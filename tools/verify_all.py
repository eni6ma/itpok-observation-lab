#!/usr/bin/env python3
"""Turnkey security and performance verifier for the ENI6MA ITPoK Observation Lab.

Runs end-to-end independent validation from a fresh clone or standalone verification kit:
  1. Binary and SHA-256 manifest integrity (darwin-arm64, linux-amd64, zero-import WASM).
  2. Circuit self-tests (Horner rotation, ETP verification, wrong-tau rejection) and WASM ABI checks.
  3. Full Python security, falsification-control, and performance-claim unit tests.
  4. Full Node.js observer, entropy, motion, and suite tests.
  5. Live 10,000-proof WASM generation + independent statistical null-gate verification.
  6. Archived transcript grading (100,000-proof archive or 200-record kit sample).
  7. Live performance benchmark suite (native single-thread, multi-core, WASM, and OpenSSL baselines).
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import platform
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from analyze import analyze  # noqa: E402
from tools.platform_bin import find_native_binary, find_node, find_wasm_module, host_key  # noqa: E402


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def run_step(label: str, cmd: list[str], cwd: Path = ROOT) -> tuple[bool, float, str]:
    t0 = time.perf_counter()
    proc = subprocess.run(cmd, cwd=str(cwd), capture_output=True, text=True, check=False)
    dt = time.perf_counter() - t0
    ok = proc.returncode == 0
    combined = (proc.stdout or "") + ("\n" + proc.stderr if proc.stderr else "")
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {label} ({dt:.2f}s)")
    if not ok:
        print(combined.strip())
    return ok, dt, combined


def check_binaries_and_manifests() -> bool:
    ok = True
    print("\n== 1. Binary & Manifest Integrity ==")
    wasm_a = ROOT / "wasm" / "observe.wasm"
    wasm_b = ROOT / "web" / "public" / "observe.wasm"
    if wasm_a.is_file() and wasm_b.is_file():
        ha = sha256_file(wasm_a)
        hb = sha256_file(wasm_b)
        if ha == hb:
            print(f"[PASS] wasm/observe.wasm == web/public/observe.wasm ({wasm_a.stat().st_size:,} B, sha256={ha[:16]}...)")
        else:
            print(f"[FAIL] WASM digest mismatch: {ha} != {hb}")
            ok = False
    else:
        w = find_wasm_module(ROOT)
        print(f"[PASS] WASM module located at {w.relative_to(ROOT)} ({w.stat().st_size:,} B, sha256={sha256_file(w)[:16]}...)")

    for rel in ("bin/itpok-observe-darwin-arm64", "bin/itpok-observe-linux-amd64"):
        p = ROOT / rel
        if p.is_file():
            print(f"[PASS] {rel} ({p.stat().st_size:,} B, sha256={sha256_file(p)[:16]}...)")
        else:
            print(f"[FAIL] Missing expected binary: {rel}")
            ok = False

    native = find_native_binary(ROOT)
    os_name, arch = host_key()
    if native is not None:
        print(f"[INFO] Active native binary for {os_name}/{arch}: {native.relative_to(ROOT)}")
    else:
        print(f"[INFO] No native binary for {os_name}/{arch}; portable zero-import WASM mode will verify circuit behavior.")

    sums_path = ROOT / "web" / "public" / "ieee-nist" / "SHA256SUMS.txt"
    if sums_path.is_file():
        lines = [ln.strip() for ln in sums_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
        checked = 0
        for ln in lines:
            digest, rel = ln.split(None, 1)
            target = sums_path.parent / rel.strip()
            if not target.is_file() or sha256_file(target) != digest:
                print(f"[FAIL] SHA256SUMS mismatch or missing file: {rel}")
                ok = False
            else:
                checked += 1
        if checked == len(lines):
            print(f"[PASS] web/public/ieee-nist/SHA256SUMS.txt ({checked}/{len(lines)} files verified)")
    return ok


def check_security_and_statistics(node_bin: str | None) -> bool:
    ok = True
    print("\n== 2. Security, Circuit Self-Tests & Statistical Gates ==")
    native = find_native_binary(ROOT)
    wasm = find_wasm_module(ROOT)

    if native is not None:
        with tempfile.TemporaryDirectory(prefix="itpok-selftest-") as td:
            step_ok, _, _ = run_step(
                f"Native circuit self-test ({native.name})",
                [str(native), "--self-test", "--evidence", td],
            )
            ok = ok and step_ok

    if node_bin is not None:
        step_ok, _, _ = run_step(
            "Portable WASM ABI zero-import & self-test",
            [node_bin, str(ROOT / "tests" / "wasm_sample.mjs"), str(wasm), "self-test"],
        )
        ok = ok and step_ok
        step_ok, _, _ = run_step(
            "Portable WASM 200-proof schema & nonce-binding check",
            [node_bin, str(ROOT / "tests" / "wasm_sample.mjs"), str(wasm), "200"],
        )
        ok = ok and step_ok

    step_ok, _, _ = run_step(
        "Python security, falsification & performance claim tests (unittest)",
        [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-p", "test_*.py", "-v"],
    )
    ok = ok and step_ok

    if node_bin is not None:
        mjs_tests = sorted((ROOT / "tests").glob("*.test.mjs"))
        if mjs_tests:
            step_ok, _, _ = run_step(
                f"Node.js observer, entropy & suite tests ({len(mjs_tests)} files)",
                [node_bin, "--test", *[str(p) for p in mjs_tests]],
            )
            ok = ok and step_ok

        # Live portable WASM 10,000-proof run + independent analyzer gate (works on all OS/arch)
        cli_path = ROOT / "cli.mjs"
        if cli_path.is_file():
            with tempfile.TemporaryDirectory(prefix="itpok-wasm-10k-") as td:
                d = Path(td)
                out_log = d / "wasm-10k.ndjson"
                out_stats = d / "wasm-10k.stats.json"
                ledger = d / "nonce-ledger.json"
                step_ok, _, _ = run_step(
                    "Live portable WASM 10,000-proof generation (cli.mjs)",
                    [
                        node_bin,
                        str(cli_path),
                        "--count",
                        "10000",
                        "--batch",
                        "2000",
                        "--profile",
                        "horner",
                        "--wasm",
                        str(wasm),
                        "--ledger",
                        str(ledger),
                        "--out",
                        str(out_log),
                        "--stats",
                        str(out_stats),
                    ],
                )
                ok = ok and step_ok
                if step_ok:
                    t0 = time.perf_counter()
                    pub = analyze(out_log)
                    dt = time.perf_counter() - t0
                    gate_ok = bool(
                        pub["schema_ok"]
                        and pub["nonce_bound"]
                        and pub["validation_ones"] == 10000
                        and pub["inside_null"]
                    )
                    status = "PASS" if gate_ok else "FAIL"
                    print(
                        f"[{status}] Independent Python gate on live WASM 10K log ({dt:.2f}s) "
                        f"chi2_max={pub['max_position_chi_square']:.2f}<=160, "
                        f"lag1_max={pub['max_lag1_abs_r']:.5f}, pair_max={pub['max_pair_abs_r']:.5f}, "
                        f"verdict={'BLOCKED' if gate_ok else 'OUT_OF_BAND'}"
                    )
                    ok = ok and gate_ok

    # Archived transcript audit
    archive_100k = ROOT / "logs" / "proof-100000.ndjson"
    stats_100k = ROOT / "logs" / "proof-100000.stats.json"
    archive_200 = ROOT / "logs" / "proof-200.ndjson"
    stats_200 = ROOT / "logs" / "proof-200.stats.json"
    if archive_100k.is_file() and stats_100k.is_file():
        step_ok, _, _ = run_step(
            "Independent grade of archived 100,000-proof log (grade.py)",
            [sys.executable, str(ROOT / "grade.py"), str(archive_100k), str(stats_100k)],
        )
        ok = ok and step_ok
    elif archive_200.is_file() and stats_200.is_file():
        step_ok, _, _ = run_step(
            "Independent grade of bundled 200-proof sample (grade.py)",
            [sys.executable, str(ROOT / "grade.py"), str(archive_200), str(stats_200)],
        )
        ok = ok and step_ok

    pub_analyzer = ROOT / "tools" / "analyze_public.py"
    sample_excerpt = ROOT / "web" / "public" / "lab" / "data" / "supplied-excerpt.ndjson"
    if pub_analyzer.is_file() and sample_excerpt.is_file():
        step_ok, _, _ = run_step(
            "Independent public analyzer on 19-record legacy excerpt",
            [sys.executable, str(pub_analyzer), str(sample_excerpt), "--profile", "legacy"],
        )
        ok = ok and step_ok

    return ok


def check_performance(node_bin: str | None, full: bool, wasm_only: bool, bench_out: Path | None) -> bool:
    print("\n== 3. Performance Benchmark & OpenSSL Baseline Verification ==")
    if node_bin is None:
        print("[FAIL] Node.js 18+ is required to run WASM and OpenSSL cryptographic baselines.")
        return False

    with tempfile.TemporaryDirectory(prefix="itpok-verify-bench-") as td:
        out_path = bench_out if bench_out is not None else (Path(td) / "benchmark-local.json")
        cmd = [sys.executable, str(ROOT / "tools" / "benchmark_circuit.py"), "--out", str(out_path)]
        if not full:
            cmd.append("--quick")
        if wasm_only:
            cmd.append("--wasm-only")

        mode_label = "full 5-trial 200K" if full else "quick 3-trial 100K"
        step_ok, _, stdout = run_step(f"Circuit & OpenSSL benchmark suite ({mode_label})", cmd)
        if not step_ok:
            return False

        data = json.loads(out_path.read_text(encoding="utf-8"))
        checks_ok = True
        if data["environment"]["wasm_host_imports"] != 0:
            print("[FAIL] WASM module must have 0 host imports")
            checks_ok = False

        wasm_r2 = data["wasm_single_thread"]["linear_fit"]["r_squared"]
        if wasm_r2 < 0.99:
            print(f"[FAIL] WASM linear fit R^2 too low: {wasm_r2}")
            checks_ok = False
        w_top = data["wasm_single_thread"]["scales"][-1]
        print(
            f"[PASS] WASM linear scaling: {w_top['us_per_proof']['mean']:.2f} us/proof "
            f"({w_top['proofs_per_second']['mean']:,.0f} proofs/s, R^2={wasm_r2})"
        )

        if data["native_single_thread"] is not None:
            nat_r2 = data["native_single_thread"]["linear_fit"]["r_squared"]
            if nat_r2 < 0.99:
                print(f"[FAIL] Native linear fit R^2 too low: {nat_r2}")
                checks_ok = False
            n100 = next(r for r in data["native_single_thread"]["scales"] if r["count"] == 100000)
            mc_top = data["native_multicore"][-1]
            ver = data["verification"]
            inv_ok = bool(
                ver["self_test_exit"] == 0
                and ver["deterministic_seed_reproducible"]
                and ver["fresh_100k_grade_pass"]
                and ver["fresh_100k_stats"]["inside_null"]
                and ver["fresh_100k_stats"]["extractor_whole_word_hits"] == 0
            )
            if not inv_ok:
                print("[FAIL] Native benchmark circuit invariants failed")
                checks_ok = False
            print(
                f"[PASS] Native 1-thread 100K: {n100['us_per_proof']['mean']:.2f} us/proof "
                f"({n100['proofs_per_second']['mean']:,.0f} proofs/s, R^2={nat_r2})"
            )
            print(
                f"[PASS] Native {mc_top['workers']}-worker parallel: "
                f"{mc_top['aggregate_proofs_per_second']['mean']:,.0f} proofs/s "
                f"({mc_top['speedup_vs_1_worker']}x speedup)"
            )

        ed_sign = next((b for b in data["crypto_baselines_single_thread"] if "Ed25519 sign" in b["primitive"]), None)
        rsa_sign = next((b for b in data["crypto_baselines_single_thread"] if "RSA-2048 sign" in b["primitive"]), None)
        if ed_sign and rsa_sign:
            print(
                f"[PASS] Same-machine OpenSSL baselines measured ({len(data['crypto_baselines_single_thread'])} primitives): "
                f"Ed25519 sign={ed_sign['us_per_op']['mean']:.2f} us, RSA-2048 sign={rsa_sign['us_per_op']['mean']:.2f} us"
            )
        if bench_out is not None:
            print(f"[INFO] Saved local benchmark JSON to {bench_out}")
        return checks_ok


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--security-only", action="store_true", help="Skip timing benchmarks and run security/integrity tests only")
    parser.add_argument("--full", action="store_true", help="Run full 5-trial 200K benchmarks instead of quick 3-trial 100K")
    parser.add_argument("--wasm-only", action="store_true", help="Force WASM-only mode for timing benchmarks")
    parser.add_argument("--bench-out", type=Path, default=None, help="Optional path to save the local benchmark JSON report")
    args = parser.parse_args()

    t_start = time.perf_counter()
    node_bin = find_node()
    print("ENI6MA ITPoK Observation Lab: Independent Security & Performance Verification")
    print(f"Host: {platform.system()} {platform.release()} ({platform.machine()}) | Python {platform.python_version()} | Node {node_bin or 'NOT FOUND'}")

    ok_1 = check_binaries_and_manifests()
    ok_2 = check_security_and_statistics(node_bin)
    ok_3 = True if args.security_only else check_performance(node_bin, args.full, args.wasm_only, args.bench_out)

    total = time.perf_counter() - t_start
    all_ok = ok_1 and ok_2 and ok_3
    print("\n======================================================================")
    print(f"VERIFICATION {'PASSED' if all_ok else 'FAILED'} in {total:.2f}s")
    print("======================================================================")
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
