# ITPoK Poisson-ETP-Horner Circuit Performance and Validation Report

## Classification: Reproducible Empirical Evidence Submission

**Submission Target:** IEEE / NIST  
**Date:** December 6, 2026  
**Profile:** `ITPOK-POISSON-ETP-HORNER-V1` (64 columns x modulus `q = 70` over 50,050 UTF-8 catalog)  
**Reference Hardware:** Apple M4 Max (ARM64, 14 logical CPUs, macOS Darwin 27.2.0)  
**Machine-Readable Evidence:** `logs/benchmark-circuit-arm64.json`, `logs/proof-100000.stats.json`, `evidence/analyze-100000.log.txt`

---

## Abstract

This report documents reproducible circuit throughput, multi-core scaling, portable WebAssembly execution, same-machine cryptographic baselines, and pre-registered statistical validation for the `ITPOK-POISSON-ETP-HORNER-V1` observation circuit. Across five independent trials on Apple M4 Max ARM64 hardware, the native binary (`bin/itpok-observe`) generates 100,000 complete challenge-witness-validation NDJSON records in **2.273 s +/- 0.008 s** (**22.73 us/proof**, **44,000 proofs/s**, linear fit `R^2 = 0.999986` across 1,000 to 200,000 proofs; archived single-run reference transcript `logs/proof-100000.ndjson`: 2.58 s, 25.80 us/proof). Across 14 concurrent workers on the same host, aggregate throughput reaches **457,606 proofs/s** (**10.41x** speedup, **2.19 us/proof** effective), projecting 100,000,000 proofs in **218.5 seconds (3.64 minutes)** on a single workstation. The zero-import WebAssembly build (`web/public/observe.wasm`, 239 KB) achieves **30.68 us/proof** (**32,596 proofs/s**, `R^2 = 1.000000`). Both the archived 100,000-proof transcript and fresh 100,000-proof benchmark runs pass all circuit self-tests, deterministic seed reproduction, and pre-registered uniformity and correlation gates (`GRADE PASS`, `INSIDE_NULL = True`).

---

## 1. Executive Summary

### 1.1 Measured Circuit Performance (Apple M4 Max, 5-Trial Means)

| Measurement | Mean Value | 95% CI / Bound | Notes |
| --- | --- | --- | --- |
| Native 1-thread (100,000 proofs) | **2.273 s** (`22.73 us/proof`) | +/- 0.008 s (`44,000 proofs/s`) | Includes full NDJSON disk write (`52.2 MB`) |
| Native 1-thread (200,000 proofs) | **4.514 s** (`22.57 us/proof`) | +/- 0.014 s (`44,306 proofs/s`) | OLS slope `22.55 us/proof`, `R^2 = 0.999986` |
| Native 14-worker parallel (700,000 proofs) | **1.531 s** (`2.19 us/proof` eff.) | +/- 0.053 s (`457,606 proofs/s`) | `10.41x` speedup vs. 1 worker; 100M in `3.64 min` |
| Portable WASM 1-thread (100,000 proofs) | **3.068 s** (`30.68 us/proof`) | +/- 0.008 s (`32,596 proofs/s`) | `observe.wasm`, 0 host imports, `R^2 = 1.000000` |
| Archived reference run (`proof-100000.ndjson`) | **2.58 s** (`25.80 us/proof`) | `38,760 proofs/s` | Archived 52.17 MB NDJSON proof record |

### 1.2 Mathematical Domain vs. Security Scope

| Quantity | Exact Formula | Value | Interpretation |
| --- | --- | --- | --- |
| Canonical credential prior `H(X)` | `64 * log2(50,050)` | **999.1093 bits** | Uniform prior over `50,050^64` (`5.7791 x 10^300`) |
| Witness response domain | `64 * log2(70)` | **392.2741 bits** | `70^64` per-challenge residue space (not interchangeable with symmetric key bits) |
| Blind forgery probability | `70^(-64)` | **`8.20 x 10^-119`** | Per-challenge blind witness guess probability |
| Pre-registered chi-square band | `df = q - 1 = 69` | **`<= 160.0`** | Applied at `N in {10000, 100000, 200000}` |
| Pre-registered Pearson threshold | `8 / sqrt(100,000)` | **`<= 0.02529822`** | Applied to lag-1 and 32 SplitMix64 column pairs |

### 1.3 Statistical and Circuit Invariant Verdicts

| Check | Archived 100K Record | Fresh 100K Benchmark Run | Threshold / Expected | Verdict |
| --- | --- | --- | --- | --- |
| Max position chi-square | `101.8242` | `99.4596` | `<= 160.0` | **PASS** |
| Mean position chi-square | `69.0093` | `69.8667` | Expected `69.0` | **PASS** |
| Max lag-1 `|r|` | `0.007364` | `0.010295` | `<= 0.025298` | **PASS** |
| Max SplitMix64 pair `|r|` | `0.009108` | `0.007496` | `<= 0.025298` | **PASS** |
| Extractor whole-word hits | `0` | `0` | `0` | **PASS** |
| Independent `grade.py` verdict | `GRADE PASS` | `GRADE PASS` | `INSIDE_NULL = True` | **PASS** |
| Circuit self-tests (`--self-test`) | `3/3 PASS` | `3/3 PASS` | `horner-rotation`, `etp-verify`, `wrong-tau` | **PASS** |
| Deterministic seed replay | Verified | Verified | Byte-identical SHA-256 on same `--seed` and `--tau0` | **PASS** |

