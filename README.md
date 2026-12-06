# ITPOK observation lab

The recorder writes a public proof log from a synthetic enrollment that stays inside the process. A fresh uniform mask enters the published residue step, and the file receives only the public tuple. The raw word, the mask, the credential, and the bijection are absent from the log, from this tree, and from the Wasmer package.

Each line is one JSON object and one passing transaction:

- `challenge.nonce` and `challenge.offsets` state the challenge the response answers. The nonce appears once.
- `response.witnesses` holds the released masked residues.
- `validation.bit` is 1, and `validation.binds` names `challenge.nonce`, so the pass bit answers that nonce.

The reference profile is q = 70 and n = 64. The shipped log contains 100000 lines. A 70-bin frequency check at that length resolves symbol bias on the order of sqrt(70/100000) ≈ 0.026. The checks read this log. They test the distributional hypothesis on the declared transcript. The sample does not prove the theorems in the cited preprints.

Zenodo record [10.5281/zenodo.24900852](https://doi.org/10.5281/zenodo.24900852). Figshare version [10.6084/m9.figshare.35235277.v1](https://doi.org/10.6084/m9.figshare.35235277.v1).

Public white paper (Post-AI / Post-Quantum Authentication): Zenodo [10.5281/zenodo.24906268](https://doi.org/10.5281/zenodo.24906268), Figshare [10.6084/m9.figshare.35235634.v1](https://doi.org/10.6084/m9.figshare.35235634.v1). PDF MD5 `457417ce7845ddfe2a9155434c99cdcf`.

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

The site is [https://itpok-observation-lab.wasmer.app](https://itpok-observation-lab.wasmer.app). `/` carries the Rosario–Wang argument. The first screen states the title, the December 6, 2026 line, and the central thesis. The call to action reads **Open the lab** and links to `/lab/`. Text links point to [eni6ma/itpok-observation-proof](https://github.com/eni6ma/itpok-observation-proof), Zenodo [10.5281/zenodo.24900852](https://doi.org/10.5281/zenodo.24900852), Figshare [10.6084/m9.figshare.35235277.v1](https://doi.org/10.6084/m9.figshare.35235277.v1), the [Rosario–Wang formalization](https://www.http6.org/read/docs/nist-markdown/Rosario_Wang_Consolidated_Formalization/), the [HTTP6 information-theoretic note](https://www.http6.org/research/information-theoretic-security/), and the public PDF at `/rosario-wang-public-white-paper.pdf`.

`/lab/` runs the included WASM recorder at 10000, 100000, and 200000 transactions. Mechanisms and definitions are disclosure panels, open before a run and closed after one. Tabs divide the instrument into Transcript, Frequency, Correlation, and Unicity. The transcript pane uses `white-space: pre` and `overflow-x: auto`. It shows the first 200 lines of the module buffer, one JSON object per line, each with a zero-based index. The line-index field jumps to an index. The nonce field filters the buffer. The legend names nonce, offsets, witnesses, and the pass bit. The download writes the buffer from `log_ptr` and `log_len` to `proof-<count>.ndjson`. The frequency tab reads D_0: max and mean position chi-square against band 160 and expectation 69, the modal match rate against 1/70, and the whole-word hits. The correlation tab reads D_1: max lag-1 and max pair absolute Pearson against 8/sqrt(N). The unicity tab states U ≈ H(K)/(D_0+D_1), lists the six figures from the run, and states that this transcript does not replace Theorem 4 or Theorem 5. The lime chip appears on a check that sits inside its null band. The module fetch is `/observe.wasm`. One copy of the module remains at `web/public/observe.wasm`.

The fetch of `/` on 2026-12-06 20:46:38 GMT returned HTTP/2 200, request id `7efaa779-3c0c-4e35-a68b-21939e89abd3`, edge version `dav_K1EIZtBuDPWM`. The fetch of `/lab/` at the same time returned HTTP/2 200, request id `9962871a-e9df-4a63-9561-d588446f454e`, edge version `dav_K1EIZtBuDPWM`. The app id is `da_Ra7IetdUo9dN`, active version `v4` (`dav_K1EIZtBuDPWM`), package `soltrinox/itpok-observation-lab@0.1.3`. The fetch of `observe.wasm` from that origin returned SHA-256 `0a5868d637c9348ac131764861184966e75fe6cdad13fac89d6f8ac4762b41b4`. The fetch of `/rosario-wang-public-white-paper.pdf` returned HTTP 200.

Deploy command:

```bash
cd web && wasmer deploy --non-interactive --publish-package
```

## GitHub

`eni6ma/itpok-observation-lab` was already a public repository, so this proof set is published at [https://github.com/eni6ma/itpok-observation-proof](https://github.com/eni6ma/itpok-observation-proof).
