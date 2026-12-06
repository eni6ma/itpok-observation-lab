# ITPOK observation lab

The recorder writes a public proof log from a synthetic enrollment that stays inside the process. A fresh uniform mask enters the published residue step, and the file receives only the public tuple. The raw word, the mask, the credential, and the bijection are absent from the log, from this tree, and from the Wasmer package.

Each line is one JSON object and one passing transaction:

- `challenge.nonce` and `challenge.offsets` state the challenge the response answers. The nonce appears once.
- `response.witnesses` holds the released masked residues.
- `validation.bit` is 1, and `validation.binds` names `challenge.nonce`, so the pass bit answers that nonce.

The reference profile is q = 70 and n = 64. The shipped log contains 100000 lines. A 70-bin frequency check at that length resolves symbol bias on the order of sqrt(70/100000) ≈ 0.026. The checks read this log. They test the distributional hypothesis on the declared transcript. The sample does not prove the theorems in the cited preprints.

Zenodo record [10.5281/zenodo.24900852](https://doi.org/10.5281/zenodo.24900852). Figshare version [10.6084/m9.figshare.35235277.v1](https://doi.org/10.6084/m9.figshare.35235277.v1).

## Commands

The recorder accepts a count from 1 through 200000. The pre-registered page counts are 10000, 100000, and 200000.

```bash
./bin/itpok-observe --count 10000 --out /tmp/itpok-10000.ndjson --stats /tmp/itpok-10000.stats.json
./bin/itpok-observe --count 100000 --out logs/proof-100000.ndjson --stats logs/proof-100000.stats.json
./bin/itpok-observe --count 200000 --out /tmp/itpok-200000.ndjson --stats /tmp/itpok-200000.stats.json
python3 analyze.py logs/proof-100000.ndjson
python3 grade.py logs/proof-100000.ndjson logs/proof-100000.stats.json
python3 -m unittest discover -s tests -v
node tests/wasm_sample.mjs wasm/observe.wasm 200
```

`analyze.py` reads the public log and refuses a path whose components include `grader` or whose name is `enrollment.json`. `grade.py` compares that reading with the recorder's aggregate statistics.

The notebook `notebooks/observation-lab.ipynb` runs the same recorder at `COUNT = 400` and prints one slim tuple. The shipped execution of that cell is stored in the notebook.

## Shipped artifacts

| Artifact | SHA-256 |
| --- | --- |
| `bin/itpok-observe` | `7381bfb9d89ee399996e24b493a198182dcf974683d749d8fa6fc11b6ac6c3ce` |
| `wasm/observe.wasm` | `0a5868d637c9348ac131764861184966e75fe6cdad13fac89d6f8ac4762b41b4` |
| `logs/proof-100000.ndjson` | `d301d60d1b1c080483236b62b93e5b2e0305a2b42d42ce40b7e5e0ef5979f59e` |

The log has 100000 lines. The native binary is the macOS arm64 recorder that wrote it. The WASM module is the recorder the Wasmer page instantiates. Both copies of the module, `wasm/observe.wasm` and `web/public/observe.wasm`, share the hash above.

## Wasmer

The page is [https://itpok-observation-lab.wasmer.app](https://itpok-observation-lab.wasmer.app). It accepts 10000, 100000, and 200000 transactions and runs the included WASM recorder. The sticky contents row lists Mechanisms, Definitions, Transcript, Results, and Unicity. The transcript pane is full width and monospace, with `white-space: pre` and `overflow-x: auto`. It shows the first 200 lines of the module buffer, one JSON object per line, each with a zero-based index. The legend names nonce, offsets, witnesses, and the pass bit. The download writes that buffer to `proof-<count>.ndjson`. The frequency card and the correlation card read the module summary for the run. The unicity card places the six figures from that summary beside D_0 and D_1. The module exports `log_ptr` and `log_len` for the full buffer. The fetch of that URL on 2026-12-06 20:08:09 GMT returned HTTP 200. The app id is `da_Ra7IetdUo9dN`, active version `v3` (`dav_2qMIbt4uwXzr`), package `soltrinox/itpok-observation-lab@0.1.2`. The fetch of `observe.wasm` from that origin returned SHA-256 `0a5868d637c9348ac131764861184966e75fe6cdad13fac89d6f8ac4762b41b4`.

Deploy command:

```bash
cd web && wasmer deploy --non-interactive --publish-package
```

## GitHub

`eni6ma/itpok-observation-lab` was already a public repository, so this proof set is published at [https://github.com/eni6ma/itpok-observation-proof](https://github.com/eni6ma/itpok-observation-proof).
