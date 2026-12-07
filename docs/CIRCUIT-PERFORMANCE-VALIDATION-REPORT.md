# ITPOK-POISSON-ETP-HORNER-V1 — Unified Performance, Cryptographic Hardness & Unicity Distance Validation Report

**Document ID:** `ITPOK-PERF-UNICITY-VAL-2026-12-07`  
**Cryptographic Profile:** `ITPOK-POISSON-ETP-HORNER-V1` (`64 × 70` fiber projection over 50,050-entry 4-track UTF-8 catalog)  
**Primary Benchmark Artifact:** `logs/benchmark-circuit-arm64.json` (generated `2026-12-07T07:57:47Z`)  
**Archived Public Transcript:** `logs/proof-100000.ndjson` ($N = 100{,}000$ proofs, `52,171,429 bytes`)  
**Independent Verification Timestamp:** `2026-12-07T08:13Z`  
**Reference Hardware:** Apple M4 Max (14 logical CPUs, `arm64`, macOS Darwin 27.2.0)  
**Overall Validation Verdict:** **PASS** — Simultaneous verification of **microsecond-scale throughput**, **392.27-bit blind-forgery / 999.11-bit credential space hardness**, **zero detected empirical channel redundancy (no finite empirical unicity crossing across 100,000 proofs)**, **positive falsification controls**, and **SHA-256 artifact integrity**.

---

## 1. Executive Scorecard: Speed, Hardness & Unicity Together

Performance numbers in cryptography are meaningless without the accompanying security and leakage profile; conversely, unicity and hardness theorems must be evaluated alongside the computational cost of realizing them on commodity silicon. Table 1 presents both pillars side-by-side for `ITPOK-POISSON-ETP-HORNER-V1`.

| Validation Pillar | Metric | Verified Result | Reference / Gate Criterion | Status |
|---|---|---|---|---|
| **Workload Class** | Primitive & Trust Model | Designated-verifier PoK (`64×70` Poisson–ETP–Horner; Gen + Verify + NDJSON) | Not a public-key NP ZK-SNARK or broadcast signature | **SCOPED** |
| **Speed (1 Core, Native)** | 5-trial mean ($N = 100\text{K}$) | **44,000 proofs/s** (**22.73 µs/proof**, $R^2 = 0.999986$) | Live spot-check: **46,542 proofs/s** (`21.49 µs`) | **PASS** |
| **Speed (14 Cores, Native)** | 5-trial mean ($N = 700\text{K}$) | **457,606 proofs/s** (**2.19 µs/proof eff.**, median **461,762/s**) | $10.41\times$ speedup; live spot-check: **417,445/s** | **PASS** |
| **Speed (1 Thread, WASM)** | 5-trial mean ($N = 100\text{K}$) | **32,596 proofs/s** (**30.68 µs/proof**, $R^2 = 1.000000$) | `observe.wasm` (`239 KB`, `0` host imports) | **PASS** |
| **Credential Hardness** | Canonical Prior $H(K)$ | **999.1093 bits** ($64\log_2 50{,}050$; guess $1.7304 \times 10^{-301}$) | Static pair $(K, d)$: **1,331.5625 bits** | **EXACT** |
| **Forgery Hardness** | Blind-Injection Bound | **$\Pr[\text{accept}] = 70^{-64} \approx 2^{-392.2741}$** ($8.1983 \times 10^{-119}$) | Whole-word holdout hits (`99,000` test rows): **0** | **PASS** |
| **Unicity (Formal Model)** | Ideal Withheld-Pad Limit | **$I(X; L_N \mid B) = 0 \implies U = \lim_{D \to 0^+} H(K)/D = \infty$** | Conserved equivocation $H(X \mid L_N, B) = H(X \mid B)$ | **PROVEN IN MODEL** |
| **Unicity (Empirical 100K)** | Plug-in Entropy vs. Null Bias | **392.2422 / 392.2741 bits** (`99.9919%`); $D_0^{\text{obs}} = 0.031870\text{ b}$ | Exact Miller–Madow null bias: $0.031855\text{ b}$ (**ratio `1.0005`**, excess $0.000015\text{ b}$) | **INSIDE NULL** |
| **Unicity (Gate Decision)** | Registered $D_0$ & $D_1$ Gates | $\chi^2_{\max} = 101.8242$, $\overline{\chi^2} = 69.0093$, lag-1 `0.007364`, pair `0.009108` | $\chi^2 \le 160$ ($\mathrm{df}=69$), $\lvert r \rvert \le 0.025298 \implies D_{\text{gate}} = 0$ (no finite crossing) | **`GRADE PASS`** |
| **Falsification Controls** | Positive-Leak Detection | **6 / 6** synthetic control tests PASS (`tests/test_controls.py`) | Confirms harness catches bias, correlation, verdict & fiber leaks | **PASS** |

---

## 2. Test Environment & Per-Proof Cryptographic Workload

All structured 5-trial benchmarks were recorded in `logs/benchmark-circuit-arm64.json` by `tools/benchmark_circuit.py`; public entropy and unicity diagnostics were independently verified via `tools/analyze_public.py`, `analyze.py`, and `grade.py`.

