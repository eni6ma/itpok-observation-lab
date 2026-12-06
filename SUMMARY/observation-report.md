# Observation report

Date: 2026-12-06

Profile `ITPOK-POISSON-ETP-HORNER-V1`. The recorder compiles one Bridson disk with \(d_{\min}=0.25\), \(w=h=1\), \(k=30\), and \(n_{\mathrm{limit}}=256\). That sample has length 13. Each admitted line is one JSON object. Offsets are the three Horner residues of the selected disk point at that line's microsecond timestamp, reduced by moduli \((30, 30, 12)\). The same process checks the row against the compiled disk at that timestamp and writes `validation.bit` 1, bound to `challenge.nonce`. The disk, the coordinates, the seed, the Horner accumulators, the raw word, and the mask are not fields of the log.

Zenodo DOI [10.5281/zenodo.24900852](https://doi.org/10.5281/zenodo.24900852). Figshare DOI [10.6084/m9.figshare.35235277.v1](https://doi.org/10.6084/m9.figshare.35235277.v1).

## Line

Top-level keys are exactly `challenge`, `response`, and `validation`.

- `challenge` keys are exactly `nonce`, `tau`, and `offsets`.
- `challenge.tau` is the decimal string of an integer microsecond. Replicated line `i` uses `tau0 + i` with public `tau0 = 1700000000000000`.
- `challenge.nonce` is `format(tau, "016x")`. The hex string occurs once.
- `offsets` and `witnesses` are each 3 integers. The column ranges are 0..29, 0..29, and 0..11.
- `validation` is `{"bit": 1, "binds": "challenge.nonce"}`.

`analyze.py` scores witnesses only on lines that have already passed that check. It does not reimplement the disk.

First line of `logs/proof-100000.ndjson`:

```json
{"challenge":{"nonce":"00060a24181e4000","tau":"1700000000000000","offsets":[2,14,8]},"response":{"witnesses":[8,24,9]},"validation":{"bit":1,"binds":"challenge.nonce"}}
```

## Replication

Public command:

```bash
./observe --count 100000 --out logs/proof-100000.ndjson --stats logs/proof-100000.stats.json
python3 analyze.py logs/proof-100000.ndjson
python3 grade.py logs/proof-100000.ndjson logs/proof-100000.stats.json
node tests/wasm_sample.mjs wasm/observe.wasm 200
```

`analyze.py` on the 100000-line log:

```text
lines 100000
n 3
column_moduli 30,30,12
schema_ok 1
nonce_bound 1
validation_ones 100000
max_position_chi_square 27.8498000000
mean_position_chi_square 19.7432400000
position_chi_square_threshold 90.0000000000
max_lag1_abs_r 0.0086232445
max_pair_abs_r 0.0881352903
pearson_threshold 0.0252982213
gate_applied 1
inside_null 0
```

`grade.py` printed `GRADE FAIL`, `recorder null band missed`, and `analyzer null band missed`. The chi-square and the lag-1 coefficient sit inside their bands. The pair coefficient does not. Witness positions 0 and 1 have Pearson correlation about \(-0.088\) at 100000 lines, about \(-0.081\) at 10000 lines, and about \(-0.085\) at 200000 lines. Counts 10000 and 200000 exited 0 with those line counts. The full capture is `evidence/analyze-100000.log.txt`.

`python3 -m unittest discover -s tests -v` ran 13 tests, all passing. `node tests/wasm_sample.mjs wasm/observe.wasm 200` printed `PASS line_count 200`, `PASS one-line-json`, `PASS nonce-binding`, and `PASS preview 200`. The notebook source was updated for the three-residue schema. Jupyter was not installed, so the cell was not re-executed.

The Linux binary's `--self-test`, inside `alpine:3.20` on `linux/amd64`, printed the Horner, ETP, and wrong-tau `[PASS]` lines and `self-test ok`.

## Artifacts

| Artifact | SHA-256 |
| --- | --- |
| `bin/itpok-observe-darwin-arm64` and `bin/itpok-observe` | `1caf258472bdd5b27ff1b8e2d3af1a692bc66feb0023b6881f5d649b3dbacddd` |
| `bin/itpok-observe-linux-amd64` | `0a054b8525b165bea5073bfb3f278736db8069099d0c622a535d0eb65c077004` |
| `wasm/observe.wasm` and `web/public/observe.wasm` | `f461c61a36b9ce76123bb49bc4850f39fcb8d8a0b4b2a4775384562f07736281` |
| `logs/proof-100000.ndjson` | `4d9e47c072605a8b9c563f79f186fd4ebbf35d241b6fc0259fb2a229ce1d1354` |

The module exports `reset`, `add`, `line_count`, `log_ptr`, `log_len`, `summary_ptr`, `summary_len`, memory, and `__getrandom_custom`. Imports are empty. `add(k)` appends `k` lines and stops at 200000. Line 0 of the module shares the native offsets `[2,14,8]` and carries witnesses `[7,5,8]`, where the native log carries `[8,24,9]`. Bridson placement uses `f32`, and later lines diverge. The shipped frequency reading remains the native log.

## Evidence

| File | Marker |
| --- | --- |
| `evidence/horner-rotation.log.txt` | `[PASS] horner-rotation same disk point at tau and tau+1 produced different offsets` |
| `evidence/etp-verify.log.txt` | `[PASS] etp-verify issued artifact verifies` and `[PASS] etp-verify wrong pool hash rejected` |
| `evidence/wrong-tau.log.txt` | `[PASS] wrong-tau offsets from tau+1 do not validate at tau` |
| `evidence/analyze-100000.log.txt` | `[PASS]` on D0 and on lag-1; `[FAIL]` on the pair term and on `inside_null` |

## Browser pages

`/` carries the Rosario–Wang argument. The call to action reads Open the lab and links to `/lab/`.

`/lab/` fetches `/observe.wasm`. Add proofs uses steps 10000, 100000, and 200000. The page states that offsets are the Horner residues of a disk point at tau, with moduli 30, 30, and 12. After each batch the frequency card reports position chi-square against the registered band and the plug-in sum of marginal deficits \(D_0^{\mathrm{obs}}=\sum_j[\log_2 q_j-\hat H(Z_j)]\). That card states that the sum is not the root-dependent redundancy \(D\) in Shannon's approximation. The correlation card reports lag-1 and registered-pair Pearson coefficients against \(8/\sqrt{N}\) and marks each term inside or outside that band. The unicity calculator displays the labeled comparison \(U\approx H(K)/D\). The denominator is the hypothetical bits-per-record value selected in the control, including \(D=0\) for the independent model, which the calculator shows as \(\infty\). `web/public/lab/app.js` computes that quotient from the entropy slider and the comparison control. A term outside its band remains on the frequency or correlation card. The calculator does not set the denominator to \(D_0+D_1\). Its caption states that the histogram deficit and the Pearson coefficients do not identify the denominator, and that an out-of-band test is not converted into secret-leakage bits.

The Shannon academy section states the withheld-pad condition. Perfect secrecy requires a withheld key \(K\) with \(H(K)\ge H(M)\), uniform and independent of the message \(M\), and absent from the observer tape, so \(P(M=m\mid C=c)=P(M=m)\). The one-time pad is \(C=M\oplus K\) with that withheld \(K\). Where the prover chooses a bookend count, that count hides alignment. Its entropy is at most \(\log_2\) of the size of the count range. The count is not the pad. Symbols that appear on the tape are part of \(C\). Transmission length is not \(H(K)\). On this published profile the tape is the timestamp, three labeled offsets, three labeled witnesses, and the pass bit. Bookends are deferred. The histogram result on the labeled residues is a different mechanism from a withheld pad. Frequency and correlation on that tape do not open the commitment. They also do not, by themselves, prove \(I(M;C)=0\) for a pad that this profile does not apply. Classical and quantum evaluation of a function of a tape independent of \(M\) leaves the posterior on \(M\) equal to the prior. That statement is scoped to this tape. It does not say the published binary, which contains the disk, is outside the observer experiment.

## Wasmer

`wasmer deploy --non-interactive --publish-package` from `web/` completed for `soltrinox/itpok-observation-lab` at version `0.1.5`. The live URL reported by the CLI is [https://itpok-observation-lab.wasmer.app](https://itpok-observation-lab.wasmer.app). Fetches of `/` and `/lab/` returned HTTP/2 200 on edge version `dav_KwGIWtPu8dkl` (request ids `684544cc-2ea3-4ea1-b53e-b1e8912a44cf` and `209676c3-31e3-42c6-ac78-1ecc1121060b`). `/observe.wasm` returned SHA-256 `f461c61a36b9ce76123bb49bc4850f39fcb8d8a0b4b2a4775384562f07736281`.

A later deploy of the withheld-pad section published package version `0.1.7` after the registry rejected `0.1.6` as already present. GET `/lab/` returned HTTP/2 200, request id `b5bc1ef3-11ee-4297-a813-7b7a349caff0`, edge `dav_RLmILtmu6add`. That response includes the withheld-pad card. The card states that the bookend count is not the pad and that bookends are deferred.
