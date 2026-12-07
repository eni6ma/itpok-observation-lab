# ENI6MA · Rosario–Wang ITPoK Observation Laboratory

[**Open the interactive laboratory**](https://proof.eni6ma.net/lab/) · [**Circuit Performance & Benchmarks**](https://proof.eni6ma.net/ieee-nist/performance.html) · [**IEEE & NIST White Paper & Proof Record**](https://proof.eni6ma.net/ieee-nist/) · [The argument](https://proof.eni6ma.net/) · [Pass+](https://eni6ma.com/pass-plus) · [HTTP6](https://www.http6.org/)

**More observations. Unchanged uncertainty.**

The public research laboratory investigates the distribution of released challenge–witness–validation records. Its mathematical exhibits illustrate the consequence of a complete root-independent observation law: under that premise, the observer's credential uncertainty is unchanged at every admissible observation count. A finite empirical log characterizes the public channel; it does not itself prove the premise or authenticate a private witness.

## Quick Verification: Security & Performance

Clone this repository and run one command to independently validate binary digests, SHA-256 manifests, circuit self-tests (Horner rotation, ETP verification, wrong-tau rejection), 10 synthetic falsification controls, deterministic seed reproducibility, live 10,000-proof statistical `BLOCKED` gates, archived 100,000-proof grading, and native/WASM/OpenSSL performance benchmarks:

```bash
git clone https://github.com/eni6ma/itpok-observation-lab.git
cd itpok-observation-lab

# Run complete security, statistical, and quick performance verification (macOS ARM64, Linux x86_64, or WASM-only):
./verify.sh

# Security, circuit self-tests, and statistical gates only (no timing benchmarks):
./verify.sh --security-only

# Full 5-trial 200,000-proof native, multi-core, WASM, and OpenSSL performance reproduction:
./verify.sh --full --bench-out logs/benchmark-local.json

# Portable zero-import WASM + OpenSSL verification on hosts without a native binary (Windows, Linux ARM64, Intel Mac):
./verify.sh --wasm-only
```

### Shipped Binaries (Verified SHA-256)

| Artifact | Platform / Runtime | Size | SHA-256 |
|---|---|---:|---|
| `bin/itpok-observe-darwin-arm64` | macOS Apple Silicon (ARM64 Mach-O) | 485 KB | `b3a6ac3aa779881cbf55713a42e2b134a3197b7e609c69dd4922b69e91028433` |
| `bin/itpok-observe-linux-amd64` | Linux x86_64 (static-pie ELF) | 636 KB | `27022b7699303dbd58a11e2b62f30cea3b83e63a5090c2cc19fd7ec5a94ba31a` |
| `wasm/observe.wasm` & `web/public/observe.wasm` | Portable WebAssembly MVP (0 host imports; Node.js 18+ or any browser) | 239 KB | `d8444c8a86e569401502b4d7b07487e91e1fde3e1f32c61e9c3afafc952fb3d1` |
| `observe` | Cross-platform shell wrapper (`Darwin:arm64` and `Linux:x86_64`) | 507 B | Dispatches matching native binary automatically |

### Verification & Benchmark Scripts

| Script / Suite | What it validates |
|---|---|
| `./verify.sh` (`tools/verify_all.py`) | End-to-end security, integrity, statistical, and performance suite with automatic platform dispatch |
| `tools/benchmark_circuit.py` | Multi-trial native single-thread (1K to 200K), multi-core scaling, portable WASM throughput, and same-machine OpenSSL baselines (SHA-256, SHA3-256, Ed25519, ECDSA P-256, RSA-2048) |
| `analyze.py` & `grade.py` | Independent Python statistical analyzer (chi-square, lag-1, 32 SplitMix64 pairs, nonce binding) and grader against recorder statistics |
| `tools/analyze_public.py` | Strict public-only schema and statistical verifier for `horner` and `legacy` profiles |
| `cli.mjs` | Portable Node.js WASM proof generator with one-use nonce ledger |
| `tests/test_analyze.py`, `tests/test_controls.py`, `tests/test_performance_claims.py` | Python unit suite (19 tests covering circuit self-tests, determinism, live 10K gate, 10 falsification controls, benchmark artifact consistency, and SHA-256 manifest) |
| `tests/*.test.mjs`, `tests/wasm_sample.mjs` | Node.js observer, entropy, motion, suite, and WASM ABI tests (12 tests) |
| `tests/browser_suite.py`, `tests/browser_reset_blocked.py` | Headless Chromium verification of `/`, `/lab/`, `/ieee-nist/`, `/ieee-nist/performance.html`, live WASM `BLOCKED` run, reset recovery, and info modals |
| `.github/workflows/verify.yml` | GitHub Actions CI running `./verify.sh` on both `ubuntu-latest` (Linux x86_64) and `macos-latest` (macOS ARM64) |

## Interactive laboratory

| Workspace | What visitors can explore |
|---|---|
| Unlimited observation | Logarithmic slider, exact integer horizons up to 100 digits, infinity limit, hypothetical entropy and comparison redundancy, theoretical equivocation and unicity |
| Public transcript | Live batch recorder where compatible, archive import, public schema, nonce correspondence and uniqueness, row inspection, NDJSON and report downloads |
| Frequency | Individual challenge and witness distributions, normalized counts, standardized residuals, chi-square and entropy tables, frequency heatmap, fixed public holdout predictor |
| Correlation | All lag-one coefficients, registered pairs, exploratory full matrix, selected position / lag / challenge relationship, categorical joint heatmap, sampled scatter and plug-in MI |
| Falsification | Ten reproducible and clearly synthetic controls for bias, correlation, hidden joint dependence, delayed effects, and duplicate nonces |
| Information theory | Binary entropy, candidate posterior, conditional entropy, mutual information, unicity, the withheld-pad condition, and single-root guessing |

All interactive plots are generated locally as SVG. The static web interface requires no npm installation, external chart CDN, account, API key, or source circuit. An archive can be analyzed even when the recorder module is unavailable. The included 19-record archive is the supplied 64-position excerpt (display indices removed); it is not generated on page load.

## Animated exhibits and public test suite

The research homepage mounts six animated undergraduate-level Shannon exhibits (entropy, conditional entropy, Bayesian updating, mutual information, unicity distance, and observable statistical resolution). Those exhibits are equation-driven teaching models, not measurements of a credential or generated transcripts. Under a complete root-independent observation law the ideal model retains the original credential uncertainty at every admissible observation horizon; the mathematical limit is distinct from the recorder's finite nonce namespace.

The laboratory page mounts animated recorded checkpoints, tabbed or unified navigation, and a one-click complete public test. Visitors select a loaded archive or explicitly generate or extend an eligible existing recorder session. The public worker revalidates accepted NDJSON and recomputes frequency, marginal entropy, and registered Pearson statistics, reporting actual row and check counts as it proceeds. The full report is downloadable. The existing independent Python analyzer remains available for independent verification. The worker uses the existing public WASM interface and one-use timestamp reservation policy; the circuit remains a black-box oracle.

The **BLOCKED** outcome is expressly limited to passing the registered public statistical challenge. **OUT OF BAND** reports a measured departure; **INCONCLUSIVE** marks counts or statistics that do not yield a registered decision. A separate controlled synthetic joint-leak experiment may show **HACKED** after exact toy label recovery. Neither a passing public gate nor a departure establishes real active proof-of-knowledge soundness or secret recovery. No private root, mask, disk data, or enrollment is read by the interface.

Shared native SVG components and responsive Pass+ styles run without external charting dependencies. Educational and empirical views remain distinct, and animations respect reduced-motion preferences.

## Research and mathematical scope

Let X be the private root and L_N the complete public history. Under a sequential root-independent conditional observation law,

$$I(X;L_N)=\sum_{i=1}^{N}I(X;T_i\mid L_{i-1})=0,$$

$$H(X\mid L_N)=H(X).$$

For a nondegenerate prior this entails no finite unicity point from that channel. The calculator's approximate comparison relationship is Shannon's random-cipher model, $U\approx H(K)/D$. The model plots do not claim to have recorded a trillion transactions, nor do they treat Pearson coefficients or observable marginal entropy deficits as leakage about X. A finite-width nonce namespace has finite implementation capacity. Passive observation and active authentication soundness are distinct experiments.

- **Standalone Scientific Journal White Paper:** [Journal Monograph PDF (13 pp.)](web/public/ieee-nist/ENI6MA_Rosario_Wang_ITPoK_Journal_White_Paper.pdf) · [Journal Monograph (Markdown)](docs/ITPOK-JOURNAL-UNICITY-COMPLEXITY-SECURITY-WHITEPAPER.md) · [Zenodo 10.5281/zenodo.24950834](https://doi.org/10.5281/zenodo.24950834) · [Figshare 10.6084/m9.figshare.35243935](https://doi.org/10.6084/m9.figshare.35243935) covering $I(X;L_N\mid B)=0$ unicity bit capacities, attack-surface immunity (frequency/correlation, brute force, Shor/Grover, algebraic trapdoors), $\Theta(n)$ Horner derivation, hardware PMU cycle complexity (`91,580` cycles/proof), and peer-reviewed proof comparisons.
- **Coupled White Paper Series (Part I + Part II):** [Coupled Compendium PDF (52 pp.)](web/public/ieee-nist/ENI6MA_Rosario_Wang_Coupled_White_Paper_Series.pdf) · [Part I: Public White Paper PDF (10 pp.)](web/public/rosario-wang-public-white-paper.pdf) · [Part II: IEEE & NIST Unicity & Performance Monograph PDF (42 pp.)](web/public/ieee-nist/ENI6MA_Rosario_Wang_IEEE_NIST_Unicity_Performance_White_Paper.pdf) · [Monograph (Markdown)](docs/ENI6MA-IEEE-NIST-ITPOK-UNICITY-PERFORMANCE-WHITEPAPER.md) · [Circuit Performance & Live WASM Benchmark](https://proof.eni6ma.net/ieee-nist/performance.html) · [Scientific Verification Kit (.zip)](web/public/ieee-nist/itpok-verification-kit.zip) · [5-Trial Benchmark JSON](logs/benchmark-circuit-arm64.json) · [Public Proof Package (`web/public/ieee-nist/`)](web/public/ieee-nist/) · [SHA-256 Manifest](web/public/ieee-nist/SHA256SUMS.txt).
- **Reproduce Circuit Benchmarks & Tests Locally:** Run `python3 -m unittest discover -s tests -p "test_*.py" -v` to validate circuit invariants, determinism, synthetic falsification controls, and manifest digests, or run `python3 tools/benchmark_circuit.py --trials 5` to reproduce native ARM64, multi-core, zero-import WASM, and same-machine OpenSSL cryptographic baselines.
- Standalone Scientific Journal White Paper: [Zenodo 10.5281/zenodo.24950834](https://doi.org/10.5281/zenodo.24950834), [Figshare 10.6084/m9.figshare.35243935](https://doi.org/10.6084/m9.figshare.35243935).
- Rosario–Wang observation preprint: [Zenodo 10.5281/zenodo.24900852](https://doi.org/10.5281/zenodo.24900852), [Figshare 10.6084/m9.figshare.35235277.v1](https://doi.org/10.6084/m9.figshare.35235277.v1).
- Public white paper (Part I of coupled series): [Zenodo 10.5281/zenodo.24906268](https://doi.org/10.5281/zenodo.24906268), [Figshare 10.6084/m9.figshare.35235634.v1](https://doi.org/10.6084/m9.figshare.35235634.v1).
- Claude E. Shannon, *Communication Theory of Secrecy Systems*, Bell System Technical Journal, 1949: [doi:10.1002/j.1538-7305.1949.tb00928.x](https://doi.org/10.1002/j.1538-7305.1949.tb00928.x).

## Withheld pad

Perfect secrecy requires a withheld key \(K\) with \(H(K)\ge H(M)\), uniform and independent of the message \(M\), and absent from the observer tape, so that \(P(M=m\mid C=c)=P(M=m)\). The one-time pad is \(C=M\oplus K\) with that withheld \(K\).

The prover may choose a bookend count. That count hides alignment. Its entropy is at most \(\log_2\) of the size of the count range. The count is not the pad.

Symbols that appear on the tape are part of \(C\). Transmission length is not \(H(K)\).

On this published profile the tape is the timestamp, three labeled offsets, three labeled witnesses, and the pass bit. Bookends are deferred. The histogram result on the labeled residues is a different mechanism from a withheld pad. Frequency and correlation on that tape do not open the commitment. They also do not, by themselves, prove \(I(M;C)=0\) for a pad that this profile does not apply.

Classical and quantum evaluation of a function of a tape independent of \(M\) leaves the posterior on \(M\) equal to the prior. That statement is scoped to this tape. It does not say the published binary, which contains the disk, is outside the observer experiment.

## Public profiles

| Profile switch | Width and alphabets | `challenge.tau` | Registered χ² maximum | Registered Pearson pairs |
|---|---|---|---|---|
| `horner` | 64; 70 at each position (50,050 UTF-8 catalog) | canonical decimal string | 160 | 32 pairs from SplitMix64 seed `0x4954504F4B` |
| `legacy` | 64; 70 at each position | decimal JSON integer | 160 | 32 pairs from SplitMix64 seed `0x4954504F4B` |

Both profiles use microseconds since Unix epoch; nonce is the same positive integer as exactly sixteen lowercase hexadecimal characters. The timestamp JSON type is part of the profile. Nanosecond formats and legacy records without `tau` are not silently accepted. Both profiles use Pearson reference band `8/sqrt(N)` and registered counts of 10,000, 100,000 and 200,000. The browser and additive independent analyzer reject undefined Pearson statistics as a passing registered gate. Expected counts below five per bin are flagged as sparse. The existing recorder may publish a private-reference extractor summary; this public observer neither uses it nor attempts to recover or compare a hidden enrolled word.

One current-profile line (illustrative 64-position schema, shortened with `...` for readability):

```json
{"challenge":{"nonce":"00060a24181e4000","tau":"1700000000000000","offsets":[60,18,17,"..."]},"response":{"witnesses":[22,60,13,"..."]},"validation":{"bit":1,"binds":"challenge.nonce"}}
```

Exactly these keys are admitted; residues must be in the position's alphabet; `tau` is parsed losslessly; `validation.bit` must be the integer 1 and `validation.binds` the literal `challenge.nonce`. Duplicate keys, unknown fields, repeated nonces, malformed objects, non-integer residues and noncanonical number types fail. The public log contains no extra labels, seeds, coordinates, enrollment, private root, raw word or masks. A positive verdict is reported by the oracle, not independently verified by this interpreter. Rejected oracle attempts and side channels, if part of a formal threat model, require separate evidence; this success-only schema does not capture them.

## Local preview

Clone the repository, or extract the overlay into its existing root as described in [installation and deployment](docs/DEPLOYMENT.md). Keep the existing Wasmer configuration and recorder binary untouched.

```bash
python3 -m http.server 8000 --directory web/public
# Open http://localhost:8000/ or http://localhost:8000/lab/
```

Serve over HTTP(S), not `file://`, because ES modules and the observation worker need a normal web origin. The page initially shows the supplied historical 19-record excerpt. Choose a schema profile and import a different NDJSON archive, or select the current recorder profile and inspect the installed WASM exports. Use the **Use actual N** button to transfer the recorded count into the theoretical horizon control without implying that secret entropy has been measured.

## Command-line use

### Independent analysis of public logs

```bash
python3 tools/analyze_public.py web/public/lab/data/supplied-excerpt.ndjson --profile legacy
python3 tools/analyze_public.py logs/proof-100000.ndjson --profile horner --out public-100000.json
```

Use the profile that matches the actual archive. A historical Git checkout may contain a different schema. The additive analyzer stops at the first invalid row and returns a nonzero exit status. It independently reproduces public histograms, chi-square, marginal entropy, registered lag and pair coefficients, public holdout statistics, sample counts and a SHA-256 of the input. It is not a grader for private extraction or a proof of root independence.

### Portable recorder adapter (requires the existing compatible WASM)

```bash
node cli.mjs --help
node cli.mjs --count 10000 --batch 1000 --profile horner \
  --out proof-10000.ndjson --stats proof-10000.public-stats.json
python3 tools/analyze_public.py proof-10000.ndjson --profile horner
```

`--wasm` optionally points to the existing recorder. Node 18+ is required. The adapter checks the public ABI and reserves the fixed microsecond range before issuing proofs, using a durable local ledger at `~/.itpok-observer/nonce-ledger.json` by default. A second fixed-start run in the same ledger is refused rather than reusing timestamps. The browser uses an origin-local IndexedDB ledger. These two local ledgers are **not** a shared global ledger. Do not use different ledgers to bypass one-use requirements. A real multi-client issuer must reserve and burn nonces centrally and expose a compatible fresh-range public interface. The current documented fixed-start binary is an educational recorder, not a global fresh-nonce issuer. For repeated offline experiments, reanalyze an archived log or use the separately labelled synthetic controls.

Historical native and Python commands remain available in the repository where the corresponding original binary/profile is installed:

```bash
./bin/itpok-observe --help                 # historical native macOS arm64 binary
python3 analyze.py logs/proof-100000.ndjson # historical analyzer, matching checkout/profile required
python3 grade.py logs/proof-100000.ndjson logs/proof-100000.stats.json
python3 -m unittest discover -s tests -v
```

The original `analyze.py`, `constants.py`, `grade.py`, `wasm/`, `bin/`, notebooks and historical logs are intentionally not replaced by this web overlay. The separate public analyzer avoids altering the existing private-reference grader semantics. Recompute artifact hashes from the actual checkout rather than copying old hashes into a new profile's documentation:

```bash
shasum -a 256 wasm/observe.wasm web/public/observe.wasm logs/proof-100000.ndjson
cmp wasm/observe.wasm web/public/observe.wasm
```

## Test the observer

```bash
node --test tests/public-observer.test.mjs
node tests/motion-core.test.mjs
node tests/suite.test.mjs "$PWD"
python3 tools/analyze_public.py web/public/lab/data/supplied-excerpt.ndjson --profile legacy
# Optional: pip install playwright; install a supported Chromium, then:
python3 tests/browser_smoke.py
python3 tests/browser_motion.py --repo "$PWD"
python3 tests/browser_suite.py --repo "$PWD"
```

The offline UI smoke tests run the production analysis and worker handler via an in-memory test transport in Chromium. Real-origin worker loading, persistent reservation, Wasmer MIME configuration, and circuit ABI execution require a deployment smoke test using the actual binary. See [verification notes](docs/VALIDATION.md).

## Deploy to Wasmer

Copy the `web/public/` overlay into the existing static public directory, **preserving** the existing `observe.wasm`, Wasmer manifest, server configuration and unrelated assets. Archive the existing root argument before replacing `index.html`. Deploy with the repository's established Wasmer command/pipeline. Verify `/`, `/lab/`, the `.mjs` modules and `/observe.wasm` on the resulting origin before switching the public release.

[Detailed deployment instructions](docs/DEPLOYMENT.md) · [Interface and statistical design](docs/INTERFACE.md) · [Validation](docs/VALIDATION.md) · [Visual walkthrough and output analysis guide](docs/WALKTHROUGH.md)

The theme is a local Pass+-inspired implementation (light blue/white surfaces, dark navy type, blue controls, rounded cards). All visual tokens are in `web/public/lab/assets/theme.css`. Apply the canonical Pass+ font and CSS variables there if those original source assets are available. No proprietary fonts or circuit sources are included.

<!-- itpok-entropy-inventory:start -->
## Mathematical inventory and exact entropy controls

The original ITPoK mathematical inventory is now available in both the [research homepage](https://proof.eni6ma.net/) and the [observation lab](https://proof.eni6ma.net/lab/). Equation (7), as specified for this update, defines the canonical uniform credential prior:

$$H(K)=\log_2(50{,}050^{64})=999.1093\ \text{bits (rounded)}.$$

| Space | Bits | Meaning |
|---|---:|---|
| AES-128 | 128.0000 | Labeled comparison reference |
| AES-256 | 256.0000 | Labeled comparison reference |
| Response domain | 392.2741 | $64\log_2 70$; blind single-word guess exponent in the stated legacy experiment |
| Ideal masks, one event | 821.3239 | $134\log_2 70$; fresh event randomness |
| Credential, padding excluded | 999.0170 | $64\log_2 50{,}000$ |
| Credential, distinct ranks | 999.0511 | $\log_2((50{,}050)_{64})$, falling factorial |
| **Canonical credential** | **999.1093** | $64\log_2 50{,}050$; default |
| Private bijection | 332.4533 | $\log_2(70!)$ |
| Static $(K,d)$ | 1,331.5625 | Canonical plus permutation capacity |
| Static plus ideal event masks | 2,152.8865 | Static plus fresh-event capacity |

The values are calculated from the stated expressions, not sums of already rounded values. Joint-space capacities assume independent uniform factors. Space capacities are not equivalent security-strength estimates; only the credential entries are credential priors. The 799,084.77-bit catalog configuration capacity is a separate explanatory item, not a selectable root entropy. It excludes tape keys. The inventory is that of the original paper model, not a redefinition of either current or legacy public recorder profile.

All four credential-scale controls default to the canonical prior: homepage equivocation and unicity, laboratory unlimited observation, and the laboratory academy guessing exhibit. Select a named space, enter up to four decimal places, or use the precision range slider. The input accepts 0.0001–2,152.8865 bits. Named presets retain unrounded floating-point logarithmic calculations; a manually entered decimal is a separate custom assumption. The lab shows `999.1093 of 999.1093 bits` on initial load. The chart animates model changes without touching the public transcript.

The constant-loss comparison accepts $0\le D\le H$ for the selected prior. Choosing **Full selected prior in one record** sets $D=H$ exactly; choosing $D=0$ yields symbolic infinity under the independent model. A positive $D$ gives the illustrative estimate $U=H/D$ and, where numerically representable, the first whole-record crossing $\lceil U\rceil$. The canonical prior at one bit per record gives approximately 999.1093 records and a crossing at record 1,000. An invalid comparison is reported, not silently clamped or substituted. Positive values so small that a numeric quotient overflows are displayed using logarithmic scientific notation, not as symbolic infinity.

The probability of a uniform single guess is displayed using the decimal logarithm $-H\log_{10}2$, without directly computing a potentially underflowing double. The canonical model displays `1.7304 × 10^-301`; the largest combined space displays `8.2527 × 10^-649`. These are uniform-space calculations, not universal forgery probabilities or measurements of the actual enrolled root.

The animated inventory chart can show capacity in bits, decimal logarithm of cardinality, cardinality in scientific notation, uniform one-guess probability on a negative-log axis, or retained model entropy. Each row explains the selected space, including its assumptions. The one-bit exhibits and small candidate-grid demonstration retain their original scales.

Under the complete root-independent observation premise, the credential's conditional entropy equals its original entropy and no finite unicity point occurs. The finite public observation log and suite characterize observable statistics independently. This update does not change the public schema, nonce reservation, WASM recorder, empirical thresholds, registered sample counts, or verdict criteria. It does not establish the independence premise or active authentication soundness by statistical testing.
<!-- itpok-entropy-inventory:end -->
