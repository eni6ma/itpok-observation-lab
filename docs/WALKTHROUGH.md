# ITPoK Observation Lab — Visual Walkthrough & Output Analysis Guide

This guide walks through every section of the **ENI6MA · Rosario–Wang ITPoK Observation Laboratory** in plain language—from the research homepage through every interactive panel in `/lab/`—and explains **how the public output is actually analyzed**.

> **Two separate worlds live on this site**
> 1. **Mathematical / Teaching Models** (blue curves, sliders, `999.1093` canonical prior): Equation-driven Shannon information-theory models. They do **not** read your data or prove anything empirically.
> 2. **Empirical Public Transcript Analyzer** (NDJSON records, `χ²`, Pearson `r`, `BLOCKED` / `INCONCLUSIVE` / `OUT OF BAND`): Runs strictly on the public `challenge`, `response`, and `validation` fields of released records—never touching any private key, mask, or enrollment file.

---

## Part 1 — The Research Homepage (`/`)

### 1. Hero & Canonical Model Summary Cards

![Homepage Hero](./screenshots/01-homepage-hero.png)

![Homepage Canonical Cards](./screenshots/01b-homepage-cards.png)

- **What this shows**: The central question—whether observing more public proofs reduces uncertainty about a hidden credential if every public observation's distribution is independent of that credential (`H(X | L_N) = H(X)`).
- **What the 4 cards mean**:
  - **999.1093**: The canonical uniform credential prior from Equation (7), `64 * log2(50,050)` bits (matching 64 positions drawn from the 50,050-entry UTF-8 catalog).
  - **∞ (Ideal model unicity distance)**: Under a completely root-independent observation channel (`D = 0` bits leaked per record), there is no finite observation count `N` where an observer narrows the secret down to one unique key.
  - **5.7791 × 10^300**: Total possible configurations (`50,050^64`) in the canonical space.
  - **100%**: Uncertainty retained under the ideal independent-channel assumption.

Below the cards, the **8-paragraph opening argument** explains the difference between *computational hardness* (locks that weaken if faster hardware, AI, or quantum computers solve the math) and *information-theoretic confidentiality* (ensuring the public channel contains no statistical distinction between secrets).

---

### 2. Mathematical Inventory

![Homepage Mathematical Inventory](./screenshots/02-homepage-inventory.png)

- **What this is**: A 10-row interactive comparison of all mathematical spaces referenced in the paper and comparison benchmarks:
  - **AES-128 (`128.0000`) & AES-256 (`256.0000`)**: Labeled comparison baselines.
  - **ITPoK response domain (`392.2741`)**: `64 * log2(70)` — blind single-word guess exponent across 64 positions modulo 70.
  - **Ideal masks, one event (`821.3239`)**: `134 * log2(70)` — fresh per-event mask randomness.
  - **Credential variants (`999.0170`, `999.0511`, `999.1093`)**: Credential space without padding (`50,000^64`), distinct ranks (falling factorial), and canonical `50,050^64`.
  - **Private bijection (`332.4533`)**, **Static `(K,d)` (`1,331.5625`)**, and **Static + ideal event masks (`2,152.8865`)**: Combined uniform factor capacities.
- **How to use it**: Click any bar to inspect its formula, assumptions, cardinality, and uniform one-guess probability (`1.7304 × 10^-301` canonical; `8.2527 × 10^-649` maximum). Use **Chart scale** to toggle between bits, `log10` cardinality, single-guess probability, and retained model entropy.

---

### 3. Six Equation-Driven Teaching Exhibits

![Six Homepage Shannon Exhibits](./screenshots/03-homepage-exhibits.png)

Each card teaches one Shannon concept interactively (without reading real logs):
- **01 · Equivocation**: Flat blue ideal curve (retaining 100% of `H` bits across `1` to `10¹⁵` observations) vs. an orange comparison curve with hypothetical constant leak `D > 0` bits/record.
- **02 · Shannon Entropy**: Binary prior uncertainty peaking at `1 bit` (`50%`) and dropping to `0` at `0%` or `100%`.
- **03 · Bayesian Updating**: Posterior probability stays unchanged when likelihood ratio `= 1`, and moves toward `100%` when `LR = 4`.
- **04 · Mutual Information**: `I(X; Y) = 0` when `Y` is independent of `X` (`P = 0.5`), and `1 bit` when `Y` reveals `X`.
- **05 · Unicity Distance**: `U ≈ H(K) / D` — `∞` in `zero` mode, finite crossing when `D > 0`.
- **06 · Statistical Resolution**: Shows noise thresholds (`8 / √N` and `√(q / N)`) shrinking as `N` grows.

