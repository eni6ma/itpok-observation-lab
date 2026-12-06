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
| `wasm/observe.wasm` | `3ed9ac36acc4c248bd63a6175b0d83bc950154ec98c612112dc32dae4644b65f` |
| `logs/proof-100000.ndjson` | `d301d60d1b1c080483236b62b93e5b2e0305a2b42d42ce40b7e5e0ef5979f59e` |

The native binary is the macOS arm64 executable that wrote the log through `--count 100000`. The WASM module is the recorder served to the browser. A fetch of `https://itpok-observation-lab.wasmer.app/observe.wasm` returned the same WASM SHA-256.

## Wasmer

Public URL: https://itpok-observation-lab.wasmer.app

HTTP status of a fetch of that URL: 200.

App id: `da_Ra7IetdUo9dN`. Active version: `v2` (`dav_Ra7Iet1uNLVz`). Package: `soltrinox/itpok-observation-lab@0.1.1`.

The page accepts 10000, 100000, and 200000. It runs the WASM recorder and displays the line count, the frequency and correlation statistics, and one sample tuple.

Deploy command and result:

```text
cd web && wasmer deploy --non-interactive --publish-package
Deploying app itpok-observation-lab (soltrinox) to Wasmer Edge...
App itpok-observation-lab (soltrinox) deployed successfully.
Live: https://itpok-observation-lab.wasmer.app
Deployment complete
```

## GitHub

`eni6ma/itpok-observation-lab` already existed as a public repository. This proof set is published at https://github.com/eni6ma/itpok-observation-proof.

## Notebook

`notebooks/observation-lab.ipynb` was executed with `COUNT = 400`. The stored output shows the recorder summary, the analyzer summary, and one slim tuple whose validation bit is bound to the challenge nonce.

## Scope

The null-band result is a property of this log under the pre-registered checks. It is the finite-sample reading of a fresh uniform mask and a constant pass bit. It is not a proof of Theorem 4 or Theorem 5.