| Component | Exact Value / Version |
|---|---|
| **CPU & OS** | Apple M4 Max (`arm64`, 14 logical CPUs), macOS Darwin `27.2.0` |
| **Native Binary** | `bin/itpok-observe` (`485,392 bytes`, SHA-256 `b3a6ac3a...91028433`) |
| **WebAssembly Module** | `web/public/observe.wasm` (`239,120 bytes`, `0` host imports, SHA-256 `d8444c8a...952fb3d1`) |
| **Harness Runtimes** | Python `3.13.7`, Node.js `v22.18.0`, OpenSSL `3.0.16` |
| **Per-Proof Operations Timed** | Monotonic microsecond nonce step ($\tau$) $\to$ 256-point Bridson Poisson-disk lookup $\to$ **64 × SHA-512** domain separations $\to$ **64 × overflow-free 256-bit enhanced Horner folds** ($\bmod\,70$) $\to$ 4-track 50,050-catalog fiber projection + rejection-sampled masking (`b < 210`) $\to$ ETP artifact issue & verify (`SHA-256` + `HMAC-SHA256`) $\to$ whole-candidate 64-column witness validation $\to$ online $\chi^2$/Pearson statistics $\to$ ~522-byte canonical NDJSON serialization. |

---

## 3. Cryptographic Hardness & Shannon Unicity Distance Validation

### 3.1 Exact Mathematical Entropy Inventory & Guessing Hardness

In `ITPOK-POISSON-ETP-HORNER-V1`, the 50,050-entry UTF-8 credential catalog is partitioned into four disjoint tracks of sizes $[1{,}400;\; 8{,}400;\; 39{,}900;\; 350]$. Every track size is an **exact integer multiple of the fiber modulus $q = 70$** ($20\times 70$, $120\times 70$, $570\times 70$, $5\times 70$, summing to $715$ catalog elements per residue fiber), eliminating baseline modulo bias prior to masking.

All capacities below are computed directly from unrounded base-2 logarithms and converted to decimal uniform single-guess probabilities via $\log_{10} p = -H\log_{10} 2$ to prevent IEEE 754 floating-point underflow (verified programmatically in `tests/test_performance_claims.py`):

| Space Designation | Exact Expression | Capacity (Bits) | Uniform Single-Guess Probability | Semantic Role |
|---|---|---:|---:|---|
| AES-128 (Reference) | $128$ | $128.0000$ | $2.9387 \times 10^{-39}$ | Symmetric computational reference |
| AES-256 (Reference) | $256$ | $256.0000$ | $8.6362 \times 10^{-78}$ | Post-quantum Grover-resistant symmetric reference |
| Private Bijection $d$ | $\log_2(70!)$ | $332.4533$ | $8.3482 \times 10^{-101}$ | Private 70-fiber permutation inside verifier boundary |
| **Witness Response Domain** | **$64\log_2(70)$** | **$392.2741$** | **$8.1983 \times 10^{-119}$** | **Exact blind single-word forgery bound ($70^{-64}$)** |
| Ideal Fresh Masks (1 Event) | $134\log_2(70)$ | $821.3239$ | $5.7130 \times 10^{-248}$ | Ideal fresh masking capacity per ceremony |
| Credential (Padding Excluded) | $64\log_2(50{,}000)$ | $999.0170$ | $1.8447 \times 10^{-301}$ | Core 50,000-entry uniform credential prior |
| Credential (Distinct Ranks) | $\log_2((50{,}050)_{64})$ | $999.0511$ | $1.8015 \times 10^{-301}$ | Falling factorial without replacement |
| **Canonical Credential $H(K)$** | **$64\log_2(50{,}050)$** | **$999.1093$** | **$1.7304 \times 10^{-301}$** | **Canonical uniform credential prior (Eq. 7)** |
| Static Secret Pair $(K, d)$ | $64\log_2(50{,}050) + \log_2(70!)$ | $1{,}331.5625$ | $1.4446 \times 10^{-401}$ | Combined static enrollment state |
| Static + Ideal Event Masks | $H(K) + H(d) + 134\log_2(70)$ | $2{,}152.8865$ | $8.2527 \times 10^{-649}$ | Combined static + ideal single-event space |

*Note: Space capacities are reported distinctly from computational security-strength estimates; public catalog ordering capacity ($\sim 799{,}085$ bits) is explicitly excluded from secret entropy.*

### 3.2 Formal Shannon Unicity Distance & Regime Comparison

Under Claude Shannon's 1949 random-cipher framework, an authentication channel leaking $D > 0$ bits of credential redundancy per observation reaches its **unicity distance** (the horizon at which the expected number of spurious candidate keys drops to zero and the secret becomes uniquely determined) at:

$$U \approx \frac{H(K)}{D}, \qquad N_{\text{cross}} = \lceil U \rceil.$$

