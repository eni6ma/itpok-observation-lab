# Outreach Letter: Risky Business

- **Classification:** Cluster 7 — AppSec, Threat Intel & Red/Blue Defenders
- **To:** Patrick Gray (`risky.biz`)
- **Subject:** `Interview Pitch: Stopping Harvest-Now-Decrypt-Later Without the Crypto Snake Oil (itpok-verification-kit.zip)`
- **Core Anchors:** Live Proof (`https://proof.eni6ma.net/ieee-nist/performance.html` · `https://itpok-observation-lab.wasmer.app/ieee-nist/`) · Repo & Kit (`https://github.com/eni6ma/itpok-observation-lab`) · Journal Paper ([Zenodo `10.5281/zenodo.24950834`](https://doi.org/10.5281/zenodo.24950834) · [Figshare `10.6084/m9.figshare.35243935`](https://doi.org/10.6084/m9.figshare.35243935))
- **Tailored Attachments:** `ENI6MA_Rosario_Wang_ITPoK_Journal_White_Paper.pdf` + §2.4 disclosure + `SHA256SUMS.txt` + `itpok-verification-kit.zip`

---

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
