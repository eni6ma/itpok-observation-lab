#!/usr/bin/env python3
"""Reproducible circuit performance and statistical validation benchmark for ITPOK-POISSON-ETP-HORNER-V1.

Measures on the local host:
  1. Native binary single-thread scaling across N in {1000, 10000, 50000, 100000, 200000} (multi-trial).
  2. Native binary multi-core parallel throughput across worker counts P in {1, 2, 4, 8, cpu_count}.
  3. Portable WebAssembly (web/public/observe.wasm) throughput via Node.js.
  4. Same-machine standard cryptographic primitive baselines via Node.js/OpenSSL
     (SHA-256, SHA3-256, Ed25519 sign/verify, ECDSA P-256 sign/verify, RSA-2048 sign/verify).
  5. Circuit self-tests, deterministic seed reproducibility, and independent analyze.py/grade.py verification.

Writes a self-contained JSON evidence artifact for scientists and mathematicians to audit and reproduce.
"""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import hashlib
import json
import math
import os
from pathlib import Path
import platform
import shutil
import statistics
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from analyze import analyze
import constants
from tools.platform_bin import find_native_binary, find_node, find_wasm_module

BIN_PATH: Path | None = find_native_binary(ROOT)
WASM_PATH: Path = find_wasm_module(ROOT)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def summarize(samples: list[float]) -> dict:
    n = len(samples)
    mean = statistics.fmean(samples)
    med = statistics.median(samples)
    sd = statistics.stdev(samples) if n > 1 else 0.0
    se = sd / math.sqrt(n) if n > 1 else 0.0
    # Normal/t approx 95% CI (for n=5, t_{0.975,4} = 2.7764)
    t_crit = 2.7764 if n == 5 else (1.96 if n >= 30 else 2.5706)
    return {
        "trials": n,
        "mean": round(mean, 6),
        "median": round(med, 6),
        "stdev": round(sd, 6),
        "min": round(min(samples), 6),
        "max": round(max(samples), 6),
        "ci95_halfwidth": round(t_crit * se, 6),
        "samples": [round(x, 6) for x in samples],
    }


def ols_linear(xs: list[float], ys: list[float]) -> dict:
    mx = statistics.fmean(xs)
    my = statistics.fmean(ys)
    sxx = sum((x - mx) ** 2 for x in xs)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    syy = sum((y - my) ** 2 for y in ys)
    slope = sxy / sxx if sxx else 0.0
    intercept = my - slope * mx
    r2 = (sxy * sxy) / (sxx * syy) if (sxx and syy) else 1.0
    return {
        "slope_sec_per_proof": slope,
        "slope_us_per_proof": round(slope * 1e6, 4),
        "intercept_ms": round(intercept * 1e3, 4),
        "r_squared": round(r2, 6),
    }


def cpu_brand() -> str:
    if sys.platform == "darwin":
        r = subprocess.run(["sysctl", "-n", "machdep.cpu.brand_string"], capture_output=True, text=True)
        if r.returncode == 0 and r.stdout.strip():
            return r.stdout.strip()
    elif sys.platform.startswith("linux"):
        cpuinfo = Path("/proc/cpuinfo")
        if cpuinfo.is_file():
            for line in cpuinfo.read_text(encoding="utf-8", errors="ignore").splitlines():
                if line.lower().startswith("model name"):
                    parts = line.split(":", 1)
                    if len(parts) == 2 and parts[1].strip():
                        return parts[1].strip()
    return platform.processor() or platform.machine()


def run_native_single(count: int, seed_hex: str, tmpdir: Path, tag: str) -> tuple[float, Path, Path]:
    out_path = tmpdir / f"native-{tag}.ndjson"
    stats_path = tmpdir / f"native-{tag}.stats.json"
    t0 = time.perf_counter()
    res = subprocess.run(
        [str(BIN_PATH), "--count", str(count), "--seed", seed_hex, "--out", str(out_path), "--stats", str(stats_path)],
        capture_output=True,
        text=True,
        check=True,
    )
    elapsed = time.perf_counter() - t0
    _ = res
    return elapsed, out_path, stats_path