Under the Rosario–Wang sequential privacy premise—fresh, uniformly distributed additive masks $m_t \sim \mathrm{Uniform}(\mathbb{Z}_{70})$ withheld from the public wire, yielding $z_t = (w_t + m_t) \bmod 70$ and constant-accept honest verdicts $V_i = 1$—every candidate credential $x \in \mathcal{X}$ induces the exact same witness likelihood $\Pr[Z = z \mid X = x, G = g, B = b] = 70^{-64}$. By the chain rule of mutual information and the Data-Processing Inequality:

$$I(X; L_N \mid B) = \sum_{i=1}^{N} I(X; \mathcal{T}_i \mid L_{i-1}, B) = 0 \implies H(X \mid L_N, B) = H(X \mid B) = 999.1093\text{ bits},$$

driving $D \to 0^+$ and $U \to \infty$ across arbitrary finite observation horizons. Table 3.2 contrasts this behavior against finite-unicity baselines:

| Channel / Cryptographic Model | Channel Redundancy ($D$) | Unicity Distance ($U \approx H(K)/D$) | First Whole-Record Crossing ($\lceil U \rceil$) | Equivocation After $N = 100{,}000$ Public Records |
|---|---:|---:|---:|---|
| Classical Public-Key (RSA-2048, ECDSA P-256, Ed25519) | Secret overdetermined by $pk$ & $\sigma$ | **$U \le 1$** | **1** (public key alone) | $H(sk \mid pk) = 0$ (computational wall only; broken by Shor) |
| Post-Quantum Public-Key (ML-DSA-65, SLH-DSA-128f) | Secret overdetermined by $pk$ & $\sigma$ | **$U \le 1$** | **1** (public key alone) | $H(sk \mid pk) = 0$ (post-quantum computational conjecture) |
| Hypothetical Leaking ENI6MA ($D = 1.0\text{ bit/record}$) | $1.0000\text{ bit/record}$ | $999.1093$ records | **$1{,}000$ records** | Collapsed to $0$ (crossed $100\times$ earlier) |
| Hypothetical Weak Leak ($D = 0.01\text{ bits/record}$) | $0.0100\text{ bits/record}$ | $99{,}910.93$ records | **$99{,}911$ records** | Collapsed to $0$ (crossed prior to $N = 100{,}000$) |
| **ENI6MA Ideal Withheld-Pad Channel ($D = 0$)** | **$0\text{ bits/record}$** | **$+\infty$ (no finite crossing)** | **None** | **Full $999.1093\text{ bits}$ conserved** |
| **ENI6MA Deterministic Binary (`itpok-observe`)** | **$D_{\text{gate}} = 0$ empirically** *(see §3.3 & §9.2)* | **No empirical crossing at $N = 100{,}000$** *(symmetric PRF-bounded against unbounded search)* | **None observed** | Empirical bias-corrected excess $D_0^{\text{corr}} = 0.000015\text{ bits}$ |

### 3.3 Empirical Unicity & Channel Redundancy Audit on $N = 100{,}000$ Real Proofs

Running the independent public-only analyzer (`python3 tools/analyze_public.py logs/proof-100000.ndjson --profile horner`) alongside `analyze.py` and `grade.py` evaluates whether the 100,000-record public transcript exhibits any measurable marginal entropy deficit ($D_0$), temporal/spatial correlation ($D_1$), or predictive holdout advantage that would induce a finite empirical unicity crossing:

| Empirical Unicity / Channel Diagnostic ($N = 100{,}000$) | Measured Value | Exact Uniform Null Expectation ($H_0$) | Registered Gate / Comparison | Verdict |
|---|---:|---:|---:|---|
| Theoretical Max Summed Marginal Entropy ($64\log_2 70$) | — | $392.274113\text{ bits}$ | $6.129283\text{ bits/column}$ | Reference |
| **Observed Summed Plug-in Entropy** ($\sum_{j=0}^{63}\widehat{H}(Z_j)$) | **$392.242243\text{ bits}$** (`99.9919%`) | $392.242258\text{ bits}$ *(Miller–Madow)* | Col range: `6.128546–6.128948` (mean `6.128785`) | **EXACT NULL FIT** |
| **Raw Plug-in Deficit ($D_0^{\text{obs}} = H_{\max} - \widehat{H}$)** | **$0.031870\text{ bits}$** | **$0.031855\text{ bits}$** *(finite-sample bias)* | Ratio $D_0^{\text{obs}} / \text{MM}_{\text{null}} =$ **`1.0005`** | **ZERO EXCESS** |
| **Miller–Madow Bias-Corrected Excess $D_0^{\text{corr}}$** | **$0.000015\text{ bits}$** | $0.000000\text{ bits}$ | $2.3 \times 10^{-7}\text{ bits/column}$ across 64 cols | **INDISTINGUISHABLE FROM 0** |
| **Per-Column Frequency $\chi^2_j$ ($D_0$ Gate)** | Max **`101.8242`** · Mean **`69.0093`** | $\mathbb{E}[\chi^2_{69}] = 69.0000$ | $\le 160.0$ (`0.636×` threshold; $+0.013\%$ mean dev.) | **PASS ($D_0$ IN NULL)** |
| **Lag-1 Temporal Pearson $\lvert r \rvert$ ($D_1$ Gate)** | Max **`0.00736407`** | $\approx 0$ ($\sigma = 0.003162$) | $\le 8/\sqrt{N} = 0.02529822$ (`0.291×` threshold) | **PASS ($D_1$ IN NULL)** |
| **32 SplitMix64 Cross-Column Pairs ($D_1$ Gate)** | Max **`0.00910773`** | $\approx 0$ ($\sigma = 0.003162$) | $\le 8/\sqrt{N} = 0.02529822$ (`0.360×` threshold) | **PASS ($D_1$ IN NULL)** |
| **Fixed Public Holdout Predictor (Train 1K / Test 99K)** | Pos rate **`0.014320`** · Whole hits **`0`** | $1/70 = 0.014286$ · $70^{-64} = 8.20\times 10^{-119}$ | $+0.000034$ position delta; `0 / 99,000` whole hits | **PASS (NO PREDICTION)** |
| **Empirical Unicity Gate Result** | **`inside = True` · `GRADE PASS`** | $D_{\text{gate}} = 0$ (no positive denominator) | No finite empirical unicity point on 100K archive | **`GRADE PASS`** |

