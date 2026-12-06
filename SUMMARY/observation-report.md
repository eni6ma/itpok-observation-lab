# Observation report

Date: 2026-12-06

The recorder is a compiled Poisson-disk oracle. Each admitted line is one JSON object. The same process checks the row against the compiled disk at that line's microsecond timestamp and writes `validation.bit` 1, bound to `challenge.nonce`. The disk, the coordinates, the seed, the Horner accumulators, the raw word, and the mask are not fields of the log.

Zenodo DOI [10.5281/zenodo.24900852](https://doi.org/10.5281/zenodo.24900852). Figshare DOI [10.6084/m9.figshare.35235277.v1](https://doi.org/10.6084/m9.figshare.35235277.v1).

## Line

Top-level keys are exactly `challenge`, `response`, and `validation`.

- `challenge` keys are exactly `nonce`, `tau`, and `offsets`.
- `challenge.tau` is an integer microsecond. Replicated line `i` uses `tau0 + i` with public `tau0 = 1700000000000000`.
- `challenge.nonce` is `format(tau, "016x")`. The hex string occurs once.
- `offsets` and `witnesses` are each 64 integers in 0..69.
- `validation` is `{"bit": 1, "binds": "challenge.nonce"}`.

A second object, a pretty-printed object, a repeated nonce, or a field that names a disk coordinate, a seed, a raw word, or a mask fails the interpreter. `analyze.py` scores witnesses only on lines that have already passed that check. It does not reimplement the disk.

First line of `logs/proof-200.ndjson`:

```json
{"challenge":{"nonce":"00060a24181e4000","tau":1700000000000000,"offsets":[38,34,46,18,8,12,6,9,20,8,45,8,49,10,26,67,42,58,32,59,39,43,55,11,41,42,38,37,19,48,65,9,57,41,9,4,60,37,0,64,39,10,9,46,31,20,48,7,16,12,20,1,21,48,34,22,62,59,25,29,68,23,61,31]},"response":{"witnesses":[57,25,25,22,46,22,48,37,11,62,26,0,22,47,20,35,16,47,41,22,0,10,67,3,50,26,28,45,3,58,66,40,47,40,7,7,19,49,1,63,16,23,28,12,68,38,55,17,38,4,1,46,3,60,7,46,62,46,7,55,42,30,37,57]},"validation":{"bit":1,"binds":"challenge.nonce"}}
```

The next line uses tau `1700000000000001` and nonce `00060a24181e4001`.

## Replication

Public command:

```bash
./observe --tau0 1700000000000000 --count 200 --out /tmp/itpok-200.ndjson --stats /tmp/itpok-200.stats.json
python3 analyze.py /tmp/itpok-200.ndjson
node tests/wasm_sample.mjs wasm/observe.wasm 200
```

The Apple silicon binary, `node` on `wasm/observe.wasm`, and the Linux binary in a `linux/amd64` Alpine 3.20 container each wrote a 200-line log with SHA-256 `920066d9a577f5882c34ae5cead779adf71bc2993a558c507a4cb2eab64b94f2`. The three hashes match. `analyze.py` matches the module summary:

```text
lines 200
q 70
n 64
schema_ok 1
nonce_bound 1
validation_ones 200
max_position_chi_square 122.7000000000
mean_position_chi_square 68.2093750000
position_chi_square_threshold 160.0000000000
max_lag1_abs_r 0.1817253926
max_pair_abs_r 0.1567225431
pearson_threshold 0.5656854249
gate_applied 0
inside_null 0
```

At N = 200 the gate does not apply, so `inside_null` is 0. A separate 10000-line run, which is a gate count, reported max position chi-square 111.71, and `grade.py` printed `GRADE PASS` with `inside_null` 1. `python3 -m unittest discover -s tests -v` ran 13 tests, all passing. The notebook was executed at count 200. Its stored output shows the same log SHA-256 and the same analyzer summary.

The Linux container command was `docker run --platform linux/amd64 --rm -v bin/itpok-observe-linux-amd64:/observe:ro alpine:3.20 /observe --self-test`, which printed `self-test ok`, followed by `--tau0 1700000000000000 --count 200`. `file` reports the Linux binary as `ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), static-pie linked, stripped`.

## Artifacts

| Artifact | SHA-256 |
| --- | --- |
| `bin/itpok-observe-darwin-arm64` and `bin/itpok-observe` | `86f325b88cc9bb19127969afb950eefc1081216d2849e720e2fafab6d390df4e` |
| `bin/itpok-observe-linux-amd64` | `f083b958aac5209543c355eaf7911f9b28e80404e8ba281c5bcfb642aa3ba69e` |
| `wasm/observe.wasm` and `web/public/observe.wasm` | `d807eb0c7bb8fbecd5830dea021a965d2299799fe159baacf37f776a04e1db55` |
| `logs/proof-200.ndjson` | `920066d9a577f5882c34ae5cead779adf71bc2993a558c507a4cb2eab64b94f2` |

The module exports `reset`, `add`, `line_count`, `log_ptr`, `log_len`, `summary_ptr`, `summary_len`, and memory. `add(k)` appends `k` lines and stops at 200000.

## Browser pages

`/` carries the Rosario–Wang argument. The call to action reads Open the lab and links to `/lab/`.

`/lab/` keeps the PassPlus column and fetches `/observe.wasm`. Add proofs uses steps 100, 1000, and 10000. The transcript pane is monospace, `white-space: pre`, and `overflow-x: auto`. It shows the latest 200 one-line tuples. A line index jumps within the buffer. A nonce filters the buffer. The download writes the full buffer through `log_ptr` and `log_len`. The frequency card reads D0 and the correlation card reads D1 after each batch. The unicity rule prints U ≈ H(K)/(D0+D1) only when a term has left its null band. Otherwise the page states that this transcript supplies no positive denominator. The page copy states that the transcript is the observer's view and that the fold is not shown.

## Wasmer

Public URL: https://itpok-observation-lab.wasmer.app

Deploy command:

```bash
cd web && wasmer deploy --non-interactive --publish-package
```

Package `soltrinox/itpok-observation-lab@0.1.4`. On 2026-12-06 21:59:49 GMT, `GET /` returned HTTP/2 200 (request id `c7a2fb5f-4ad9-42e4-8ddc-fe8d9b8bf2a3`, edge version `dav_2OPIqtEuA5j6`) and `GET /lab/` returned HTTP/2 200 (request id `d7941c9d-a7df-4041-ae1f-8161617b8f67`, edge version `dav_2OPIqtEuA5j6`). The live `observe.wasm` SHA-256 is `d807eb0c7bb8fbecd5830dea021a965d2299799fe159baacf37f776a04e1db55`.

## Scope

The null-band result is a property of an accepted log under the pre-registered checks. It does not replace Theorem 4 or Theorem 5 of the model-substitution preprint.