def benchmark_native_scaling(scales: list[int], trials: int, tmpdir: Path) -> dict:
    rows = []
    xs, ys = [], []
    # Warm up binary/page cache once
    w_t, w_o, w_s = run_native_single(1000, f"{0xA00000:064x}", tmpdir, "warmup")
    w_o.unlink(missing_ok=True)
    w_s.unlink(missing_ok=True)

    for scale in scales:
        elapsed_list = []
        us_list = []
        rate_list = []
        for t in range(trials):
            seed_hex = f"{(0x100000 + scale * 17 + t):064x}"
            dt, op, sp = run_native_single(scale, seed_hex, tmpdir, f"s{scale}-t{t}")
            elapsed_list.append(dt)
            us_list.append((dt / scale) * 1e6)
            rate_list.append(scale / dt)
            # Keep one 100k artifact for statistical audit if needed, delete others to save space
            if not (scale == 100000 and t == 0):
                op.unlink(missing_ok=True)
                sp.unlink(missing_ok=True)
        row = {
            "count": scale,
            "elapsed_seconds": summarize(elapsed_list),
            "us_per_proof": summarize(us_list),
            "proofs_per_second": summarize(rate_list),
        }
        rows.append(row)
        xs.append(float(scale))
        ys.append(row["elapsed_seconds"]["mean"])

    return {
        "scales": rows,
        "linear_fit": ols_linear(xs, ys),
        "sample_100k_out": str(tmpdir / "native-s100000-t0.ndjson"),
        "sample_100k_stats": str(tmpdir / "native-s100000-t0.stats.json"),
    }


def benchmark_native_multicore(per_worker_count: int, trials: int, tmpdir: Path) -> list[dict]:
    ncpu = os.cpu_count() or 4
    worker_counts = sorted({w for w in (1, 2, 4, 8, ncpu) if w <= ncpu})
    results = []
    baseline_rate = None

    for workers in worker_counts:
        wall_times = []
        agg_rates = []
        total_proofs = workers * per_worker_count
        for t in range(trials):
            def task(idx: int) -> tuple[Path, Path]:
                seed_hex = f"{(0x500000 + workers * 1000 + t * 100 + idx):064x}"
                _, op, sp = run_native_single(per_worker_count, seed_hex, tmpdir, f"mc-w{workers}-t{t}-i{idx}")
                return op, sp

            t0 = time.perf_counter()
            with ThreadPoolExecutor(max_workers=workers) as ex:
                paths = list(ex.map(task, range(workers)))
            wall = time.perf_counter() - t0
            for op, sp in paths:
                op.unlink(missing_ok=True)
                sp.unlink(missing_ok=True)
            wall_times.append(wall)
            agg_rates.append(total_proofs / wall)

        mean_rate = statistics.fmean(agg_rates)
        if baseline_rate is None:
            baseline_rate = mean_rate
        results.append({
            "workers": workers,
            "proofs_per_worker": per_worker_count,
            "total_proofs": total_proofs,
            "wall_seconds": summarize(wall_times),
            "aggregate_proofs_per_second": summarize(agg_rates),
            "effective_us_per_proof": round(1e6 / mean_rate, 4),
            "speedup_vs_1_worker": round(mean_rate / baseline_rate, 3),
            "projected_100m_seconds": round(100_000_000 / mean_rate, 2),
        })
    return results


