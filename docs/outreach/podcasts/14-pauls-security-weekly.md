# Outreach Letter: Paul's Security Weekly

- **Classification:** Cluster 7 — AppSec, Threat Intel & Red/Blue Defenders
- **To:** Paul Asadoorian (`securityweekly.com`)
- **Subject:** `Interview & Live Bug-Hunt Demo: Immune to Shor & Trapdoors, Running at 457,606 Proofs/s (ITPoK)`
- **Core Anchors:** Live Proof (`https://itpok-observation-lab.wasmer.app/ieee-nist/` · `https://proof.eni6ma.net/ieee-nist/performance.html`) · Repo & Kit (`https://github.com/eni6ma/itpok-observation-lab`) · Journal Paper ([Zenodo `10.5281/zenodo.24950834`](https://doi.org/10.5281/zenodo.24950834) · [Figshare `10.6084/m9.figshare.35243935`](https://doi.org/10.6084/m9.figshare.35243935))
- **Tailored Attachments:** `ENI6MA_Rosario_Wang_ITPoK_Journal_White_Paper.pdf` + `tests/test_controls.py` + `itpok-verification-kit.zip`

---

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
