import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from analyze import analyze, path_is_withheld, schema_ok  # noqa: E402
from constants import draw_pairs  # noqa: E402

BIN = ROOT / "bin" / "itpok-observe"
WASM = ROOT / "wasm" / "observe.wasm"
NODE_SCRIPT = ROOT / "tests" / "wasm_sample.mjs"


class RecorderTests(unittest.TestCase):
    def test_self_test(self):
        proc = subprocess.run([str(BIN), "--self-test"], check=False, capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertIn("self-test ok", proc.stdout)

    def test_pairs_match_preregistered_draw(self):
        proc = subprocess.run([str(BIN), "--print-pairs"], check=False, capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        got = []
        for line in proc.stdout.splitlines():
            left, right = line.split()
            got.append((int(left), int(right)))
        self.assertEqual(got, draw_pairs())
        self.assertEqual(len(got), 32)
        self.assertEqual(len(set(got)), 32)

    def test_refuses_withheld_path(self):
        self.assertTrue(path_is_withheld(Path("/tmp/out/grader/enrollment.json")))
        self.assertTrue(path_is_withheld(Path("enrollment.json")))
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
            self.assertEqual(set(first["challenge"]), {"nonce", "offsets"})
            self.assertEqual(set(first["response"]), {"witnesses"})
            self.assertEqual(first["validation"], {"bit": 1, "binds": "challenge.nonce"})
            self.assertEqual(raw_line.count(first["challenge"]["nonce"]), 1)
            raw = log.read_text(encoding="utf-8")
            for forbidden in ("credential", "bijection", "enrollment", '"mask"', "raw_word", "timestamp", "payload"):
                self.assertNotIn(forbidden, raw)
            self.assertTrue(schema_ok(first))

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
            grade = subprocess.run(
                [sys.executable, str(ROOT / "grade.py"), str(log), str(stats)],
                check=False,
                capture_output=True,
                text=True,
            )
            self.assertEqual(grade.returncode, 0, grade.stdout + grade.stderr)
            self.assertIn("GRADE PASS", grade.stdout)

    def test_wasm_sample_matches_native_line(self):
        node = subprocess.run(["node", "--version"], check=False, capture_output=True, text=True)
        self.assertEqual(node.returncode, 0, node.stderr)
        with tempfile.TemporaryDirectory() as tmp:
            log = Path(tmp) / "one.ndjson"
            proc = subprocess.run(
                [str(BIN), "--count", "1", "--out", str(log)],
                check=False,
                capture_output=True,
                text=True,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            native = log.read_text(encoding="utf-8").splitlines()[0]
            wasm = subprocess.run(
                ["node", str(NODE_SCRIPT), str(WASM), "1"],
                check=False,
                capture_output=True,
                text=True,
            )
            self.assertEqual(wasm.returncode, 0, wasm.stderr)
            sample, summary = wasm.stdout.split("\n", 1)
            self.assertEqual(sample, native)
            self.assertIn("lines 1", summary)
            self_test = subprocess.run(
                ["node", str(NODE_SCRIPT), str(WASM), "self-test"],
                check=False,
                capture_output=True,
                text=True,
            )
            self.assertEqual(self_test.returncode, 0, self_test.stderr)


if __name__ == "__main__":
    unittest.main()