def benchmark_wasm_and_crypto(node_bin: str, wasm_scales: list[int], trials: int) -> dict:
    js = r"""
const fs = require('node:fs');
const crypto = require('node:crypto');
const { performance } = require('node:perf_hooks');

async function main() {
  const cfg = JSON.parse(process.env.BENCH_CFG);
  const wasmBytes = fs.readFileSync(cfg.wasmPath);
  const mod = await WebAssembly.compile(wasmBytes);
  const imports = WebAssembly.Module.imports(mod);
  const inst = await WebAssembly.instantiate(mod, {});
  const exp = inst.exports;

  // Warm up WASM
  exp.reset();
  exp.add(500);

  const wasmResults = [];
  for (const count of cfg.wasmScales) {
    const times = [];
    const us = [];
    const rates = [];
    let lastBytes = 0;
    for (let t = 0; t < cfg.trials; t++) {
      if (exp.reset() !== 0) throw new Error('wasm reset failed');
      const t0 = performance.now();
      if (exp.add(count) !== 0) throw new Error('wasm add failed');
      const dt = (performance.now() - t0) / 1000.0;
      if (exp.line_count() !== count) throw new Error('wasm line_count mismatch');
      lastBytes = exp.log_len() >>> 0;
      times.push(dt);
      us.push((dt / count) * 1e6);
      rates.push(count / dt);
    }
    wasmResults.push({ count, ndjson_bytes: lastBytes, times, us, rates });
  }

  // Same-machine standard cryptographic primitive baselines (Node.js / OpenSSL)
  const msg = Buffer.alloc(64, 0x42);
  const edKeys = crypto.generateKeyPairSync('ed25519');
  const ecKeys = crypto.generateKeyPairSync('ec', { namedCurve: 'prime256v1' });
  const rsaKeys = crypto.generateKeyPairSync('rsa', { modulusLength: 2048 });

  const edSig = crypto.sign(null, msg, edKeys.privateKey);
  const ecSig = crypto.sign('sha256', msg, ecKeys.privateKey);
  const rsaSig = crypto.sign('sha256', msg, rsaKeys.privateKey);

  function bench(name, iterations, fn) {
    // Warm up
    for (let i = 0; i < Math.min(200, iterations); i++) fn();
    const times = [];
    const us = [];
    const rates = [];
    for (let t = 0; t < cfg.trials; t++) {
      const t0 = performance.now();
      for (let i = 0; i < iterations; i++) fn();
      const dt = (performance.now() - t0) / 1000.0;
      times.push(dt);
      us.push((dt / iterations) * 1e6);
      rates.push(iterations / dt);
    }
    return { primitive: name, iterations, times, us, rates };
  }

  const cryptoBaselines = [
    bench('SHA-256 (64B input)', 100000, () => crypto.createHash('sha256').update(msg).digest()),
    bench('SHA3-256 (64B input)', 100000, () => crypto.createHash('sha3-256').update(msg).digest()),
    bench('Ed25519 sign (64B)', 10000, () => crypto.sign(null, msg, edKeys.privateKey)),
    bench('Ed25519 verify (64B)', 10000, () => crypto.verify(null, msg, edKeys.publicKey, edSig)),
    bench('ECDSA P-256 sign (64B)', 10000, () => crypto.sign('sha256', msg, ecKeys.privateKey)),
    bench('ECDSA P-256 verify (64B)', 10000, () => crypto.verify('sha256', msg, ecKeys.publicKey, ecSig)),
    bench('RSA-2048 sign (64B)', 500, () => crypto.sign('sha256', msg, rsaKeys.privateKey)),
    bench('RSA-2048 verify (64B)', 5000, () => crypto.verify('sha256', msg, rsaKeys.publicKey, rsaSig)),
  ];

  process.stdout.write(JSON.stringify({
    node_version: process.version,
    openssl_version: process.versions.openssl,
    wasm_imports: imports.length,
    wasm_results: wasmResults,
    crypto_baselines: cryptoBaselines,
  }));
}

main().catch((err) => { console.error(err); process.exit(1); });
"""
    cfg = json.dumps({"wasmPath": str(WASM_PATH), "wasmScales": wasm_scales, "trials": trials})
    env = dict(os.environ, BENCH_CFG=cfg)
    r = subprocess.run([node_bin, "-e", js], env=env, capture_output=True, text=True, check=True)
    raw = json.loads(r.stdout)

    wasm_rows = []
    xs, ys = [], []
    for row in raw["wasm_results"]:
        s_t = summarize(row["times"])
        wasm_rows.append({
            "count": row["count"],
            "ndjson_bytes": row["ndjson_bytes"],
            "elapsed_seconds": s_t,
            "us_per_proof": summarize(row["us"]),
            "proofs_per_second": summarize(row["rates"]),
        })
        xs.append(float(row["count"]))
        ys.append(s_t["mean"])

    crypto_rows = []
    for row in raw["crypto_baselines"]:
        s_us = summarize(row["us"])
        s_rate = summarize(row["rates"])
        crypto_rows.append({
            "primitive": row["primitive"],
            "iterations_per_trial": row["iterations"],
            "us_per_op": s_us,
            "ops_per_second": s_rate,
            "projected_100m_single_thread_seconds": round(100_000_000 / s_rate["mean"], 2),
        })

    return {
        "node_version": raw["node_version"],
        "openssl_version": raw["openssl_version"],
        "wasm_host_imports": raw["wasm_imports"],
        "wasm_scaling": {
            "scales": wasm_rows,
            "linear_fit": ols_linear(xs, ys),
        },
        "crypto_baselines_single_thread": crypto_rows,
    }


