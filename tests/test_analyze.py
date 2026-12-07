import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from analyze import analyze, path_is_withheld, schema_ok  # noqa: E402
from constants import COLUMN_MODULI, N, N_PAIRS, PROFILE_PAIRS, PUBLIC_TAU0, draw_pairs  # noqa: E402
from tools.platform_bin import find_native_binary, find_node, find_wasm_module  # noqa: E402

BIN = find_native_binary(ROOT)
WASM = find_wasm_module(ROOT)
NODE_BIN = find_node()
NODE_SCRIPT = ROOT / "tests" / "wasm_sample.mjs"


class RecorderTests(unittest.TestCase):
    @unittest.skipIf(BIN is None, "No native itpok-observe binary for this host OS/arch; WASM tests still run")
    def test_self_test(self):
        proc = subprocess.run([str(BIN), "--self-test"], check=False, capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertIn("self-test ok", proc.stdout)

    def test_pairs_are_32_splitmix64_pairs(self):
        self.assertEqual(len(PROFILE_PAIRS), N_PAIRS)
        self.assertEqual(len(set(PROFILE_PAIRS)), N_PAIRS)
        self.assertEqual(list(PROFILE_PAIRS), draw_pairs())

    def test_refuses_withheld_path(self):
        self.assertTrue(path_is_withheld(Path("/tmp/out/grader/enrollment.json")))
        self.assertTrue(path_is_withheld(Path("enrollment.json")))
        if BIN is not None:
            proc = subprocess.run(
                [str(BIN), "--count", "1", "--out", "/tmp/out/grader/enrollment.json"],
                check=False,
                capture_output=True,
                text=True,
            )
            self.assertEqual(proc.returncode, 5)
            self.assertIn("refusing", proc.stderr)
        with self.assertRaises(PermissionError):
            analyze(Path("/tmp/out/grader/enrollment.json"))

    @unittest.skipIf(BIN is None, "No native itpok-observe binary for this host OS/arch; WASM tests still run")
    def test_public_tuple_and_hashes(self):
        with tempfile.TemporaryDirectory() as tmp:
            log = Path(tmp) / "sample.ndjson"
            stats = Path(tmp) / "sample.stats.json"
            proc = subprocess.run(
                [str(BIN), "--count", "40", "--out", str(log), "--stats", str(stats)],
                check=False,
                capture_output=True,
                text=True,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            result = analyze(log)
            self.assertTrue(result["schema_ok"])
            self.assertTrue(result["nonce_bound"])
            self.assertEqual(result["lines"], 40)
            self.assertEqual(result["validation_ones"], 40)
            self.assertFalse(result["gate_applied"])
            raw_line = log.read_text(encoding="utf-8").splitlines()[0]
            first = json.loads(raw_line)
            self.assertEqual(set(first), {"challenge", "response", "validation"})
            self.assertEqual(set(first["challenge"]), {"nonce", "tau", "offsets"})
            self.assertIsInstance(first["challenge"]["tau"], str)
            tau0 = int(first["challenge"]["tau"])
            self.assertEqual(first["challenge"]["nonce"], format(tau0, "016x"))
            self.assertEqual(len(first["challenge"]["offsets"]), N)
            self.assertEqual(len(first["response"]["witnesses"]), N)
            for index, value in enumerate(first["challenge"]["offsets"]):
                self.assertLess(value, COLUMN_MODULI[index])
            for index, value in enumerate(first["response"]["witnesses"]):
                self.assertLess(value, COLUMN_MODULI[index])
            self.assertEqual(set(first["response"]), {"witnesses"})
            self.assertEqual(first["validation"], {"bit": 1, "binds": "challenge.nonce"})
            self.assertEqual(raw_line.count(first["challenge"]["nonce"]), 1)
            taus = []
            for line in log.read_text(encoding="utf-8").splitlines():
                item = json.loads(line)
                tau = int(item["challenge"]["tau"])
                taus.append(tau)
                self.assertEqual(item["challenge"]["nonce"], format(tau, "016x"))
                self.assertEqual(len(item["challenge"]["offsets"]), N)
            self.assertEqual(taus, list(range(taus[0], taus[0] + 40)))
            self.assertEqual(len(set(taus)), 40)
            raw = log.read_text(encoding="utf-8")
            for forbidden in ("credential", "bijection", "enrollment", '"mask"', "raw_word", "timestamp", "payload"):
                self.assertNotIn(forbidden, raw)
            self.assertTrue(schema_ok(first))

    def test_schema_requires_tau_and_rejects_a_repeated_nonce(self):
        def line(tau, offsets=None, witnesses=None):
            nonce = format(tau, "016x")
            payload = {
                "challenge": {
                    "nonce": nonce,
                    "tau": str(tau),
                    "offsets": [j % 70 for j in range(N)] if offsets is None else offsets,
                },
                "response": {"witnesses": [(j + 1) % 70 for j in range(N)] if witnesses is None else witnesses},
                "validation": {"bit": 1, "binds": "challenge.nonce"},
            }
            return json.dumps(payload, separators=(",", ":"))

        good = json.loads(line(PUBLIC_TAU0))
        self.assertTrue(schema_ok(good))
        missing = json.loads(line(PUBLIC_TAU0))
        del missing["challenge"]["tau"]
        self.assertFalse(schema_ok(missing))
        as_int = json.loads(line(PUBLIC_TAU0))
        as_int["challenge"]["tau"] = PUBLIC_TAU0
        self.assertFalse(schema_ok(as_int))
        bad_offsets = [j % 70 for j in range(N)]
        bad_offsets[0] = 70
        wide = json.loads(line(PUBLIC_TAU0, offsets=bad_offsets))
        self.assertFalse(schema_ok(wide))
        mismatched = json.loads(line(PUBLIC_TAU0))
        mismatched["challenge"]["nonce"] = "0000000000000001"
        self.assertFalse(schema_ok(mismatched))
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "dup.ndjson"
            path.write_text(line(PUBLIC_TAU0) + "\n" + line(PUBLIC_TAU0) + "\n", encoding="utf-8")
            result = analyze(path)
            self.assertFalse(result["schema_ok"])
            self.assertFalse(result["nonce_bound"])
            self.assertEqual(result["lines"], 1)

    @unittest.skipIf(BIN is None, "No native itpok-observe binary for this host OS/arch; WASM tests still run")
    def test_gate_10000(self):
        with tempfile.TemporaryDirectory() as tmp:
            log = Path(tmp) / "gate.ndjson"
            stats = Path(tmp) / "gate.stats.json"
            proc = subprocess.run(
                [str(BIN), "--count", "10000", "--out", str(log), "--stats", str(stats)],
                check=False,
                capture_output=True,
                text=True,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            result = analyze(log)
            grade = subprocess.run(
                [sys.executable, str(ROOT / "grade.py"), str(log), str(stats)],
                check=False,
                capture_output=True,
                text=True,
            )
            self.assertTrue(result["schema_ok"])
            self.assertEqual(result["lines"], 10000)
            self.assertLessEqual(
                result["max_position_chi_square"], result["position_chi_square_threshold"]
            )
            self.assertLessEqual(result["max_lag1_abs_r"], result["pearson_threshold"])
            self.assertNotIn("differs", grade.stdout)
            self.assertNotIn("public tuple check failed", grade.stdout)
            self.assertLessEqual(result["max_pair_abs_r"], result["pearson_threshold"])
            self.assertTrue(result["inside_null"])
            self.assertEqual(grade.returncode, 0, grade.stdout + grade.stderr)
            self.assertIn("GRADE PASS", grade.stdout)

    @unittest.skipIf(NODE_BIN is None, "Node.js 18+ not found on PATH")
    def test_wasm_transcript_preview(self):
        node = subprocess.run([NODE_BIN, "--version"], check=False, capture_output=True, text=True)
        self.assertEqual(node.returncode, 0, node.stderr)
        wasm = subprocess.run(
            [NODE_BIN, str(NODE_SCRIPT), str(WASM), "200"],
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertEqual(wasm.returncode, 0, wasm.stdout + wasm.stderr)
        for marker in ("PASS line_count 200", "PASS one-line-json", "PASS nonce-binding", "PASS preview 200"):
            self.assertIn(marker, wasm.stdout)
        self_test = subprocess.run(
            [NODE_BIN, str(NODE_SCRIPT), str(WASM), "self-test"],
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertEqual(self_test.returncode, 0, self_test.stderr)
        self.assertIn("wasm self-test ok", self_test.stdout)


if __name__ == "__main__":
    unittest.main()
