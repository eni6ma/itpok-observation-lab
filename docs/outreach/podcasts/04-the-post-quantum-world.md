# Outreach Letter: The Post-Quantum World

- **Classification:** Cluster 3 — Post-Quantum & PKI Transition Leaders
- **To:** Konstantinos Karagiannis (Protiviti)
- **Subject:** `Interview Pitch: Halting Harvest-Now-Decrypt-Later Transcript Leakage at 14x RSA Speeds (ITPoK, Zenodo 10.5281/zenodo.24950834)`
- **Core Anchors:** Live Proof (`https://itpok-observation-lab.wasmer.app/ieee-nist/` · `https://proof.eni6ma.net/ieee-nist/performance.html`) · Repo & Kit (`https://github.com/eni6ma/itpok-observation-lab`) · Journal Paper ([Zenodo `10.5281/zenodo.24950834`](https://doi.org/10.5281/zenodo.24950834) · [Figshare `10.6084/m9.figshare.35243935`](https://doi.org/10.6084/m9.figshare.35243935)) · Part I ([Zenodo `10.5281/zenodo.24906268`](https://doi.org/10.5281/zenodo.24906268))
- **Tailored Attachments:** `rosario-wang-public-white-paper.pdf` (Part I) + `ENI6MA_Rosario_Wang_ITPoK_Journal_White_Paper.pdf` + `itpok-verification-kit.zip`

---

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
