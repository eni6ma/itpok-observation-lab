# Outreach Letter: Security Cryptography Whatever

- **Classification:** Cluster 1 — Peer Cryptographers & Protocol Breakers
- **To:** Deirdre Connolly, Thomas Ptacek, David Adrian *(CC / Pitch Note for Jean-Paul Aumasson)* — `securitycryptographywhatever.com`
- **Subject:** `Interview & Break-It Challenge: Zero-Information Pairwise Auth (22.73 µs / U -> ∞) + Catching Our Own limb[0] Bug`
- **Core Anchors:** Live Proof (`https://proof.eni6ma.net/ieee-nist/performance.html` · `https://itpok-observation-lab.wasmer.app/ieee-nist/`) · Repo & Kit (`https://github.com/eni6ma/itpok-observation-lab`) · Journal Paper ([Zenodo `10.5281/zenodo.24950834`](https://doi.org/10.5281/zenodo.24950834) · [Figshare `10.6084/m9.figshare.35243935`](https://doi.org/10.6084/m9.figshare.35243935))
- **Tailored Attachments:** `ENI6MA_Rosario_Wang_ITPoK_Journal_White_Paper.pdf`, `tests/test_controls.py`, §2.4 boundary notes, `itpok-verification-kit.zip`

---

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