---

## Part 2 — Inside the Interactive Laboratory (`/lab/`)

### 4. Complete Public Test Console

#### Default 19-record archive (`INCONCLUSIVE`)
![Lab Test Console - 19-record Archive](./screenshots/04-lab-test-console.png)

#### Rebuilt 64 × 70 (50,050 UTF-8) WASM recorder at 10,000 proofs (`BLOCKED`)
![Lab Test Console - 10,000 WASM Proofs BLOCKED](./screenshots/04b-lab-blocked-10k.png)

- **What it does**: Runs `runPublicSuite` in a background Web Worker over the loaded archive or newly generated WASM proofs, executing all `231` independent checks for the `64 × 70` profile (`5` integrity checks, `64` position `χ²`, `64` marginal entropies, `64` lag-1 Pearson `r`, `32` SplitMix64 pair `r`, holdout diagnostic, and registered checkpoint decision).
- **How to read the verdict**:
  - **`BLOCKED`** (green): At a registered checkpoint (`10,000`, `100,000`, or `200,000`), all `χ²` (`≤ 160`), lag-1 `|r|` (`≤ 8 / √N`), and all 32 pair `|r|` (`≤ 8 / √N`) values stayed inside their bands. *Scoped strictly to the public statistical challenge; does not evaluate active forgery or secret recovery.*
  - **`INCONCLUSIVE`** (amber): Integrity checks passed, but sample size is not a registered checkpoint (like the 19-record archive) or expected bin counts are below 5.
  - **`OUT OF BAND`** (red): At least one `χ²` or Pearson statistic exceeded its registered band.
  - **`STOPPED`** (red/error): Input was malformed, WASM failed to load, or a partial prefix was rejected.

---

### 5. Section 01 — Unlimited Observation & Model Controls

![Lab Unlimited Observation](./screenshots/05-lab-unlimited-observation.png)

- **Controls (top left)**: Choose observation count (`500` to `10¹⁵`, 100-digit integer, `N → ∞`, or `Use actual N`), initial root entropy (default `999.1093` bits), and hypothetical comparison loss `D` (`0` to `H`, rejecting `D > H` with an explicit error).
- **Equivocation & Unicity (right)**: With `H = 999.1093` and `D = 1 bit/record`, the ideal model retains **100% (`999.1093 of 999.1093 bits`)**, while the leaky comparison drops to **49.9554%** at `N = 500`, reaches unicity at **999.1093 records**, and crosses record **1,000**.
- **Mathematical Inventory (bottom)**: Same 10-space interactive chart inside the theory tab.

---

### 6. Section 02 — Evidence Workspace & WASM Recorder

![Lab Observe Public Transcript](./screenshots/06-lab-observe-transcript.png)

- **Public input & WASM exports (left)**: Switch between `Current · 64 × 70 (50,050 UTF-8) · decimal-string τ` (`horner`) and `Legacy · 64 × 70 · integer τ` (`legacy`), load the supplied 19-record archive, import NDJSON (`≤ 200,000` rows), or click **Inspect WASM exports** to verify `/observe.wasm` read-only without consuming nonces.
- **Bundled recorder (right)**: Runs `/observe.wasm` locally in the browser with an origin-local IndexedDB nonce reservation ledger (`τ = 1700000000000000 + index`) to prevent local replay of the fixed sequence.
- **Summary cards, NDJSON stream & inspector (middle/bottom)**: Displays accepted count, unique nonces, witness residues, marginal entropy sum, `max χ²`, `max |r|`, and inspects individual rows (`challenge`, `response`, `validation`).

---

### 7. Animated Checkpoint Replay

![Lab Animated Replay](./screenshots/07-lab-animated-replay.png)

- Replays saved checkpoints as batches accumulate, plotting `Marginal entropy convergence`, `Frequency test evolution`, and `Temporal and positional correlation` against their registered bands.

---

### 8. Section 03 — Frequency Distribution

![Lab Frequency Distribution](./screenshots/08-lab-frequency.png)

- Inspects any position `0..63` in counts, normalized probabilities, or standardized residuals `(O - E) / √E`, renders a `64 × 70` position-by-residue heatmap, tabulates per-position `χ²` and marginal entropy, and reports the diagnostic holdout modal predictor.

