# ITPOK observation lab

The recorder is a black-box oracle. One Poisson disk is compiled into the WebAssembly module and both native binaries. Each line folds the selected disk point by a distinct microsecond timestamp, checks that row against the same disk at that timestamp, and writes one public tuple. The disk, the coordinates, the seed, the Horner accumulators, the raw word, and the mask stay inside the binary. They are not command flags, and `--self-test` does not print them.

The published file is one JSON object per line, with no extra whitespace. The interpreter accepts a line only when the object matches the schema below. Frequency and correlation then score the witness residues of the accepted lines.

Zenodo record [10.5281/zenodo.24900852](https://doi.org/10.5281/zenodo.24900852). Figshare version [10.6084/m9.figshare.35235277.v1](https://doi.org/10.6084/m9.figshare.35235277.v1).

Public white paper (Post-AI / Post-Quantum Authentication): Zenodo [10.5281/zenodo.24906268](https://doi.org/10.5281/zenodo.24906268), Figshare [10.6084/m9.figshare.35235634.v1](https://doi.org/10.6084/m9.figshare.35235634.v1). PDF MD5 `457417ce7845ddfe2a9155434c99cdcf`.

## Line

Top-level keys are exactly `challenge`, `response`, and `validation`.

- `challenge` keys are exactly `nonce`, `tau`, and `offsets`.
- `response` keys are exactly `witnesses`.
- `validation` keys are exactly `bit` and `binds`.
- `challenge.tau` is an integer microsecond. On a replicated run, line `i` has `tau0 + i`.
- `challenge.nonce` is `format(tau, "016x")`: sixteen lowercase hexadecimal digits. That hex string occurs once in the line.
- `challenge.offsets` is 64 integers, each in 0..69. Each offset is the Horner residue of the selected disk point at that tau, reduced into 0..69.
- `response.witnesses` is 64 integers, each in 0..69.
- `validation.bit` is 1.
- `validation.binds` is the string `challenge.nonce`.

A repeated tau or nonce is rejected. The reference profile scored after acceptance is q = 70 and n = 64. The pre-registered position chi-square band is 160. The pre-registered Pearson band is 8/sqrt(N). The gate counts are 10000, 100000, and 200000. At every other count, `gate_applied` is 0 and `inside_null` is 0. While both readings stay inside their null bands, the transcript supplies no positive denominator for U ≈ H(K)/(D0+D1).

## Commands

`observe` selects `bin/itpok-observe-darwin-arm64` on Apple silicon and `bin/itpok-observe-linux-amd64` on Linux amd64. `bin/itpok-observe` is the Apple silicon binary. The public replication timestamp is `1700000000000000`. There is no `--seed` flag. The flags are `--tau0`, `--count`, `--out`, `--stats`, and `--self-test`.

```bash
./observe --tau0 1700000000000000 --count 200 --out /tmp/itpok-200.ndjson --stats /tmp/itpok-200.stats.json
python3 analyze.py /tmp/itpok-200.ndjson
python3 grade.py /tmp/itpok-10000.ndjson /tmp/itpok-10000.stats.json
python3 -m unittest discover -s tests -v
node tests/wasm_sample.mjs wasm/observe.wasm 200
./observe --self-test
```

`analyze.py` reads the public log and refuses a path whose components include `grader` or whose name is `enrollment.json`. It accepts `tau` and requires `nonce == format(tau, "016x")`, with each tau and nonce unique in the file. It does not reimplement the disk. `grade.py` compares that reading with the recorder's aggregate statistics.

The notebook `notebooks/observation-lab.ipynb` calls `observe` at count 200 and then `analyze.py`. The stored output shows the log SHA-256, one public line, the analyzer summary, and the six figures.

## Shipped artifacts

| Artifact | SHA-256 |
| --- | --- |
| `bin/itpok-observe-darwin-arm64` | `86f325b88cc9bb19127969afb950eefc1081216d2849e720e2fafab6d390df4e` |
| `bin/itpok-observe` | `86f325b88cc9bb19127969afb950eefc1081216d2849e720e2fafab6d390df4e` |
| `bin/itpok-observe-linux-amd64` | `f083b958aac5209543c355eaf7911f9b28e80404e8ba281c5bcfb642aa3ba69e` |
| `wasm/observe.wasm` | `d807eb0c7bb8fbecd5830dea021a965d2299799fe159baacf37f776a04e1db55` |
| `logs/proof-200.ndjson` | `920066d9a577f5882c34ae5cead779adf71bc2993a558c507a4cb2eab64b94f2` |

`web/public/observe.wasm` has the same SHA-256 as `wasm/observe.wasm`. The module exports `reset`, `add`, `line_count`, `log_ptr`, `log_len`, `summary_ptr`, `summary_len`, and the linear memory those pointers address. `add(k)` appends `k` lines and stops at 200000. The Linux binary is an ELF 64-bit x86-64 static-pie executable.

The 200-line log SHA-256 above is the same value from the Apple silicon binary, from `node` on `wasm/observe.wasm`, and from the Linux binary inside a `linux/amd64` container. `analyze.py` on that log matches the module summary: max position chi-square `122.7000000000`, max lag-1 absolute Pearson `0.1817253926`, max pair absolute Pearson `0.1567225431`, `gate_applied` 0, and `inside_null` 0.

## Wasmer

The site is [https://itpok-observation-lab.wasmer.app](https://itpok-observation-lab.wasmer.app). `/` carries the Rosario–Wang argument. The call to action reads **Open the lab** and links to `/lab/`.

`/lab/` keeps the PassPlus column. It fetches `/observe.wasm`. Add proofs uses steps 100, 1000, and 10000. The transcript shows the latest 200 one-line tuples, scrolls sideways, jumps to a line index, filters by nonce, and downloads the full buffer. The frequency and correlation cards read D0 and D1 after each batch. The unicity line prints U ≈ H(K)/(D0+D1) only when a term has left its null band. Otherwise it states that this transcript supplies no positive denominator.

Deploy command:

```bash
cd web && wasmer deploy --non-interactive --publish-package
```

Package `soltrinox/itpok-observation-lab@0.1.4`. On 2026-12-06 21:59:49 GMT the fetch of `/` returned HTTP/2 200, request id `c7a2fb5f-4ad9-42e4-8ddc-fe8d9b8bf2a3`, edge version `dav_2OPIqtEuA5j6`. The fetch of `/lab/` at the same time returned HTTP/2 200, request id `d7941c9d-a7df-4041-ae1f-8161617b8f67`, edge version `dav_2OPIqtEuA5j6`. The fetch of `/observe.wasm` returned SHA-256 `d807eb0c7bb8fbecd5830dea021a965d2299799fe159baacf37f776a04e1db55`, the same hash as the module that wrote the replicated log.

## GitHub

The proof set is published at [https://github.com/eni6ma/itpok-observation-proof](https://github.com/eni6ma/itpok-observation-proof).