> **Why the Miller–Madow Check Matters:** On any finite sample of $N = 100{,}000$ truly i.i.d. uniform draws over $q = 70$ bins, the plug-in Shannon entropy estimator has an exact first-order downward statistical bias of $(q - 1)/(2 N \ln 2) = 0.00049773\text{ bits/column}$, or $64 \times 0.00049773 = 0.031855\text{ bits}$ summed across 64 columns. The measured plug-in deficit of `logs/proof-100000.ndjson` is `0.031870 bits`—matching the exact mathematical expectation of finite-sample uniform noise to within **`0.000015 bits` (`0.05%`)**.

### 3.4 Positive-Control Falsification Evidence (Proving the Unicity Audit Catches Real Leaks)

A null-band pass is scientifically credible only when the same audit suite decisively *fails* when redundancy or structural leakage is present:

1. **Automated Positive Controls (`tests/test_controls.py` — 6 / 6 PASS):**
   - `test_cleartext_extractor_recovers_constant_word`: Modal extractor achieves `1.0` per-position match and `80/80` whole-word hits when masking is absent.
   - `test_counterexample_5_verdict_moves_and_residue_stays_flat`: Proves that a secret-dependent verdict bit yields plug-in $\text{MI} > 0.9\text{ bits}$ even when witness residues remain flat ($\chi^2 < 160$, $\text{MI} < 0.05$)—justifying why the public schema mandates `validation.bit == 1` on 100% of records.
   - `test_counterexample_7_diagonal_correlation` & `test_counterexample_3_uniform_margins_joint_relation`: Proves uniform margins ($\chi^2 < 160$) can still hide $|r| = 1.0$ joint dependence, caught immediately by pairwise correlation and mutual information checks.
   - `test_fiber_index_candidate_set_shrinks`: Demonstrates how unmasked fiber indices collapse a 20-element candidate set to the unique secret rank in 30 rounds (finite unicity), contrasting directly with masked witnesses.
   - `test_classroom_mi_and_centroid_stay_near_chance`: Confirms independent observations hold $\text{MI} < 0.05$ and nearest-centroid accuracy within $0.50 \pm 0.02$.
2. **In-Vivo Historical Falsification Victory (`SUMMARY/2026-12-06-poisson-utf8-64x70-rebuild.md`):** Before the SHA-512 domain-separation rebuild, an earlier prototype whose Horner domain separators differed only in `limb[0]` (`1, 13, 43`) passed marginal $\chi^2$ and lag-1 checks—**but was immediately rejected (`GRADE FAIL`) by the registered pair Pearson gate** at `max_pair_abs_r = 0.0881` native (`+0.3317` WASM). Fixing the domain separator and overflow-free 256-bit Horner fold dropped cross-column correlation by an order of magnitude to `0.009108` (`GRADE PASS`).

---

## 4. Native ARM64 Single-Thread Performance Scaling

Measured across 5 independent timed trials per scale (`tools/benchmark_circuit.py`, distinct 256-bit seeds after a 1,000-proof warmup), running `bin/itpok-observe` end-to-end (generation + verification + online stats + NDJSON disk write):

| Proof Count ($N$) | Elapsed Mean $\pm$ 95% CI (s) | Latency Mean $\pm$ 95% CI (µs/proof) | Latency Median (µs/proof) | Throughput Mean $\pm$ 95% CI (proofs/s) | Min–Max Throughput (proofs/s) |
|---:|---:|---:|---:|---:|---:|
| $1{,}000$ | $0.026375 \pm 0.000139$ | $26.37 \pm 0.14$ | $26.42$ | $37{,}916 \pm 200$ | $37{,}763\text{–}38{,}115$ |
| $10{,}000$ | $0.231333 \pm 0.000475$ | $23.13 \pm 0.05$ | $23.15$ | $43{,}228 \pm 89$ | $43{,}170\text{–}43{,}333$ |
| $50{,}000$ | $1.143438 \pm 0.010477$ | $22.87 \pm 0.21$ | $22.78$ | $43{,}730 \pm 398$ | $43{,}188\text{–}43{,}941$ |
| **$100{,}000$** | **$2.272733 \pm 0.007675$** | **$22.73 \pm 0.08$** | **$22.70$** | **$44{,}000 \pm 148$** | **$43{,}831\text{–}44{,}120$** |
| $200{,}000$ | $4.514068 \pm 0.013987$ | $22.57 \pm 0.07$ | $22.60$ | $44{,}306 \pm 137$ | $44{,}186\text{–}44{,}430$ |

