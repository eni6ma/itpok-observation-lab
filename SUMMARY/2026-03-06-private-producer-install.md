# private-producer install

Date: 2026-03-06

Private crate: `/tmp/itpok-poisson-horner-producer` (path dependency on
`ENI6MA-WORK-LOCAL/.../eni6ma_entropy_engine`). No `.rs` / `.c` circuit
source under this lab tree.

## Installed digests (SHA-256)

| Path | SHA-256 |
| --- | --- |
| `bin/itpok-observe` | `f99965082baecaaf1c12a116f79d9aa8bce7dde9a33ae9d6942c32b73fa8b100` |
| `bin/itpok-observe-darwin-arm64` | `f99965082baecaaf1c12a116f79d9aa8bce7dde9a33ae9d6942c32b73fa8b100` |
| `wasm/observe.wasm` | `738453cee46ce05ff4efd794a8843e426cb8799bff78280edcb08d563e7c2a2a` |
| `web/public/observe.wasm` | `738453cee46ce05ff4efd794a8843e426cb8799bff78280edcb08d563e7c2a2a` |

`bin/itpok-observe-linux-amd64` not shipped (cross-link blocked on this host).

## Smoke (`--count 200`)

```text
exit=0
{"challenge":{"nonce":"00060a24181e4000","tau":"1700000000000000","offsets":[2,14,8]},"response":{"witnesses":[8,24,9]},"validation":{"bit":1,"binds":"challenge.nonce"}}
```

Full 100k log deferred to ship-logs.