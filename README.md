# ITPOK observation lab

The recorder in `bin/itpok-observe` writes a public proof transcript from a synthetic enrollment that stays inside the process. Each line is one retired event. The line carries a challenge (`request`, `offsets`, `nonce`, `timestamp`), a response (`payload` and `witnesses`, the released masked residues), and validation bit 1. The raw word, the mask, the credential, and the bijection are not written. `out/grader/` is not part of this tree.

`request` is the SHA-256 hex digest of the offset list joined by commas. `payload` is the SHA-256 hex digest of the 64 witness bytes. `timestamp` is `1700000000000` plus the line index. Residues lie in `0..69`. The reference profile is `q=70`, `n=64`, one synthetic enrollment, and 100000 lines.

The shipped transcript is `logs/proof-100000.ndjson`. The native binary that wrote it is a macOS arm64 executable. The same recorder, compiled to WebAssembly, is `wasm/observe.wasm` and `web/public/observe.wasm`. The page at [https://itpok-observation-lab.wasmer.app](https://itpok-observation-lab.wasmer.app) accepts 10000, 100000, and 200000 transactions, runs that module, and displays the line count, the frequency and correlation statistics, and one sample tuple. The default is 100000.

A 70-bin frequency check at 100000 lines resolves symbol bias on the order of sqrt(70/100000) ≈ 0.026. The sample checks the distributional hypothesis on the declared log. It does not prove the theorems in Zenodo [10.5281/zenodo.24900852](https://doi.org/10.5281/zenodo.24900852) or Figshare [10.6084/m9.figshare.35235277.v1](https://doi.org/10.6084/m9.figshare.35235277.v1).

## Commands

Record, then analyze, then grade. Counts 10000, 100000, and 200000 are the pre-registered page sizes. The native binary also accepts any count from 1 through 200000 so a local notebook can use a smaller count. The null-band gate is applied at the three page sizes.

```sh
./bin/itpok-observe --count 10000 --out /tmp/itpok-10000.ndjson --stats /tmp/itpok-10000.stats.json
./bin/itpok-observe --count 100000 --out logs/proof-100000.ndjson --stats logs/proof-100000.stats.json
./bin/itpok-observe --count 200000 --out /tmp/itpok-200000.ndjson --stats /tmp/itpok-200000.stats.json
python3 analyze.py logs/proof-100000.ndjson
python3 grade.py logs/proof-100000.ndjson logs/proof-100000.stats.json
python3 -m unittest discover -s tests -v
```

`notebooks/observation-lab.ipynb` runs the same sequence locally. Its count parameter was executed at 500.

The Wasmer package is the `web/` directory. The deploy command, run from `web/`, was:

```sh
wasmer deploy --non-interactive --publish-package
```

The public repository is [https://github.com/eni6ma/itpok-observation-lab](https://github.com/eni6ma/itpok-observation-lab).
