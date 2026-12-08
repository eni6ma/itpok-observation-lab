# Outreach Letter: Absolute AppSec

- **Classification:** Cluster 7 — AppSec, Threat Intel & Red/Blue Defenders
- **To:** Ken Johnson & Seth Law (`absoluteappsec.com`)
- **Subject:** `AppSec Interview & Challenge: Killing Replayable Bearer JWTs With Non-Replayable 22.73 µs Zero-Info Proofs`
- **Core Anchors:** Live Proof (`https://itpok-observation-lab.wasmer.app/ieee-nist/` · `https://proof.eni6ma.net/ieee-nist/performance.html`) · Repo & Kit (`https://github.com/eni6ma/itpok-observation-lab`) · Journal Paper ([Zenodo `10.5281/zenodo.24950834`](https://doi.org/10.5281/zenodo.24950834) · [Figshare `10.6084/m9.figshare.35243935`](https://doi.org/10.6084/m9.figshare.35243935))
- **Tailored Attachments:** `ENI6MA_Rosario_Wang_ITPoK_Journal_White_Paper.pdf` + `tests/test_controls.py` + `itpok-verification-kit.zip`

---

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
