# ITPOK observation lab

The recorder is a black-box oracle for profile `ITPOK-POISSON-ETP-HORNER-V1`. One Poisson disk is compiled into the WebAssembly module and the native binaries. Each line selects a disk point, folds that point by a distinct microsecond timestamp through `derive_row_mod_enhanced`, checks the row against the same disk at that timestamp, and writes one public tuple. The disk, the coordinates, the seed, the Horner accumulators, the raw word, and the mask stay inside the binary.

The published file is one JSON object per line, with no extra whitespace. The interpreter accepts a line only when the object matches the schema below. Frequency and correlation then score the witness residues of the accepted lines.

Zenodo record [10.5281/zenodo.24900852](https://doi.org/10.5281/zenodo.24900852). Figshare version [10.6084/m9.figshare.35235277.v1](https://doi.org/10.6084/m9.figshare.35235277.v1).

Public white paper (Post-AI / Post-Quantum Authentication): Zenodo [10.5281/zenodo.24906268](https://doi.org/10.5281/zenodo.24906268), Figshare [10.6084/m9.figshare.35235634.v1](https://doi.org/10.6084/m9.figshare.35235634.v1). PDF MD5 `457417ce7845ddfe2a9155434c99cdcf`.

## Profile ITPOK-POISSON-ETP-HORNER-V1

Bridson parameters, left at the locked values: \(d_{\min}=0.25\), \(w=1\), \(h=1\), \(k=30\), \(n_{\mathrm{limit}}=256\). Sampling the unit square at that minimum distance produced `disk_len` 13. Index selection normalizes the entropy index into \(0..154\) and then reduces the index modulo the disk length.

Horner column moduli are \((30, 30, 12)\). `challenge.offsets` holds the three residues of the selected disk point at `challenge.tau`.

| Object | Contents | Where it lives | What the public log shows |
| --- | --- | --- | --- |
| Poisson disk | Bridson points and their identifiers | Inside the binary | Absent. `disk_len` 13 is the measured length, not a coordinate list |
| Alphabet | Column moduli 30, 30, and 12 | The reduction rule | The legal range of each residue |
| Offsets | Horner residues of one disk point at \(\tau\) | `challenge.offsets` | Three integers, one per column |
| Witnesses | Released residues in the same moduli | `response.witnesses` | Three integers |
| Timestamp \(\tau\) | Microsecond count for the line | `challenge.tau` | Decimal string. The nonce is the same integer in sixteen lowercase hex digits |

Reconstruction and frequency are different readings, as in section 10 of `SUMMARY/2026-12-06-poisson-circuit-construction.md`. Rebuilding the circuit on the same snapshot at the recorded \(\tau\) reproduces the offsets. `evidence/horner-rotation.log.txt` records that the same disk point at \(\tau\) and at \(\tau+1\) produced different offsets. `evidence/wrong-tau.log.txt` records that offsets taken from \(\tau+1\) do not validate at \(\tau\). `evidence/etp-verify.log.txt` records that an issued artifact verifies and that a wrong pool hash is rejected.

`analyze.py` reads the released witnesses only. It does not rebuild the disk. On `logs/proof-100000.ndjson` the maximum position chi-square is 27.8498000000, inside the band 90. The maximum lag-1 absolute Pearson is 0.0086232445, inside \(8/\sqrt{100000}=0.0252982213\). The maximum pair absolute Pearson is 0.0881352903, outside that band. The coefficient outside the band is the correlation of witness positions 0 and 1. `inside_null` is 0. The bands stay at 90 and \(8/\sqrt{N}\).

## Line

Top-level keys are exactly `challenge`, `response`, and `validation`.

- `challenge` keys are exactly `nonce`, `tau`, and `offsets`.
- `response` keys are exactly `witnesses`.
- `validation` keys are exactly `bit` and `binds`.
- `challenge.tau` is the decimal string of an integer microsecond. On a replicated run, line `i` has `tau0 + i`.
- `challenge.nonce` is `format(tau, "016x")`: sixteen lowercase hexadecimal digits. That hex string occurs once in the line.
- `challenge.offsets` is 3 integers. Index 0 lies in 0..29, index 1 lies in 0..29, and index 2 lies in 0..11. Each offset is the Horner residue of the selected disk point at that tau.
- `response.witnesses` is 3 integers in those same ranges.
- `validation.bit` is 1.
- `validation.binds` is the string `challenge.nonce`.

A repeated tau or nonce is rejected. The pre-registered position chi-square band is 90. The pre-registered Pearson band is \(8/\sqrt{N}\). The scored pairs are \((0,1)\), \((0,2)\), and \((1,2)\). The gate counts are 10000, 100000, and 200000. At every other count, `gate_applied` is 0 and the analyzer's `inside_null` is 0. When a gate count leaves the chi-square band or the Pearson band, `inside_null` is 0 and the denominator of \(U \approx H(K)/(D_0+D_1)\) is the term that left its band.

First line of `logs/proof-100000.ndjson`:

```json
{"challenge":{"nonce":"00060a24181e4000","tau":"1700000000000000","offsets":[2,14,8]},"response":{"witnesses":[8,24,9]},"validation":{"bit":1,"binds":"challenge.nonce"}}
```

## Commands

`observe` selects `bin/itpok-observe-darwin-arm64` on Apple silicon and `bin/itpok-observe-linux-amd64` on Linux amd64. When the Linux file is absent, the wrapper exits 1 and names that absence. `bin/itpok-observe` is the Apple silicon binary. The public replication timestamp is `1700000000000000`. Published runs omit `--seed`, so the binary uses the seed compiled into it. The flags are `--tau0`, `--count`, `--out`, `--stats`, `--seed`, `--self-test`, and `--evidence`.

```bash
./observe --tau0 1700000000000000 --count 200 --out /tmp/itpok-200.ndjson --stats /tmp/itpok-200.stats.json
./observe --count 10000 --out /tmp/itpok-proof-10000.ndjson --stats /tmp/itpok-proof-10000.stats.json
./observe --count 100000 --out logs/proof-100000.ndjson --stats logs/proof-100000.stats.json
./observe --count 200000 --out /tmp/itpok-proof-200000.ndjson --stats /tmp/itpok-proof-200000.stats.json
python3 analyze.py logs/proof-100000.ndjson
python3 grade.py logs/proof-100000.ndjson logs/proof-100000.stats.json
python3 -m unittest discover -s tests -v
node tests/wasm_sample.mjs wasm/observe.wasm 200
./observe --self-test --evidence evidence
```

`analyze.py` reads the public log and refuses a path whose components include `grader` or whose name is `enrollment.json`. It accepts `tau` as a decimal string and requires `nonce == format(int(tau), "016x")`, with each tau and nonce unique in the file. Residues are checked against \((30, 30, 12)\). It does not reimplement the disk. `grade.py` compares that reading with the recorder's aggregate statistics.

On the 100000-line log, `analyze.py` exits 1 and `grade.py` prints `GRADE FAIL` with `recorder null band missed` and `analyzer null band missed`. The chi-square and lag-1 figures agree between the two programs and sit inside their bands. The pair figure agrees and sits outside its band. The captured reading is `evidence/analyze-100000.log.txt`.

The notebook `notebooks/observation-lab.ipynb` calls `observe` at count 200 and then `analyze.py`. Jupyter was not installed when the cell was updated for this profile, so the cell was not re-executed and the previous stored output was cleared.

## Shipped artifacts

| Artifact | SHA-256 |
| --- | --- |
| `bin/itpok-observe-darwin-arm64` | `1caf258472bdd5b27ff1b8e2d3af1a692bc66feb0023b6881f5d649b3dbacddd` |
| `bin/itpok-observe` | `1caf258472bdd5b27ff1b8e2d3af1a692bc66feb0023b6881f5d649b3dbacddd` |
| `bin/itpok-observe-linux-amd64` | `0a054b8525b165bea5073bfb3f278736db8069099d0c622a535d0eb65c077004` |
| `wasm/observe.wasm` | `f461c61a36b9ce76123bb49bc4850f39fcb8d8a0b4b2a4775384562f07736281` |
| `logs/proof-100000.ndjson` | `4d9e47c072605a8b9c563f79f186fd4ebbf35d241b6fc0259fb2a229ce1d1354` |

`web/public/observe.wasm` has the same SHA-256 as `wasm/observe.wasm`. The module exports `reset`, `add`, `line_count`, `log_ptr`, `log_len`, `summary_ptr`, `summary_len`, memory, and `__getrandom_custom`. It imports nothing. `add(k)` appends `k` lines and stops at 200000. The Linux binary is an ELF 64-bit x86-64 static-pie executable, linked on this Darwin host with `x86_64-linux-musl-gcc` 14.2.0. A `linux/amd64` container on `alpine:3.20` ran `./observe --self-test` from that binary and printed `self-test ok` together with the three `[PASS]` evidence lines.

Counts 10000 and 200000 exited 0 and wrote 10000 and 200000 lines. Those two files were left under `/tmp` (`/tmp/itpok-proof-10000.ndjson`, `/tmp/itpok-proof-200000.ndjson`). The shipped log is `logs/proof-100000.ndjson`.

Line 0 of the native log and line 0 from `node` on `wasm/observe.wasm` share tau `1700000000000000`, nonce `00060a24181e4000`, and offsets `[2,14,8]`. The witness triple is `[8,24,9]` in the native log and `[7,5,8]` in the wasm log. Later lines diverge in the offsets as well. Bridson placement uses `f32` distances, and the two targets do not reproduce one disk. The shipped frequency reading is the native file. A 10000-line run of the published page reported line count 10000, maximum position chi-square `26.317999999999994` inside band 90, and maximum pair absolute Pearson `0.33174223212638454` outside \(8/\sqrt{10000}=0.08\).

## Wasmer

The site package is `soltrinox/itpok-observation-lab`. `/` carries the Rosario–Wang argument. The call to action reads **Open the lab** and links to `/lab/`.

`/lab/` fetches `/observe.wasm`. Add proofs uses steps 10000, 100000, and 200000. The transcript shows the latest 200 one-line tuples. Offsets on the page are the three Horner residues of a disk point at tau. Frequency, correlation, and unicity use three positions, moduli \((30,30,12)\), chi-square band 90, and the three column pairs. The unicity line prints \(U \approx H(K)/(D_0+D_1)\) when a term has left its null band.

Deploy command:

```bash
cd web && wasmer deploy --non-interactive --publish-package
```

Package version in `web/wasmer.toml` is `0.1.5`. On 2026-12-06 `wasmer deploy --non-interactive --publish-package` from `web/` completed for app `itpok-observation-lab` (`soltrinox`). The CLI reported [https://itpok-observation-lab.wasmer.app](https://itpok-observation-lab.wasmer.app).

A fetch of `/` returned HTTP/2 200, request id `684544cc-2ea3-4ea1-b53e-b1e8912a44cf`, edge version `dav_KwGIWtPu8dkl`. A fetch of `/lab/` at the same deployment returned HTTP/2 200, request id `209676c3-31e3-42c6-ac78-1ecc1121060b`, edge version `dav_KwGIWtPu8dkl`, and the profile text for `ITPOK-POISSON-ETP-HORNER-V1` with count steps 10000, 100000, and 200000. A fetch of `/observe.wasm` returned SHA-256 `f461c61a36b9ce76123bb49bc4850f39fcb8d8a0b4b2a4775384562f07736281`, the same hash as `wasm/observe.wasm`, content length 255578, request id `5f5ad4e9-40cf-4bef-9dc8-cd0a39092953`.

## GitHub

The proof set is published at [https://github.com/eni6ma/itpok-observation-proof](https://github.com/eni6ma/itpok-observation-proof).
