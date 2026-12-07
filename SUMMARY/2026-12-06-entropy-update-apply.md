# Entropy precision and mathematical inventory update — 2026-12-06

## Scope

Apply `itpok-entropy-update` into `itpok-observation-lab` with strict SHA-256 verification and an exact 3-way merge of `web/public/lab/index.html` preserving the lab-only **Withheld pad** card. Retain `observe.wasm`, historical logs, native binaries, and pre-existing untracked files untouched. Bump `web/wasmer.toml` to `0.1.9` for Wasmer Edge publishing.

## Applied and merged files

### Added (`SOURCE-MANIFEST.json` `updated_sha256` verified)

| Path | SHA-256 |
|---|---|
| `web/public/lab/assets/entropy-presets.mjs` | `577d5cd100f239073662fcaeba1bdfd807e6946891d2324cba66627342828bea` |
| `web/public/lab/assets/math-format.mjs` | `82dfed8dfea3c63f4f558fdf9da783eaa7202244f9076802f6527b3c5130aa1e` |
| `web/public/lab/assets/entropy-ui.mjs` | `e16b41d500e42d8189482746be8e00105dea5bd143cdfbf1de5f179d06b96e74` |
| `web/public/lab/assets/entropy.css` | `fb126b6dcbfc1d5ec5833bf12830f5fe74ccf095d41f928b76b80f9448da866c` |
| `tests/entropy-presets.test.mjs` | `9c717deb77babe0e7fe8556ca98eb28abfa5b837dd8b4c933c83e2169c423377` |
| `tests/entropy_browser_bundle.py` | `dbd96a312a9d1e80bffc2b631d54afec278f47c6ab42c413f844d207ea053067` |

### Modified

- `web/public/index.html` — verified `99014a6d65615b1d27d30efee5dcdbaf55e497d81610d14f878c77f7942e4f5d` (`entropy.css`, `[data-entropy-hero]`, 8-paragraph `#opening-argument`, `#entropy-inventory`).
- `web/public/lab/index.html` — exact 3-way merge matching updated `51d41931f2d8a0173809d6004fae4962cae24d38461eb3999be348398e11a36a` outside the preserved `Withheld pad` card inside `#academy`.
- `web/public/lab/app.js` — verified `67abf8661f457c5a287e703cbfad6edb8bc7c693dd320ce6e7bdb49cdef6eee2d`.
- `web/public/lab/assets/motion.mjs` — verified `0cb572a909cc0a364864c03cc5f1d5adedfdf972c75bbe8dd47ecf1a54b09958`.
- `tests/motion-core.test.mjs`, `tests/browser_motion.py`, `tests/browser_suite.py` — verified against `SOURCE-MANIFEST.json`.
- `README.md` — appended marked `<!-- itpok-entropy-inventory:start/end -->` section from `README-ADDENDUM.md`, retaining all existing sections.
- `docs/VALIDATION.md` — added local entropy-update verification criteria.
- `web/wasmer.toml` — bumped version `0.1.8` → `0.1.9`.

### Preserved untouched

- `wasm/observe.wasm` and `web/public/observe.wasm` (`f461c61a36b9ce76123bb49bc4850f39fcb8d8a0b4b2a4775384562f07736281`).
- `Withheld pad` card in `web/public/lab/index.html` and `## Withheld pad` in `README.md`.
- Pre-existing untracked documents and earlier `SUMMARY/` files.

## Verification results

| Check | Result |
|---|---|
| `node --check` (`app.js`, `entropy-presets.mjs`, `math-format.mjs`, `entropy-ui.mjs`, `motion.mjs`) | PASS |
| `node --test tests/*.test.mjs` | PASS (12/12 test groups) |
| `node tests/motion-core.test.mjs` & `node tests/suite.test.mjs "$PWD"` | PASS |
| `python3 tools/analyze_public.py web/public/lab/data/supplied-excerpt.ndjson --profile legacy` | PASS (`schema_ok: true`, `N: 19`) |
| `python3 -m unittest discover -s tests -v` | PASS (13/13) |
| `python3 tests/browser_motion.py --repo "$PWD"` | PASS (no JS errors) |
| `python3 tests/browser_suite.py --repo "$PWD"` | PASS (no JS errors) |
| Local HTTP + Playwright worker/WASM export probe | PASS (200 on all assets, `log_ptr`/`log_len` exported, no page JS errors) |
| `cmp wasm/observe.wasm web/public/observe.wasm` | PASS (byte-identical) |
