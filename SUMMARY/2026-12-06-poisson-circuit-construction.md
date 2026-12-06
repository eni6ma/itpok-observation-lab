# Poisson-disk circuit construction

Date: 2026-12-06

This note states how a standard ENI6MA circuit is built from one Poisson disk, how a single ITPOK circuit issues a challenge and solves it, and how the resulting payloads are written for a later frequency and correlation reading. The alphabet and the disk are different objects. The 50,050-entry catalog in `ENI6MA.com/prototypes/itpok-demo-circuit/src/lib.rs` (`N_CAT = 50_050`) and the eligible Unicode count `pool_size: 155666` in `generated/public-info.json` name the alphabet from which secret ranks are drawn. They do not place the entropy points. The projective offsets are the residues produced when a disk point is folded by the nonce timestamp. They are not the catalog.

The source of the construction is `ENI6MA-WORK-LOCAL/gitlab/dev/circuit-core/eni6ma_entropy_engine`. The recorder published in this tree on 2026-12-06 is profile `ITPOK-POISSON-ETP-HORNER-V1`. Bridson parameters stay at \(d_{\min}=0.25\), \(w=h=1\), \(k=30\), \(n_{\mathrm{limit}}=256\). That sample produced `disk_len` 13. Index selection normalizes into \(0..154\) and then reduces modulo the disk length. Public offsets are the three Horner residues at \(\tau\) under moduli \((30,30,12)\). `logs/proof-100000.ndjson` is the shipped log. Position chi-square on that log stays inside 90. The Pearson correlation of witness positions 0 and 1 does not stay inside \(8/\sqrt{N}\).

Sections below that name a 64-position alphabet with \(q=70\) describe the earlier reference profile. The file this tree now publishes uses three columns and moduli \((30,30,12)\). The circuit source stays outside this repository.

## 1. Objects

Five objects stay distinct.

| Object | Contents | Where it lives | What may be done with it |
| --- | --- | --- | --- |
| Poisson disk | Points \((x_i, y_i)\) with identifiers, produced by Bridson sampling | The pool snapshot inside the circuit | Lookup by entropy index. Source of the word that Horner folds |
| Pool hash | SHA-256 over the point identifiers in order | The same snapshot | Compared at validation. Bound into an ETP artifact |
| Nonce timestamp \(\tau\) | Microsecond time of the challenge | The challenge and the written line | Modulus of the Horner fold. Changes the alphabet rotation |
| Alphabet | Catalog ranks, 50,050 entries drawn from the eligible Unicode set | Enrollment, not the public log | The secret is a rank in this alphabet. Column moduli select how a residue is reduced |
| Public tuple | Nonce, offsets, witnesses, validation bit | The ndjson log | The only input to the frequency and correlation checks |

The raw word \(Y\), the mask, the credential, and the private bijection stay inside the circuit process. They are not fields of the written line.

## 2. One disk for every circuit

`bridson_sample` in `src/engine/poisson.rs` fills a rectangle until `points.len()` reaches `point_limit`. The command default in `src/main.rs` is

\[
\mathcal{P}=\{d_{\min}=0.25,\; w=1,\; h=1,\; k=30,\; n_{\mathrm{limit}}=256\}.
\]

The cell size is \(d_{\min}/\sqrt{2}\). A candidate is drawn in the annulus from \(d_{\min}\) to \(2d_{\min}\) around an active point and is kept only when it lies inside the rectangle and is at least \(d_{\min}\) from every point already stored. The sampler is deterministic once the caller supplies the random stream.

`generate_snapshot` in `src/engine/pool.rs` seeds ChaCha20 from a 32-byte seed and passes that stream to `bridson_sample`. For each kept point at index \(i\) the identifier is

\[
ID_i=\mathrm{SHA256}(p \mathbin{\|} \mathrm{seed} \mathbin{\|} i \mathbin{\|} x_i \mathbin{\|} y_i).
\]

\(p\) is the compile-time prime. The pool hash is SHA-256 over those identifiers in order. The snapshot carries the seed, the parameters, the points, the hash, and an HMAC-SHA256 signature keyed by SHA-256 of the prime. `validate_snapshot` rejects a snapshot whose signature does not match.

