# ENI6MA / Rosario–Wang ITPoK: Academic Journals, Standards Groups, Research Communities & Podcast Outreach Directory

**Document Reference:** Standalone Scientific Journal Monograph ([Zenodo `10.5281/zenodo.24950834`](https://doi.org/10.5281/zenodo.24950834) · [Figshare `10.6084/m9.figshare.35243935`](https://doi.org/10.6084/m9.figshare.35243935))  
**Profile:** `ITPOK-POISSON-ETP-HORNER-V1`  
**Validation Repository:** [github.com/eni6ma/itpok-observation-lab](https://github.com/eni6ma/itpok-observation-lab) · **Live Portal:** [itpok-observation-lab.wasmer.app/ieee-nist/](https://itpok-observation-lab.wasmer.app/ieee-nist/)

---

## Part I — Submission Targets: NIST, IEEE, Ethereum, Cryptographic Venues & Standards Groups

### First: Two Pre-Submission Moves (This Week)

1. **Publish the Rust Prover Reference Source (or Pre-Announce Audit Access):** Cryptographers on NIST `pqc-forum`, IACR ePrint, IEEE TIFS, and `ethresear.ch` enforce **Kerckhoffs's principle**. Expect pushback if `bin/itpok-observe` remains binary-only; opening the core (`bridson_sample`, `derive_horner_domain`, `mul_add_2p64_mod`, `etp`) or spotlighting §2.4 (ideal withheld-pad vs. deterministic ChaCha20/SHA-512 reproducibility binary) prevents premature rejection.
2. **Prepare Two Formatting Variants From the Manuscript:**
   - **IEEE Two-Column (`IEEEtran` LaTeX PDF)** for IEEE journals (`https://authorcenter.ieee.org/`).
   - **Anonymized Double-Blind PDF** for USENIX Security 2027 (Cycle 2 full paper due **Jan 26, 2027**) and ACM CCS 2027 (Cycle 1 full paper due **Jan 14, 2027**).

### Tier 1 — Submit This Week (Instant / Rolling Intake)

| Organization / Venue | Submission Channel / Portal | Why It Matters & How to Frame It |
|---|---|---|
| **IACR Cryptology ePrint Archive** | `https://eprint.iacr.org/` | Premier daily feed read by NIST, IEEE, IETF, and Ethereum cryptographers (typically 1–3 day screening, non-exclusive with journals). |
| **arXiv (`cs.CR` + `cs.IT`)** | `https://arxiv.org/` *(needs first-time `cs.CR` endorsement)* | Explicitly encouraged by IEEE Information Theory Society prior to or alongside journal submission; cross-lists Information Theory & Crypto. |
| **IEEE Transactions on Information Theory (TIT)** | [IEEE Author Portal](https://authorcenter.ieee.org/) (`itsoc.org`) | Flagship archival venue for Shannon unicity divergence ($U \to \infty$), DPI / Holevo invariance, and Miller–Madow bias proofs. |
| **IEEE Transactions on Information Forensics & Security (TIFS)** | [IEEE Author Portal](https://authorcenter.ieee.org/) | Best archival security-engineering fit for falsification controls (`tests/test_controls.py`), PMU cycles (`91,580` /proof), and `limb[0]` defect detection. |
| **IEEE Access** | [IEEE Access Guidelines](https://ieeeaccess.ieee.org/) / Author Portal | Fastest peer-reviewed IEEE journal turnaround (weeks rather than months), open access, indexed in IEEE Xplore. |
| **Ethereum Research (`ethresear.ch`)** | `https://ethresear.ch/` (Cryptography / Post-Quantum / Account Abstraction) | Post in active PQC & `leanVM` / EIP threads (**frame accurately**: designated-verifier `22.73 µs` proof generation does *not* replace public L1 consensus signatures like BLS/ECDSA; pitch it for ultra-fast Shor-immune **sequencer/RPC/relayer/session-key auth, TEE-MPC co-signing, and state-channel proofs** avoiding 3–17 KB PQ signature bloat & 7M+ R1CS constraint folding overhead). |

### Tier 2 — Direct Outreach This Month (NIST, IETF/IRTF, & Standards Working Groups)

| Organization / Working Group | Channel / Contact | Target Angle |
|---|---|---|
| **NIST Post-Quantum Cryptography (PQC)** | `pqc-forum@list.nist.gov` · `pqc-comments@nist.gov` | Introduce `ITPOK-POISSON-ETP-HORNER-V1` as a **designated-verifier, zero-information complement** to FIPS 203/204/205 (`2.17×`–`14.63×` faster than M4 Max OpenSSL ECDSA/Ed25519/RSA round-trips). |
| **NIST Privacy-Enhancing Cryptography (PEC)** | `pec-forum@list.nist.gov` | Best NIST WG fit for proof-of-knowledge protocols, zero-information channels ($I(X; L_N \mid B) = 0$), and empirical indistinguishability testing. |
| **NIST Multi-Party Threshold Cryptography (MPTC)** | `mptc-forum@list.nist.gov` | Relevant to sharding/splitting the private $70$-fiber permutation $d$ and Bridson snapshot across distributed threshold verifier enclaves. |
| **NIST NCCoE PQC Migration & SP 800-63** | NIST CSRC / NCCoE PQC Migration project | Enterprise/federal digital authentication guidelines (`SP 800-63`) for high-throughput verifier infrastructure migrating off P-256/RSA. |
| **IRTF Crypto Forum Research Group (CFRG)** | CFRG mailing list / Internet-Draft tracker | Standard technical vetting venue bridging academic primitives into IETF specs (requires full open algorithmic specification). |
| **IETF PQUIP, WIMSE & OAuth / TIGRESS** | IETF Datatracker / WG mailing lists | Workload identity (`WIMSE`) and ephemeral single-use proof-of-possession protocols matching `22.73 µs` per-request economics. |
| **ZKProof Standards** | `https://zkproof.org/` | Security benchmarking & taxonomy comparison of designated-verifier ITPoK (`O(n)`, `~522 B`) vs. Groth16 / PLONK / Bulletproofs / STARKs (Table 4.3B). |
| **IEEE P3205 (Blockchain Interoperability)** | `https://ieee.org/` (Standards Association P3205) | Data authentication and cross-chain relayer/enclave authentication layers needing Shor-immune speed. |
| **IEEE Transactions on Dependable & Secure Computing (TDSC) / IEEE Security & Privacy** | [IEEE Author Portal](https://authorcenter.ieee.org/) | Systems-and-security audience for end-to-end protocol safety, constant-time/L1D behavior, and falsification harnesses. |
| **Cloud Security Alliance (CSA) — Quantum-Safe Security WG** | `https://cloudsecurityalliance.org/` | Industry/enterprise PQC guidance & cloud control architecture briefings. |
| **FIDO Alliance & W3C WebAuthn WG** | `https://fidoalliance.org/` / `https://w3.org/` | Exploratory brief on low-overhead post-quantum authentication alternatives for constrained hardware authenticators/TPMs where ML-DSA size/RAM strains chips. |

### Tier 3 — Flagship Peer-Reviewed Conferences (2027 Cycles)

| Venue | Verified Deadline | Notes |
|---|---|---|
| **ACM CCS 2027** (Atlanta, Oct 2027) | Cycle 1 Abstract: **Jan 7, 2027** · Paper: **Jan 14, 2027** *(Cycle 2: Apr 29, 2027)* | Double-blind; ideal for formal proofs + attack-surface immunity + artifact badge. |
| **USENIX Security 2027** (Denver, Aug 2027) | Cycle 2 Registration: **Jan 19, 2027** · Paper: **Jan 26, 2027** | Strong fit for systems telemetry, Apple M4 Max PMU cycle analysis, zero-import WASM, and reproducibility artifacts. |
| **IACR CHES / CRYPTO / EUROCRYPT / ASIACRYPT / TCC** | Rolling seasonal cycles (`iacr.org`) | **CHES** fits constant-time masking (`b < 210`), ARMv8.4 SHA-2 / Horner microarchitecture, and enclave side-channel hardening; **TCC / CRYPTO** fit formal unicity/UC active-oracle extensions. *(Real World Crypto 2027 talks closed Oct 15, 2026; target RWC 2028).* |

### Suggested Week-by-Week Execution (Starting Dec 7, 2026)

- **Week 1 (Dec 7–13):**
  1. Post to **IACR ePrint** (`eprint.iacr.org`) and **arXiv** (`cs.CR` / `cs.IT`, once endorsed) alongside `10.5281/zenodo.24950834`.
  2. Convert the manuscript to `IEEEtran` LaTeX two-column format and submit to **IEEE TIFS** or **IEEE TIT** (or **IEEE Access** for fast open-access review) via `authorcenter.ieee.org`.
  3. Post a focused technical benchmark note on **`ethresear.ch`** scoped cleanly to post-quantum fast designated-verifier / sequencer / session-key & TEE/MPC authentication linking `logs/benchmark-circuit-arm64.json` and `tests/test_controls.py`.
- **Weeks 2–3 (Mid–Late December):**
  4. Send concise technical notes linking the Zenodo/Figshare DOIs and live verification commands to **`pec-forum@list.nist.gov`**, **`pqc-forum@list.nist.gov`**, **`mptc-forum@list.nist.gov`**, **ZKProof.org**, and **IRTF CFRG**.
- **Late December – Mid January:**
  5. Prepare the anonymized double-blind PDF and artifact package for **ACM CCS 2027 (Jan 7 / Jan 14)** and **USENIX Security 2027 Cycle 2 (Jan 19 / Jan 26)**.

---

## Part II — Candidate Cybersecurity, Cryptography, Post-Quantum & Protocol Podcasts

### Tier 1 — Core Cryptography, Zero-Knowledge & Post-Quantum Research Podcasts

1. **Security Cryptography Whatever (`securitycryptographywhatever.com`)**
   - **Hosts:** Deirdre Connolly, Thomas Ptacek, David Adrian *(also Jean-Paul Aumasson)*
   - **Focus:** Deep technical cryptography, real-world protocols, lattice/post-quantum standards, and implementation flaws.
   - **Pitch angle:** `limb[0]` linear-shift falsification case study (`tests/test_controls.py` catching `max_pair_abs_r = 0.0881` before rebuild), exact ideal withheld-pad vs. PRF-seed boundaries (§2.4), and `22.73 µs` ARM64 benchmarking vs. OpenSSL 3.0.16.
2. **Zero Knowledge Podcast (`zeroknowledge.fm`)**
   - **Host:** Anna Rose
   - **Focus:** Zero-knowledge proofs, post-quantum Ethereum (`leanVM` / `leanSig`), MPC, lattices, and AI × cryptography.
   - **Pitch angle:** Contrast `O(n)` Horner (`91,580` cycles/proof, zero NTTs/pairings) and `U = ∞` designated-verifier channels against recursive STARK/SNARK PQ aggregation bottlenecks (Table 4.3B).
3. **ZK Hack / ZK Whiteboard Sessions** *(incl. David Wong / `zkSecurity`)*
   - **Focus:** Architectural breakdowns and security auditing of proof systems (`BN254`, `PLONK`, `STARKs`, hash-based circuits).
   - **Pitch angle:** Technical deep-dive on *Information-Theoretic Proofs of Knowledge (`ITPoK`)* vs. NP computational ZK-SNARKs, inviting live cryptanalysis against the `100K` archive and `observe.wasm`.
4. **The Post-Quantum World** *(Protiviti)*
   - **Host:** Konstantinos Karagiannis
   - **Focus:** Enterprise and national PQC transitions, quantum threats to RSA/ECC, and quantum-safe architectures.
   - **Pitch angle:** How `U = ∞` unicity-bounded authentication eliminates "harvest-now, decrypt-later" exposure on recurring credential logs while complementing NIST FIPS 203/204/205.
5. **Root Causes: A PKI and Security Podcast** *(Sectigo)*
   - **Hosts:** Tim Callan and Jason Soroko
   - **Focus:** PKI, TLS/CA roots, digital certificates, short-lived credentials, and PQC transition mechanics.
   - **Pitch angle:** Compare `U ≤ 1` PKI signatures (and shrinking token lifetimes) against continuous `22.7 µs` designated-verifier proofs (`457,606 /s` on 14 cores).

### Tier 2 — Ethereum, Crypto Infrastructure & Protocol Speed Podcasts

6. **Unchained** *(crypto journalism + technical panels, incl. Justin Drake / PQC episodes)*
   - **Pitch angle:** Post-AI & post-quantum resilience beyond curve/lattice assumptions; how microsecond designated-verifier proofs fit high-frequency relayers, custodians, and RPC/session layers.
7. **Bankless & Bell Curve**
   - **Focus:** Ethereum scaling, cryptography roadmaps, institutional infrastructure, and protocol economics.
   - **Pitch angle:** Computational hardness (`U ≤ 1`) vs. channel secrecy (`U = ∞`) alongside latency/throughput economics (`2.17×` faster than ECDSA P-256 round-trips).

### Tier 3 — Deep Technical Cybersecurity, Hardware & Systems Podcasts

8. **Security Now** *(TWiT)*
   - **Hosts:** Steve Gibson and Leo Laporte
   - **Focus:** Long-form (~2 hour) deep dives into cryptographic math, hashing, hardware security, and network protocols.
   - **Pitch angle:** Send the standalone 13-page journal PDF + interactive WASM verifier (`https://itpok-observation-lab.wasmer.app/ieee-nist/`); ideal for breaking down `70^{-64}` bounds, bit capacities, and Miller–Madow chi-square mechanics.
9. **Oxide and Friends**
   - **Hosts:** Bryan Cantrill and Adam Leventhal (Oxide Computer Company)
   - **Focus:** Low-level systems hardware bring-up, Rust tooling, root-of-trust key ceremonies, and supply-chain security.
   - **Pitch angle:** Microarchitectural telemetry — fitting `disk_len = 256` inside `64 KiB` L1D cache at `4.42–4.45 IPC` (`91,580` PMU cycles/proof, `1.86 MiB` RAM, zero page faults) and `239 KB` zero-import `wasm32` determinism (`next_u64() as usize`).
10. **Risky Business**
    - **Host:** Patrick Gray
    - **Focus:** Unfiltered infosec news, threat intelligence, and skeptical scrutiny of security claims.
    - **Pitch angle:** Lead with verifiable falsification & epistemic discipline (§2.4 + §3.1 — explicitly distinguishing `observe.wasm` PRF mode from physical withheld-pad OTP, plus open `tests/test_controls.py` leak tests).
11. **Absolute AppSec**
    - **Hosts:** Ken Johnson and Seth Law
    - **Focus:** Application security architecture, authentication APIs, and replacing fragile bearer JWT/session cookies.
    - **Pitch angle:** Replacing static bearer tokens with per-request, non-replayable nonce-bound proofs at `22.73 µs` latency and `~522 B` JSON payloads.
12. **Paul’s Security Weekly**
    - **Host:** Paul Asadoorian
    - **Focus:** Hands-on technical defense/vulnerability discussions and live security demonstrations.
13. **Software Engineering Daily**
    - **Focus:** Production cloud/systems engineering, Rust/WASM performance, end-to-end encryption, and zero-trust enclaves at scale.

### Tier 4 — Broad Reach, Narrative & Intelligence Briefings

- **CyberWire Daily** — Short daily security news briefings; pitch as a research release note once an IEEE/NIST/IACR milestone or open-source release lands.
- **The Privacy, Security & OSINT Show** *(Michael Bazzell)* — Tactical privacy & OpSec audience; pitch after HTTP6 / consumer client tools ship rather than raw theory.
- **Darknet Diaries** *(Jack Rhysider)* — Story-driven cybercrime narratives (only relevant if framed around a broader cryptanalysis narrative).
- **Breaking Math** *(Gabe Perez-Giz)* — Conceptual mathematics podcast; strong fit for explaining *Shannon's 1949 unicity distance ($U = H(K)/D$)* and why vanishing channel redundancy defeats pattern extractors.

### Outreach Pitch Template Notes
Keep outreach emails under ~150 words with three concrete hooks:
1. **Exact claim + scope:** *"Designated-verifier $O(n)$ proof of knowledge over $\mathbb{Z}_{70}^{64}$ with $I(X;L_N\mid B)=0$ under withheld masks ($U=\infty$), $70^{-64}$ blind forgery, and $22.73\ \mu\text{s}$ / $91{,}580$ cycles end-to-end on Apple M4 Max."*
2. **Direct links testable in 60 seconds:** Live WASM lab (`https://itpok-observation-lab.wasmer.app/ieee-nist/`), Zenodo DOI (`10.5281/zenodo.24950834`), Figshare DOI (`10.6084/m9.figshare.35243935`), and GitHub falsification suite (`https://github.com/eni6ma/itpok-observation-lab`).
3. **Open invitation to attack/falsify:** Highlight positive leak controls (`tests/test_controls.py`), the pre-rebuild `limb[0]` bug catch, and §2.4 transparency regarding the deterministic ChaCha20 CLI seed vs. physical TRNG withheld-pad mode.