---

### 9. Section 04 — Correlation Analysis

![Lab Correlation Analysis](./screenshots/09-lab-correlation.png)

- Plots lag-1 Pearson `r` across all 64 positions and the 32 SplitMix64 registered pairs against `± 8 / √N`, provides an on-demand `64 × 64` exploratory correlation heatmap (first 10,000 rows), and lets you inspect joint residue counts, sampled scatter plots, and plug-in categorical mutual information for any pair/lag/offset relationship.

---

### 10. Section 05 — Synthetic Controls (Falsification)

![Lab Falsification Synthetic Controls](./screenshots/10-lab-falsification.png)

- Runs 10 isolated toy experiments (`uniform`, `bias`, `temporal`, `position`, `nonlinear`, `public-bias`, `joint-leak`, `root-labelled`, `delayed`, `duplicate`) that never enter the real archive.
- Above (`joint-leak` at 100% injection): `Z = (C + X) mod q` keeps marginal `χ²` and lag `|r|` inside their bands while `Label ↔ (Z - C) MI` reaches `~1 bit`, recovering all synthetic toy labels and displaying the red **`HACKED`** banner—showing why passing marginal uniformity alone does not prove root independence.

---

### 11. Section 06 — Information Theory & Withheld Pad

![Lab Academy and Withheld Pad](./screenshots/11-lab-academy-withheld-pad.png)

- Interactive binary entropy, illustrative `4..256` candidate posterior grid, mutual information (`0 + 0 + ... + 0 = 0`), precision uniform-space single-guess probability (`1.7304 × 10^-301` at `999.1093` bits), and the **Withheld pad** card explaining why bookend counts and visible tape symbols are distinct from a withheld Shannon one-time pad `K`.

---

### 12. Section 07 — Independent Reproduction

![Lab Independent Reproduction](./screenshots/12-lab-reproduce.png)

- Summarizes registered profile parameters (`64 × 70`, `χ² ≤ 160`, 32 pairs, `8 / √N`, checkpoints `10K / 100K / 200K`) and links to the preprints, Shannon (1949), and GitHub repository.

---

## Part 3 — How the Output Is Actually Analyzed (4-Stage Pipeline)

Both the browser worker ([core.mjs](../web/public/lab/core.mjs), [suite-core.mjs](../web/public/lab/assets/suite-core.mjs)) and the independent Python CLI ([analyze_public.py](../tools/analyze_public.py) / [analyze.py](../analyze.py)) execute the exact same pipeline on NDJSON records—never reading private keys, masks, or enrollment files:

1. **Strict Schema & Nonce-Binding Gate (`parseLine` / `parse_line`)**:
   - Enforces exact keys (`challenge.{nonce, tau, offsets}`, `response.{witnesses}`, `validation.{bit, binds}`), rejects duplicate keys via raw token scanning, rejects non-integer tokens, checks `tau` JSON type (`string` for `horner`, `integer` for `legacy`) with lossless `BigInt` / Python `int` parsing, verifies `nonce == tau.toString(16).padStart(16, '0')` appears once and is unique across the transcript, validates `64` residues in `0..69`, and requires `validation.bit === 1` and `validation.binds === "challenge.nonce"`.
2. **Single-Pass Streaming Accumulators (`Analyzer.add`)**:
   - Updates `64 × 70` witness & offset histograms, 64 lag-1 Pearson accumulators, 32 registered SplitMix64 pair accumulators (`seed = 0x4954504F4B`), consecutive `tau` continuity, and a modal holdout predictor trained on rows `1..1,000` and scored on rows `> 1,000`.
3. **Statistical Snapshot & Checkpoint Gate (`Analyzer.snapshot` / `runPublicSuite`)**:
   - Computes per-position `χ²` (requiring expected count `N / 70 ≥ 5`), marginal Shannon entropy `H`, and Pearson `r` (keeping zero-variance correlations `null`, never `0`).
   - Evaluates **`BLOCKED`** / **`OUT OF BAND`** / **`INCONCLUSIVE`** at `N ∈ {10,000, 100,000, 200,000}` against `max χ² ≤ 160` and `max |r| ≤ 8 / √N`.
4. **Independent CLI Verification**:
   ```sh
   python3 tools/analyze_public.py logs/proof-100000.ndjson --profile horner
   python3 analyze.py logs/proof-100000.ndjson
   python3 grade.py logs/proof-100000.ndjson logs/proof-100000.stats.json
   ```
