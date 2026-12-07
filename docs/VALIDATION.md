# Validation and release notes

## Verified in the build environment

- JavaScript syntax checks for `app.js`, `core.mjs`, `worker.mjs` and `cli.mjs`.
- Independent Python and JavaScript agreement on the supplied 19-record legacy excerpt: 19 unique nonces, 1,216 witness residues, marginal entropy sum approximately 256.0221687537597 bits/record, maximum position chi-square approximately 95.21052631578952, maximum absolute lag-one Pearson approximately 0.6340283053975825, maximum registered absolute pair Pearson approximately 0.43517738145118084. The excerpt is too small for registered inference; these are descriptive calculations. The summed marginal entropy differs from pooled-symbol entropy because the estimators use different empirical distributions.
- All ten synthetic control modes executed in the JavaScript engine. In the 10,000-row current-profile full-injection joint-leak control, label–difference plug-in MI is approximately 0.999983 bits, while marginal and registered Pearson tests may remain inside their bands. One injected duplicate was rejected. This is synthetic evidence about test sensitivity only.
- Offline Chromium UI test with a test-only in-memory transport using the actual worker handler and real supplied archive. Tested actual-count transfer, billion-scale and arbitrary integer horizons, infinity, histogram selector, joint relationship chart, matrix, separate synthetic controls, unavailable-WASM error path, and mobile width (390 CSS pixels; no document overflow). No page JavaScript errors during this offline test.

## Not verified in the build environment

Direct HTTP navigation was blocked by the container browser policy; module-worker transport was also unavailable in that offline browser context. The offline test substitutes transport and fetch assets only. It does not certify Wasmer hosting, module-worker delivery, IndexedDB reservation, or actual circuit execution. The actual recorder WASM bytes were not present in this workspace. The existing binary and release manifest must be retained and exercised on the target origin. No private circuit source has been accessed, fabricated, or included. No GitHub push or Wasmer deployment has been made. The exact original Pass+ stylesheet and font assets were not accessible; the visible theme was reproduced through local tokens.

## Motion overlay and public suite (local)

Run from the repository root after the guarded motion installer has been applied:

```bash
node --test tests/public-observer.test.mjs
node tests/motion-core.test.mjs
node tests/suite.test.mjs "$PWD"
python3 tests/browser_motion.py --repo "$PWD"
python3 tests/browser_suite.py --repo "$PWD"
```

Local expectations:

- `motion-core.test.mjs`: Shannon entropy endpoints and symmetry; ideal retention for finite N and the infinity limit; unicity for zero and positive redundancy; Bayesian prior invariance when the likelihood ratio is one; binary-channel mutual information; sensitivity bands; strictly ordered checkpoint validation.
- `suite.test.mjs`: deterministic synthetic current-profile null fixture at 10,000 → scoped BLOCKED; biased fixture at 10,000 → OUT OF BAND even with undefined lag; 19 rows → INCONCLUSIVE; mismatched original snapshot → error; failed prefix and empty input rejected; actual monotonic counters; synthetic joint-leak complete recovery.
- `browser_motion.py`: offline Chromium coverage of the six educational exhibits, controls and play/pause, mobile width; three replay plots, checkpoint stepping/speed, missing values, failed-prefix warning, empty history, no page JavaScript errors.
- `browser_suite.py`: offline Chromium with the actual public worker handler and analyzer via test-only transport; tab and unified views; legacy and current suite counts; exact scan counts; source change resets verdict; synthetic recovery red card separate from real-data outcome; missing WASM produces visible STOPPED; mobile width; no page JavaScript errors.

All generated example datasets are TEST-ONLY. The application must not substitute them for a recorder. Preview images are teaching examples and test fixtures, not production results.

Staging notes (do not invent production results here): after local PASS, confirm `.mjs` MIME type, `/` and `/lab/` static paths, CSP, archive suite against the independent Python analyzer, synthetic HACKED isolation, and Wasmer configuration on a reviewed staging origin before any deploy.

## Acceptance criteria before release

