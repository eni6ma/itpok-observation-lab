# ENI6MA ITPoK Unified Publication, Submission & Outreach Master Plan

**Date:** 2026-12-07  
**Canonical Profile:** `ITPOK-POISSON-ETP-HORNER-V1` (`64 x 70`, 50,050 UTF-8 catalog)  
**Primary Public Endpoint:** https://proof.eni6ma.net/ieee-nist/performance.html  
**Proof Record Hub:** https://proof.eni6ma.net/ieee-nist/  
**Wasmer Mirror Hub:** https://itpok-observation-lab.wasmer.app/ieee-nist/  
**Public Validation Repository:** https://github.com/eni6ma/itpok-observation-lab  
**Universal Payloads & Channel Specs:** [`docs/UNIVERSAL-PAYLOAD-AND-CHANNEL-VARIANTS.md`](./UNIVERSAL-PAYLOAD-AND-CHANNEL-VARIANTS.md)  

> **Unified Source of Truth:** This document consolidates the full inventory of **what to publish**, **which artifact to submit to each venue**, the **NIST / IEEE / Academic / Web3 / IETF submission directory**, **week-by-week deadlines**, **reviewer framing**, and the **Tier 1–4 podcast outreach playbook**.

---

## 1. Publication & Artifact Inventory (What Is Live vs. What to Publish & Build)

### A. Currently Live / Staged Artifacts (`web/public/ieee-nist/SHA256SUMS.txt` & `docs/publish-staging/`)