Every circuit that is to agree on a proof loads this same snapshot. `EntropyEngine` holds `pool: Option<PoolSnapshot>`. `import_pool` accepts the classic snapshot and clears any integer pool, so only one pool is active. A second circuit with a different disk is a different pool hash. The single-circuit laboratory uses one engine and one snapshot, so the issuer and the solver are two calls on the same points.

The integer grid in `src/engine/int_pool.rs` is a different embedding. `build.rs` defaults that grid to 155 rows and 1 column of 512-bit residuals. The comment in `int_pool.rs` describes a 155 by 155 grid. That grid is not the disk. The construction in this note uses the classic snapshot, because `generate_challenge_with` and `generate_minimal_nonce` read `snap.points` when the classic pool is loaded.

## 3. Nonce timestamp and Horner folding

The nonce timestamp \(\tau\) is a nonzero microsecond count. It is the folding modulus, not a second pool.

`mod_u128_horner` in `src/engine/horner_test.rs` reduces a 512-bit word \(x=(x_7,\ldots,x_0)\) by processing limbs from high to low in base \(2^{64}\):

\[
a_7 = x_7 \bmod \tau, \qquad a_j = (a_{j+1}\cdot 2^{64} + x_j) \bmod \tau.
\]

`mod_u128_horner_enhanced` adds a prime limb into each step. `enhance_time_sensitivity` mixes \(\tau\) with the first two limbs of the prime, and `create_dynamic_prime` multiplies each prime limb by a factor taken from \(\tau\). `derive_row_mod_enhanced` then forms three domain-separated words with separators `SEP_Q = 1`, `SEP_R = 13`, and `SEP_S = 43`, folds each by the enhanced timestamp, and reduces into the alphabet columns

\[
q = g_q \bmod 30, \qquad r = g_r \bmod 30, \qquad s = g_s \bmod 12.
\]

Those three residues are the projective offsets for a three-column alphabet. `column_moduli_for` in `src/engine/nonce.rs` selects the moduli from the alphabet count: \((30,30,12)\) for three columns, with an extra modulus 8 or 6 when the count is four or five. The catalog size does not enter this reduction. The catalog is the set of symbols a secret rank names. The offsets are the positions those symbols occupy after the fold at this \(\tau\).

The same disk point at \(\tau\) and at \(\tau+1\) does not produce the same residues, because \(\tau\) is inside the enhanced modulus and inside the dynamic prime. That is the binding of the alphabet rotation to the nonce.

The function `derive_row_values_from_coords` hashes \(x\), \(y\), the prime, and \(\tau\) and reduces modulo the column width. That hash is the path the classic nonce uses today. The standard circuit this note requires replaces that hash with the Horner fold, so the offsets that are written are the residues of `derive_row_mod_enhanced` applied to the 512-bit word derived from the disk point. The disk still supplies the point. The timestamp still supplies the modulus.

## 4. One circuit, two calls

ITPOK here is the response of a circuit to a challenge that names the same disk. A twin deployment would load the same snapshot in a second process. A single-circuit run keeps the snapshot in one `EntropyEngine` and calls it twice.

The first call issues the challenge. The second call interprets that challenge, writes the witness, and validates the payload it just produced. No second disk is sampled between the calls. `next_index` advances when the challenge is issued, and the solver addresses the points by the indexes and identifiers already placed in the challenge. It does not draw a new Bridson sample.

## 5. Challenge

`generate_challenge_with` takes a row count, an optional timestamp, and an alphabet count. When the timestamp is omitted, the engine uses the current microsecond. When the classic pool is loaded, row \(i\) is

\[
\mathrm{idx} = (\mathrm{next\_index}+i) \bmod 155,
\]

and the row hash stored in the challenge is `snap.points[idx].id`. The entropy-index modulus is `MAX_ENTROPY_INDEX = 155` in `src/util.rs`. If `point_limit` is 256, indexes 0 through 154 address points that exist, and an index past the last point returns `pool exhausted`. The challenge payload is

\[
\mathcal{C}=\{\tau_{\mathrm{session}}, \{(ID_{i}, i)\}\}.
\]

The point identifiers are public in the challenge. The coordinates stay in the snapshot. The secret rank in the alphabet is not a field of \(\mathcal{C}\).

ETP binds a selected identifier into an artifact when `EntropyEngine::issue` runs. `issue_artifact` in `src/engine/etp.rs` computes

