# Unified 50,050 UTF-8 (64 × 70) Poisson–ETP–Horner rebuild — 2026-12-06

## Root causes resolved

1. **Horner domain-separator linear shift (`horner_test.rs`)**: `SEP_Q/R/S` previously differed only in `limb[0]` (`1`, `13`, `43`), preserving a linear shift modulo `enhanced_tau` and producing a `-0.34` offset correlation and `-0.088` (native) / `+0.33` (WASM) witness correlation on `(0, 1)`. Replaced with SHA-512 domain-separated 512-bit words (`derive_horner_domain`) and exact overflow-free 256-bit Horner reduction (`mul_add_2p64_mod`), eliminating `wrapping_mul(1 << 64)` truncation.
2. **Poisson disk saturation and RNG divergence (`poisson.rs`, `circuit.rs`)**: Changed `d_min = 0.25` (`disk_len = 13`) to `d_min = 0.05` (`disk_len = 256`) and replaced `rr.gen::<usize>()` (`64`-bit native vs `32`-bit `wasm32`) with `rr.next_u64() as usize`.
3. **50,050 UTF-8 catalog & ETP verification (`circuit.rs`, `stats.rs`)**: Unified `ITPOK-POISSON-ETP-HORNER-V1` onto the `64 × 70` 4-track 50,050 UTF-8 fiber projection (`TRACK_N = [1400, 8400, 39900, 350]`), verified `etp::verify_artifact` on every line, and used rejection-sampled `residue70` masks (`b < 210`).

## Rebuilt artifacts (SHA-256)

| Artifact | SHA-256 |
|---|---|
| `bin/itpok-observe`, `bin/itpok-observe-darwin-arm64` | `b3a6ac3aa779881cbf55713a42e2b134a3197b7e609c69dd4922b69e91028433` |
| `bin/itpok-observe-linux-amd64` | `27022b7699303dbd58a11e2b62f30cea3b83e63a5090c2cc19fd7ec5a94ba31a` |
| `wasm/observe.wasm`, `web/public/observe.wasm` | `d8444c8a86e569401502b4d7b07487e91e1fde3e1f32c61e9c3afafc952fb3d1` |
| `logs/proof-100000.ndjson` | `784a2f168b3d3c85602c85adf0261c9a7c92600eba99b584130c68aa11a34be83` |
| `logs/proof-100000.stats.json` | `340deae479a6edefb88d7f813e3cbc263a35d0d9285f73567d35e015bce44e13` |

## Verification

- `./bin/itpok-observe --self-test`: `disk_len 256`, `[PASS]` on `horner-rotation`, `etp-verify`, `wrong-tau`.
- `python3 analyze.py logs/proof-100000.ndjson` & `grade.py`: `GRADE PASS`, `inside_null 1`, `max_position_chi_square 101.8242`, `max_lag1_abs_r 0.0073640678`, `max_pair_abs_r 0.0091077314`.
- `python3 -m unittest discover -s tests -v`: 13/13 passed (including 10K `GRADE PASS` and WASM 200-row self-test).
- `node --test tests/*.test.mjs`: 12/12 passed.
- `node tests/suite.test.mjs "$PWD"`: PASS (`231` checks `blocked`).
- `browser_motion.py`, `browser_suite.py`, and live HTTP Chromium 10K WASM run: PASS (`BLOCKED`, `231 / 231`).
