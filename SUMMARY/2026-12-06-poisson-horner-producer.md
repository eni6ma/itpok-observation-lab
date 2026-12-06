# Poisson–ETP–Horner producer session

Date: 2026-12-06

Profile `ITPOK-POISSON-ETP-HORNER-V1`. Circuit source stayed in the private build directory. This repository received binaries, the wasm module, the 100000-line log, the analyzer, and the evidence files.

## Claims and artifacts

| Claim | Artifact | SHA-256 or marker |
| --- | --- | --- |
| Apple silicon recorder | `bin/itpok-observe`, `bin/itpok-observe-darwin-arm64` | `1caf258472bdd5b27ff1b8e2d3af1a692bc66feb0023b6881f5d649b3dbacddd` |
| Linux amd64 recorder | `bin/itpok-observe-linux-amd64` | `0a054b8525b165bea5073bfb3f278736db8069099d0c622a535d0eb65c077004` |
| Wasm module | `wasm/observe.wasm`, `web/public/observe.wasm` | `f461c61a36b9ce76123bb49bc4850f39fcb8d8a0b4b2a4775384562f07736281` |
| Shipped log, 100000 lines | `logs/proof-100000.ndjson` | `4d9e47c072605a8b9c563f79f186fd4ebbf35d241b6fc0259fb2a229ce1d1354` |
| Recorder statistics for that log | `logs/proof-100000.stats.json` | `4be3d555ac758047befbfd25d757d95c4a238e42da7d635d58d00a73e5bae84e` |

The Linux file is an ELF 64-bit x86-64 static-pie executable. The link used `x86_64-linux-musl-gcc` 14.2.0, which was already installed. `docker run --platform linux/amd64 --rm -v bin/itpok-observe-linux-amd64:/observe:ro alpine:3.20 /observe --self-test` printed `self-test ok`.

Bridson parameters stayed at \(d_{\min}=0.25\), \(w=h=1\), \(k=30\), \(n_{\mathrm{limit}}=256\). `--self-test` printed `disk_len 13`. Index selection normalizes into \(0..154\) and then reduces modulo that length.

`--count 10000` wrote 10000 lines to `/tmp/itpok-proof-10000.ndjson` and exited 0. `--count 200000` wrote 200000 lines to `/tmp/itpok-proof-200000.ndjson` and exited 0. Those two files are not the shipped log.

## Evidence

| File | Lines |
| --- | --- |
| `evidence/horner-rotation.log.txt` | `[PASS] horner-rotation same disk point at tau and tau+1 produced different offsets` |
| `evidence/etp-verify.log.txt` | `[PASS] etp-verify issued artifact verifies`; `[PASS] etp-verify wrong pool hash rejected` |
| `evidence/wrong-tau.log.txt` | `[PASS] wrong-tau offsets from tau+1 do not validate at tau` |
| `evidence/analyze-100000.log.txt` | `[PASS] D0 position chi-square inside band 90`; `[PASS] D1 lag-1 absolute Pearson inside 8/sqrt(N)`; `[FAIL] D1 pair absolute Pearson outside 8/sqrt(N)`; `[FAIL] inside_null` |

`analyze.py logs/proof-100000.ndjson` exited 1. Maximum position chi-square was 27.8498000000 against band 90. Maximum lag-1 absolute Pearson was 0.0086232445 against 0.0252982213. Maximum pair absolute Pearson was 0.0881352903. `grade.py` printed `GRADE FAIL` because both the recorder and the analyzer reported the null miss. The bands stayed at 90 and \(8/\sqrt{N}\).

Witness positions 0 and 1 carry that pair coefficient: about \(-0.088\) at 100000 lines, \(-0.081\) at 10000 lines, and \(-0.085\) at 200000 lines. Pairs \((0,2)\) and \((1,2)\) and the three lag-1 series stay inside the band. The residue-match rate on the 100000-line statistics file is 0.0491766667 against null 0.05, inside the band 0.005. `extractor_whole_word_hits` is 0.

`node tests/wasm_sample.mjs wasm/observe.wasm 200` printed `PASS line_count 200`, `PASS one-line-json`, `PASS nonce-binding`, and `PASS preview 200`. `python3 -m unittest discover -s tests -v` ran 13 tests, all passing. The notebook source at `notebooks/observation-lab.ipynb` describes the three-residue line. Jupyter was not installed, so that cell was not re-executed.

Line 0 from `node` on `wasm/observe.wasm` has offsets `[2,14,8]` and witnesses `[7,5,8]`. Line 0 of the native log has the same offsets and witnesses `[8,24,9]`. Later wasm lines diverge in the offsets. Bridson placement uses `f32`. The shipped log is the native file. The published page, after Add 10000, reported line count 10000, maximum position chi-square `26.317999999999994`, and maximum pair absolute Pearson `0.33174223212638454`. That pair term also sits outside \(8/\sqrt{10000}\).

## Wasmer

`wasmer deploy --non-interactive --publish-package` from `web/` completed. The CLI named [https://itpok-observation-lab.wasmer.app](https://itpok-observation-lab.wasmer.app). Package version in `web/wasmer.toml` is `0.1.5`.

| Fetch | Result |
| --- | --- |
| `/` | HTTP/2 200, request id `684544cc-2ea3-4ea1-b53e-b1e8912a44cf`, edge `dav_KwGIWtPu8dkl` |
| `/lab/` | HTTP/2 200, request id `209676c3-31e3-42c6-ac78-1ecc1121060b`, edge `dav_KwGIWtPu8dkl`, profile text and counts 10000 / 100000 / 200000 |
| `/observe.wasm` | HTTP/2 200, request id `5f5ad4e9-40cf-4bef-9dc8-cd0a39092953`, content length 255578, SHA-256 `f461c61a36b9ce76123bb49bc4850f39fcb8d8a0b4b2a4775384562f07736281` |

The home page does not state a 64-witness alphabet. `/lab/` states that offsets are Horner residues of a disk point at tau.
