# Observation report

Date: 2026-12-06

The recorder wrote 100000 public proof tuples for one synthetic enrollment at `q=70` and `n=64`. Each tuple carries a challenge (`request`, `offsets`, `nonce`, `timestamp`), a response (`payload` and the witnesses, the released masked residues), and validation bit 1. The raw word, the mask, the credential, and the bijection were wiped inside the process and are absent from the log, the statistics file, and this tree.

The sample checks the distributional hypothesis behind Theorem 5 and the masked-word case of Theorem 4 on this declared log. It does not replace those proofs.

- Zenodo DOI: [10.5281/zenodo.24900852](https://doi.org/10.5281/zenodo.24900852)
- Figshare DOI: [10.6084/m9.figshare.35235277.v1](https://doi.org/10.6084/m9.figshare.35235277.v1)

## Producer and log

| Object | Value |
| --- | --- |
| Native binary | `bin/itpok-observe` |
| Binary sha256 | `fc285dd65fa08ba2bdb696327b84f62c1d4d8ff6f58097063a8381cb65c9d8fb` |
| WASM module | `wasm/observe.wasm` (same bytes as `web/public/observe.wasm`) |
| WASM sha256 | `3fc8308e6da272d8a0e37ae2079ac6b7a1f50791fdc4d8687189986e0af13797` |
| Shipped log | `logs/proof-100000.ndjson` |
| Line count | 100000 |
| Log sha256 | `b06c7af05aed841958f97e0cef7226d4a79f5e62f3b8b6f7989d7a1f954d410c` |
| Log size | 64270961 bytes |

Command:

```sh
./bin/itpok-observe --count 100000 --out logs/proof-100000.ndjson --stats logs/proof-100000.stats.json
```

## Frequency and correlation

The analyzer read only the public log. Per-position chi-square is scored against the uniform 70-bin alphabet. Lag-1 dependence and 32 position pairs drawn from seed `0x4954504F4B` are scored by absolute Pearson correlation. The Pearson threshold at this length is `8/sqrt(100000) ≈ 0.0253`. The chi-square null band is 160, above ordinary sampling of a chi-square with 69 degrees of freedom and below the shift produced by a one-percent single-bin bias at this length.

Detection scale of a 70-bin frequency check at 100000 lines: sqrt(70/100000) ≈ 0.026.

| Check | Observed | Null band | Result |
| --- | --- | --- | --- |
| Max per-position chi-square | 103.7226000000 | ≤ 160 | inside |
| Mean per-position chi-square | 67.0849718750 | mean of the reference law is 69 | inside |
| Max lag-1 absolute correlation | 0.0083978738 | ≤ 0.0252982213 | inside |
| Max pair absolute correlation | 0.0054375941 | ≤ 0.0252982213 | inside |
| Validation bit 1 | 100000 of 100000 | constant accept | inside |
| Schema, request hash, payload hash, timestamp | pass | public tuple rule | inside |
| Extractor whole-word hits | 0 | 0 under a fresh mask | inside |
| Mean per-position match rate | 0.0143059374 | 1/70 ≈ 0.0142857142, band 0.005 | inside |

`python3 grade.py logs/proof-100000.ndjson logs/proof-100000.stats.json` printed `GRADE PASS`. The analyzer and the recorder agreed on the chi-square and correlation figures within the grade tolerance.

## In-memory controls

The published log is the honest subject tape. Exposure tapes are not stored here, because those tapes would publish a root bit, a repeated coordinate, or a fiber index in place of the masked residue. `python3 -m unittest discover -s tests -v` ran 12 tests, all passing, including these controls:

| Control | Exposed field | Statistic that moved |
| --- | --- | --- |
| Cleartext constant word | the witness equals the word on every line | modal match rate 1 and whole-word hits equal the line count |
| Counterexample 5 | verdict equals the protected bit while the residue stays uniform | mutual information of the verdict above 0.9 bit; residue chi-square stays under 160 and residue mutual information stays under 0.05 bit |
| Counterexample 7 | one coordinate repeated | Pearson correlation 1; both margins stay under the chi-square threshold |
| Counterexample 3 | `z0 XOR z1` equals a fixed bit on a 2-symbol word | Pearson correlation −1; both margins stay under the 2-bin chi-square threshold |
| Fiber index | the published value is the fiber index under fresh offsets | the candidate rank set shrinks to the single enrolled rank |

## Classroom estimator

`tests/test_controls.py` draws 20000 independent lines at `q=4`, `n=2`, with a balanced binary label. Plug-in mutual information stayed under 0.05 bit. Nearest-centroid accuracy on the held-out half stayed within 0.02 of 1/2. That check is the finite-sample reading of a label-independent line. It is not a second 100000-line tape.

## Notebook

`notebooks/observation-lab.ipynb` was executed with `COUNT = 500`. The recorder, analyzer, and grader all completed. The gate is not applied below the page sizes, and `grade.py` printed `GRADE PASS` on the public tuple checks. The extractor match rate on that run was 0.0148437500, beside the null 0.0142857142.

## Wasmer

Deploy command, from `web/`:

```sh
wasmer deploy --non-interactive --publish-package
```

| Field | Value |
| --- | --- |
| Namespace | `soltrinox` |
| App | `itpok-observation-lab` |
| App id | `da_Ra7IetdUo9dN` |
| Version | `v1` |
| Version id | `dav_KgYIZtZu86ow` |
| Public URL | https://itpok-observation-lab.wasmer.app |
| Fetch | `HTTP/2 200` on `GET /` at 2026-12-06T19:28:31Z |
| Request id | `3589f68b-0914-4da5-97f6-6ac3ede1a521` |

The response `content-type` was `text/html; charset=utf-8`. The body is the observation page. The page states that it accepts 10000, 100000, and 200000, and the served HTML contains the public tuple fields, including validation bit 1.

## GitHub

Public repository: https://github.com/eni6ma/itpok-observation-lab

The committed proof set is the native binary, the WASM module, the 100000-line log, the frequency and correlation test, the notebook, this report, and the README. Circuit source, mint source, the raw word, the mask, the credential, the bijection, and `out/grader/` are not in the tree.