1. The actual `observe.wasm` loads with the expected exports, returns success statuses, appends valid LF-terminated records, advances line count and preserves earlier public bytes.
2. The actual module produces the chosen profile's public schema, starting at the documented fixed timestamp; a different start or profile must use an explicit adapter contract, not a guess. Validate the reserved range before accepting each batch. Test local persistent reservation with an interrupted run and multiple same-origin tabs. A global production verifier ledger is outside this overlay.
3. A downloadable archive matches the accepted records; the independent analyzer reproduces the browser's counts and signed statistics to numerical tolerance. At registered checkpoints compare original public-analyzer outputs for the same profile, while accounting for intentionally different handling of undefined Pearson and private extractor metrics.
4. An out-of-band test stays visible. No finite sample marks the theoretical root-independence premise as proven. No observed Pearson value is converted to root-information bits.
5. Synthetic controls never mutate the public log. Review expected-cell warnings and fixed/checkpoint versus exploratory results. Repeat controls with multiple seeds if making a statistical power claim.
6. Confirm desktop/mobile styling and keyboard navigation with the deployed assets and canonical brand tokens if available. Test downloads, pause at batch boundaries and exact timestamp rendering.
7. Inspect Git changes and deployment logs. Preserve the existing WASM/native binary and configuration. Keep private source out of the public directory.
8. Motion/suite local Node and Playwright checks listed above pass against this checkout before staging review.

## Entropy precision and mathematical inventory update (local)

Run from the repository root after applying the entropy overlay (`itpok-entropy-update`) and preserving the lab-only **Withheld pad** card:

```bash
node --test tests/*.test.mjs
node tests/motion-core.test.mjs
node tests/suite.test.mjs "$PWD"
python3 tests/browser_motion.py --repo "$PWD"
python3 tests/browser_suite.py --repo "$PWD"
```

Local expectations:

- `entropy-presets.test.mjs`: all 10 calculated inventory entries (including canonical `999.1093` bits = `64 * Math.log2(50050)` and `2,152.8865` max), real `remaining`/`unicity` across finite and infinite horizons, log-space uniform-guess formatting without double underflow (`10^-301`, `10^-401`, `10^-649`), strict `0 <= D <= H` redundancy parsing, and finite scientific-notation display for extreme positive-loss quotients.
- `browser_motion.py`: homepage `[data-entropy-hero]` metrics, 8-paragraph `#opening-argument`, 10-bar `#entropy-inventory` with equal track widths, exhibits 01 and 05 precision controls defaulting to `999.1093` bits, invalid custom input preservation, mobile width, and checkpoint replay without page JS errors.
- `browser_suite.py`: lab canonical `999.1093 of 999.1093 bits` initial state, `1,000` first whole-record crossing at 1 bit/record, dynamic `full`/custom loss cap rejection when switching to a smaller prior, academy guessing (`1.7304 × 10^-301` and `8.2527 × 10^-649`), preserved `Withheld pad` section, 231 legacy / 231 current (`64 × 70` over 50,050 UTF-8) suite checks, synthetic `HACKED` isolation, missing-WASM `STOPPED`, and mobile width without page JS errors.

## Unified 50,050 UTF-8 (64 × 70) Poisson–ETP–Horner rebuild (local)

- Rebuilt native macOS (`bin/itpok-observe`, `bin/itpok-observe-darwin-arm64`), Linux x86-64 (`bin/itpok-observe-linux-amd64`), and `wasm/observe.wasm` / `web/public/observe.wasm` (`d8444c8a...`) with:
  - Deterministic 64-bit RNG indexing in Bridson sampling (`poisson.rs`), `d_min = 0.05` (`disk_len = 256`).
  - Exact 256-bit modular Horner reduction (`mod_u128_horner` / `mod_u128_horner_enhanced`) and SHA-512 domain separation (`derive_horner_domain`), eliminating the prior `limb[0]` `+1/+13/+43` linear correlation.
  - ETP artifact verification (`etp::issue_artifact` + `etp::verify_artifact`) plus 50,050-entry 4-track UTF-8 fiber projection (`TRACK_N = [1400, 8400, 39900, 350]`, `64 × 70`) and rejection-sampled masks (`b < 210`).
- `analyze.py` and `grade.py` on `logs/proof-100000.ndjson` (`horner`): `GRADE PASS`, `inside_null 1`, `max_position_chi_square 101.8242` (`≤ 160`), `max_lag1_abs_r 0.0073640678`, `max_pair_abs_r 0.0091077314` (`≤ 0.0252982213`).
- `python3 -m unittest discover -s tests -v`: 13/13 passed (including 10,000-line `GRADE PASS` gate and 200-line WASM self-test/preview).
- Live local HTTP Playwright run generating `10,000` proofs from `web/public/observe.wasm`: **`BLOCKED` (`231 / 231` checks)**.