\[
\begin{aligned}
C &= \mathrm{SHA256}(p \mathbin{\|} \tau \mathbin{\|} ID),\\
MAC &= \mathrm{HMAC\text{-}SHA256}_{\mathrm{SHA256}(p)}(C \mathbin{\|} \mathcal{H}_{\mathrm{pool}}),\\
H &= \mathrm{SHA256}(C \mathbin{\|} MAC).
\end{aligned}
\]

The artifact is \(\{ID, C, MAC, H, \tau, \mathcal{H}_{\mathrm{pool}}, p\}\). Issuance consumes the pool in order and stops when `next_index` passes the last identifier. Verification recomputes \(C\), \(MAC\), and \(H\) and rejects an artifact whose pool hash or prime differs from the loaded snapshot. The challenge stage may record this artifact beside \(\mathcal{C}\). The analysis log described in section 8 does not need the MAC. It needs \(\tau\), the offsets, the witnesses, and the validation bit.

## 6. Interpretation

The second call reads \(\mathcal{C}\) and the same snapshot.

For each item \((ID, i)\), the circuit finds the point whose identifier equals \(ID\). The coordinates \((x, y)\) of that point and the challenge timestamp \(\tau_{\mathrm{session}}\) enter the Horner fold of section 3. The resulting column residues are `challenge.offsets` for that line. They are the alphabet rotation at this nonce: the place a catalog rank occupies after the fold, not the rank itself.

The witness residues are the released response at that rotation. In the masked ITPOK step the released word is \(z_t=(y_t+m_t)\bmod q\) with a fresh mask. Under this construction the mask is taken from the same disk and the same \(\tau\), so a later reconstruction with the snapshot and \(\tau\) reproduces \(z_t\) without storing the mask. The written field is `response.witnesses`, the list of released residues. The coordinates, the mask, and the secret rank remain in the process.

`two_way_row_hash` commits the row:

\[
\mathcal{H}_{\mathrm{row}}=\mathrm{SHA256}(\texttt{TWO\_WAY\_ROW\_HASH} \mathbin{\|} \mathrm{idx} \mathbin{\|} \mathrm{values} \mathbin{\|} i \mathbin{\|} p \mathbin{\|} \tau).
\]

The witness payload carries that hash, the round, and the zone. It does not carry \(x\) or \(y\).

## 7. Validation

The witness payload is passed back into the same engine. `validate_proof_payload` requires a `RESPONSE` object and a `PROJECTION` object.

`validate_response` on the classic pool accepts the response when every `row_hash` equals some `snap.points[j].id`. The integer-pool branch instead recomputes the row hash at `resp.session_tau` and searches the grid. The classic branch therefore checks membership of the identifier in the disk. The Horner reconstruction required here additionally recomputes `derive_row_mod_enhanced` at `session_tau` and checks that the offsets in the response equal that recomputation. A response that names a point identifier but carries offsets from a different timestamp fails that check.

`validate_witness_proof` compares the witness zones with the embedded secret through the projection. The combined result is valid only when both checks accept. The validation bit written to the log is 1 when that conjunction holds and 0 otherwise. The bit is bound to \(\tau_{\mathrm{session}}\) because both checks use that timestamp. A constant accept on an honest run, for every secret rank, is the case in which the bit adds no information about which rank was enrolled. A bit that varies with the rank is a different experiment.

## 8. The line written to disk

Each completed pass appends one JSON object and one newline. The file is the analysis log. A separate file may hold the pool snapshot. The analysis log does not contain the snapshot, the coordinates, the seed, or the secret.

```json
{"challenge":{"nonce":"<16 hex of tau>","tau":"<decimal microseconds>","offsets":[30,12,7]},"response":{"witnesses":[4,18,9]},"validation":{"bit":1,"binds":"challenge.nonce"}}
```

`offsets` and `witnesses` have the same length, one entry per alphabet column after the fold. For the three-column moduli the length is 3. An ITPOK reference profile that publishes 64 turns writes 64 residues in each list. The length is a parameter of the profile. The construction of each residue is the same fold.

`validation.binds` is the string `challenge.nonce`, and the nonce value occurs once in the line. The pass bit answers that nonce.

The recorder creates the file only after `validate_proof_payload` returns. A failed validation is either omitted or written with bit 0, and the frequency run declared below uses the lines whose bit is 1. The count of lines is the number of valid transactions. The command accepts that count from 1 upward. The observation-lab gate used for the published page remains 10000, 100000, and 200000.

