# Hacker News Submission Package: ENI6MA / Rosario–Wang ITPoK

**Primary Submission URL:** `https://proof.eni6ma.net/`  
**Direct Contact:** `soltrinox@gmail.com`  
**Repository & Kit:** `https://github.com/eni6ma/itpok-observation-lab`

> **HN Submission Tip:** On `news.ycombinator.com/submit`, Hacker News limits **text** to `4,000` characters (`<= 80` chars for **title**). The body below is **`3,598` characters (`3,627` CRLF)**. Paste it directly into a **Text Post** (leaving **url** blank) OR submit `https://proof.eni6ma.net/` in **url** and post the body immediately as the opening author comment.

---

## Bold Title Options (Verified <= 80 Characters)

- **Top Pick (`76` chars):** `Show HN: Authentication That Leaks Zero Bits – 14x Faster Than RSA (22.7 µs)`
- **Alternative 1 (`70` chars):** `Show HN: Goodbye Math Puzzles – Zero-Leakage Auth in 22.7 µs (14x RSA)`
- **Alternative 2 (`66` chars):** `Show HN: Beyond P-256 – Zero-Information Authentication in 22.7 µs`
- **Alternative 3 (`73` chars):** `Show HN: Authentication Immune to AI and Shor, Running at 457k Proofs/Sec`
- **Alternative 4 (`71` chars):** `Show HN: Authentication With Zero Transcript Leakage at 457k Proofs/Sec`

---

## Full Ready-to-Paste Hacker News Post (`3,598` chars / `3,627` CRLF)

```text
Live laboratory: https://proof.eni6ma.net/
Source, kit & tests: https://github.com/eni6ma/itpok-observation-lab
Direct email: soltrinox@gmail.com

In one week (Dec 2-5, 2026), three cybersecurity alarms hit back to back: the NSA urged immediate PQC transition; Chrome moved to distrust ECDSA P-256 CA keys starting March 15, 2027; and OpenAI and Anthropic jointly confirmed unreleased AI models uncovered underlying mathematical weaknesses in cryptography protecting today's internet.

Here is the deeper problem across existing crypto systems: almost every deployed authentication primitive -- RSA, ECDSA, Ed25519, BLS -- bets long-term trust on computational hardness. Any protocol whose wire transcript carries extractable mathematical redundancy gives recorded traffic ("harvest-now, decrypt-later") to future quantum machines and AI pattern extractors. Worse, current post-quantum replacements force multi-kilobyte signatures, heavy RAM, and steep CPU overhead onto every handshake.

For blockchains and crypto coins, that crisis hits twice:
Networks securing trillions in custody, wallet signers, validator meshes, sequencers, bridges, and RPC relays rely heavily on ECDSA/BLS. Post-quantum consensus proposals face kilobyte signature bloat and millions of folding constraints, threatening throughput, fees, and light clients. While L1 broadcast blocks require public consensus signatures, the vast surrounding coin infrastructure -- custodian-to-exchange links, P2P validator transport, wallet-to-RPC sessions, relayers, and TEE/MPC nodes -- does NOT need public consensus PKI at all.

Introducing ENI6MA and the Rosario-Wang Information-Theoretic Proof of Knowledge (ITPoK), profile ITPOK-POISSON-ETP-HORNER-V1 (64 x 70 fiber projection, 50,050-entry UTF-8 catalog):

- Zero leakage under withheld masks: Conditional mutual information vanishes identically across transcripts, I(X; T_1, ..., T_N | B) = 0, conserving the full 999.1093-bit prior, driving Shannon unicity U -> infinity, and bounding blind forgery at 70^-64 (~8.1983 x 10^-119). No factoring, curves, pairings, or lattices exist in the transcript for AI or Shor to break.
- O(n) hardware speed: On Apple M4 Max PMU (/usr/bin/time -l), each ~522 B proof completes in 91,580.33 cycles (404,848.88 insns, 4.42-4.45 IPC in 64 KiB L1D cache, ~1.88 MiB RAM) -- 22.73 us native 1-core (44,000/s) and 457,606 proofs/s on 14 cores, plus 30.68 us in zero-import 239 KB (~234 KiB) WASM. That beats same-machine OpenSSL 3.0.16 ECDSA P-256 (2.17x), Ed25519 (2.34x), and RSA-2048 (14.63x).

Strict honesty boundaries upfront:
1. Scope: ITPoK secures pairwise / designated-verifier links (wallets, RPCs, exchanges, validators, APIs), NOT L1 broadcast consensus signatures or CA roots.
2. Falsification: Section 2.4 separates ideal withheld-pad secrecy from our deterministic ChaCha20/SHA-512 benchmark binary. Pre-release leak tests (tests/test_controls.py) caught a real limb[0] shift bias (0.0881 / -0.34), eliminated cleanly to 0.007364 (max chi^2 = 101.8242 <= 160, GRADE PASS).

Authors of our ITPoK papers (ENI6MA & Rosario Cybernetics):
Frank Dylan Rosario, Lin Grant Wang, Octavia Sulea, Francisco Perez, Taher Elgamal, and Lucas Root.

DOIs: https://doi.org/10.5281/zenodo.24950834 | Figshare: https://doi.org/10.6084/m9.figshare.35243935 | Part I: https://doi.org/10.5281/zenodo.24906268

Try the live lab, pull source & itpok-verification-kit.zip on GitHub, verify SHA256SUMS.txt, and try breaking our controls:
  https://proof.eni6ma.net/
  https://github.com/eni6ma/itpok-observation-lab

Reach out directly: soltrinox@gmail.com
```