---

## 2. Experimental Configuration and Artifact Provenance

| Property | Value |
| --- | --- |
| Profile | `ITPOK-POISSON-ETP-HORNER-V1` |
| Circuit parameters | Bridson `d_min=0.05, w=1, h=1, k=30, point_limit=256`; 64 columns x modulus `q = 70` over 50,050 UTF-8 4-track fiber catalog |
| Native binary (`bin/itpok-observe`) | ARM64 macOS native, `485,392 bytes`, SHA-256 `b3a6ac3aa779881cbf55713a42e2b134a3197b7e609c69dd4922b69e91028433` |
| Portable WASM (`web/public/observe.wasm`) | `239,120 bytes`, 0 host imports, SHA-256 `d8444c8a86e569401502b4d7b07487e91e1fde3e1f32c61e9c3afafc952fb3d1` |
| Host environment | Apple M4 Max (14 logical CPUs, `arm64`, Darwin 27.2.0), Python 3.13.7, Node.js v22.18.0, OpenSSL 3.0.16 |

Each emitted NDJSON record contains the public observation tuple `{"challenge": {"nonce", "tau", "offsets"}, "response": {"witnesses"}, "validation": {"bit", "binds"}}`, with 64 challenge offsets and 64 witness residues (`0 <= v < 70`) totaling ~522 bytes per record.

---

## 3. Multi-Trial Circuit Scaling Results

### 3.1 Native ARM64 Single-Thread Scaling (`bin/itpok-observe`, 5 trials per scale)

| Proof Count (`N`) | Mean Wall Time (s) | 95% CI (s) | Mean Latency (us/proof) | Mean Throughput (proofs/s) |
| ---: | ---: | ---: | ---: | ---: |
| 1,000 | 0.0264 | +/- 0.0001 | 26.37 | 37,916 |
| 10,000 | 0.2313 | +/- 0.0005 | 23.13 | 43,228 |
| 50,000 | 1.1434 | +/- 0.0105 | 22.87 | 43,730 |
| 100,000 | **2.2727** | **+/- 0.0077** | **22.73** | **44,000** |
| 200,000 | **4.5141** | **+/- 0.0140** | **22.57** | **44,306** |

Ordinary least-squares fit across `N = 1,000` to `200,000`:
- **Marginal cost (slope):** `22.5509 us/proof`
- **Process startup + setup intercept:** `9.4144 ms`
- **Coefficient of determination:** `R^2 = 0.999986`

### 3.2 Native ARM64 Multi-Core Parallel Scaling (50,000 proofs/worker, 5 trials each)

| Concurrent Workers | Total Proofs / Trial | Mean Wall Time (s) | Aggregate Throughput (proofs/s) | Effective Latency (us/proof) | Speedup vs. 1 Worker | Projected 100M Duration |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 50,000 | 1.138 | 43,942 | 22.76 | 1.00x | 37.9 min (2,276 s) |
| 2 | 100,000 | 1.155 | 86,584 | 11.55 | 1.97x | 19.2 min (1,155 s) |
| 4 | 200,000 | 1.170 | 170,943 | 5.85 | 3.89x | 9.7 min (585 s) |
| 8 | 400,000 | 1.207 | 331,449 | 3.02 | 7.54x | 5.0 min (302 s) |
| **14** | **700,000** | **1.531** | **457,606** | **2.19** | **10.41x** | **3.64 min (218.5 s)** |

Note: Parallel scaling reaches `10.41x` across all 14 logical CPUs (10 performance cores + 4 efficiency cores on Apple M4 Max), confirming the circuit is embarrassingly parallel across independent proof streams.

### 3.3 Portable WebAssembly Single-Thread Scaling (`web/public/observe.wasm`, 5 trials per scale)

| Proof Count (`N`) | NDJSON Buffer Size | Mean Wall Time (s) | Mean Latency (us/proof) | Mean Throughput (proofs/s) |
| ---: | ---: | ---: | ---: | ---: |
| 1,000 | 0.50 MB | 0.0308 | 30.82 | 32,453 |
| 10,000 | 4.98 MB | 0.3070 | 30.70 | 32,571 |
| 50,000 | 24.88 MB | 1.5323 | 30.65 | 32,631 |
| **100,000** | **49.75 MB** | **3.0679** | **30.68** | **32,596** |

WASM linear fit: slope `30.6739 us/proof`, `R^2 = 1.000000` (1.35x native latency inside a zero-import sandboxed WebAssembly VM).

---

## 4. Same-Machine Cryptographic Primitive Baselines

All baseline timings below were measured on the **exact same Apple M4 Max host** during the same benchmark run (`Node.js v22.18.0` / `OpenSSL 3.0.16`, single-threaded, 5 trials per primitive, 64-byte payload) so comparisons are directly auditable without relying on mismatched literature numbers.