| Artifact | Scope & Length | Status & Archive DOIs | Best Usage |
|---|---|---|---|
| **`ENI6MA_Rosario_Wang_ITPoK_Journal_White_Paper.pdf`**<br>`SHA-256: dc554d389bed87524056a615bcb75c0991b88a6b07cf370b8c10330335be4016` (`13 pp.`, `~158 KB`) | Standalone Scientific Journal White Paper: formal unicity ($U \to \infty$), $O(n)$ Horner proofs, Apple M4 Max hardware PMU cycles (`91,580.33` /proof), attack-surface immunity | **PUBLISHED** on Zenodo [`10.5281/zenodo.24950834`](https://doi.org/10.5281/zenodo.24950834) & Figshare [`10.6084/m9.figshare.35243935`](https://doi.org/10.6084/m9.figshare.35243935); live on web hub & GitHub | **Primary artifact** for IACR ePrint, arXiv, NIST forums, IRTF CFRG, `ethresear.ch`, and scientific podcast technical deep dives |
| **`rosario-wang-public-white-paper.pdf`**<br>`SHA-256: 0251f66d886440700101a57745d249f34a3b3693f61bd0f87443855a13dd88fc` (`~81 KB`) | Part I Public White Paper: *Beyond Computational Hardness: Why AI Cannot Discover Information That Does Not Exist in the Channel* | **PUBLISHED** on Zenodo [`10.5281/zenodo.24906268`](https://doi.org/10.5281/zenodo.24906268) & Figshare [`10.6084/m9.figshare.35235634.v1`](https://doi.org/10.6084/m9.figshare.35235634.v1) | Executive & policy intro for CISO teams, IEEE S&P Magazine, FS-ISAC, CISA/DARPA, and narrative podcasts |
| **`ENI6MA_Rosario_Wang_IEEE_NIST_Unicity_Performance_White_Paper.pdf`**<br>`SHA-256: eb12657f2f2649e8cc53df6438c5ed4f35642374b9ba305f4892566d02d658a2` (`42 pp.`, `~341 KB`) | Part II Monograph: eight-chapter IEEE/NIST engineering spec, Chapter IV falsification (`limb[0]`), full empirical validation | **STAGED** in `docs/publish-staging/` (`zenodo-deposit.json`, `figshare-metadata.yaml`); hosted live on `web/public/ieee-nist/` *(prior related IDs: `10.5281/zenodo.24900852`, `10.6084/m9.figshare.35235277.v1`)* | Deep engineering reference, NCCoE / IEEE-SA working-group informational annex, and cryptanalysis audit packet |
| **`ENI6MA_Rosario_Wang_Coupled_White_Paper_Series.pdf`**<br>`SHA-256: 78ea3fb3c6ec92e57e2fb31481a23c0fd0d0b49720e345ac0ca4feaecf705081` (`52 pp.`, `~500 KB`) | Combined Part I + Part II Series Compendium | **HOSTED / STAGED** on `web/public/ieee-nist/` & `docs/publish-staging/` | Complete background dossier for working groups and press/podcast producers |
| **`itpok-verification-kit.zip`**<br>`SHA-256: 461a9046b8a10b76f8e0e57c7ea13509980ccab29eba175a7fa5a7e6129078e8` (`~2.0 MB`) | Reproducible audit kit: unit/leak tests (`tests/test_controls.py`), benchmarks (`tools/benchmark_circuit.py`), `records/` (`benchmark-circuit-arm64.json`, `proof-100000.stats.json`, `analyze-100000.log.txt`, `proof-200.ndjson`, `etp-verify.log.txt`, `wrong-tau.log.txt`) & `observe.wasm` (`~234 KB`) | **LIVE** on web hub & GitHub | **Mandatory companion link** on every technical submission (Artifact Evaluation, `ethresear.ch`, `pqc-forum`, Trail of Bits / HashCloak) |

### B. What Remains to Publish / Generate Before Submissions Go Out

| Item | Action Required | Why It Unblocks Submissions |
|---|---|---|
| **1. Kerckhoffs Prover Source Publication** | Open-source (or publish audited reference crate for) the Rust arithmetic core: `bridson_sample`, `derive_horner_domain`, `mul_add_2p64_mod`, `etp` over $GF(2^{64}) / GF(2^{128})$ | Prevents automatic desk/reviewer rejection on IACR ePrint, `pqc-forum`, IRTF CFRG, `ethresear.ch`, and IEEE TIFS where closed binaries fail Kerckhoffs's principle |
| **2. `IEEEtran` Two-Column LaTeX PDF** | Typeset `docs/ITPOK-JOURNAL-UNICITY-COMPLEXITY-SECURITY-WHITEPAPER.md` into IEEE `IEEEtran` two-column format | Required/expected by **IEEE TIT**, **IEEE TIFS**, **IEEE TDSC**, and **IEEE Access** ScholarOne intake |
| **3. Double-Blind Anonymized PDF + Artifact Mirror** | Strip author names, ORCID, `eni6ma.net` domains, and non-anonymous GitHub URLs into an anonymous archive | Mandatory for double-blind peer review at **ACM CCS 2027** and **USENIX Security 2027** |
| **4. Finalize Staged Part II Deposit (Optional Companion DOI)** | Complete upload/publish of `docs/publish-staging/zenodo-deposit.json` & `figshare-metadata.yaml` if Part II (`42 pp.`) should carry its own standalone Zenodo/Figshare version DOI distinct from `10.5281/zenodo.24950834` | Cleanly resolves citations if you attach Part II alongside the 13-page Journal White Paper |
| **5. Secure `cs.CR` arXiv Endorsement** | Request endorsement from an established `cs.CR` / `cs.IT` author | Unlocks immediate cross-listed `cs.CR` + `cs.IT` arXiv indexing (required for first-time `cs.CR` submitters) |

---

## 2. Week-by-Week Execution Roadmap (Starting Dec 7, 2026)

1. **Days 1–3 (Pre-Submission Gate):**
   - Publish (or commit audit access for) the Rust prover core + generate the `IEEEtran` two-column PDF from the 13-page Journal White Paper.
   - Lock `itpok-verification-kit.zip` and verify `SHA256SUMS.txt` integrity (`shasum -a 256 -c SHA256SUMS.txt`).
2. **Week 1 (Dec 7–13 — Immediate Zero-Gatekeeping Intake):**
   - **IACR ePrint (`eprint.iacr.org`):** Upload the 13-page `ENI6MA_Rosario_Wang_ITPoK_Journal_White_Paper.pdf` citing Zenodo `10.5281/zenodo.24950834`, Figshare `10.6084/m9.figshare.35243935`, and `itpok-verification-kit.zip`.
   - **arXiv (`cs.CR` + `cs.IT`):** Submit cross-listed preprint once endorsement clears.
   - **IEEE Journal Submission (`authorcenter.ieee.org`):** Submit the `IEEEtran` two-column PDF to **IEEE TIFS**, **IEEE TIT**, or **IEEE Access** (fast open-access review).
   - **Ethereum Research (`ethresear.ch`):** Publish benchmark & falsification thread in **Cryptography / Post-Quantum**, accurately scoped to designated-verifier P2P/RPC/sequencer/session authentication (`22.73 µs` native, `30.68 µs` WASM, `457,606 /s` on 14 cores).
3. **Weeks 2–4 (Mid–Late December — NIST, IETF, IEEE-SA & Podcast Outreach):**
   - Send focused technical briefs linking `10.5281/zenodo.24950834` and the 60-second CLI repro to **`pec-forum@list.nist.gov`**, **`pqc-forum@list.nist.gov`**, **`mptc-forum@list.nist.gov`**, **`crypto-privacy@nist.gov`**, **`pqc-comments@nist.gov`**, **NCCoE PQC CoI**, **IRTF CFRG (`cfrg@irtf.org`)**, **IETF PQUIP (`pqc@ietf.org`)**, **ZKProof.org**, and **IEEE P1943 / P3172 / P1947 / P3205**.
   - Begin Tier 1–2 **podcast outreach** (Security Cryptography Whatever, Zero Knowledge Podcast, ZK Hack, The Post-Quantum World, Root Causes) using the ~150-word pitch in Section 6.
4. **Late December – January 2027 (Major Peer-Reviewed Conferences):**
   - **ACM CCS 2027 (Atlanta, Oct 11–15, 2027):** Cycle 1 Abstract due **Jan 7, 2027**; Full Paper due **Jan 14, 2027** *(Cycle 2: Apr 22 / Apr 29, 2027)*.
   - **USENIX Security 2027 (Denver, Aug 11–13, 2027):** Cycle 2 Mandatory Registration due **Jan 19, 2027**; Full Paper due **Jan 26, 2027**.
   - **Real World Crypto (RWC 2027 / 2028):** Contributed-talk CFP for RWC 2027 (Seattle, Apr 5–7, 2027) closed **Oct 15, 2026**; monitor RWC 2027 lightning talks/workshops and queue a full proposal for **RWC 2028**.

---

## 3. Complete Submission Matrix: Which Target Gets What

### Tier 1: NIST (Direct Standards & Cryptography Groups)

| Target Group | Submission / Contact Path | What to Send / Submit | Why They Matter |
|---|---|---|---|
| **NIST Privacy-Enhancing Cryptography (PEC)** | `crypto-privacy@nist.gov` & `pec-forum@list.nist.gov` | 13-pp. Journal White Paper (`10.5281/zenodo.24950834`) + 1-page note on $I(X; L_N \mid B) = 0$ + `itpok-verification-kit.zip` link | Closest NIST home for proofs of knowledge, zero-information channels, and privacy-preserving authentication. |
| **NIST PQC Forum & Comments** | `pqc-forum@list.nist.gov`, `pqc-comments@nist.gov`, `andrew.regenscheid@nist.gov`, `csrc-inquiry@nist.gov` | Technical note positioning designated-verifier ITPoK as a Shor-immune complement to FIPS 203/204/205 (`2.17×–14.63×` faster than OpenSSL ECDSA/Ed25519/RSA round-trips) | Read daily by NIST PQC leads, NSA cryptographers, and lattice/hash researchers tied to NIST IR 8547 deprecation timelines. |
| **NIST Multi-Party Threshold Cryptography (MPTC)** | `mptc-forum@list.nist.gov` | Short technical note on threshold/sharded splitting of the $70$-fiber permutation $d$ and Bridson domain across verifier enclaves | Active NIST forum on distributed secret-sharing authentication and non-standard symmetric/IT primitives. |
| **NIST NCCoE Migration to PQC** | `nccoe.nist.gov/projects/migration-post-quantum-cryptography` | 13-pp. Journal White Paper + 42-pp. Part II Monograph + `itpok-verification-kit.zip` as informational contribution | Bridges NIST SP 1800-38 migration architecture to enterprise deployments and practical tooling. |
| **NIST Digital Identity Guidelines (SP 800-63)** | CSRC Digital Identity public comment channel | Concise brief on verifier-bound authentication for federal AAL2/AAL3 workflows | Governs federal digital authentication assurance where zero-import `30.68 µs` WASM verification fits naturally. |

### Tier 2: IEEE (Journals, Conferences & Standards Working Groups)

| Target Group | Submission / Contact Path | What to Submit | Why They Matter |
|---|---|---|---|
| **IEEE Transactions on Information Theory (TIT)** | `mc.manuscriptcentral.com/t-it` (`itsoc.org`) | **`IEEEtran` 2-col PDF** of the Journal White Paper emphasizing Theorems on $U \to \infty$, DPI/Holevo invariance, and Miller–Madow chi-square bounds | Flagship Shannon-theory archival journal. |
| **IEEE Transactions on Information Forensics & Security (TIFS)** | `https://authorcenter.ieee.org/` / ScholarOne (rolling) | **`IEEEtran` 2-col PDF** + GitHub / `itpok-verification-kit.zip` artifact link spotlighting `tests/test_controls.py`, Chapter IV `limb[0]` falsification, and `91,580.33` cycles/proof telemetry | Top peer-reviewed IEEE journal for authentication protocols, statistical verification, and side-channel/transcript audits. |
| **IEEE Transactions on Dependable & Secure Computing (TDSC)** | `https://authorcenter.ieee.org/` (rolling) | **`IEEEtran` 2-col PDF** focusing on constant-time bounds, L1D `64 KiB` cache behavior (`4.42–4.45` IPC), and falsification harnesses | Strong systems-and-security reliability audience. |
| **IEEE Access** | `https://ieeeaccess.ieee.org/` (rolling open-access) | **`IEEEtran` 2-col PDF** + verification kit | Rapid ~4–6 week open-access peer-reviewed IEEE Xplore DOI. |
| **IEEE Security & Privacy Magazine** | IEEE Computer Society portal (`computer.org`) | **6-page synthesis** combining Part I (`10.5281/zenodo.24906268`) with Part II / PMU empirical results | High-visibility bimonthly read by CISOs, standards leads, and applied security engineers. |
| **IEEE Symposium on Security & Privacy (S&P / "Oakland")** | Rolling multi-cycle HotCRP (`sp2027.ieee-security.org`) | **Double-blind anonymized PDF** + anonymous artifact bundle | Premier academic security conference. |
| **IEEE-SA Working Groups (`P1943`, `P3172`, `P1947`, `P3205`)** | IEEE-SA Working Group participation / guest briefing | 13-pp. Journal White Paper + 52-pp. Coupled Series PDF + live WASM demo | Covers Post-Quantum Network Security (`P1943`), PQC Migration (`P3172`), Quantum Cybersecurity (`P1947`), and Blockchain Interop (`P3205`). |

### Tier 3: Academic Preprints & Peer-Reviewed Security Conferences

| Target Group | Submission / Contact Path | What to Submit & Deadline | Why They Matter |
|---|---|---|---|
| **IACR Cryptology ePrint Archive** | `eprint.iacr.org` | 13-pp. Journal White Paper PDF + Kerckhoffs source pointer *(Submit Week 1; 1–3 day screening)* | Daily feed for working cryptographers worldwide; non-exclusive with journals. |
| **arXiv (`cs.CR` + `cs.IT` cross-list)** | `arxiv.org` | LaTeX/PDF of 13-pp. Journal White Paper referencing Zenodo `10.5281/zenodo.24950834` *(Requires `cs.CR` endorsement)* | Indexed by Google Scholar & Semantic Scholar; encouraged by IEEE Information Theory Society. |
| **USENIX Security 2027** (Denver, Aug 11–13, 2027) | HotCRP submission | **Anonymized PDF + Artifact Evaluation bundle** — Cycle 2 Reg: **Jan 19, 2027** · Paper: **Jan 26, 2027** | Ideal for Apple M4 Max PMU counters, zero-import WASM (`30.68 µs`), and reproducible test harness badges. |
| **ACM CCS 2027** (Atlanta, Oct 11–15, 2027) | HotCRP submission | **Anonymized PDF + Artifact bundle** — Cycle 1 Abs: **Jan 7**, Paper: **Jan 14, 2027** *(Cycle 2: Apr 22 / Apr 29, 2027)* | Flagship ACM security conference with strong applied-crypto & PQC track. |
| **IACR CHES / TCC / CRYPTO / EUROCRYPT** | `iacr.org` seasonal CFPs | Formalized domain-specific submission (**CHES** for ARMv8.4 / Horner microarchitecture; **TCC / CRYPTO** for UC/active-oracle model) | Highest-prestige cryptographic sub-discipline conferences. |
| **Real World Crypto (RWC 2027 / 2028) & IEEE EuroS&P** | `rwc.iacr.org` / `ieee-security.org` | Note: RWC 2027 contributed talks closed Oct 15, 2026; target RWC 2027 lightning talks & **RWC 2028** | Top venue for production cryptography speed & engineering bug stories. |

### Tier 4: Ethereum, ZK & High-Speed Web3 Cryptography Organizations

| Target Group | Submission / Contact Path | What to Send & Exact Framing | Why They Matter |
|---|---|---|---|
| **Ethereum Research (`ethresear.ch`)** | Post under Cryptography / Post-Quantum | Link Journal DOI (`10.5281/zenodo.24950834`) + `logs/benchmark-circuit-arm64.json` + `tests/test_controls.py` *(Pairwise transport, sequencer, RPC, session-key & TEE/MPC auth at `22.73 µs` / `457,606 /s` vs. `leanSig`/`leanXMSS` L1 broadcast signatures where folding hits ~7.1M R1CS constraints/sig)* | Primary venue for Ethereum core PQC researchers. |
| **Ethereum Foundation Post-Quantum & Lean Ethereum / PSE** | `pq.ethereum.org` & `pse.dev` | 13-pp. Journal White Paper + zero-import `observe.wasm` (`234 KB`, `30.68 µs` / `32,596 /s`) | Actively benchmarking fast PQC auth & browser WASM verifiers. |
| **ZKProof Standards** | `zkproof.org` (Working Groups / Community Proposals; ZKProof 8 held May 2026, ZKProof 9 TBD) | Technical comparison note positioning $O(n)$ designated-verifier ITPoK (`~522 B`) alongside Groth16 / PLONK / Bulletproofs / STARKs | Standardizes PoK security models and verifier benchmarking. |
| **0xPARC & Privacy & Scaling Explorations (PSE)** | GitHub / Discord / research outreach | Live WASM verifier (`itpok-observation-lab.wasmer.app`) + `observe.wasm` | Core community building client-side WASM proofs. |
| **Solana / Anza / Firedancer & Sui / Aptos / StarkWare / Polygon** | Research & security engineering teams | Short benchmark memo highlighting `457,606 proofs/s` (14 cores), `1.88 MiB` RAM, validator/RPC/cross-chain auth | Focused on microsecond verification bottlenecks and Move/WASM crypto. |
| **HashCloak / Trail of Bits / Least Authority** | Independent crypto audit outreach | 13-pp. paper + 42-pp. spec + Rust prover source + `itpok-verification-kit.zip` for external cryptanalysis challenge | Independent third-party review establishes institutional credibility. |

### Tier 5: Internet Protocols, Identity & Post-Quantum Alliances

| Target Group | Submission / Contact Path | What to Send / Submit | Why They Matter |
|---|---|---|---|
| **IRTF Crypto Forum Research Group (CFRG)** | `cfrg@irtf.org` / IETF Datatracker | 13-pp. Journal White Paper + open Rust algorithmic spec (post-Kerckhoffs step) | Gatekeeper for cryptographic primitives entering IETF standards. |
| **IETF PQUIP, WIMSE, OAuth & TIGRESS** | `pqc@ietf.org` & `datatracker.ietf.org` | Protocol brief on ephemeral proof-of-possession, workload identity (`WIMSE`), and credential transfer at `22.73 µs` per request | Operational homes for post-quantum TLS, workload auth, and token binding. |
| **Linux Foundation PQCA (Open Quantum Safe)** | `pqca.org` | Benchmarking comparison note & open C/Rust/WASM harness | IBM/AWS/Google/Cisco/SandboxAQ consortium maintaining PQC benchmarks. |
| **Cloud Security Alliance (CSA) QSSWG** | `cloudsecurityalliance.org` | 13-pp. Journal White Paper + Part I (`10.5281/zenodo.24906268`) | Cloud security & CISO post-quantum migration architectures. |
| **FIDO Alliance, W3C WebAuthn WG & OpenID Foundation** | `fidoalliance.org`, `w3.org`, `openid.net` | Exploratory brief for constrained authenticators/TPMs where ML-DSA signature/RAM overhead is tight | Owns WebAuthn/Passkeys and web federated identity standards. |
| **Cloudflare Research** | `research.cloudflare.com` | Zero-import `observe.wasm` benchmark (`30.68 µs`, `234 KB`) + OpenSSL comparison | Evaluates PQC auth latency directly applicable to Workers and edge TLS. |
| **FS-ISAC & CISA / DHS S&T / DARPA I2O** | `fsisac.com` / BAAs & PQC advisories | Part I + Journal White Paper + Part II coupled PDF (`ENI6MA_Rosario_Wang_Coupled_White_Paper_Series.pdf`) | Banking/federal groups evaluating sub-millisecond harvest-now-decrypt-later defenses. |

---

## 4. Crucial Framing Rules & 60-Second Verification Workflow

Lead every submission with **exact primitive scope**, **adversarial rigor**, and **reproducible hardware evidence**:

1. **State the exact primitive class in sentence 1:** Designated-verifier information-theoretic proof-of-knowledge (`ITPOK-POISSON-ETP-HORNER-V1`, $64 \times 70$ fiber projection over a 50,050-entry UTF-8 catalog, $O(n)$ Horner evaluation over $\mathbb{Z}_{70}^{64}$), distinct from broadcast public-key signatures and general NP ZK-SNARKs.
2. **Separate the formal withheld-pad model from the deterministic lab binary (§2.4):** Clearly distinguish the ideal withheld-pad Shannon theorem ($I(X; L_N \mid B) = 0$, $U \to \infty$, $H(K) \approx 999.1093$ bits, $\Pr[\text{forge}] = 70^{-64} \approx 8.1983 \times 10^{-119}$) from the deterministic verification binary (`itpok-observe` ChaCha20/SHA-512 PRF / `observe.wasm`) published strictly for empirical throughput and statistical uniformity auditing.
3. **Lead with the Chapter IV falsification catch (`tests/test_controls.py`):** Show how the pre-registered test harness caught and eliminated a real Horner `limb[0]` linear-shift correlation defect (`-0.34` / `max_pair_abs_r = 0.0881` down to `0.007364 <= 0.025298`, `GRADE PASS`, `INSIDE_NULL = True`, max position $\chi^2 = 101.8242 \le 160$, zero whole-word extractor hits).
4. **Cite hardware PMU & OpenSSL comparison numbers (`Apple M4 Max` via `/usr/bin/time -l`):**
   - `91,580.33` CPU cycles/proof (`1,430.94` cycles/column), `404,848.88` instructions/proof at `4.42–4.45` IPC inside `64 KiB` L1D cache (`~1.88 MiB` peak RAM).
   - `22.73 ± 0.08 µs/proof` native (`44,000 proofs/s` 1-core; `457,606 proofs/s` across 14 cores) and `30.68 ± 0.08 µs/proof` (`32,596 proofs/s`, `234 KB` zero-import `observe.wasm`).
   - `2.17x` faster than same-machine OpenSSL ECDSA P-256, `2.34x` faster than Ed25519, and `14.63x` faster than RSA-2048 round-trips.
5. **Put the 60-second verification commands up front:**
   ```bash
   shasum -a 256 -c SHA256SUMS.txt
   python3 -m unittest discover -s tests -p "test_*.py" -v
   python3 tools/benchmark_circuit.py --trials 5
   /usr/bin/time -l bin/itpok-observe
   ```

---

## 5. Candidate Cybersecurity, Cryptography, Post-Quantum & Protocol Podcasts

### Tier 1: Pure Cryptography, Post-Quantum & Zero-Knowledge Shows (Highest Fit)

| Podcast | Hosts / Affiliation | Focus | Best Artifact & Pitch Angle |
|---|---|---|---|
| **Security Cryptography Whatever** | Deirdre Connolly (SandboxAQ), Thomas Ptacek (Fly.io), David Adrian *(also Jean-Paul Aumasson)* | Working cryptographers, TLS/PQC protocols, implementation bugs | Send Journal PDF + `tests/test_controls.py`. Pitch §2.4 transparency, pairwise vs. public signatures, and how Chapter IV falsification caught & fixed the `limb[0]` bias (`-0.34 -> 0.007364`). |
| **Zero Knowledge Podcast** | Anna Rose (`zeroknowledge.fm`) | ZK research, post-quantum Ethereum (`leanVM`/`leanSig`), MPC | Send Journal PDF + WASM lab link. Contrast $O(n)$ Horner (`91,580` cycles, zero NTTs/pairings) and `U = ∞` channels vs. recursive STARK/SNARK PQ folding overhead. |
| **ZK Hack / ZK Whiteboard Sessions** | Anna Rose & rotating researchers (incl. David Wong / `zkSecurity`) | Hands-on proof-system auditing (`BN254`, `PLONK`, `STARKs`) | Invite live cryptanalysis of `100K` NDJSON transcript + `observe.wasm` and walk through GF arithmetic & transcript bias elimination. |
| **The Post-Quantum World** | Konstantinos Karagiannis (Protiviti) | Enterprise PQC transitions, NIST tracking, quantum threat mitigation | Send Journal PDF + Part I DOI. Frame `U = ∞` designated-verifier auth as a Shor-immune symmetric/OTP-style primitive running `2.17x–14.63x` faster than OpenSSL PKI. |
| **Root Causes: A PKI and Security Podcast** | Tim Callan & Jason Soroko (Sectigo) | PKI, X.509, CA roots, short-lived certs & PQC migration | Contrast `U <= 1` PKI signatures (and shrinking token TTLs) against continuous `22.73 µs` verifier-bound proofs (`457,606 /s` on 14 cores). |

### Tier 2: Ethereum, Protocol & Web3 Infrastructure Shows

| Podcast | Platform / Focus | Audience | Best Artifact & Pitch Angle |
|---|---|---|---|
| **Unchained** | Flagship Web3 journalism & core R&D panels | Protocol founders, L1/L2 & wallet teams | Post-AI & post-quantum resilience in RPC, relayer, custodian, and P2P session authentication without signature bloat. |
| **Bankless** | Ethereum ecosystem & technical R&D episodes | Ethereum builders & community | Why not every PQ bottleneck requires L1 consensus folding — pairwise/session auth already runs at `457,606 proofs/s`. |
| **Bell Curve** | Blockworks Research (protocol infra & MEV) | Rollup, sequencer & validator engineers | Sequencer/relayer/validator-mesh authentication economics: `2.17x` faster than ECDSA P-256 at `91,580` cycles/proof. |

### Tier 3: Deep Systems, Security Engineering & Applied Infosec Shows

| Podcast | Hosts / Network | Audience | Best Artifact & Pitch Angle |
|---|---|---|---|
| **Security Now** | Steve Gibson & Leo Laporte (TWiT) | Deep-dive technical practitioners | Send 13-pp. Journal PDF + interactive WASM verifier; break down Shannon $U = H(K)/D$, `70^{-64}` bounds, and Miller–Madow chi-square validation. |
| **Oxide and Friends** | Bryan Cantrill & Adam Leventhal (Oxide Computer Company) | Systems engineers, Rust & silicon performance specialists | Microarchitectural deep dive: fitting `disk_len = 256` inside `64 KiB` L1D cache at `4.42–4.45` IPC (`404,848` insns in `91,580` cycles, `~1.88 MiB` RAM) and `234 KB` zero-import WASM (`30.68 µs`). |
| **Risky Business** | Patrick Gray | Infosec & threat-intel practitioners | Lead with epistemic discipline (§2.4 ChaCha20 CLI vs. physical withheld pad) + practical harvest-now-decrypt-later mitigation with zero latency penalty. |
| **Absolute AppSec** | Ken Johnson & Seth Law | AppSec architects & pentesters | Replace static bearer JWTs/session cookies with per-request nonce-bound proofs at `22.73 µs` latency and `~522 B` JSON payloads. |
| **Paul's Security Weekly** | Paul Asadoorian | Enterprise defenders & red/blue teams | Cryptanalytic attack-surface immunity (Grover vs. Shor, trapdoor elimination, live `itpok-verification-kit.zip` demo). |
| **Software Engineering Daily** | Independent engineering hosts | Production cloud, Rust & WASM developers | Shipping a deterministic `30.68 µs` zero-import WebAssembly cryptographic verifier across native and browser targets. |

### Tier 4: Narrative Cybersecurity, Privacy & Math Communication Shows

| Podcast | Hosts / Focus | Audience | Best Artifact & Pitch Angle |
|---|---|---|---|
| **CyberWire Daily** | N2K CyberWire editorial team | CISOs, federal/DoD security leaders | Concise research briefing pegged to Zenodo/Figshare DOI release and IEEE/NIST submission milestones. |
| **The Privacy, Security & OSINT Show** | Michael Bazzell | Privacy & OpSec practitioners | Pitch once HTTP6/consumer client tools ship, highlighting zero transcript leakage ($I(X; L_N \mid B) = 0$) under withheld masks. |
| **Darknet Diaries** | Jack Rhysider | Broad cyber storytelling audience | *Hold for a future narrative hook* once independently bug-bounty/peer-reviewed (breaking vs. defending real auth protocols). |
| **Breaking Math** | Gabe Perez-Giz | Math-literate STEM audience | Intuitive explanation of Claude Shannon's 1949 unicity distance, information-theoretic secrecy vs. hardness assumptions, and $O(n)$ Horner evaluation. |

---

## 6. Copy-Paste Submission & Outreach Templates

### A. Podcast & Technical Community Outreach (~150 Words)

> **Subject:** Benchmark & Falsification Audit: Designated-Verifier ITPoK ($O(n)$ Horner, `91,580` cycles / `22.73 µs` native, `30.68 µs` WASM)  
>  
> We published a standalone 13-page technical white paper (**Zenodo DOI:** `10.5281/zenodo.24950834` | **Figshare DOI:** `10.6084/m9.figshare.35243935`) alongside a reproducible observation kit (`itpok-verification-kit.zip`) analyzing the Rosario–Wang designated-verifier Information-Theoretic Proof-of-Knowledge (`ITPOK-POISSON-ETP-HORNER-V1`, $64 \times 70$ / 50,050 UTF-8 catalog).  
>  
> **Clarifying the primitive:** This is pairwise/designated-verifier authentication ($I(X; L_N \mid B) = 0$, $U \to \infty$, $\Pr[\text{forge}] = 70^{-64}$ under withheld masks), not a broadcast public-key signature or general NP SNARK—so Shor/Grover key-recovery and algebraic trapdoor reductions do not apply beyond symmetric pad entropy.  
>  
> **Hardware & falsification evidence:** On Apple M4 Max (`/usr/bin/time -l`), `itpok-observe` executes in **91,580.33 cycles** (`404,848.88` insns, `4.42–4.45` IPC, `~1.88 MiB` RAM) — `22.73 ± 0.08 µs/proof` native (`457,606 /s` on 14 cores) and `30.68 ± 0.08 µs` (`32,596 /s`) zero-import WASM (`2.17x–14.63x` faster than same-machine OpenSSL ECDSA/Ed25519/RSA round-trips). In Chapter IV, our pre-registered harness also caught and eliminated a `-0.34` Horner `limb[0]` shift correlation down to `0.007364`.  
>  
> **Live hub & 60s repro:** https://proof.eni6ma.net/ieee-nist/performance.html | Mirror: https://itpok-observation-lab.wasmer.app/ieee-nist/ | Repo: https://github.com/eni6ma/itpok-observation-lab  

### B. Standards Group Opening Note (NIST PEC / PQC / MPTC, IRTF CFRG, IEEE-SA)

> **Subject:** Technical Contribution Notice: Designated-Verifier $O(n)$ Information-Theoretic PoK (`ITPOK-POISSON-ETP-HORNER-V1`) & Reproducible Observation Kit  
>  
> We invite cryptanalytic review of our standalone monograph ([Zenodo `10.5281/zenodo.24950834`](https://doi.org/10.5281/zenodo.24950834) · [Figshare `10.6084/m9.figshare.35243935`](https://doi.org/10.6084/m9.figshare.35243935)) characterizing a designated-verifier proof-of-knowledge over $\mathbb{Z}_{70}^{64}$ intended strictly as a pairwise/verifier-bound complement to NIST FIPS 203/204/205 public-key standards (e.g., high-frequency session, workload, enclave, and telemetry authentication).  
>  
> Rather than relying on computational lattice/curve assumptions ($U \le 1$), withheld-pad executions conserve prior equivocation ($I(X; L_N \mid B) = 0$, $U \to \infty$) while achieving `91,580.33` CPU cycles/proof (`22.73 µs` native; `30.68 µs` zero-import WASM) on Apple M4 Max. All statistical uniformity gates, positive leak controls (`tests/test_controls.py`), SHA-256 manifests (`SHA256SUMS.txt`), and benchmark artifacts are archived at https://proof.eni6ma.net/ieee-nist/ and https://github.com/eni6ma/itpok-observation-lab.  
