"""Independent scientific validation tests for ITPOK-POISSON-ETP-HORNER-V1 circuit performance and proof claims."""

import hashlib
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from analyze import analyze
import constants
from tools.platform_bin import find_native_binary

BIN_PATH = find_native_binary(ROOT)
BENCH_JSON = ROOT / "logs" / "benchmark-circuit-arm64.json"
WEB_IEEE_DIR = ROOT / "web" / "public" / "ieee-nist"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


class CircuitPerformanceValidationTests(unittest.TestCase):
    def test_exact_mathematical_domain_constants(self):
        prior_bits = constants.N * math.log2(50050)
        response_bits = sum(math.log2(q) for q in constants.COLUMN_MODULI)
        self.assertEqual(constants.N, 64)
        self.assertEqual(constants.COLUMN_MODULI, (70,) * 64)
        self.assertAlmostEqual(prior_bits, 999.1093, places=4)
        self.assertAlmostEqual(response_bits, 392.2741, places=4)
        self.assertAlmostEqual(constants.pearson_threshold(100000), 8.0 / math.sqrt(100000), places=12)
        self.assertAlmostEqual(constants.MATCH_NULL, 1.0 / 70.0, places=12)

    @unittest.skipIf(BIN_PATH is None, "No native itpok-observe binary for this host OS/arch")
    def test_circuit_self_tests_pass(self):
        with tempfile.TemporaryDirectory(prefix="itpok-st-") as td:
            ev = Path(td)
            r = subprocess.run(
                [str(BIN_PATH), "--self-test", "--evidence", str(ev)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(r.returncode, 0, r.stderr)
            for fname in ("horner-rotation.log.txt", "etp-verify.log.txt", "wrong-tau.log.txt"):
                p = ev / fname
                self.assertTrue(p.is_file(), f"Missing self-test evidence {fname}")
                self.assertIn("PASS", p.read_text(encoding="utf-8").upper())

    @unittest.skipIf(BIN_PATH is None, "No native itpok-observe binary for this host OS/arch")
    def test_deterministic_seed_reproducibility(self):
        seed = "fedcba9876543210" * 4
        with tempfile.TemporaryDirectory(prefix="itpok-det-") as td:
            d = Path(td)
            outs = []
            stats = []
            for idx in (1, 2):
                o = d / f"run{idx}.ndjson"
                s = d / f"run{idx}.stats.json"
                r = subprocess.run(
                    [str(BIN_PATH), "--count", "1000", "--seed", seed, "--tau0", "1700000000000000", "--out", str(o), "--stats", str(s)],
                    capture_output=True,
                    text=True,
                    check=True,
                )
                self.assertEqual(r.returncode, 0)
                outs.append(sha256_file(o))
                stats.append(sha256_file(s))
            self.assertEqual(outs[0], outs[1], "Identical seed/tau0 must emit byte-identical NDJSON")
            self.assertEqual(stats[0], stats[1], "Identical seed/tau0 must emit byte-identical stats")

    @unittest.skipIf(BIN_PATH is None, "No native itpok-observe binary for this host OS/arch")
    def test_live_10k_gate_passes_independent_grader(self):
        with tempfile.TemporaryDirectory(prefix="itpok-10k-") as td:
            d = Path(td)
            o = d / "proof-10000.ndjson"
            s = d / "proof-10000.stats.json"
            subprocess.run(
                [str(BIN_PATH), "--count", "10000", "--seed", "a" * 64, "--out", str(o), "--stats", str(s)],
                capture_output=True,
                text=True,
                check=True,
            )
            pub = analyze(o)
            self.assertTrue(pub["schema_ok"])
            self.assertTrue(pub["nonce_bound"])
            self.assertEqual(pub["validation_ones"], 10000)
            self.assertTrue(pub["inside_null"])
            self.assertLessEqual(pub["max_position_chi_square"], constants.POSITION_CHI_MAX)
            self.assertLessEqual(pub["max_lag1_abs_r"], constants.pearson_threshold(10000))
            self.assertLessEqual(pub["max_pair_abs_r"], constants.pearson_threshold(10000))
            gr = subprocess.run(
                [sys.executable, str(ROOT / "grade.py"), str(o), str(s)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(gr.returncode, 0, gr.stdout + gr.stderr)
            self.assertTrue(gr.stdout.startswith("GRADE PASS"))

    def test_published_benchmark_artifact_consistency(self):
        self.assertTrue(BENCH_JSON.is_file(), f"Run tools/benchmark_circuit.py to generate {BENCH_JSON}")
        data = json.loads(BENCH_JSON.read_text(encoding="utf-8"))
        self.assertEqual(data["profile"], constants.PROFILE_ID)
        self.assertEqual(data["environment"]["wasm_host_imports"], 0)
        # Linear scaling check across measured native counts
        self.assertGreaterEqual(data["native_single_thread"]["linear_fit"]["r_squared"], 0.99)
        # Multi-core parallel speedup check
        mc = data["native_multicore"]
        self.assertGreater(len(mc), 1)
        self.assertGreater(mc[-1]["speedup_vs_1_worker"], 1.5)
        # Verification block checks
        ver = data["verification"]
        self.assertEqual(ver["self_test_exit"], 0)
        self.assertTrue(ver["deterministic_seed_reproducible"])
        self.assertTrue(ver["fresh_100k_grade_pass"])
        self.assertTrue(ver["fresh_100k_stats"]["inside_null"])
        self.assertEqual(ver["fresh_100k_stats"]["extractor_whole_word_hits"], 0)
        # Internal arithmetic consistency on 100k native row
        row100 = next(r for r in data["native_single_thread"]["scales"] if r["count"] == 100000)
        expected_rate = 100000.0 / row100["elapsed_seconds"]["mean"]
        self.assertAlmostEqual(row100["proofs_per_second"]["mean"] / expected_rate, 1.0, places=2)
        # Ensure all crypto baselines have positive measured ops/sec and consistent 100M projections
        for base in data["crypto_baselines_single_thread"]:
            rate = base["ops_per_second"]["mean"]
            self.assertGreater(rate, 0.0)
            self.assertAlmostEqual(base["projected_100m_single_thread_seconds"], 100_000_000.0 / rate, delta=1.0)

    @unittest.skipUnless((WEB_IEEE_DIR / "SHA256SUMS.txt").is_file(), "Web IEEE/NIST manifest not present in standalone kit")
    def test_public_web_sha256_manifest_integrity(self):
        sums = WEB_IEEE_DIR / "SHA256SUMS.txt"
        self.assertTrue(sums.is_file())
        lines = [ln.strip() for ln in sums.read_text(encoding="utf-8").splitlines() if ln.strip()]
        self.assertGreaterEqual(len(lines), 10)
        for ln in lines:
            digest, rel = ln.split(None, 1)
            target = WEB_IEEE_DIR / rel.strip()
            self.assertTrue(target.is_file(), f"Missing manifest file: {rel}")
            self.assertEqual(sha256_file(target), digest, f"SHA-256 mismatch for {rel}")


if __name__ == "__main__":
    unittest.main()
