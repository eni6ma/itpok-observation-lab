# Outreach Letter: CyberWire Daily

- **Classification:** Cluster 8 — Mathematics, Executive Daily Briefings, Privacy & Narrative Security
- **To:** N2K CyberWire Editorial Team (`thecyberwire.com`)
- **Subject:** `Research News Brief & Interview Offer: Dual-Archived White Papers Show 22.73 µs Zero-Info Post-Quantum Auth (ITPoK)`
- **Timing Note:** Best timed to Zenodo/Figshare release or follow-on IEEE / NIST / IACR submission milestone.
- **Core Anchors:** Live Proof (`https://proof.eni6ma.net/ieee-nist/` · `https://proof.eni6ma.net/ieee-nist/performance.html`) · Repo & Kit (`https://github.com/eni6ma/itpok-observation-lab`) · Journal Paper ([Zenodo `10.5281/zenodo.24950834`](https://doi.org/10.5281/zenodo.24950834) · [Figshare `10.6084/m9.figshare.35243935`](https://doi.org/10.6084/m9.figshare.35243935)) · Part I ([Zenodo `10.5281/zenodo.24906268`](https://doi.org/10.5281/zenodo.24906268))
- **Tailored Attachments:** `rosario-wang-public-white-paper.pdf` (Part I) + `ENI6MA_Rosario_Wang_ITPoK_Journal_White_Paper.pdf`

---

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