Suggested command, once the binary exists:

```bash
./observe --count 1000 --out proof-1000.ndjson --stats proof-1000.stats.json
python3 analyze.py proof-1000.ndjson
```

`observe` selects `bin/itpok-observe-darwin-arm64` on Apple silicon and `bin/itpok-observe-linux-amd64` on Linux amd64. Those two executables are the same construction. They are not yet in the tree.

## 9. Frequency and correlation after the file exists

The analyzer reads the ndjson and nothing else. `analyze.py` refuses a path whose components include `grader` or whose name is `enrollment.json`. It does not open the pool snapshot. The checks are properties of the released residues.

**Frequency, the reading of \(D_0\).** For each witness position the analyzer counts residues in \(q\) bins. On the reference profile \(q=70\) and there are 64 positions. The chi-square statistic against equal bins has expectation \(q-1=69\). The pre-registered band in `constants.py` is 160. The plug-in entropy \(\hat H(Z_t)\) of the pooled residues gives

\[
D_0=\log_2 q-\hat H(Z_t).
\]

A modal extractor that guesses the secret symbol by the most frequent residue at each position has expectation \(1/q\) when the residues are uniform. Whole-word hits count lines on which every position matches. \(D_0\) supplies redundancy only when the maximum chi-square exceeds 160 or the match rate leaves \(1/q\pm 0.005\).

**Correlation, the reading of \(D_1\).** Lag-1 Pearson is computed at each position between successive lines. Thirty-two further pairs of positions are drawn once from seed `0x4954504F4B` by splitmix64. That seed chooses which pairs are scored. It is not the disk seed. The pre-registered band is \(8/\sqrt{N}\). \(D_1\) supplies redundancy only when a coefficient exceeds that band.

**Unicity.** Shannon’s approximation is \(U\approx H(K)/D\) with \(D=D_0+D_1\). \(H(K)\) is not measured by the log. When both readings stay inside their null bands, the denominator is not positive on this file, and the sample does not yield a finite unicity distance. That is the finite-sample reading of \(I(X;L_N)=0\) and \(H(X\mid L_N)=H(X)\) under a kernel that ignores the enrolled rank. The detection scale of a \(q\)-bin frequency check is on the order of \(\sqrt{q/N}\). For \(q=70\) and \(N=100000\) that scale is about 0.026. A null result inside that scale does not replace Theorem 4 or Theorem 5 of the model-substitution preprint (Zenodo `10.5281/zenodo.24900852`, Figshare `10.6084/m9.figshare.35235277.v1`).

The pass bit is inside \(L_N\). On a file of honest passes it is constant, so it does not distinguish ranks. A file in which the bit equals a predicate of the rank is the counterexample in which the masked residues can look uniform while the verdict carries the secret. The analyzer reports the bit and does not drop it.

## 10. What a later analysis is allowed to conclude

The written line supports two statements, and only after the binary in this note has produced the file.

The offsets are the Horner residues of a named disk point at the recorded \(\tau\). Rebuilding the circuit with the same snapshot and the same \(\tau\) reproduces those offsets and those witnesses. That is reconstruction.

The frequency and correlation statistics are measurements on the released residues alone. Agreement with the uniform and uncorrelated null means this file did not supply a positive \(D_0\) or \(D_1\). It does not measure the size of the disk. The disk size in the default command is 256 points. The entropy of a secret rank drawn from the 50,050-entry alphabet is a property of that alphabet, \(64\log_2 50050\) bits when 64 ranks are drawn independently. Those two quantities are not interchangeable, and neither is printed by `analyze.py`.

## 11. Sources in the tree

- `eni6ma_entropy_engine/src/engine/poisson.rs` — Bridson sampler.
- `eni6ma_entropy_engine/src/engine/pool.rs` — snapshot, point identifiers, pool hash.
- `eni6ma_entropy_engine/src/engine/nonce.rs` — challenge, witness hash, validation, column moduli.
- `eni6ma_entropy_engine/src/engine/horner_test.rs` — Horner fold and alphabet residues at \(\tau\).
- `eni6ma_entropy_engine/src/engine/etp.rs` — commitment of a point identifier at \(\tau\) to the pool hash.
- `eni6ma_entropy_engine/src/main.rs` — default disk parameters.
- `itpok-observation-lab/analyze.py` and `constants.py` — frequency and correlation checks on a public log.
