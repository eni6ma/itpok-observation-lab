# Outreach Letter: Unchained

- **Classification:** Cluster 4 — Ethereum, Crypto Infrastructure & Protocol Economics
- **To:** Laura Shin & Editorial Production Team (`unchainedcrypto.com`)
- **Subject:** `Interview Pitch: Post-Quantum Auth at 457,606 Proofs/sec — Rethinking Security Beyond Public Signature Bloat`
- **Core Anchors:** Live Proof (`https://itpok-observation-lab.wasmer.app/ieee-nist/` · `https://proof.eni6ma.net/ieee-nist/performance.html`) · Repo & Kit (`https://github.com/eni6ma/itpok-observation-lab`) · Journal Paper ([Zenodo `10.5281/zenodo.24950834`](https://doi.org/10.5281/zenodo.24950834) · [Figshare `10.6084/m9.figshare.35243935`](https://doi.org/10.6084/m9.figshare.35243935))
- **Tailored Attachments:** `ENI6MA_Rosario_Wang_ITPoK_Journal_White_Paper.pdf` + `itpok-verification-kit.zip`

---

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
