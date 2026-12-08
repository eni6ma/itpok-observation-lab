# Outreach Letter: ZK Hack & ZK Whiteboard Sessions

- **Classification:** Cluster 2 — Zero-Knowledge & Proof-System Architects
- **To:** Anna Rose & David Wong (`zkSecurity`) / ZK Hack Production Team
- **Subject:** `Live Whiteboard / Code Audit Pitch: Breaking & Building O(n) Information-Theoretic Proofs of Knowledge (observe.wasm + 100K Archive)`
- **Core Anchors:** Live Proof (`https://proof.eni6ma.net/ieee-nist/performance.html` · `https://itpok-observation-lab.wasmer.app/ieee-nist/`) · Repo & Kit (`https://github.com/eni6ma/itpok-observation-lab`) · Journal Paper ([Zenodo `10.5281/zenodo.24950834`](https://doi.org/10.5281/zenodo.24950834))
- **Tailored Attachments:** `observe.wasm`, `records/proof-100000.stats.json`, `tests/test_controls.py`, `itpok-verification-kit.zip`

---

Hi Anna, David, and the ZK Hack team,

We have huge admiration for what you have created with **ZK Hack and ZK Whiteboard Sessions**—few initiatives have done more to give builders and auditors real hands-on fluency in proof-system design and soundness hunting. Your community spends every week tracking down under-constrained bugs and transcript leaks, which is precisely why they will care deeply about what happens when pairwise authentication moves off computational NP circuits (`BN254`, `PLONK`, `STARKs`) onto an information-theoretic $O(n)$ construction that eliminates algebraic trapdoors while achieving microsecond browser speed. Globally, it points toward a new tier of zero-leakage point-to-point security that changes how developers architect client, enclave, and sequencer links.

We just published **`ITPOK-POISSON-ETP-HORNER-V1`** (**Zenodo DOI:** `10.5281/zenodo.24950834` | **Figshare:** `10.6084/m9.figshare.35243935`), a designated-verifier Information-Theoretic Proof-of-Knowledge over $GF(2^{64})/GF(2^{128})$ and $\mathbb{Z}_{70}^{64}$. Under withheld masks, Shannon unicity diverges ($I(X; L_N \mid B) = 0$, $U \to \infty$, blind forgery $70^{-64}$) alongside **`91,580.33` cycles/proof (`22.73 µs` native; `457,606 /s` on 14 cores)** and **`30.68 µs` inside a `234 KB` zero-import `observe.wasm`**. Even more relevant for ZK Hack auditors: our Chapter IV regression caught a real `limb[0]` linear-shift transcript correlation (`max_pair_abs_r = 0.0881 -> 0.007364`, $\max \chi^2 = 101.8242 \le 160$) using positive leak controls (`tests/test_controls.py`).

We invite your builders and security researchers to **try the proof live and download our `itpok-verification-kit.zip` and `100,000`-proof archive** to inspect the math and challenge our controls directly.

- Try Live Demo: https://proof.eni6ma.net/ieee-nist/performance.html · https://itpok-observation-lab.wasmer.app/ieee-nist/  
- Download Kit & Transcript Archive: https://github.com/eni6ma/itpok-observation-lab

We would be honored to collaborate on a **ZK Whiteboard / ZK Hack** interview walking live through how we built the finite-field prover, how we caught the shift bias, its global implications, and the engineering consequences this technology brings to your listeners and the broader cryptographic industry.

Best regards,  
Frank Dylan Rosario & Lin Grant Wang  
ENI6MA / Rosario Cybernetics · `[Sender Contact / Scheduling Link]`