- **OLS Linear Fit ($N \in [1{,}000,\;200{,}000]$):** Marginal slope **`22.5509 µs/proof`** (asymptotic single-core ceiling $\approx 44{,}344\text{ proofs/s}$), fixed process/snapshot startup intercept **`9.4144 ms`**, **`R² = 0.999986`**.
- **Live Verification Spot-Check (`2026-12-07T08:06Z`, $N = 100{,}000$):** `2.1486 s` $\to$ **`21.49 µs/proof`** (**`46,542 proofs/s`**).

---

## 5. Native ARM64 Multi-Core Performance Scaling

Measured across $P \in \{1, 2, 4, 8, 14\}$ concurrent `bin/itpok-observe` processes (50,000 proofs/worker, 5 trials per concurrency level, writing full NDJSON archives concurrently):

| Workers ($P$) | Total Proofs | Wall Time Mean $\pm$ 95% CI (s) | Aggregate Throughput Mean $\pm$ 95% CI (proofs/s) | Effective Latency (µs/proof) | Speedup vs. 1 Worker | Parallel Efficiency | Projected 100M Proofs |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | $50{,}000$ | $1.1379 \pm 0.0095$ | $43{,}942 \pm 362$ | $22.76$ | $1.000\times$ | $100.0\%$ | $2{,}275.7\text{ s}$ (37.9 min) |
| 2 | $100{,}000$ | $1.1550 \pm 0.0041$ | $86{,}584 \pm 308$ | $11.55$ | $1.970\times$ | $98.5\%$ | $1{,}155.0\text{ s}$ (19.2 min) |
| 4 | $200{,}000$ | $1.1700 \pm 0.0035$ | $170{,}943 \pm 503$ | $5.85$ | $3.890\times$ | $97.3\%$ | $585.0\text{ s}$ (9.75 min) |
| 8 | $400{,}000$ | $1.2069 \pm 0.0118$ | $331{,}449 \pm 3{,}218$ | $3.02$ | $7.543\times$ | $94.3\%$ | $301.7\text{ s}$ (5.03 min) |
| **14** | **$700{,}000$** | **$1.5306 \pm 0.0530$** | **$457{,}606 \pm 15{,}388$** | **$2.19$** | **$10.414\times$** | **$74.4\%$** | **$218.5\text{ s}$ (3.64 min)** |

- **Median 14-worker throughput:** **`461,762 proofs/s`** (5-trial range: `436,451–467,375 proofs/s`, sustaining ~239 MB/s aggregate NDJSON output).
- **Live Verification Spot-Check (`2026-12-07T08:06Z`, 14 workers × 50K = 700K):** `1.6769 s` $\to$ **`417,445 proofs/s`** (**`2.40 µs/proof`** effective; 100M projected in `3.99 min`).

---

## 6. Portable WebAssembly (`observe.wasm`) Single-Thread Performance

Measured in Node.js `v22.18.0` via `WebAssembly.instantiate` of `web/public/observe.wasm` (`239,120 bytes`, **0 host imports**, 5 trials per scale):

| Proof Count ($N$) | Output NDJSON Size (bytes) | Elapsed Mean $\pm$ 95% CI (s) | Latency Mean $\pm$ 95% CI (µs/proof) | Throughput Mean $\pm$ 95% CI (proofs/s) |
|---:|---:|---:|---:|---:|
| $1{,}000$ | $521{,}912$ | $0.030815 \pm 0.000319$ | $30.82 \pm 0.32$ | $32{,}453 \pm 333$ |
| $10{,}000$ | $5{,}217{,}284$ | $0.307024 \pm 0.000846$ | $30.70 \pm 0.08$ | $32{,}571 \pm 90$ |
| $50{,}000$ | $26{,}085{,}357$ | $1.532297 \pm 0.004397$ | $30.65 \pm 0.09$ | $32{,}631 \pm 93$ |
| **$100{,}000$** | **$52{,}170{,}508$** | **$3.067854 \pm 0.007875$** | **$30.68 \pm 0.08$** | **$32{,}596 \pm 83$** |

- **OLS Linear Fit:** Slope **`30.6739 µs/proof`**, intercept **`-0.1265 ms`**, **`R² = 1.000000`** (`74.1%` of native ARM64 single-core throughput with zero host dependencies).

---

## 7. Unified Speed × Hardness × Unicity Comparison (Same-Machine M4 Max + PQC Reference)

