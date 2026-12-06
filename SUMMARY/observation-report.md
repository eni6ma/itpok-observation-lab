# Observation report

Date: 2026-12-06

The recorder wrote 100000 public proof tuples from one synthetic enrollment. The enrollment, the bijection, the raw word, and the mask remain inside the recorder process and do not appear in the log. Every shipped line is a pass. The frequency and correlation checks read that log. The sample tests the distributional hypothesis behind Theorem 5 and the masked-word case of Theorem 4 in the model-substitution preprint. It does not replace those proofs.

Zenodo DOI [10.5281/zenodo.24900852](https://doi.org/10.5281/zenodo.24900852). Figshare DOI [10.6084/m9.figshare.35235277.v1](https://doi.org/10.6084/m9.figshare.35235277.v1).

## Line

One JSON object per transaction:

- `challenge` carries `nonce` and `offsets`. The nonce occurs once.
- `response.witnesses` carries the released masked residues, n = 64 values in 0..69.
- `validation` is `{"bit": 1, "binds": "challenge.nonce"}`. The pass bit answers the nonce named in the challenge.

First line of `logs/proof-100000.ndjson`:

```json
{"challenge":{"nonce":"1ff9dedbe6041e73","offsets":[3,17,33,69,62,56,8,59,61,31,25,43,12,8,69,2,49,44,49,20,17,6,11,26,45,56,17,44,51,27,49,61,33,61,52,26,59,66,40,63,19,61,66,11,0,40,5,56,63,53,44,36,23,18,18,62,52,8,13,49,0,50,38,13]},"response":{"witnesses":[24,66,22,26,62,17,28,2,22,58,15,47,38,27,58,20,22,10,7,52,24,66,56,12,65,39,40,2,3,50,1,40,22,19,52,36,65,55,63,69,60,8,29,27,45,0,6,34,23,61,56,18,21,33,38,40,45,3,28,48,12,50,37,24]},"validation":{"bit":1,"binds":"challenge.nonce"}}
```

## Detection boundary

On the reference profile, q = 70 and the log length is 100000. A 70-bin frequency check at this length resolves symbol bias on the order of sqrt(70/100000) ≈ 0.026. The pre-registered position chi-square band is 160. The pre-registered Pearson band for lag-1 and for the 32 position pairs drawn from seed `0x4954504F4B` is 8/sqrt(N). At N = 100000 that threshold is 0.0252982213. The modal-residue match rate under a fresh uniform mask has expectation 1/q = 0.0142857142.

## Statistics

Recorder aggregates in `logs/proof-100000.stats.json`:

| Check | Value |
| --- | --- |
| lines | 100000 |
| max position chi-square | 103.7225999999 |
| mean position chi-square | 67.0849718749 |
| max lag-1 absolute correlation | 0.0083978738 |
| max pair absolute correlation | 0.005437594 |
| extractor whole-word hits | 0 |
| extractor mean per-position match | 0.0143059374 |
| inside null band | 1 |

The independent Python reading of the same log reports max position chi-square 103.7226000000, max lag-1 absolute correlation 0.0083978738, and max pair absolute correlation 0.0054375941, with `schema_ok` 1, `nonce_bound` 1, and `validation_ones` 100000. `grade.py` accepts the pair of readings. The position chi-square sits below 160, both correlations sit below the Pearson threshold, the whole-word hit count is 0, and the match rate sits at 1/q.

## Artifacts

| Artifact | SHA-256 |
| --- | --- |
| `bin/itpok-observe` | `7381bfb9d89ee399996e24b493a198182dcf974683d749d8fa6fc11b6ac6c3ce` |
| `wasm/observe.wasm` | `0a5868d637c9348ac131764861184966e75fe6cdad13fac89d6f8ac4762b41b4` |
| `logs/proof-100000.ndjson` | `d301d60d1b1c080483236b62b93e5b2e0305a2b42d42ce40b7e5e0ef5979f59e` |

The native binary is the macOS arm64 executable that wrote the shipped log through `--count 100000`. The WASM module is the recorder the page instantiates. `run(count)` writes one JSON object per line, and `log_ptr` together with `log_len` expose that buffer. The shipped log is the native recorder's 100000-line file. The module transcript is the buffer from a separate run of that same public tuple schema.

## Browser pages

The site has two routes. `/` carries the Rosario–Wang argument in one centered column. The first screen states the title, the December 6, 2026 line, and the central thesis. The call to action reads Open the lab and links to `/lab/`. Sections 1–13, the conclusion, and the source list are disclosure panels. Equations are HTML in the page. The home page omits the sealed-envelope sentence from section 2 and the four-position clock sentence from section 5. The probability tables remain. The fetch of `/` on 2026-12-06 20:46:38 GMT contained neither `envelope` nor `clock`.

`/lab/` keeps the recorder. Mechanisms and definitions are disclosure panels, open on the first visit and closed after a run. Tabs divide the instrument into Transcript, Frequency, Correlation, and Unicity. The transcript pane is monospace, `white-space: pre`, and `overflow-x: auto`. It shows the first 200 lines, each with a zero-based index. The line-index field jumps to an index. The nonce field filters the buffer. The legend names nonce, offsets, witnesses, and the pass bit. The download writes the module buffer, through `log_ptr` and `log_len`, to `proof-<count>.ndjson`. The module fetch is `/observe.wasm`.

Mechanisms. On each transaction the module applies a fresh mask and forms z_t = (y_t + m_t) mod 70. The published tuple carries the nonce, the offsets, the witnesses, and the pass bit bound to that nonce. The raw word and the mask stay inside the module.

Definitions. The profile is q = 70 and n = 64. The frequency check is a per-position chi-square on 70 bins, with expectation 69 and band 160. The correlation check is lag-1 Pearson and the 32 pairs from seed `0x4954504F4B`, read against 8/sqrt(N). Unicity distance has the form U ≈ H(K)/D. Theorem 5 states I(X; L_N) = 0 and H(X | L_N) = H(X) under a root-independent kernel. The detection scale is sqrt(70/N).

Results. The frequency card reads the max and mean position chi-square against band 160 and expectation 69, the modal match rate against 1/70, and the whole-word hits. The correlation card reads the max lag-1 and max pair absolute Pearson against 8/sqrt(N). The figures come from the module summary for the run just completed.

Unicity. D_0 = log2(70) − Ĥ(Z_t) is the reading of the frequency card. D_1 is dependence across positions and successive lines, which is the reading of the correlation card. The pass bit is constant and bound to the nonce, so the bit adds no root bit. With both terms at the null, U ≈ H(K)/(D_0+D_1) has no positive denominator from this log. The card prints the six figures from the run beside those two terms. Inside the detection scale, this transcript does not feed the unicity formula a redundancy, and the sample does not replace Theorem 4 or Theorem 5.

The module run at 10000 lines, read back by `analyze.py`, agreed on max position chi-square 87.9380000000, mean position chi-square 67.7775625000, max lag-1 absolute correlation 0.0217749474, and max pair absolute correlation 0.0172751362. That reading had `schema_ok` 1, `nonce_bound` 1, `validation_ones` 10000, and `inside_null` 1. The module summary at 100000 lines reported max position chi-square 108.3132000000, mean position chi-square 71.9428625000, max lag-1 absolute correlation 0.0088981537, max pair absolute correlation 0.0093079424, modal match rate 0.0142514063 against null rate 0.0142857143, whole-word hits 0, and `inside_null` 1. The module run at 200000 lines reported 99343020 log bytes, max position chi-square 98.4482000000, max lag-1 absolute correlation 0.0059423787, max pair absolute correlation 0.0045436819, whole-word hits 0, and `inside_null` 1, inside a 153747456-byte memory.

`node tests/wasm_sample.mjs wasm/observe.wasm 200` printed `PASS line_count 200`, `PASS one-line-json`, `PASS nonce-binding`, and `PASS preview 200`. `python3 -m unittest discover -s tests -v` ran 12 tests, all passing.

## Wasmer

Public URL: https://itpok-observation-lab.wasmer.app

HTTP status of `/` on 2026-12-06 20:46:38 GMT: HTTP/2 200, request id `7efaa779-3c0c-4e35-a68b-21939e89abd3`, edge version `dav_K1EIZtBuDPWM`. HTTP status of `/lab/` at the same time: HTTP/2 200, request id `9962871a-e9df-4a63-9561-d588446f454e`, edge version `dav_K1EIZtBuDPWM`. The same fetch of `observe.wasm` returned SHA-256 `0a5868d637c9348ac131764861184966e75fe6cdad13fac89d6f8ac4762b41b4`. The fetch of `/rosario-wang-public-white-paper.pdf` returned HTTP 200.

App id: `da_Ra7IetdUo9dN`. Active version: `v4` (`dav_K1EIZtBuDPWM`). Package: `soltrinox/itpok-observation-lab@0.1.3`.

`/` carries the argument. The call to action reads Open the lab and links to `/lab/`. `/lab/` accepts 10000, 100000, and 200000. It runs the WASM recorder. Tabs list Transcript, Frequency, Correlation, and Unicity. The transcript pane shows the first 200 one-line tuples from the module buffer, and the download saves the full buffer.

Deploy command and result:

```text
cd web && wasmer deploy --non-interactive --publish-package
Deploying app itpok-observation-lab (soltrinox) to Wasmer Edge...
App itpok-observation-lab (soltrinox) deployed successfully.
Live: https://itpok-observation-lab.wasmer.app
Deployment complete
```

`wasmer app version list` shows v4 created 2026-12-06T20:46:28.744154Z with id `dav_K1EIZtBuDPWM`.

## GitHub

`eni6ma/itpok-observation-lab` already existed as a public repository. This proof set is published at https://github.com/eni6ma/itpok-observation-proof.

## Notebook

`notebooks/observation-lab.ipynb` was executed with `COUNT = 400`. The stored output shows the recorder summary, the analyzer summary, and one slim tuple whose validation bit is bound to the challenge nonce.

## Scope

The null-band result is a property of this log under the pre-registered checks. It is the finite-sample reading of a fresh uniform mask and a constant pass bit. It is not a proof of Theorem 4 or Theorem 5.
