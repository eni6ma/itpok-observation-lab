# Outreach Letter: Root Causes — A PKI and Security Podcast

- **Classification:** Cluster 3 — Post-Quantum & PKI Transition Leaders
- **To:** Tim Callan & Jason Soroko (Sectigo)
- **Subject:** `Interview Pitch: Beyond Short-Lived Certs — What Happens When Verifier-Bound Auth Stops Relying on PKI Signatures (22.73 µs)`
- **Core Anchors:** Live Proof (`https://proof.eni6ma.net/ieee-nist/performance.html` · `https://itpok-observation-lab.wasmer.app/ieee-nist/`) · Repo & Kit (`https://github.com/eni6ma/itpok-observation-lab`) · Journal Paper ([Zenodo `10.5281/zenodo.24950834`](https://doi.org/10.5281/zenodo.24950834) · [Figshare `10.6084/m9.figshare.35243935`](https://doi.org/10.6084/m9.figshare.35243935)) · Part I ([Zenodo `10.5281/zenodo.24906268`](https://doi.org/10.5281/zenodo.24906268))
- **Tailored Attachments:** `rosario-wang-public-white-paper.pdf` (Part I) + `ENI6MA_Rosario_Wang_ITPoK_Journal_White_Paper.pdf` + `itpok-verification-kit.zip`

---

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