Table 7 brings **same-machine Apple M4 Max latency (OpenSSL 3.0.16)**, **quantum/AI exposure**, **Shannon unicity distance**, and **round-trip efficiency** into a single comparable view:

| Cryptographic System | Trust Model & Security Paradigm | Shannon Unicity ($U$) | Quantum / AI Cryptanalysis Exposure | Same-Machine M4 Max Latency (1 Core) | Full Round-Trip (Gen/Sign + Verify) | Speed Ratio vs. ITPoK Round-Trip |
|---|---|---|---|---:|---:|---|
| **ENI6MA ITPoK (`64×70`, native)** | **Designated-Verifier PoK** (999.11-b prior; $70^{-64}$ blind bound) | **$U = \infty$** (ideal withheld pad); **no empirical crossing at 100K** *(§9.2)* | **Zero-MI in withheld-pad regime; Shor-immune SHA-512/ChaCha20 in seeded binary** | **$22.73\ \mu\text{s}$** *(incl. verify + NDJSON)* | **$22.73\ \mu\text{s}$** (`2.19 µs` on 14 cores) | **$1.00\times$ (Baseline)** |
| ENI6MA ITPoK (`64×70`, WASM) | Designated-Verifier PoK (portable browser/edge) | Same as above | Same as above | $30.68\ \mu\text{s}$ | $30.68\ \mu\text{s}$ | $1.35\times$ slower |
| ECDSA P-256 (64 B) | Public-Key Asymmetric (Classical ECDLP) | **$U \le 1$** ($pk$ fixes $sk$) | **Broken by Shor**; CA distrust scheduled | $13.63\ \mu\text{s}$ sign / $35.61\ \mu\text{s}$ verify | **$49.24\ \mu\text{s}$** | **ITPoK is $2.17\times$ faster** *(sign alone $1.67\times$ faster)* |
| Ed25519 (64 B) | Public-Key Asymmetric (Classical ECDLP) | **$U \le 1$** ($pk$ fixes $sk$) | **Broken by Shor** | $15.77\ \mu\text{s}$ sign / $37.42\ \mu\text{s}$ verify | **$53.19\ \mu\text{s}$** | **ITPoK is $2.34\times$ faster** *(sign alone $1.44\times$ faster)* |
| RSA-2048 (64 B) | Public-Key Asymmetric (Classical Factoring) | **$U \le 1$** ($pk$ fixes $sk$) | **Broken by Shor** (~112-b classical) | $321.65\ \mu\text{s}$ sign / $11.00\ \mu\text{s}$ verify | **$332.65\ \mu\text{s}$** | **ITPoK is $14.63\times$ faster** *(verify alone $2.07\times$ faster)* |
| NIST ML-DSA-65 (FIPS 204) | Public-Key Post-Quantum (Module-LWE/SIS) | **$U \le 1$** ($pk$ fixes $sk$) | Computational lattice conjecture (3,309 B sig) | ~120–350 µs sign *(ARM64 lit. ref.)* | **>180–450 µs** *(est.)* | **ITPoK is ~8–20× faster** *(est.)* |
| NIST SLH-DSA-128f (FIPS 205) | Public-Key Post-Quantum (Hash Tree) | **$U \le 1$** ($pk$ fixes $sk$) | Hash-preimage conjecture (17,088 B sig) | ~2,000–15,000 µs sign *(ARM64 lit. ref.)* | **>2,000–15,000 µs** *(est.)* | **ITPoK is ~90–660× faster** *(est.)* |
| SHA-256 / SHA3-256 (64 B) | Keyless Hash / Symmetric MAC Building Block | N/A (keyless) | Symmetric Grover $\sqrt{N}$ | **$0.423\ \mu\text{s}$ / $0.536\ \mu\text{s}$** | Sub-µs raw MAC | $42\text{–}54\times$ faster (1 hash vs. 64× SHA-512 + Horner + I/O) |

> **Reconciliation Note:** Earlier informal draft tables in `logs/IEEE-NIST-PROOF-GENERATION-PERFORMANCE-SUBMISSION.md` (v1.0) and literature reference ranges in `docs/ENI6MA-IEEE-NIST-ITPOK-UNICITY-PERFORMANCE-WHITEPAPER.md` (§7.1–7.2) cited slower generic ARM64 estimates for ECDSA P-256 sign (`150–500 µs`), Ed25519 sign (`35–80 µs`), RSA-2048 sign (`800–2,500 µs`), and SHA-256 (`40–120 µs`), and v1.0 contained arithmetic errors on 100M projections. **Table 7 supersedes those estimates on Apple Silicon** with directly measured same-machine OpenSSL 3.0.16 telemetry.

---

## 8. Circuit Self-Tests, Dual-100K Gate Agreement & Automated Test Suite

### 8.1 Circuit Integrity Self-Tests & Determinism

