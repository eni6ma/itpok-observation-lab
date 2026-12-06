# Validation and release notes

## Verified in the build environment

- JavaScript syntax checks for `app.js`, `core.mjs`, `worker.mjs` and `cli.mjs`.
- Independent Python and JavaScript agreement on the supplied 19-record legacy excerpt: 19 unique nonces, 1,216 witness residues, marginal entropy sum approximately 256.0221687537597 bits/record, maximum position chi-square approximately 95.21052631578952, maximum absolute lag-one Pearson approximately 0.6340283053975825, maximum registered absolute pair Pearson approximately 0.43517738145118084. The excerpt is too small for registered inference; these are descriptive calculations. The summed marginal entropy differs from pooled-symbol entropy because the estimators use different empirical distributions.
- All ten synthetic control modes executed in the JavaScript engine. In the 10,000-row current-profile full-injection joint-leak control, label–difference plug-in MI is approximately 0.999983 bits, while marginal and registered Pearson tests may remain inside their bands. One injected duplicate was rejected. This is synthetic evidence about test sensitivity only.
- Offline Chromium UI test with a test-only in-memory transport using the actual worker handler and real supplied archive. Tested actual-count transfer, billion-scale and arbitrary integer horizons, infinity, histogram selector, joint relationship chart, matrix, separate synthetic controls, unavailable-WASM error path, and mobile width (390 CSS pixels; no document overflow). No page JavaScript errors during this offline test.

## Not verified in the build environment

Direct HTTP navigation was blocked by the container browser policy; module-worker transport was also unavailable in that offline browser context. The offline test substitutes transport and fetch assets only. It does not certify Wasmer hosting, module-worker delivery, IndexedDB reservation, or actual circuit execution. The actual recorder WASM bytes were not present in this workspace. The existing binary and release manifest must be retained and exercised on the target origin. No private circuit source has been accessed, fabricated, or included. No GitHub push or Wasmer deployment has been made. The exact original Pass+ stylesheet and font assets were not accessible; the visible theme was reproduced through local tokens.

## Acceptance criteria before release

1. The actual `observe.wasm` loads with the expected exports, returns success statuses, appends valid LF-terminated records, advances line count and preserves earlier public bytes.
2. The actual module produces the chosen profile's public schema, starting at the documented fixed timestamp; a different start or profile must use an explicit adapter contract, not a guess. Validate the reserved range before accepting each batch. Test local persistent reservation with an interrupted run and multiple same-origin tabs. A global production verifier ledger is outside this overlay.
3. A downloadable archive matches the accepted records; the independent analyzer reproduces the browser's counts and signed statistics to numerical tolerance. At registered checkpoints compare original public-analyzer outputs for the same profile, while accounting for intentionally different handling of undefined Pearson and private extractor metrics.
4. An out-of-band test stays visible. No finite sample marks the theoretical root-independence premise as proven. No observed Pearson value is converted to root-information bits.
5. Synthetic controls never mutate the public log. Review expected-cell warnings and fixed/checkpoint versus exploratory results. Repeat controls with multiple seeds if making a statistical power claim.
6. Confirm desktop/mobile styling and keyboard navigation with the deployed assets and canonical brand tokens if available. Test downloads, pause at batch boundaries and exact timestamp rendering.
7. Inspect Git changes and deployment logs. Preserve the existing WASM/native binary and configuration. Keep private source out of the public directory.
