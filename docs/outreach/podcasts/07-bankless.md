# Outreach Letter: Bankless

- **Classification:** Cluster 4 — Ethereum, Crypto Infrastructure & Protocol Economics
- **To:** Ryan Sean Adams, David Hoffman & Production Team (`bankless.com`)
- **Subject:** `Guest Pitch: Solving Ethereum's Other Post-Quantum Bottleneck at 457,606 Proofs/s (Without Consensus Bloat)`
- **Core Anchors:** Live Proof (`https://proof.eni6ma.net/ieee-nist/performance.html` · `https://itpok-observation-lab.wasmer.app/ieee-nist/`) · Repo & Kit (`https://github.com/eni6ma/itpok-observation-lab`) · Journal Paper ([Zenodo `10.5281/zenodo.24950834`](https://doi.org/10.5281/zenodo.24950834) · [Figshare `10.6084/m9.figshare.35243935`](https://doi.org/10.6084/m9.figshare.35243935))
- **Tailored Attachments:** `ENI6MA_Rosario_Wang_ITPoK_Journal_White_Paper.pdf` + `itpok-verification-kit.zip`

---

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
