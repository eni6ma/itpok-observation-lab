# ENI6MA / Rosario–Wang ITPoK: Custom Podcast Outreach & Interview Letters

**Campaign Subject:** `ITPOK-POISSON-ETP-HORNER-V1` — Pairwise Zero-Information Authentication in Microseconds  
**Try the Proof Live (30 Seconds):** https://proof.eni6ma.net/ieee-nist/performance.html · https://itpok-observation-lab.wasmer.app/ieee-nist/  
**Download the Tech & Verification Kit:** https://github.com/eni6ma/itpok-observation-lab (`itpok-verification-kit.zip`, `observe.wasm`, `tests/test_controls.py`, `SHA256SUMS.txt`)  
**Published DOIs:**  
- **Scientific Journal White Paper (13 pp.):** Zenodo [`10.5281/zenodo.24950834`](https://doi.org/10.5281/zenodo.24950834) · Figshare [`10.6084/m9.figshare.35243935`](https://doi.org/10.6084/m9.figshare.35243935)  
- **Part I Public White Paper (*Beyond Computational Hardness*):** Zenodo [`10.5281/zenodo.24906268`](https://doi.org/10.5281/zenodo.24906268) · Figshare [`10.6084/m9.figshare.35235634.v1`](https://doi.org/10.6084/m9.figshare.35235634.v1)  

> **How to Use This Playbook:** Every letter below opens with genuine admiration for the host/show, explains why their listeners will care and the global cybersecurity implications, invites hosts and listeners to test the live browser proof and download our verification kit, and expresses how honored we would be to share the technology and its industry-wide consequences in an interview—while maintaining strict pairwise and §2.4 boundaries. Standalone per-show `.md` files live under [`docs/outreach/podcasts/`](./outreach/podcasts/). Replace `[Sender Contact / Scheduling Link]` before sending.

---

## Cluster 1 — Peer Cryptographers & Protocol Breakers

### 1. Security Cryptography Whatever
**Source File:** [`01-security-cryptography-whatever.md`](./outreach/podcasts/01-security-cryptography-whatever.md)  
**To:** Deirdre Connolly, Thomas Ptacek, David Adrian *(CC / Pitch Note for Jean-Paul Aumasson)* — `securitycryptographywhatever.com`  
**Subject:** Interview & Break-It Challenge: Zero-Information Pairwise Auth (22.73 µs / U -> ∞) + Catching Our Own limb[0] Bug  

Hi Deirdre, Thomas, and David,

We have tremendous respect for what the three of you built with **Security Cryptography Whatever**—it is one of the very few places in security media where real cryptographers dissect protocol claims without letting marketing hand-waving slide. Because your listeners care deeply about whether new cryptographic primitives survive adversarial scrutiny and what genuinely shifts the global cybersecurity landscape, we wanted to put our newly archived work directly in front of you. For fifty years, digital authentication has relied on computational hardness puzzles (`U <= 1`) that invite algebraic shortcuts, AI pattern extraction, or quantum attacks while looming PQC migrations force multi-kilobyte signature and latency overhead across every link. If pairwise authentication no longer leaks transcript structure at all—and runs faster than classical ECDSA—it fundamentally alters how critical infrastructure defends sessions and machine identities.

We just published our 13-page technical paper (**Zenodo DOI:** `10.5281/zenodo.24950834` | **Figshare:** `10.6084/m9.figshare.35243935`) alongside a live browser proof lab introducing **`ITPOK-POISSON-ETP-HORNER-V1`**—a strictly **pairwise, designated-verifier Information-Theoretic Proof-of-Knowledge** over $\mathbb{Z}_{70}^{64}$ (`999.1093`-bit uniform catalog prior, $70^{-64}$ blind forgery bound). Where broadcast PKI signatures remain essential for public trust, the consequence for high-frequency session, service, and workload authentication is tectonic: under withheld masks, transcript mutual information drops to zero ($I(X; L_N \mid B) = 0$, Shannon unicity $U \to \infty$), yet proof generation runs in $O(n)$ Horner time at **`91,580.33` CPU cycles (`22.73 µs` native ARM64; `457,606 proofs/s` on 14 cores)** and **`30.68 µs` in a `234 KB` zero-import WASM binary**—beating same-machine OpenSSL ECDSA P-256 by `2.17x`, Ed25519 by `2.34x`, and RSA-2048 by `14.63x`.

We know your audience expects complete intellectual honesty before taking any claim seriously: §2.4 explicitly separates the ideal withheld-pad Shannon model from our deterministic ChaCha20/SHA-512 verification binary, and our pre-registered test harness (`tests/test_controls.py`) caught and eliminated a real `limb[0]` linear-shift bias (`max_pair_abs_r = 0.0881` down to `0.007364`, `GRADE PASS`) before release.

**Try the proof in 30 seconds and download the kit:**  
- Live Interactive Proof: https://proof.eni6ma.net/ieee-nist/performance.html (Mirror: https://itpok-observation-lab.wasmer.app/ieee-nist/)  
- Download Verification Kit, `observe.wasm` & Positive Leak Controls: https://github.com/eni6ma/itpok-observation-lab (`itpok-verification-kit.zip`)

We would be truly honored to join you on **Security Cryptography Whatever** for an unvarnished interview sharing how we built this technology, its global implications, and the real architectural consequences it carries for legacy PKI, PQC migrations, and your listeners' threat models.

Best regards,  
Frank Dylan Rosario & Lin Grant Wang  
ENI6MA / Rosario Cybernetics · `[Sender Contact / Scheduling Link]`

---

## Cluster 2 — Zero-Knowledge & Proof-System Architects

### 2. Zero Knowledge Podcast
**Source File:** [`02-zero-knowledge-podcast.md`](./outreach/podcasts/02-zero-knowledge-podcast.md)  
**To:** Anna Rose — `zeroknowledge.fm`  
**Subject:** Guest Pitch: O(n) Information-Theoretic Proofs in 91,580 Cycles (30.68 µs Browser WASM) & the Post-SNARK Authentication Landscape  

Hi Anna,

We deeply admire what you have built with the **Zero Knowledge Podcast**—your interviews have shaped how an entire generation of cryptographers, protocol founders, and privacy engineers understands modern proof systems. Your listeners know firsthand the heavy structural bottleneck looming over zero-knowledge and post-quantum infrastructure: proving integrity globally with arithmetic circuits, NTTs, and STARK/SNARK folding costs huge proving time and signature bloat when forced onto everyday point-to-point connections. Yet most internet, wallet, RPC, enclave, and sequencer links do not need public broadcast proofs—if they can authenticate with zero leakage in microseconds, the architectural implications change the economics of the entire cryptographic cybersecurity landscape.

We just published **`ITPOK-POISSON-ETP-HORNER-V1`** (**Zenodo DOI:** `10.5281/zenodo.24950834` · **Figshare:** `10.6084/m9.figshare.35243935`), introducing a strictly designated-verifier $O(n)$ Information-Theoretic Proof-of-Knowledge over $\mathbb{Z}_{70}^{64}$. Under withheld masks, a `~522 B` verifier-bound proof achieves vanishing transcript mutual information ($I(X; L_N \mid B) = 0$, Shannon unicity $U \to \infty$, $\Pr[\text{forge}] = 70^{-64}$) using pure Horner arithmetic—zero pairings, zero lattices, zero NTTs. On Apple M4 Max, it executes in **`91,580.33` cycles (`22.73 µs` native; `457,606 proofs/s` on 14 cores)** and compiles to a **`234 KB` zero-import `observe.wasm` module running at `30.68 µs` (`32,596 /s`)** directly in the browser—more than **`2.17x` faster than OpenSSL ECDSA P-256** and **`14.63x` faster than RSA-2048**.

Just as importantly for your technically discerning audience, we documented how our `tests/test_controls.py` falsification suite caught and cured a real Horner `limb[0]` bias (`-0.34 -> 0.007364`, `GRADE PASS`) prior to release, while §2.4 draws a crisp boundary between our deterministic observability binary and ideal withheld-pad secrecy.

**Explore the live WASM proof and download the full verification kit here:**  
- Live Browser Lab: https://itpok-observation-lab.wasmer.app/ieee-nist/ · https://proof.eni6ma.net/ieee-nist/performance.html  
- Download Kit & Source: https://github.com/eni6ma/itpok-observation-lab (`itpok-verification-kit.zip`)

We would be truly honored to join you on the **Zero Knowledge Podcast** to share how we built this system, its global implications alongside computational SNARK/STARK tooling, and the practical consequences it creates for Web3, privacy tooling, and your listeners' architectures.

Warm regards,  
Frank Dylan Rosario & Lin Grant Wang  
ENI6MA / Rosario Cybernetics · `[Sender Contact / Scheduling Link]`

---

### 3. ZK Hack & ZK Whiteboard Sessions
**Source File:** [`03-zk-hack-and-whiteboard-sessions.md`](./outreach/podcasts/03-zk-hack-and-whiteboard-sessions.md)  
**To:** Anna Rose & David Wong (`zkSecurity`) / ZK Hack Production Team  
**Subject:** Live Whiteboard / Code Audit Pitch: Breaking & Building O(n) Information-Theoretic Proofs of Knowledge (observe.wasm + 100K Archive)  

Hi Anna, David, and the ZK Hack team,

We have huge admiration for what you have created with **ZK Hack and ZK Whiteboard Sessions**—few initiatives have done more to give builders and auditors real hands-on fluency in proof-system design and soundness hunting. Your community spends every week tracking down under-constrained bugs and transcript leaks, which is precisely why they will care deeply about what happens when pairwise authentication moves off computational NP circuits (`BN254`, `PLONK`, `STARKs`) onto an information-theoretic $O(n)$ construction that eliminates algebraic trapdoors while achieving microsecond browser speed. Globally, it points toward a new tier of zero-leakage point-to-point security that changes how developers architect client, enclave, and sequencer links.

We just published **`ITPOK-POISSON-ETP-HORNER-V1`** (**Zenodo DOI:** `10.5281/zenodo.24950834` | **Figshare:** `10.6084/m9.figshare.35243935`), a designated-verifier Information-Theoretic Proof-of-Knowledge over $GF(2^{64})/GF(2^{128})$ and $\mathbb{Z}_{70}^{64}$. Under withheld masks, Shannon unicity diverges ($I(X; L_N \mid B) = 0$, $U \to \infty$, blind forgery $70^{-64}$) alongside **`91,580.33` cycles/proof (`22.73 µs` native; `457,606 /s` on 14 cores)** and **`30.68 µs` inside a `234 KB` zero-import `observe.wasm`**. Even more relevant for ZK Hack auditors: our Chapter IV regression caught a real `limb[0]` linear-shift transcript correlation (`max_pair_abs_r = 0.0881 -> 0.007364`, $\max \chi^2 = 101.8242 \le 160$) using positive leak controls (`tests/test_controls.py`).

We invite your builders and security researchers to **try the proof live and download our `itpok-verification-kit.zip` and `100,000`-proof archive** to inspect the math and challenge our controls directly.

- Try Live Demo: https://proof.eni6ma.net/ieee-nist/performance.html · https://itpok-observation-lab.wasmer.app/ieee-nist/  
- Download Kit & Transcript Archive: https://github.com/eni6ma/itpok-observation-lab

We would be honored to collaborate on a **ZK Whiteboard / ZK Hack** interview walking live through how we built the finite-field prover, how we caught the shift bias, its global implications, and the engineering consequences this technology brings to your listeners and the broader cryptographic industry.

Best regards,  
Frank Dylan Rosario & Lin Grant Wang  
ENI6MA / Rosario Cybernetics · `[Sender Contact / Scheduling Link]`

---

## Cluster 3 — Post-Quantum & PKI Transition Leaders

### 4. The Post-Quantum World
**Source File:** [`04-the-post-quantum-world.md`](./outreach/podcasts/04-the-post-quantum-world.md)  
**To:** Konstantinos Karagiannis (Protiviti)  
**Subject:** Interview Pitch: Halting Harvest-Now-Decrypt-Later Transcript Leakage at 14x RSA Speeds (ITPoK, Zenodo 10.5281/zenodo.24950834)  

Hi Konstantinos,

We deeply admire your work on **The Post-Quantum World**—your episodes have become essential listening for enterprise architects, federal teams, and CISOs navigating quantum risk with technical realism. Right now, your listeners face one of the hardest strategic dilemmas of the post-quantum migration: moving millions of internal APIs, machine identities, and high-frequency enterprise sessions onto larger lattice signatures creates massive bandwidth, RAM, and latency penalties—while still betting long-term security on computational hardness as AI cryptanalysis accelerates alongside quantum hardware. When recurring pairwise authentication stops leaking mathematical redundancy altogether and executes faster than classical PKI, it reshapes global post-quantum economics.

We just published two peer-archived monographs (**Part I Public White Paper:** Zenodo `10.5281/zenodo.24906268`; **Scientific Journal Paper:** Zenodo `10.5281/zenodo.24950834` | Figshare `10.6084/m9.figshare.35243935`) presenting **`ITPOK-POISSON-ETP-HORNER-V1`**—a practical, Shor-immune, designated-verifier authentication primitive engineered strictly as a high-speed complement alongside NIST FIPS 203/204/205. When verifier masks are withheld, channel mutual information vanishes ($I(X; L_N \mid B) = 0$, Shannon unicity $U \to \infty$), giving harvest-now-decrypt-later adversaries zero structural signal to mine. Even more striking for your enterprise listeners: native execution takes **`22.73 µs` (`457,606 proofs/s` on 14 cores)** and **`30.68 µs` in zero-import browser WebAssembly**—running **`2.17x` faster than OpenSSL ECDSA P-256, `2.34x` faster than Ed25519, and `14.63x` faster than RSA-2048** round-trips.

We invite you and your listeners to test our live browser verifier and download our open `itpok-verification-kit.zip` (`SHA256SUMS.txt` verified, including our `tests/test_controls.py` leak suite and transparent §2.4 boundaries).

- Live Proof Demo: https://itpok-observation-lab.wasmer.app/ieee-nist/ · https://proof.eni6ma.net/ieee-nist/performance.html  
- Download Verification Kit & White Papers: https://github.com/eni6ma/itpok-observation-lab

We would be deeply honored to join you on **The Post-Quantum World** to share how we built this architecture, its global implications, why separating broadcast PKI from zero-information pairwise authentication changes the cybersecurity landscape, and the practical consequences this holds for your listeners' PQC transitions.

Best regards,  
Frank Dylan Rosario & Lin Grant Wang  
ENI6MA / Rosario Cybernetics · `[Sender Contact / Scheduling Link]`

---

### 5. Root Causes — A PKI and Security Podcast
**Source File:** [`05-root-causes-pki-security.md`](./outreach/podcasts/05-root-causes-pki-security.md)  
**To:** Tim Callan & Jason Soroko (Sectigo)  
**Subject:** Interview Pitch: Beyond Short-Lived Certs — What Happens When Verifier-Bound Auth Stops Relying on PKI Signatures (22.73 µs)  

Hi Tim and Jason,

We have tremendous admiration for what the two of you deliver every week on **Root Causes**—your ability to unpack certificate lifecycles, PQC governance, and enterprise PKI architecture with depth and clarity is unmatched in the identity space. Because your listeners are actively grappling with shrinking certificate TTLs (`U <= 1`) alongside escalating post-quantum signature sizes and verification costs, this research hits directly at the future of machine and session identity. If high-frequency pairwise authentication shifts off asymmetric signature creation altogether onto an information-theoretic primitive that leaks zero redundancy and executes faster than classical PKI, it carries profound implications for the entire certificate and identity ecosystem.

Our newly published research (**Part I:** Zenodo `10.5281/zenodo.24906268`; **Scientific Journal Paper:** Zenodo `10.5281/zenodo.24950834` | Figshare `10.6084/m9.figshare.35243935`) explores that exact paradigm with **`ITPOK-POISSON-ETP-HORNER-V1`**. While broadcast trust roots (FIPS 204/205) continue anchoring public PKI identity, recurring pairwise machine-to-machine and session authentication moves onto $70^{-64}$-bounded $O(n)$ proofs that conserve full equivocation ($I(X; L_N \mid B) = 0$, $U \to \infty$ under withheld masks) inside **`~522 B` JSON payloads** and **`~1.88 MiB` RAM**—executing in **`22.73 µs` native (`457,606 /s` across 14 cores)** and **`30.68 µs` zero-import browser WASM (`2.17x–14.63x` faster than OpenSSL ECDSA/Ed25519/RSA)**.

We invite you both and your technical audience to run our live browser proof lab, download our open verification kit (`itpok-verification-kit.zip`), and inspect our falsification tests (`tests/test_controls.py`).

- Interactive Proof Lab: https://proof.eni6ma.net/ieee-nist/performance.html · https://itpok-observation-lab.wasmer.app/ieee-nist/  
- Download Kit & Papers: https://github.com/eni6ma/itpok-observation-lab

We would be honored to join you on **Root Causes** to share how we built this technology, its global implications alongside modern PKI trust roots, and the architectural consequences it brings to automated identity and post-quantum enterprise operations for your listeners.

Best regards,  
Frank Dylan Rosario & Lin Grant Wang  
ENI6MA / Rosario Cybernetics · `[Sender Contact / Scheduling Link]`

---

## Cluster 4 — Ethereum, Crypto Infrastructure & Protocol Economics

### 6. Unchained
**Source File:** [`06-unchained.md`](./outreach/podcasts/06-unchained.md)  
**To:** Laura Shin & Editorial Production Team (`unchainedcrypto.com`)  
**Subject:** Interview Pitch: Post-Quantum Auth at 457,606 Proofs/sec — Rethinking Security Beyond Public Signature Bloat  

Hi Laura and the Unchained team,

We have long admired **Unchained** for tackling the sharpest technical and security inflection points shaping crypto and Ethereum without shying away from hard engineering truths. Your listeners—builders, custodians, protocol leads, and security researchers—will care immediately about a quiet crisis looming over post-quantum readiness: while L1 consensus requires broadcast signatures (`leanSig`/`leanXMSS`), massive infrastructure surfaces across crypto—RPC nodes, custodian approvals, cross-chain relayers, validator meshes, and wallet sessions—are pairwise links paying multi-kilobyte PQC signature and latency penalties they simply do not need. Eliminating those bottlenecks with information-theoretic authentication changes both Web3 security economics and the broader cybersecurity landscape.

We just published our 13-page Scientific Journal White Paper (**Zenodo DOI:** `10.5281/zenodo.24950834` | **Figshare:** `10.6084/m9.figshare.35243935`) alongside a live verification portal introducing **`ITPOK-POISSON-ETP-HORNER-V1`**. Instead of relying on elliptic curves or heavy lattice assumptions, withheld-mask executions conserve full information-theoretic secrecy ($I(X; L_N \mid B) = 0$, Shannon unicity $U \to \infty$, blind forgery $70^{-64}$) while generating proofs in **`22.73 µs` native (`457,606 proofs/s` on 14 cores)** and **`30.68 µs` in a `234 KB` zero-import WebAssembly binary**—more than **`2.17x` faster than OpenSSL ECDSA P-256** and **`14.63x` faster than RSA-2048**.

We invite your listeners and technical guests to test the live WASM prover in browser and download our complete `itpok-verification-kit.zip` (`tests/test_controls.py` included) to challenge our claims directly.

- Try Live Demo: https://itpok-observation-lab.wasmer.app/ieee-nist/ · https://proof.eni6ma.net/ieee-nist/performance.html  
- Download Kit & Papers: https://github.com/eni6ma/itpok-observation-lab

We would be truly honored to come on **Unchained** for an interview sharing how we built this technology, its global post-quantum implications for wallets, custodians, and exchanges, and the consequences this paradigm carries for your listeners and the entire security industry.

Best regards,  
Frank Dylan Rosario & Lin Grant Wang  
ENI6MA / Rosario Cybernetics · `[Sender Contact / Scheduling Link]`

---

### 7. Bankless
**Source File:** [`07-bankless.md`](./outreach/podcasts/07-bankless.md)  
**To:** Ryan Sean Adams, David Hoffman & Production Team (`bankless.com`)  
**Subject:** Guest Pitch: Solving Ethereum's Other Post-Quantum Bottleneck at 457,606 Proofs/s (Without Consensus Bloat)  

Hi Ryan, David, and the Bankless team,

We deeply respect how **Bankless** connects complex frontier protocol research—from Lean Ethereum and post-quantum resilience to zero-knowledge scaling—directly to the builders and community driving the ecosystem forward. Your listeners know that L1 post-quantum consensus signature aggregation (`leanXMSS`) fights through millions of R1CS constraints, yet few realize how much of the network—wallet-to-RPC, sequencer pipelines, relayers, and P2P sessions—still depends on ECDSA/PKI links exposed to future quantum breaks and AI cryptanalysis. Removing those assumptions on pairwise links while running faster than legacy ECDSA carries profound implications for Ethereum and the entire cybersecurity industry.

We just released **`ITPOK-POISSON-ETP-HORNER-V1`** (**Zenodo DOI:** `10.5281/zenodo.24950834` | **Figshare:** `10.6084/m9.figshare.35243935`) with a clear breakthrough for ecosystem architects: for pairwise verifier-bound links, you do not need consensus signatures at all. Moving onto an $O(n)$ Information-Theoretic Proof-of-Knowledge ($I = 0$ under withheld masks, Shannon unicity $U \to \infty$, $70^{-64}$ forgery bound), client and node links verify in **`22.73 µs` native (`457,606 proofs/s` across 14 cores)** and **`30.68 µs` in zero-import browser WebAssembly** (`2.17x` faster than OpenSSL ECDSA P-256, `14.63x` faster than RSA-2048) inside tiny **`~522 B`** JSON payloads.

We invite the Bankless community to click into our live browser proof lab and download the open `itpok-verification-kit.zip` to test the math and speed firsthand.

- Run the Live Proof: https://proof.eni6ma.net/ieee-nist/performance.html · https://itpok-observation-lab.wasmer.app/ieee-nist/  
- Download & Audit the Repo: https://github.com/eni6ma/itpok-observation-lab

We would be honored to join you on **Bankless** to share how we built this technology, why information-theoretic channel security transforms post-quantum readiness without consensus bloat, and what consequences this holds for Ethereum's next decade and your listeners.

Cheers,  
Frank Dylan Rosario & Lin Grant Wang  
ENI6MA / Rosario Cybernetics · `[Sender Contact / Scheduling Link]`

---

### 8. Bell Curve
**Source File:** [`08-bell-curve.md`](./outreach/podcasts/08-bell-curve.md)  
**To:** Blockworks Bell Curve Hosts & Producers  
**Subject:** Protocol Infra Deep Dive: Eliminating P2P, Sequencer & Relayer Auth Bottlenecks at 91,580 Cycles / 22.73 µs  

Hey Bell Curve team,

We are huge fans of **Bell Curve**—your technical precision around rollup execution, sequencers, MEV pipelines, and validator architecture sets the standard for infrastructure analysis. Your listeners obsess over every microsecond of serialization and verification overhead, which is why they will immediately grasp the global stakes of post-quantum migration: looming PQ signature standards threaten to re-inject multi-kilobyte payloads and millisecond latency across every authenticated hop. Shifting high-frequency pairwise infrastructure links onto zero-information proofs that outrun classical ECDSA changes both protocol performance economics and long-term cryptographic resilience.

Our newly published work (**Zenodo DOI:** `10.5281/zenodo.24950834` | **Figshare:** `10.6084/m9.figshare.35243935`) targets that bottleneck directly. While L1 broadcast validity belongs to public signatures, point-to-point transport, sequencer RPC, TEE/MPC enclaves, and relayer authentication can drop pairings, lattices, and NTTs using **`ITPOK-POISSON-ETP-HORNER-V1`**: an $O(n)$ Information-Theoretic Proof-of-Knowledge delivering Shor-immune security ($I(X; L_N \mid B) = 0$, $U \to \infty$, $70^{-64}$ blind forgery) at **`91,580.33` cycles/proof (`22.73 µs` single-core, `457,606 /s` on 14 cores)**, **`~1.88 MiB` RAM**, **`~522 B` JSON**, and **`30.68 µs` zero-import `observe.wasm`**—more than `2.17x` faster than same-machine OpenSSL ECDSA P-256.

We even showcase our pre-registered falsification discipline (`tests/test_controls.py`), which caught and killed a `limb[0]` shift correlation bug (`0.0881 -> 0.007364`, `GRADE PASS`) prior to publication. Invite your engineers to test our live browser lab and pull `itpok-verification-kit.zip` right now.

- Live Proof Hub & Benchmarks: https://proof.eni6ma.net/ieee-nist/performance.html  
- Download Kit & Telemetry Logs: https://github.com/eni6ma/itpok-observation-lab

We would be honored to join you on **Bell Curve** to share how we built this technology, its global infrastructure implications, and the engineering consequences when high-throughput networks outrun legacy cryptographic assumptions for your listeners.

Best,  
Frank Dylan Rosario & Lin Grant Wang  
ENI6MA / Rosario Cybernetics · `[Sender Contact / Scheduling Link]`

---

## Cluster 5 — Silicon, Rust & Deep Systems Engineering

### 9. Oxide and Friends
**Source File:** [`09-oxide-and-friends.md`](./outreach/podcasts/09-oxide-and-friends.md)  
**To:** Bryan Cantrill & Adam Leventhal (Oxide Computer Company)  
**Subject:** Systems Telemetry & Cryptographic Bring-Up: 91,580 Cycles (4.45 IPC), 64 KiB L1D Fit, and Zero-Import WASM Auth  

Hi Bryan and Adam,

We have enormous respect for **Oxide and Friends** and the engineering ethos you champion at Oxide—very few shows take bare-metal silicon bring-up, Rust systems discipline, and root-of-trust hardware design seriously from first principles. Your listeners understand that cryptography libraries too often ignore hardware geometry, forcing systems engineers to choose between slow legacy RSA/ECDSA round-trips or bloated lattice keys. What happens to the global authentication landscape when you engineer an **information-theoretic proof system** down to L1 data cache fit and cycle-level PMU determinism is a systems story your audience will love dissecting.

We just published our 13-page monograph (**Zenodo DOI:** `10.5281/zenodo.24950834` | **Figshare:** `10.6084/m9.figshare.35243935`) on **`ITPOK-POISSON-ETP-HORNER-V1`** ($O(n)$ Horner evaluation over $\mathbb{Z}_{70}^{64}$), and the hardware numbers tell the story cleanly:
- **Silicon Profile (Apple M4 Max via `/usr/bin/time -l`):** `disk_len = 256` fits inside **`64 KiB` L1D cache**, running **`404,848.88` instructions in `91,580.33` cycles (`4.42–4.45` IPC)**, `~1.88 MiB` peak RSS, zero page faults—sustaining **`22.73 µs/proof` (`457,606 /s` on 14 cores)**, **`2.17x–14.63x` faster than OpenSSL ECDSA/Ed25519/RSA**.
- **Portable Target:** Compiles cleanly to a **`234 KB` zero-import `observe.wasm`** (`30.68 µs`, deterministic `next_u64() as usize`).
- **Pre-Registered Falsification:** Our own `tests/test_controls.py` harness caught a real `limb[0]` shift correlation (`-0.34 -> 0.007364`, `GRADE PASS`), while §2.4 draws an explicit bright line between deterministic benchmark PRFs and ideal withheld-mask secrecy ($I(X; L_N \mid B) = 0$, $U \to \infty$).

We invite you both to inspect the binaries, try the live proof, and download our repository to scrutinize the measurements directly.

- Live Proof & PMU Metrics: https://proof.eni6ma.net/ieee-nist/performance.html · https://itpok-observation-lab.wasmer.app/ieee-nist/  
- Download Repository & Kit: https://github.com/eni6ma/itpok-observation-lab

We would be deeply honored to join you on **Oxide and Friends** to share how we engineered this down to the silicon, the global implications of moving pairwise auth beyond computational hardness, and what the hardware and security consequences mean for your listeners and the entire industry.

Best regards,  
Frank Dylan Rosario & Lin Grant Wang  
ENI6MA / Rosario Cybernetics · `[Sender Contact / Scheduling Link]`

---

### 10. Software Engineering Daily
**Source File:** [`10-software-engineering-daily.md`](./outreach/podcasts/10-software-engineering-daily.md)  
**To:** Software Engineering Daily Production Team  
**Subject:** Episode Pitch: Shipping Post-Quantum Zero-Information Auth in a 234 KB Zero-Import WebAssembly Module (30.68 µs)  

Hi SE Daily team,

We deeply admire **Software Engineering Daily**—you consistently give engineers the architectural story behind consequential infrastructure before it hits mainstream cloud stacks. Every backend, edge, and platform engineer in your audience is staring down costly post-quantum migrations that threaten bigger keys, tail-latency spikes, and brittle native crypto dependencies across edge workers and browsers. What shifts across production software architecture if high-frequency pairwise authentication drops mathematical hardness puzzles, stops leaking transcript redundancy altogether, and executes in 30 microseconds inside zero-dependency WebAssembly? That global performance-plus-security trade-off directly reshapes how modern distributed systems defend service boundaries.

We just open-sourced our verification lab and published our 13-page Scientific Journal White Paper (**Zenodo DOI:** `10.5281/zenodo.24950834` | **Figshare:** `10.6084/m9.figshare.35243935`) for **`ITPOK-POISSON-ETP-HORNER-V1`**. Built specifically as a pairwise/verifier-bound complement alongside FIPS 203/204/205 public-key systems, it achieves vanishing transcript mutual information ($I(X; L_N \mid B) = 0$, Shannon unicity $U \to \infty$, blind forgery $70^{-64}$) inside a **`~522 B` JSON payload** and **`~1.88 MiB` RAM** footprint—executing in **`22.73 µs` native (`457,606 /s` across 14 cores)** and **`30.68 µs` inside a `234 KB` zero-import `observe.wasm`** (`2.17x` faster than OpenSSL ECDSA P-256 and `14.63x` faster than RSA-2048). We also walk openly through how automated falsification (`tests/test_controls.py`) caught and eliminated a `limb[0]` shift bias (`-0.34 -> 0.007364`, `GRADE PASS`) pre-release.

We invite your engineering listeners to test the live WASM prover directly in Chrome or Safari and download `itpok-verification-kit.zip` to benchmark it locally.

- Try Live WASM Proof: https://itpok-observation-lab.wasmer.app/ieee-nist/ · https://proof.eni6ma.net/ieee-nist/performance.html  
- Download Tech & Test Suite: https://github.com/eni6ma/itpok-observation-lab

We would be honored to join **Software Engineering Daily** for an interview sharing how we built this portable stack, its global implications for cloud and browser security, and the architectural consequences it brings to your listeners.

Best regards,  
Frank Dylan Rosario & Lin Grant Wang  
ENI6MA / Rosario Cybernetics · `[Sender Contact / Scheduling Link]`

---

## Cluster 6 — Long-Form Technical Math & Security Deep Dives

### 11. Security Now (TWiT)
**Source File:** [`11-security-now.md`](./outreach/podcasts/11-security-now.md)  
**To:** Steve Gibson & Leo Laporte (`grc.com` / TWiT Network)  
**Subject:** Deep-Dive Story & Interactive Demo: Information-Theoretic Authentication Reaching Unicity U -> ∞ at 22.73 µs  

Hi Steve and Leo,

We have immense admiration for **Security Now** and for the two of you personally—for over two decades, your Tuesday deep dives have taught millions of listeners how cryptography works down to the individual bit, cycle, and statistical test. Because your audience cares deeply about fundamental security properties rather than buzzwords, they will immediately recognize the historic significance of this shift: almost every classical login and public-key exchange leaks enough mathematical redundancy to invite future factoring, elliptic-curve breaks, AI pattern analysis, or "harvest-now, decrypt-later" collection. Moving pairwise authentication off computational guessing onto Claude Shannon's unicity limit—while outrunning classical PKI in speed—carries massive implications for global cybersecurity.

We just published our 13-page Scientific Journal White Paper (**Zenodo DOI:** `10.5281/zenodo.24950834` | **Figshare:** `10.6084/m9.figshare.35243935`) and Part I monograph (`10.5281/zenodo.24906268`) introducing **`ITPOK-POISSON-ETP-HORNER-V1`**. Using a $64 \times 70$ catalog construction ($H(K) \approx 999.1093$ bits, blind forgery odds $70^{-64} \approx 8.1983 \times 10^{-119}$), withheld-mask execution holds conditional mutual information at literally zero ($I(X; L_N \mid B) = 0$, $U = H(K)/D \to \infty$), while running in **`91,580.33` CPU cycles (`22.73 µs` native; `30.68 µs` zero-import `234 KB` WebAssembly)**—beating same-machine OpenSSL ECDSA (`2.17x`), Ed25519 (`2.34x`), and RSA-2048 (`14.63x`).

Best of all, Steve can audit every claim bit-by-bit: we published a full verification lab (`tests/test_controls.py`, Miller–Madow chi-square gates, transparent §2.4 boundaries, and the exact story of catching and eliminating a `-0.34` Horner `limb[0]` bias down to `0.007364`, `GRADE PASS`) alongside an instant browser verifier.

- Interactive Browser Verifier: https://proof.eni6ma.net/ieee-nist/performance.html · https://itpok-observation-lab.wasmer.app/ieee-nist/  
- Download Kit, PDF & Chi-Square Logs: https://github.com/eni6ma/itpok-observation-lab

We would be deeply honored to share this technology, how we built it, its global implications, and its consequences for the entire security industry with **Security Now**'s listeners.

Warm regards,  
Frank Dylan Rosario & Lin Grant Wang  
ENI6MA / Rosario Cybernetics · `[Sender Contact / Scheduling Link]`

---

## Cluster 7 — AppSec, Threat Intel & Red/Blue Defenders

### 12. Absolute AppSec
**Source File:** [`12-absolute-appsec.md`](./outreach/podcasts/12-absolute-appsec.md)  
**To:** Ken Johnson & Seth Law (`absoluteappsec.com`)  
**Subject:** AppSec Interview & Challenge: Killing Replayable Bearer JWTs With Non-Replayable 22.73 µs Zero-Info Proofs  

Hey Ken and Seth,

We deeply respect **Absolute AppSec**—nobody cuts more cleanly through theoretical fluff to focus on real developer ergonomics, API authentication bugs, and what attackers exploit in production every day. Your listeners spend endless hours mitigating replayable bearer JWTs, stolen session cookies, and looming post-quantum token bloat across microservices. Changing API and service-to-service authentication from static replayable tokens to microsecond zero-information proofs carries huge real-world consequences for application security worldwide.

We just released **`ITPOK-POISSON-ETP-HORNER-V1`** (**Zenodo DOI:** `10.5281/zenodo.24950834` | **Figshare:** `10.6084/m9.figshare.35243935`) alongside a live browser prover and open falsification repository. Built specifically for pairwise client-to-server and service-to-service authentication, it replaces static bearer credentials with nonce-bound $O(n)$ Information-Theoretic Proofs-of-Knowledge (`~522 B` JSON payloads, $70^{-64}$ forgery resistance, $I(X; L_N \mid B) = 0$ zero transcript leakage under withheld masks) executing in **`22.73 µs` native (`457,606 proofs/s` on 14 cores)** and **`30.68 µs` inside a `234 KB` zero-import WASM module**—more than **`2.17x` faster than ECDSA P-256** and **`14.63x` faster than RSA-2048**.

Better yet for AppSec pentesters: §2.4 draws a transparent line between our deterministic benchmark binary and ideal withheld-mask secrecy, and our own pre-registered leak tests (`tests/test_controls.py`) caught and fixed a real `-0.34` `limb[0]` bias before release (`0.0881 -> 0.007364`, `GRADE PASS`). We invite you both to test the proof live and download `itpok-verification-kit.zip` to try breaking it.

- Live Demo: https://itpok-observation-lab.wasmer.app/ieee-nist/ · https://proof.eni6ma.net/ieee-nist/performance.html  
- Download Kit & Pentest Suite: https://github.com/eni6ma/itpok-observation-lab

We would be honored to come on **Absolute AppSec** to share how we built this, its global implications against token theft and post-quantum latency, and what consequences it creates for API security with your listeners.

Best,  
Frank Dylan Rosario & Lin Grant Wang  
ENI6MA / Rosario Cybernetics · `[Sender Contact / Scheduling Link]`

---

### 13. Risky Business
**Source File:** [`13-risky-business.md`](./outreach/podcasts/13-risky-business.md)  
**To:** Patrick Gray (`risky.biz`)  
**Subject:** Interview Pitch: Stopping Harvest-Now-Decrypt-Later Without the Crypto Snake Oil (itpok-verification-kit.zip)  

Hi Patrick,

We have enormous respect for **Risky Business**—for years, your show has been the gold standard for straight-talking security journalism that shreds crypto snake oil on sight and focuses squarely on operational reality. Your listeners know the acute rock-and-a-hard-place facing defenders globally right now: either leave transcripts exposed to harvest-now-decrypt-later adversaries and accelerating AI pattern extractors, or force slow, oversized post-quantum PKI onto high-frequency internal links that never needed broadcast signatures in the first place. Eliminating transcript leakage on pairwise links while running faster than legacy PKI shifts that strategic balance in a way your audience will care deeply about.

We just published our 13-page technical paper (**Zenodo DOI:** `10.5281/zenodo.24950834` | **Figshare:** `10.6084/m9.figshare.35243935`) and open verification lab for **`ITPOK-POISSON-ETP-HORNER-V1`**. Here is the blunt scope upfront: it does *not* replace public certificates (FIPS 204/205). Instead, for pairwise session, service, and workload authentication, withheld-mask execution achieves zero transcript mutual information ($I(X; L_N \mid B) = 0$, $U \to \infty$, blind forgery $70^{-64}$) while verifying in **`22.73 µs` (`91,580.33` cycles)** native and **`30.68 µs`** zero-import browser WASM—`2.17x` to `14.63x` faster than OpenSSL ECDSA/Ed25519/RSA. Rather than hiding behind black boxes, §2.4 explicitly distinguishes deterministic benchmark mode from ideal OTP secrecy, and our own `tests/test_controls.py` caught and fixed a `limb[0]` correlation flaw (`-0.34 -> 0.007364`, `GRADE PASS`) openly on the record.

We invite your sharpest skeptics to test our live browser demo and inspect `itpok-verification-kit.zip` (`SHA256SUMS.txt` verified).

- Live Proof & Benchmarks: https://proof.eni6ma.net/ieee-nist/performance.html  
- Download Open Verification Kit: https://github.com/eni6ma/itpok-observation-lab

We would be truly honored to share how we built this technology, its global defensive implications, and its practical consequences for enterprise and government PQC strategy with **Risky Business** listeners.

Best regards,  
Frank Dylan Rosario & Lin Grant Wang  
ENI6MA / Rosario Cybernetics · `[Sender Contact / Scheduling Link]`

---

### 14. Paul's Security Weekly
**Source File:** [`14-pauls-security-weekly.md`](./outreach/podcasts/14-pauls-security-weekly.md)  
**To:** Paul Asadoorian (`securityweekly.com`)  
**Subject:** Interview & Live Bug-Hunt Demo: Immune to Shor & Trapdoors, Running at 457,606 Proofs/s (ITPoK)  

Hi Paul,

We have long admired **Paul's Security Weekly** and your relentless commitment to arming defenders, architects, and red/blue teams with tools they can immediately run and test in the real world. Your listeners sit on the front lines of an asymmetric crisis: attackers hoard recorded traffic today, AI speeds up pattern discovery, and incoming quantum standards threaten heavy server overhead. Showing defenders how pairwise authentication can step off breakable algebraic puzzles onto zero-information theory—while actually running faster than RSA and ECDSA—carries major real-world consequences across enterprise defense.

Our team just published **`ITPOK-POISSON-ETP-HORNER-V1`** (**Zenodo DOI:** `10.5281/zenodo.24950834` | **Figshare:** `10.6084/m9.figshare.35243935`): a designated-verifier Proof-of-Knowledge delivering a $999.1093$-bit catalog prior and $70^{-64}$ forgery ceiling where withheld masks yield literally zero extractable transcript redundancy ($U \to \infty$)—making Shor factoring/discrete-log breaks and algebraic trapdoor shortcuts inapplicable. On Apple M4 Max hardware, it executes in **`91,580.33` cycles (`22.73 µs` native; `457,606 /s` on 14 cores)** and **`30.68 µs` in `234 KB` zero-import WASM** (`2.17x–14.63x` faster than OpenSSL PKI), and our pre-registered falsification suite (`tests/test_controls.py`) transparently caught and eliminated an actual `limb[0]` shift defect (`0.0881 -> 0.007364`, `GRADE PASS`) pre-release.

We invite you and your red/blue team community to run the live WASM proof in browser and download `itpok-verification-kit.zip` to put our claims through the wringer.

- Try Live Proof: https://itpok-observation-lab.wasmer.app/ieee-nist/ · https://proof.eni6ma.net/ieee-nist/performance.html  
- Download Verification Kit & Source: https://github.com/eni6ma/itpok-observation-lab

We would be honored to join **Paul's Security Weekly** to share how we engineered this construction, its global implications against transcript harvesting and quantum threats, and what these defensive consequences mean for your listeners.

Cheers,  
Frank Dylan Rosario & Lin Grant Wang  
ENI6MA / Rosario Cybernetics · `[Sender Contact / Scheduling Link]`

---

## Cluster 8 — Mathematics, Executive Daily Briefings, Privacy & Narrative Security

### 15. Breaking Math
**Source File:** [`15-breaking-math.md`](./outreach/podcasts/15-breaking-math.md)  
**To:** Gabe Perez-Giz (`breakingmathpodcast.com`)  
**Subject:** Episode Pitch: Turning Claude Shannon's 1949 Unicity Distance (U -> ∞) Into 22.73 µs Living Code  

Hi Gabe,

We genuinely admire what you do on **Breaking Math**—making foundational mathematical ideas feel alive, intuitive, and consequential for curious STEM listeners is a rare gift. In 1949, Claude Shannon proved one of information theory's sharpest laws: **unicity distance ($U \approx H(K)/D$)**, measuring how much intercepted data an adversary needs before a secret collapses to a unique solution. Almost every real-world security protocol leaves $D > 0$, meaning AI or quantum computers with enough compute eventually win. Exploring what happens mathematically—and to the global cybersecurity industry—when a practical authentication protocol drives transcript redundancy $D \to 0$ so $U \to \infty$ in microseconds is a story tailor-made for your audience.

We just published our 13-page Scientific Journal White Paper (**Zenodo DOI:** `10.5281/zenodo.24950834` | **Figshare:** `10.6084/m9.figshare.35243935`) turning that theorem into **`ITPOK-POISSON-ETP-HORNER-V1`**. Operating over a $64 \times 70$ catalog ($H(K) \approx 999.1093$ bits, blind forgery $70^{-64} \approx 8.1983 \times 10^{-119}$) with $O(n)$ Horner polynomial folding, withheld-mask execution preserves full prior equivocation ($I(X; L_N \mid B) = 0$) while running in **`22.73 µs` (`91,580.33` CPU cycles)** and **`30.68 µs` inside a `234 KB` browser WASM sandbox**—faster than classical OpenSSL cryptography! Even better, our statistical controls (`tests/test_controls.py`) uncovered a subtle `-0.34` linear-shift correlation in `limb[0]` before release and proved its elimination down to `0.007364` (`GRADE PASS`).

We invite you and your listeners to test the live browser proof and download our open lab kit (`itpok-verification-kit.zip`).

- Interactive Proof Lab: https://itpok-observation-lab.wasmer.app/ieee-nist/ · https://proof.eni6ma.net/ieee-nist/performance.html  
- Download Kit & Papers: https://github.com/eni6ma/itpok-observation-lab

We would be deeply honored to join you on **Breaking Math** to share the math behind how we built it, its global implications, and the remarkable consequences shifting away from computational hardness carries for cryptography and your listeners.

Warm regards,  
Frank Dylan Rosario & Lin Grant Wang  
ENI6MA / Rosario Cybernetics · `[Sender Contact / Scheduling Link]`

---

### 16. CyberWire Daily
**Source File:** [`16-cyberwire-daily.md`](./outreach/podcasts/16-cyberwire-daily.md)  
**To:** N2K CyberWire Editorial Team (`thecyberwire.com`)  
**Subject:** Research News Brief & Interview Offer: Dual-Archived White Papers Show 22.73 µs Zero-Info Post-Quantum Auth (ITPoK)  

*(Timing Note: Best timed to Zenodo/Figshare release or follow-on IEEE / NIST / IACR submission milestone.)*  

Hello CyberWire Editorial Team,

We deeply admire **CyberWire Daily** for setting the benchmark in concise, authoritative security intelligence trusted every morning by CISOs, federal leaders, and practitioners worldwide. Because your listeners are urgently balancing NIST IR 8547 deprecation timelines and harvest-now-decrypt-later warnings against the heavy latency overhead of post-quantum PKI migrations, our newly archived findings address a critical strategic shift across the entire cybersecurity landscape: offloading high-frequency pairwise authentication onto zero-information proofs that leak zero redundancy while running faster than legacy RSA and ECDSA.

ENI6MA / Rosario Cybernetics has released two peer-archived white papers (**Part I Public Brief:** Zenodo `10.5281/zenodo.24906268`; **Standalone Scientific Monograph:** Zenodo `10.5281/zenodo.24950834` | Figshare `10.6084/m9.figshare.35243935`) alongside a deterministic open verification kit documenting **`ITPOK-POISSON-ETP-HORNER-V1`**. Designed strictly as a pairwise, verifier-bound complement alongside FIPS 203/204/205 public-key standards, withheld-mask proofs conserve zero transcript leakage ($I = 0$, Shannon unicity $U \to \infty$, blind forgery $70^{-64}$) while verifying at **`91,580.33` cycles (`22.73 µs` native; `457,606 /s` across 14 cores)** and **`30.68 µs` zero-import browser WASM**—**`2.17x` to `14.63x` faster than same-machine OpenSSL ECDSA/Ed25519/RSA**.

We invite your team and listeners to test the live proof portal and download `itpok-verification-kit.zip` (`SHA256SUMS.txt` verified, including `tests/test_controls.py`).

- Public Proof Hub: https://proof.eni6ma.net/ieee-nist/performance.html · https://itpok-observation-lab.wasmer.app/ieee-nist/  
- Verification Kit & Source: https://github.com/eni6ma/itpok-observation-lab

We would be honored to coordinate a crisp briefing interview on **CyberWire Daily** sharing how we built this architecture, its global implications for enterprise and federal PQC transitions, and the real-world consequences for your listeners when authentication stops relying solely on computational hardness.

Best regards,  
Frank Dylan Rosario & Lin Grant Wang  
ENI6MA / Rosario Cybernetics · `[Sender Contact / Scheduling Link]`

---

### 17. The Privacy, Security & OSINT Show
**Source File:** [`17-privacy-security-osint-show.md`](./outreach/podcasts/17-privacy-security-osint-show.md)  
**To:** Michael Bazzell (`inteltechniques.com`)  
**Subject:** Briefing & Future Interview Pitch: Zero-Leakage Authentication Leaving Literally Zero Channel Footprint (I = 0)  

*(Timing Note: Send as an early technical preview now, or time the primary booking request right as user-facing HTTP6 / consumer client tools ship.)*  

Hi Michael,

We have enormous respect for your work on **The Privacy, Security & OSINT Show**—very few educators match your practical discipline around minimizing digital footprints, metadata leakage, and long-term collection risks. Your listeners know that even when payload content is encrypted, authentication handshakes and static credentials routinely leave durable structural trails for automated collectors and AI pattern extractors. Imagine what changes globally across privacy and operational security when pairwise authentication leaves literally **zero statistical footprint** in the wire transcript while running inside a tiny portable WebAssembly module.

We just published our open scientific research and verification lab (**Zenodo DOI:** `10.5281/zenodo.24950834` | **Figshare:** `10.6084/m9.figshare.35243935`; **Part I:** `10.5281/zenodo.24906268`) introducing **`ITPOK-POISSON-ETP-HORNER-V1`**. Pairwise executions with withheld masks keep transcript mutual information identically at zero ($I(X; L_N \mid B) = 0$, Shannon unicity $U \to \infty$, blind forgery $70^{-64}$) while validating proofs inside a **`234 KB` zero-import WebAssembly binary (`30.68 µs`)** or native runtime (**`22.73 µs`**, **`2.17x–14.63x` faster than OpenSSL PKI**). We also document transparent §2.4 boundaries and publish `tests/test_controls.py` leak controls openly.

We invite you to try our live proof lab and download `itpok-verification-kit.zip` (`SHA256SUMS.txt` verified) as an early preview today—and as user-facing HTTP6 client tools roll out, we would be deeply honored to join you for an interview sharing how we built zero-information authentication, its global privacy implications, and what consequences disappearing channel metadata creates for your listeners and the entire security industry.

- Try Live WASM Proof: https://itpok-observation-lab.wasmer.app/ieee-nist/ · https://proof.eni6ma.net/ieee-nist/performance.html  
- Download Kit & Papers: https://github.com/eni6ma/itpok-observation-lab

Respectfully,  
Frank Dylan Rosario & Lin Grant Wang  
ENI6MA / Rosario Cybernetics · `[Sender Contact / Scheduling Link]`

---

### 18. Darknet Diaries
**Source File:** [`18-darknet-diaries.md`](./outreach/podcasts/18-darknet-diaries.md)  
**To:** Jack Rhysider (`darknetdiaries.com`)  
**Subject:** Story Preview & Open Cryptanalysis Challenge: Inside Breaking Our Own Unicity Protocol Before the World Could  

*(Timing Note: Hold formal episode booking until independent third-party cryptanalysis, bug-bounty engagement, or NIST/IEEE peer-review milestones yield a full narrative arc; keep this ready as an early hook or post-audit pitch.)*  

Hi Jack,

We are huge admirers of **Darknet Diaries**—nobody captures the real human tension, high-stakes brinksmanship, and hidden technical turning points inside cybersecurity quite like you do. Your listeners understand that cryptography history is usually written years after the fact, when attackers quietly crack an assumption the world trusted—harvesting encrypted traffic today for AI models or quantum machines tomorrow. What makes this story resonate deeply with your audience is not only what happens globally if pairwise authentication refuses to play computational guessing games ($U \to \infty$), but what happened inside our own lab when we tried ruthlessly to break our own creation before the world could.

Our newly archived work (**Zenodo DOI:** `10.5281/zenodo.24950834` | **Part I:** `10.5281/zenodo.24906268`) introduces **`ITPOK-POISSON-ETP-HORNER-V1`**, pairwise zero-information authentication running at **`22.73 µs`** native (`91,580` CPU cycles) and **`30.68 µs`** in a `234 KB` browser WebAssembly lab—`14.63x` faster than RSA-2048. While building our open test harness (`tests/test_controls.py`) to challenge outside cryptanalysts to break us, our own controls caught a real, hidden `limb[0]` mathematical correlation (`-0.34`) lurking inside our polynomial shift—so we documented the failure transparently, fixed it down to `0.007364` noise floor (`GRADE PASS`), and published the entire verification kit for the world to attack next.

Anyone can test the proof live in 30 seconds or download `itpok-verification-kit.zip` right now. As independent cryptanalysts and standards bodies put it through the wringer over the coming months, we would be honored to stay in touch for a future **Darknet Diaries** interview sharing how we built it, its global implications, and the real-world consequences for your listeners and an entire security industry if computational assumptions stop being the default.

- Try the Live Proof: https://itpok-observation-lab.wasmer.app/ieee-nist/ · https://proof.eni6ma.net/ieee-nist/performance.html  
- Download Kit & Regression Story: https://github.com/eni6ma/itpok-observation-lab

Best regards,  
Frank Dylan Rosario & Lin Grant Wang  
ENI6MA / Rosario Cybernetics · `[Sender Contact / Scheduling Link]`