| Operation (Single-Thread, Apple M4 Max) | Mean Latency (us/op) | 95% CI (us) | Throughput (ops/s) | Projected 100M (1-Thread) |
| --- | ---: | ---: | ---: | ---: |
| SHA-256 hash (64B, HW accelerated) | 0.42 | +/- 0.02 | 2,367,374 | 42.2 s |
| SHA3-256 hash (64B) | 0.54 | +/- 0.01 | 1,866,686 | 53.6 s |
| RSA-2048 verify (64B) | 11.00 | +/- 0.05 | 90,943 | 18.3 min |
| ECDSA P-256 sign (64B) | 13.63 | +/- 0.08 | 73,388 | 22.7 min |
| Ed25519 sign (64B) | 15.77 | +/- 0.17 | 63,402 | 26.3 min |
| **ITPoK Horner Native (full proof + NDJSON)** | **22.73** | **+/- 0.08** | **44,000** | **37.9 min (3.6 min on 14 cores)** |
| **ITPoK Horner WASM (full proof + NDJSON)** | **30.68** | **+/- 0.08** | **32,596** | **51.1 min** |
| ECDSA P-256 verify (64B) | 35.61 | +/- 0.51 | 28,087 | 59.3 min |
| Ed25519 verify (64B) | 37.42 | +/- 0.32 | 26,724 | 62.4 min |
| ECDSA P-256 round-trip (sign + verify) | **49.23** | derived | **20,311** | 82.1 min |
| Ed25519 round-trip (sign + verify) | **53.19** | derived | **18,799** | 88.7 min |
| RSA-2048 sign (64B) | 321.65 | +/- 0.64 | 3,109 | 536.1 min (8.9 hr) |
| RSA-2048 round-trip (sign + verify) | **332.64** | derived | **3,006** | 554.4 min (9.2 hr) |

**Engineering takeaway:** One `itpok-observe` cycle computes the full challenge-witness-validation circuit AND serializes a 522-byte JSON record in **22.73 us** (native) / **30.68 us** (WASM). On the same hardware, that full round-trip is **2.17x faster than an ECDSA P-256 sign+verify cycle (`49.23 us`)**, **2.34x faster than an Ed25519 sign+verify cycle (`53.19 us`)**, and **14.6x faster than an RSA-2048 sign+verify cycle (`332.64 us`)**, while relying on information-theoretic channel properties rather than discrete-logarithm or factoring hardness. Hash primitives (`SHA-256` at `0.42 us`) remain ~54x faster per call because they perform a single block compression rather than a 64-column witness evaluation and transcript serialization.

---

## 5. Independent Reproduction Instructions for Scientists and Cryptographers

Clone the public repository or download the standalone verification kit (`itpok-verification-kit.zip`) from the `/ieee-nist/` proof endpoint and run:

```bash
# 1. Verify circuit invariants, deterministic seed replay, 10k live gate, benchmark integrity, and SHA-256 manifest
python3 -m unittest discover -s tests -p "test_*.py" -v

# 2. Reproduce the full multi-trial native, multi-core, WASM, and OpenSSL cryptographic baselines on your host
python3 tools/benchmark_circuit.py --trials 5 --out logs/benchmark-circuit-local.json

# 3. Run an independent 100,000-proof generation and grade it with the independent analyzer
./bin/itpok-observe --count 100000 --out /tmp/itpok-100k.ndjson --stats /tmp/itpok-100k.stats.json
python3 analyze.py /tmp/itpok-100k.ndjson
python3 grade.py /tmp/itpok-100k.ndjson /tmp/itpok-100k.stats.json

# 4. Verify packaged web proof digests
(cd web/public/ieee-nist && shasum -a 256 -c SHA256SUMS.txt)
```

---

## 6. Epistemic Scope and References

Statistical gates (`chi-square <= 160`, `|r| <= 8/sqrt(N)`) verify empirical uniformity and catch implementation regressions across the observed public transcript; they complement rather than substitute for the formal mathematical proofs of root independence and active proof-of-knowledge soundness.

- **Public Repository & Verification Suite:** [https://github.com/eni6ma/itpok-observation-lab](https://github.com/eni6ma/itpok-observation-lab)
- **Observation Preprint (Zenodo):** [https://doi.org/10.5281/zenodo.24900852](https://doi.org/10.5281/zenodo.24900852)
- **Observation Preprint (Figshare):** [https://doi.org/10.6084/m9.figshare.35235277.v1](https://doi.org/10.6084/m9.figshare.35235277.v1)
- **Public White Paper (Zenodo):** [https://doi.org/10.5281/zenodo.24906268](https://doi.org/10.5281/zenodo.24906268)
- **Public White Paper (Figshare):** [https://doi.org/10.6084/m9.figshare.35235634.v1](https://doi.org/10.6084/m9.figshare.35235634.v1)
- **Shannon (1949):** Claude E. Shannon, *Communication Theory of Secrecy Systems*, Bell System Technical Journal, 28(4), 656-715.