def verify_circuit_invariants(sample_100k_out: Path, sample_100k_stats: Path, tmpdir: Path) -> dict:
    # 1. Circuit self-tests
    ev_dir = tmpdir / "self-test-evidence"
    ev_dir.mkdir(exist_ok=True)
    st = subprocess.run(
        [str(BIN_PATH), "--self-test", "--evidence", str(ev_dir)],
        capture_output=True,
        text=True,
        check=True,
    )
    self_test_logs = {
        p.name: p.read_text(encoding="utf-8").strip()
        for p in sorted(ev_dir.glob("*.log.txt"))
    }

    # 2. Deterministic reproducibility check on identical seed & tau0
    seed = "0123456789abcdef" * 4
    _, o1, s1 = run_native_single(2000, seed, tmpdir, "det-1")
    _, o2, s2 = run_native_single(2000, seed, tmpdir, "det-2")
    det_log_match = sha256_file(o1) == sha256_file(o2)
    det_stats_match = sha256_file(s1) == sha256_file(s2)
    o1.unlink(missing_ok=True)
    o2.unlink(missing_ok=True)
    s1.unlink(missing_ok=True)
    s2.unlink(missing_ok=True)

    # 3. Independent analyze.py + grade.py check on freshly generated 100,000-proof benchmark run
    pub = analyze(sample_100k_out)
    grade = subprocess.run(
        [sys.executable, str(ROOT / "grade.py"), str(sample_100k_out), str(sample_100k_stats)],
        capture_output=True,
        text=True,
        check=True,
    )
    rec_stats = json.loads(sample_100k_stats.read_text(encoding="utf-8"))
    sample_100k_out.unlink(missing_ok=True)
    sample_100k_stats.unlink(missing_ok=True)

    # 4. Also check the archived 100,000-proof stats in logs/proof-100000.stats.json
    archived_stats = json.loads((ROOT / "logs" / "proof-100000.stats.json").read_text(encoding="utf-8"))

    return {
        "self_test_exit": st.returncode,
        "self_test_logs": self_test_logs,
        "deterministic_seed_reproducible": bool(det_log_match and det_stats_match),
        "fresh_100k_grade_pass": grade.stdout.strip().startswith("GRADE PASS"),
        "fresh_100k_stats": {
            "lines": pub["lines"],
            "schema_ok": pub["schema_ok"],
            "nonce_bound": pub["nonce_bound"],
            "validation_ones": pub["validation_ones"],
            "max_position_chi_square": round(pub["max_position_chi_square"], 6),
            "mean_position_chi_square": round(pub["mean_position_chi_square"], 6),
            "position_chi_square_threshold": pub["position_chi_square_threshold"],
            "max_lag1_abs_r": round(pub["max_lag1_abs_r"], 8),
            "max_pair_abs_r": round(pub["max_pair_abs_r"], 8),
            "pearson_threshold": round(pub["pearson_threshold"], 8),
            "inside_null": pub["inside_null"],
            "extractor_whole_word_hits": rec_stats["extractor_whole_word_hits"],
        },
        "archived_100k_stats_sha256": sha256_file(ROOT / "logs" / "proof-100000.stats.json"),
        "archived_100k_inside_null": archived_stats["inside_null"],
    }


