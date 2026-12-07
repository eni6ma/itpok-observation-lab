# Live lab browser check

Date: 2026-12-06. URL: https://itpok-observation-lab.wasmer.app/lab/

The published page runs the recorder in the browser. No code change, commit, or Wasmer publish was made.

## What was clicked

1. Schema set to Current · 30 / 30 / 12.
2. Batch size set to 100.
3. Start recorder.
4. Add proofs.

## What the page showed

- Status: `Recorder ready. Each requested range must be reserved before add.` then `Batch accepted: 100 public records.`
- Diagnostics: exports `memory`, `__getrandom_custom`, `add`, `line_count`, `log_len`, `log_ptr`, `reset`, `summary_len`, `summary_ptr`. Imports: none.
- Transcript: 100 lines. Each line is one compact JSON object. Line 0 begins `{"challenge":{"nonce":"00060a24181e4000","tau":"1700000000000000","offsets":[2,14,8],"response":{"witnesses":[7,5,8]...`
- Frequency: max χ² 42.8, mean 27.8, reference band 90. Position 0 χ² 33.8. Chip: Sparse expected bins.
- Correlation: max lag |r| 0.1360135, max pair |r| 0.2118938, band 0.8. Chip: Within reference band.
- Unicity calculator: independent model `D = 0` displayed as ∞. Hypothetical comparison `D = 0.000001` bits/record displayed as `256,000,000 records`. The section states that the public histogram deficit and Pearson coefficients do not identify the denominator for root recovery.
- The status string `The recorder module did not export the transcript buffer.` was absent. `log_ptr` and `log_len` were present.
- Download NDJSON became enabled after the batch.

## Where execution happened

`web/public/lab/worker.mjs` on the origin matches the local file (SHA-256 `20fe0da8550cdfab03b36d5c94ce2609afa20bf9b843ea3371f434832361f3aa`). That worker fetches `../observe.wasm` and calls `WebAssembly.instantiate`. The document resource list for the page contained `theme.css`, `app.js`, `core.mjs`, and `worker.mjs`. Worker subresource timing does not appear on the document timeline; the export list appears only after that fetch and instantiate succeed. POST to `/lab/` and POST to `/observe.wasm` returned HTTP 405.

## HTTP after the check

GET `/lab/` HTTP 200. Request `8f039827-d587-4ddd-b52f-438af2633d77`. Edge `dav_RLmILtmu6add`. Last-modified `Sun, 06 Dec 2026 23:12:15 GMT`.

GET `/observe.wasm` HTTP 200, `application/wasm`, 255578 bytes. Request `243519d0-154e-4f28-99d1-745c6617e527`.