| Check | Evidence / Verification Mechanism | Observed Result | Status |
|---|---|---|---|
| **Horner $\tau \to \tau+1$ Rotation** | `./bin/itpok-observe --self-test` (`evidence/horner-rotation.log.txt`) | `disk_len 256`; `[PASS] horner-rotation same disk point at tau and tau+1 produced different offsets` | **PASS** |
| **ETP Artifact Commitment** | `./bin/itpok-observe --self-test` (`evidence/etp-verify.log.txt`) | `[PASS] etp-verify issued artifact verifies`; `[PASS] etp-verify wrong pool hash rejected` | **PASS** |
| **Wrong-Timestamp Rejection** | `./bin/itpok-observe --self-test` (`evidence/wrong-tau.log.txt`) | `[PASS] wrong-tau offsets from tau+1 do not validate at tau` | **PASS** |
| **Deterministic Seed Bit-Identity** | Repeated identical `--seed` + `--tau0` runs (`test_performance_claims.py`) | Byte-identical NDJSON and stats SHA-256 digests | **PASS** |

### 8.2 Dual-100K Independent Statistical Gate Agreement

Both the archived 100K archive (`logs/proof-100000.ndjson`) and the fresh 100K transcript generated during `tools/benchmark_circuit.py` independently clear every pre-registered gate:

| Gate Statistic ($N = 100{,}000$) | Threshold / Null | Archived 100K (`logs/proof-100000.ndjson`) | Fresh Benchmark 100K (`benchmark-circuit-arm64.json`) | Verdict |
|---|---:|---:|---:|---|
| Valid Schema & Unique Nonces | $100{,}000 / 100{,}000$ | $100{,}000 / 100{,}000$ | $100{,}000 / 100{,}000$ | **PASS** |
| Constant Acceptance (`validation.bit == 1`) | $100{,}000$ | $100{,}000$ | $100{,}000$ | **PASS** |
| Max Position $\chi^2_j$ ($\mathrm{df} = 69$) | $\le 160.0$ | `101.824200` | `99.459600` | **PASS** |
| Mean Position $\chi^2_j$ ($\mathrm{df} = 69$) | $\approx 69.0$ | `69.009272` | `69.866728` | **CONSISTENT** |
| Max Lag-1 Temporal $\lvert r \rvert$ | $\le 0.02529822$ | `0.00736407` | `0.01029488` | **PASS** |
| Max Registered Pair $\lvert r \rvert$ (32 pairs) | $\le 0.02529822$ | `0.00910773` | `0.00749630` | **PASS** |
| Whole-Word Extractor Hits | $= 0$ | `0` | `0` | **PASS** |
| Independent Grader (`grade.py`) | `GRADE PASS` (`exit 0`) | **`GRADE PASS`** | **`GRADE PASS`** | **PASS** |

### 8.3 Automated Test Verification (`2026-12-07T08:06Z`)

- `python3 -m unittest tests/test_performance_claims.py -v`: **6 / 6 PASS** (`0.871 s`).
- `python3 -m unittest discover -s tests -v`: **18 / 18 non-Node tests PASS** (all recorder, analyzer, positive falsification control, and performance-claim tests); the 1 remaining test (`test_wasm_transcript_preview`) requires `node` executable access to run `tests/wasm_sample.mjs`.

---

## 9. Epistemic Scope, Cryptographic Boundaries & Open Validation Targets

1. **Statistical Null Gates $\neq$ Mathematical Secrecy Proof:** Passing $\chi^2$, Pearson, holdout, and Miller–Madow entropy tests on $N = 100{,}000$ records confirms the public stream behaves indistinguishably from an i.i.d. uniform channel across all registered marginal and pairwise tests (and caught the prior `limb[0]` linear-shift bug). Finite statistical testing never substitutes for formal proof of $I(X; L_N \mid B) = 0$.
2. **Withheld One-Time-Pad vs. Finite-Seed Unicity Boundary:** Literal unconditional infinite unicity ($U = \infty$ against a computationally unbounded adversary) requires fresh, truly independent, withheld mask entropy ($\ge 392.27\text{ bits/event}$) never derived from a finite seed (`README.md` "Withheld pad" & `SUMMARY/2026-12-06-shannon-pad-condition.md`). Because the deterministic `itpok-observe` reproducibility binary seeds its Bridson disk from a 32-byte ChaCha20 seed and derives offsets/masks via SHA-512/HMAC from the snapshot and $\tau$, the concrete binary delivers **post-quantum symmetric PRF security** (immune to Shor’s algorithm) rather than literal unbounded-adversary infinite unicity once total observed bits exceed finite secret entropy. Deployments targeting strict Shannon unicity must provision fresh withheld mask entropy per ceremony.
3. **Trust-Model Scope:** ENI6MA is a **designated-verifier** authentication channel (shared private reference state) designed to complement—not replace—publicly verifiable signatures (ECDSA, Ed25519, NIST ML-DSA/SLH-DSA) or general-purpose NP ZK-SNARKs/STARKs.
4. **Open Milestones for Formal Standardization:** Public release of the Rust circuit source code (Kerckhoffs’s principle), machine-checked proofs for active-oracle soundness and universal knowledge extraction beyond single-shot blind injection, compact binary framing benchmarks vs. NDJSON, and physical 100M+ multi-node production runs.