def main() -> int:
    global BIN_PATH, WASM_PATH
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "logs" / "benchmark-circuit-arm64.json")
    parser.add_argument("--trials", type=int, default=5)
    parser.add_argument("--quick", action="store_true", help="Run a shorter 3-trial benchmark up to 100k")
    parser.add_argument("--bin", type=Path, default=None, help="Explicit path to native itpok-observe binary")
    parser.add_argument("--wasm", type=Path, default=None, help="Explicit path to observe.wasm module")
    parser.add_argument(
        "--wasm-only",
        action="store_true",
        help="Benchmark portable WASM and OpenSSL baselines without requiring a native host binary",
    )
    args = parser.parse_args()

    if args.wasm is not None:
        WASM_PATH = find_wasm_module(ROOT, args.wasm)
    if args.wasm_only:
        BIN_PATH = None
    elif args.bin is not None:
        BIN_PATH = find_native_binary(ROOT, args.bin)
        if BIN_PATH is None:
            raise RuntimeError(f"Requested native binary is missing or not executable: {args.bin}")
    else:
        BIN_PATH = find_native_binary(ROOT)

    trials = 3 if args.quick else args.trials
    native_scales = [1000, 10000, 50000, 100000] if args.quick else [1000, 10000, 50000, 100000, 200000]
    wasm_scales = [1000, 10000, 50000] if args.quick else [1000, 10000, 50000, 100000]
    mc_per_worker = 25000 if args.quick else 50000

    node_bin = find_node()
    if not node_bin:
        raise RuntimeError("Node.js binary not found; required for WASM and OpenSSL crypto baselines.")

    native = None
    invariants = None
    multicore = None
    with tempfile.TemporaryDirectory(prefix="itpok-bench-") as td:
        tmpdir = Path(td)
        if BIN_PATH is not None:
            native = benchmark_native_scaling(native_scales, trials, tmpdir)
            invariants = verify_circuit_invariants(
                Path(native.pop("sample_100k_out")),
                Path(native.pop("sample_100k_stats")),
                tmpdir,
            )
            multicore = benchmark_native_multicore(mc_per_worker, trials, tmpdir)
        else:
            archived_stats_path = ROOT / "logs" / "proof-100000.stats.json"
            archived_stats = json.loads(archived_stats_path.read_text(encoding="utf-8")) if archived_stats_path.is_file() else {}
            invariants = {
                "mode": "wasm-only",
                "note": "No native binary matched host OS/arch or --wasm-only was requested.",
                "archived_100k_stats_sha256": sha256_file(archived_stats_path) if archived_stats_path.is_file() else None,
                "archived_100k_inside_null": archived_stats.get("inside_null"),
            }
        wasm_crypto = benchmark_wasm_and_crypto(node_bin, wasm_scales, trials)

    # Canonical mathematical domain constants (exact formulas, no approximations conflating domain with security bits)
    prior_bits = 64 * math.log2(50050)
    response_domain_bits = 64 * math.log2(70)
    blind_forgery_prob = 70.0 ** (-64)

    native_rel = None
    if BIN_PATH is not None:
        try:
            native_rel = str(BIN_PATH.resolve().relative_to(ROOT.resolve()))
        except ValueError:
            native_rel = str(BIN_PATH)
    try:
        wasm_rel = str(WASM_PATH.resolve().relative_to(ROOT.resolve()))
    except ValueError:
        wasm_rel = str(WASM_PATH)

    payload = {
        "schema_version": "itpok-circuit-benchmark-v1",
        "generated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "profile": constants.PROFILE_ID,
        "environment": {
            "cpu": cpu_brand(),
            "logical_cpus": os.cpu_count(),
            "architecture": platform.machine(),
            "os": f"{platform.system()} {platform.release()}",
            "python_version": platform.python_version(),
            "node_version": wasm_crypto["node_version"],
            "openssl_version": wasm_crypto["openssl_version"],
            "native_binary": native_rel,
            "native_binary_bytes": BIN_PATH.stat().st_size if BIN_PATH is not None else None,
            "native_binary_sha256": sha256_file(BIN_PATH) if BIN_PATH is not None else None,
            "wasm_module": wasm_rel,
            "wasm_module_bytes": WASM_PATH.stat().st_size,
            "wasm_module_sha256": sha256_file(WASM_PATH),
            "wasm_host_imports": wasm_crypto["wasm_host_imports"],
        },
        "mathematical_domain": {
            "columns_n": constants.N,
            "column_modulus_q": 70,
            "catalog_size_per_column": 50050,
            "canonical_credential_prior_bits": round(prior_bits, 4),
            "witness_response_domain_bits": round(response_domain_bits, 4),
            "blind_forgery_probability": f"{blind_forgery_prob:.2e}",
            "chi_square_df": 69,
            "chi_square_threshold": constants.POSITION_CHI_MAX,
            "pearson_sigma": constants.PEARSON_SIGMA,
            "pearson_threshold_100k": round(constants.pearson_threshold(100000), 8),
        },
        "native_single_thread": native,
        "native_multicore": multicore,
        "wasm_single_thread": wasm_crypto["wasm_scaling"],
        "crypto_baselines_single_thread": wasm_crypto["crypto_baselines_single_thread"],
        "verification": invariants,
    }

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {args.out} ({args.out.stat().st_size} bytes)")
    # Print compact summary
    if native is not None and multicore is not None:
        n100 = next(r for r in native["scales"] if r["count"] == 100000)
        mc_top = multicore[-1]
        print(
            f"Native ({native_rel}) 100k (1-thread): {n100['elapsed_seconds']['mean']:.3f}s "
            f"({n100['us_per_proof']['mean']:.2f} us/proof, {n100['proofs_per_second']['mean']:,.0f} proofs/s, R2={native['linear_fit']['r_squared']})"
        )
        print(
            f"Native {mc_top['workers']}-worker parallel: {mc_top['aggregate_proofs_per_second']['mean']:,.0f} proofs/s "
            f"({mc_top['speedup_vs_1_worker']}x speedup, 100M projected={mc_top['projected_100m_seconds']:.1f}s)"
        )
        print(
            f"Invariants: self_test={invariants['self_test_exit']==0} "
            f"deterministic={invariants['deterministic_seed_reproducible']} "
            f"fresh_100k_grade_pass={invariants['fresh_100k_grade_pass']}"
        )
    else:
        print("Native benchmarks skipped (WASM-only mode or unsupported native host OS/arch).")
    w_top = wasm_crypto["wasm_scaling"]["scales"][-1]
    print(
        f"WASM {w_top['count']}: {w_top['us_per_proof']['mean']:.2f} us/proof "
        f"({w_top['proofs_per_second']['mean']:,.0f} proofs/s)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
