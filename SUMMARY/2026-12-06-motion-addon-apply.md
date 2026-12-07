# Motion addon apply — 2026-12-06

## Scope

Apply `itpok-motion-addon` into `itpok-observation-lab` with the guarded installer only. Preserve lab-only withheld-pad content. Merge documentation, import tests, validate locally. No commit, push, or Wasmer deploy.

## Installer

```sh
python3 /Users/rosario/work/itpok-motion-addon/apply_motion.py --repo /Users/rosario/work/itpok-observation-lab --check
python3 /Users/rosario/work/itpok-motion-addon/apply_motion.py --repo /Users/rosario/work/itpok-observation-lab
```

`--check` and apply both reported the same 11 paths. Preflight passed before write.

### Modified (anchor inserts)

- `web/public/index.html` — `motion.css` / `motion.mjs`; `#shannon-motion`
- `web/public/lab/index.html` — suite/motion CSS+JS; `#test-console`; `#public-motion`; `#synthetic-verdict`; nav link
- `web/public/lab/app.js` — public SVG animation, suite coordinator, checkpoint bridge, HACKED UI
- `web/public/lab/worker.mjs` — `runPublicSuite` / `full-check`
- `web/public/lab/core.mjs` — synthetic `labelRecovery` bookkeeping

### Added (verbatim; SHA-256 match SOURCE-MANIFEST.json `updated_sha256`)

| Path | SHA-256 |
|---|---|
| `web/public/lab/assets/motion-core.mjs` | `eb8a5457f74bc724f9150848236d94c80509598862fbd6ca3ac11f780a6d29c0` |
| `web/public/lab/assets/motion.mjs` | `0cf824d131ef44b6a28786e5c7af24bbeea013fa79feb4fd721fb3f22f13700e` |
| `web/public/lab/assets/motion.css` | `f4d276ad5fedaab6f731a987dedb299bc094cec17a12a03e603803a6b88aab25` |
| `web/public/lab/assets/suite-core.mjs` | `02134c6b2419a4ce176d2cea852dbeeff713b421b677a1c0f844e3d262136d23` |
| `web/public/lab/assets/suite.mjs` | `a1fd2f9b4b4f80349279bd169a17fdfa712949bf70639bce7d5659b7d297b2ee` |
| `web/public/lab/assets/suite.css` | `b1790b919b8adda519420b5b0c7ff7a5c7890cf2cb521b9121c3b8e8195ffdec` |

### Preserved

- Withheld-pad card remains in `web/public/lab/index.html` (section text under "Withheld pad").
- Untouched by this apply: `observe.wasm`, `theme.css`, NDJSON archive, Wasmer configs, private/oracle sources.

## Documentation and tests

- Merged `README-ADDENDUM.md` into `README.md` as **Animated exhibits and public test suite**; citations, profiles, checksums, and withheld-pad section retained.
- Copied into `tests/`: `motion-core.test.mjs`, `suite.test.mjs`, `browser_motion.py`, `browser_suite.py`.
- Extended `docs/VALIDATION.md` with local motion/suite commands and staging notes (no invented production results).

## Validation results

| Check | Result | Evidence |
|---|---|---|
| `node --test tests/public-observer.test.mjs` | PASS 5/5 | TAP: tests 5, fail 0 |
| `node tests/motion-core.test.mjs` | PASS | `PASS: entropy, ideal-model invariance, ...` |
| `node tests/suite.test.mjs "$PWD"` | PASS | `PASS: registered null, observed departure, ...` |
| `python3 tests/browser_motion.py --repo "$PWD"` | PASS | six exhibits; replay; no JS errors (`CHROMIUM_PATH` = Playwright Chromium for Testing) |
| `python3 tests/browser_suite.py --repo "$PWD"` | PASS | 231 legacy / 19 registered checks; HACKED synthetic isolation; STOPPED on missing WASM |
| Local HTTP smoke (`python3 -m http.server` on `web/public`) | PASS | `/` 200 with `shannon-motion`; `/lab/` 200 with `test-console`, `public-motion`, `Withheld pad`; assets and `observe.wasm` 200 |

Installer/anchor fallout fixes: none required.

## Out of scope (not done)

- Git commit / push
- Wasmer deploy
- Nonce-ledger resets
- Edits to `observe.wasm`, `theme.css`, NDJSON, Wasmer configs, private/oracle sources

## Human checkpoint

Review `git diff`, then approve commit and/or staging deploy separately.