---

## 10. Independent Validation Protocol (Reproduce Speed + Unicity + Hardness in < 2 Minutes)

Run these commands from the repository root to independently verify every performance, hardness, and unicity claim in this report:

```bash
# 1. Verify SHA-256 integrity of binaries, logs, benchmark JSON, and audit code
shasum -a 256 bin/itpok-observe web/public/observe.wasm \
  logs/benchmark-circuit-arm64.json logs/proof-100000.ndjson \
  logs/proof-100000.stats.json tools/benchmark_circuit.py \
  tools/analyze_public.py tests/test_performance_claims.py \
  tests/test_controls.py analyze.py grade.py constants.py

# 2. Run circuit integrity self-tests (disk_len=256, horner-rotation, etp-verify, wrong-tau)
./bin/itpok-observe --self-test

# 3. Independently audit empirical unicity, entropy (D0), correlation (D1), and holdout on 100K proofs
python3 tools/analyze_public.py logs/proof-100000.ndjson --profile horner | tail -n 30
python3 analyze.py logs/proof-100000.ndjson
python3 grade.py logs/proof-100000.ndjson logs/proof-100000.stats.json

# 4. Run positive falsification controls & performance-claim test suites (expects: 12/12 OK)
python3 -m unittest tests/test_controls.py tests/test_performance_claims.py -v

# 5. Run full Python + WASM unit suite (requires Node.js 18+ on PATH)
python3 -m unittest discover -s tests -v

# 6. Reproduce the full 5-trial native, multi-core, WASM, and OpenSSL benchmark
python3 tools/benchmark_circuit.py --trials 5 --out /tmp/repro-benchmark-arm64.json
```

---

## 11. Cryptographic Artifact Manifest (Verified `2026-12-07T08:13Z`)

| Repository Path | Exact Size (bytes) | Verified SHA-256 Digest |
|---|---:|---|
| `bin/itpok-observe` | 485,392 | `b3a6ac3aa779881cbf55713a42e2b134a3197b7e609c69dd4922b69e91028433` |
| `bin/itpok-observe-darwin-arm64` | 485,392 | `b3a6ac3aa779881cbf55713a42e2b134a3197b7e609c69dd4922b69e91028433` |
| `bin/itpok-observe-linux-amd64` | 635,552 | `27022b7699303dbd58a11e2b62f30cea3b83e63a5090c2cc19fd7ec5a94ba31a` |
| `wasm/observe.wasm` | 239,120 | `d8444c8a86e569401502b4d7b07487e91e1fde3e1f32c61e9c3afafc952fb3d1` |
| `web/public/observe.wasm` | 239,120 | `d8444c8a86e569401502b4d7b07487e91e1fde3e1f32c61e9c3afafc952fb3d1` |
| `logs/benchmark-circuit-arm64.json` | 26,090 | `9ad05b023772ffcf55958d43af8797d4ef3087a0bfb65ab0ef37ef382f812b1a` |
| `logs/proof-100000.ndjson` | 52,171,429 | `784a2f168b3d3c8602c85adf0261c9a7c92600eba99b584130c68aa11a34be83` |
| `logs/proof-100000.stats.json` | 732 | `340deae479a6edefb88d7f813e3cbc263a35d0d9285f73567d35e015bce44e13` |
| `evidence/analyze-100000.log.txt` | 892 | `f1f8df0c4c0a760be0844a1bb97a17616f36c1951db5fc5060fb301b74704cc0` |
| `evidence/horner-rotation.log.txt` | 96 | `3df95e885102ef48f32d1fe9f53c8e5632f7ced6511a3764a45f20f1019055cf` |
| `evidence/etp-verify.log.txt` | 86 | `c2c3fa36c561ec8e2610b0cecb6253ae86d2be3537fe01ff7045aaa212379a7d` |
| `evidence/wrong-tau.log.txt` | 59 | `1ab35764c50de9f9cda77649842f0571482f00ab00c015230f1227ef405705a1` |
| `tools/benchmark_circuit.py` | 19,941 | `8fbc3f0e08b16067683d61a021e5b59d0e6ad358456bbe5909d231b279a48876` |
| `tools/analyze_public.py` | 7,015 | `8e69c5726d15bc08e902220e938a329cfd94d1a72851b23cf92402ad5b901a7f` |
| `tests/test_performance_claims.py` | 6,821 | `55cce25dbac2d147a2b69205b1a7e5d38534d729d180d925b984a43afe46978b` |
| `tests/test_controls.py` | 3,542 | `da7ba1c1f77685fc0e2fecddfcbee909097eda577ca0239089b94d6c254f2e54` |
| `analyze.py` | 11,913 | `47aa8772ba917ff7e2d6729b44fe1dafdf710ab3ea762103d9d37cf8623d87e4` |
| `grade.py` | 2,960 | `3d3354953f94a566fcb7ec9d718fd04c58f8dda5716292dffc3b175789c9c753` |
| `constants.py` | 2,060 | `614a029bc4fcdd6403ba2153a98f059201376606c5a873da244ab9a96de851d` |
