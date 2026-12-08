# Outreach Letter: Oxide and Friends

- **Classification:** Cluster 5 — Silicon, Rust & Deep Systems Engineering
- **To:** Bryan Cantrill & Adam Leventhal (Oxide Computer Company)
- **Subject:** `Systems Telemetry & Cryptographic Bring-Up: 91,580 Cycles (4.45 IPC), 64 KiB L1D Fit, and Zero-Import WASM Auth`
- **Core Anchors:** Live Proof (`https://proof.eni6ma.net/ieee-nist/performance.html` · `https://itpok-observation-lab.wasmer.app/ieee-nist/`) · Repo & Kit (`https://github.com/eni6ma/itpok-observation-lab`) · Journal Paper ([Zenodo `10.5281/zenodo.24950834`](https://doi.org/10.5281/zenodo.24950834) · [Figshare `10.6084/m9.figshare.35243935`](https://doi.org/10.6084/m9.figshare.35243935))
- **Tailored Attachments:** `ENI6MA_Rosario_Wang_ITPoK_Journal_White_Paper.pdf` + `records/benchmark-circuit-arm64.json` + `observe.wasm` (`234 KB`)

---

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
