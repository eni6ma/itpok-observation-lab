# Replicated public log

Date: 2026-12-06

Apple silicon, WebAssembly, and Linux amd64 wrote one 200-line public log for `--tau0 1700000000000000 --count 200`. SHA-256 `920066d9a577f5882c34ae5cead779adf71bc2993a558c507a4cb2eab64b94f2`.

- `bin/itpok-observe-darwin-arm64` SHA-256 `86f325b88cc9bb19127969afb950eefc1081216d2849e720e2fafab6d390df4e`
- `bin/itpok-observe-linux-amd64` SHA-256 `f083b958aac5209543c355eaf7911f9b28e80404e8ba281c5bcfb642aa3ba69e`
- `wasm/observe.wasm` SHA-256 `d807eb0c7bb8fbecd5830dea021a965d2299799fe159baacf37f776a04e1db55`

https://itpok-observation-lab.wasmer.app/ and https://itpok-observation-lab.wasmer.app/lab/ returned HTTP 200. The live module hash matches `wasm/observe.wasm`. Commit `50875c6b5bc44484823988a4603b9a798a92902b` on `main`.

A later release compile was aborted. The working-tree recorders were restored to that commit so the local binaries match the replicated log.
