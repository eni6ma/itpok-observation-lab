# Zero-Information Authentication in Linear Time: Unicity-Bound Bit Capacities, $O(n)$ Horner Proof Generation, Cycle-Level Silicon Complexity, and Attack-Surface Immunity in the Rosario–Wang ITPoK Construction

**Authors:** Frank Dylan Rosario (ORCID: 0009-0008-2740-6840), Lin Grant Wang, Octavia Sulea, Francisco Perez, Taher Elgamal, and Lucas Root  
**Affiliation:** ENI6MA and Rosario Cybernetics  
**Cryptographic Profile:** `ITPOK-POISSON-ETP-HORNER-V1` ($64 \times 70$ Fiber Projection over a $50{,}050$-Entry UTF-8 Catalog)  
**Validation Repository:** `https://github.com/eni6ma/itpok-observation-lab` · **Public Proof Portal:** `https://itpok-observation-lab.wasmer.app/ieee-nist/`  
**Coupled Series References:** Zenodo [`10.5281/zenodo.24900852`](https://doi.org/10.5281/zenodo.24900852), [`10.5281/zenodo.24906268`](https://doi.org/10.5281/zenodo.24906268) · Figshare [`10.6084/m9.figshare.35235277.v1`](https://doi.org/10.6084/m9.figshare.35235277.v1), [`10.6084/m9.figshare.35235634.v1`](https://doi.org/10.6084/m9.figshare.35235634.v1)

---

## Abstract

We present a formal information-theoretic, complexity-theoretic, and empirical hardware evaluation of the **Rosario–Wang Information-Theoretic Proof of Knowledge (ITPoK)** architecture instantiated under the `ITPOK-POISSON-ETP-HORNER-V1` profile. Unlike asymmetric authentication schemes and zero-knowledge proofs whose secrecy or soundness depends on conjectured hardness assumptions (integer factorization, discrete logarithms, bilinear pairings, or module lattices), the ideal withheld-pad Rosario–Wang channel enforces exact conditional likelihood invariance across every candidate credential $x \in \mathcal{X}$ ($\Pr[Z = z \mid X = x, G = g, B = b] = 70^{-64}$), forcing cumulative mutual information over arbitrary finite transcript archives to vanish identically: $I(X; \mathcal{T}_1, \dots, \mathcal{T}_N \mid B) = 0$. Consequently, conditional credential equivocation remains strictly conserved at the full canonical prior $H(X \mid L_N, B) = 64 \log_2(50{,}050) = 999.1093\text{ bits}$ (uniform single-guess probability $1.7304 \times 10^{-301}$), Shannon's random-cipher unicity distance diverges ($U = \lim_{D \to 0^+} H(K)/D = +\infty$), and blind whole-word forgery is unconditionally bounded at $\Pr[\text{accept}] = 70^{-64} \approx 2^{-392.2741} = 8.1983 \times 10^{-119}$.

Architecturally, proof generation achieves strict $\Theta(n)$ arithmetic complexity in the witness dimension ($n = 64$ columns) and $\Theta(N)$ scaling in batch size by replacing superlinear polynomial commitment FFTs, multi-scalar elliptic-curve multiplications, and lattice sampling loops with $n$ domain-separated SHA-512 evaluations and fixed $8$-limb overflow-free 256-bit Horner modular reductions over a $256$-point Bridson Poisson-disk snapshot ($\sim 16\text{ KB}$, resident inside L1 data cache). Across five-trial empirical benchmarking on an Apple M4 Max (`arm64`), the native verifier/prover executes end-to-end proof generation, ETP commitment verification, whole-candidate validation, online $\chi^2$/Pearson statistics, and canonical NDJSON emission in **$22.73 \pm 0.08\ \mu\text{s/proof}$** (**$44{,}000 \pm 148\text{ proofs/s}$** single-core; $R^2 = 0.999986$), scales across $14$ cores to **$457{,}606 \pm 15{,}388\text{ proofs/s}$** ($2.19\ \mu\text{s/proof}$ effective), and executes inside a zero-import $239\text{ KB}$ WebAssembly module at **$30.68 \pm 0.08\ \mu\text{s/proof}$** ($R^2 = 1.000000$). Direct hardware Performance Monitoring Unit (PMU) regression across $N \in [10^3, 2 \times 10^5]$ yields a marginal hardware cost of **$91{,}580.33\text{ CPU cycles/proof}$** (**$1{,}430.94\text{ cycles/column}$**) and **$404{,}848.88\text{ instructions/proof}$** at **$4.42\text{–}4.45\text{ instructions per cycle (IPC)}$**, outperforming same-machine OpenSSL 3.0.16 sign-plus-verify round-trips for ECDSA P-256 ($2.17\times$), Ed25519 ($2.34\times$), and RSA-2048 ($14.63\times$). Across $100{,}000$ real logged transcripts (`52.17 MB`), summed marginal entropy reaches $392.242243$ of $392.274113\text{ bits}$, matching exact finite-sample Miller–Madow uniform null noise ($0.031855\text{ bits}$ expected vs. $0.031870\text{ bits}$ observed; residual excess $1.5 \times 10^{-5}\text{ bits}$), and clears every pre-registered statistical gate alongside six positive synthetic falsification controls.

---

## Nomenclature

| Symbol / Term | Formal Definition | Profile Value / Domain |
|---|---|---|
| $n$ ($N_{\mathrm{col}}$) | Number of independent witness coordinate columns per proof | $n = 64$ |
| $q$ ($H$) | Algebraic fiber modulus per witness column | $q = 70$ ($\mathbb{Z}_{70}$) |
| $\mathcal{X}, H(K)$ | Enrolled secret credential space and canonical uniform prior entropy | $50{,}050^{64}$; $999.1093\text{ bits}$ |
| $d \in S_{70}$ | Private 70-fiber permutation retained within the authorized boundary | $H(d) = \log_2(70!) = 332.4533\text{ bits}$ |
| $\mathcal{P}$ | Bridson Poisson-disk reservoir $\{d_{\min}, w, h, k, n_{\mathrm{limit}}\}$ | $\{0.05, 1, 1, 30, 256\}$ (`disk_len = 256`) |
| $\tau$ | Monotonic 64-bit microsecond challenge nonce (`uint64`) | Dynamic Horner folding modulus |
| $G, Z, V$ | Public challenge offsets, released masked witnesses, verification verdict | $\mathbb{Z}_{70}^{64}, \mathbb{Z}_{70}^{64}, \{0, 1\}$ |
| $L_N, B$ | Cumulative archive $(\mathcal{T}_1, \dots, \mathcal{T}_N)$ and public prior knowledge | $N \in \mathbb{N}$ records |
| $U, D$ | Shannon unicity distance $U \approx H(K)/D$ and per-record redundancy | $D = 0 \implies U = +\infty$ |
| $D_0^{\text{obs}}, D_0^{\text{corr}}$ | Raw marginal entropy deficit and Miller–Madow bias-corrected excess | $0.031870\text{ b}$, $0.000015\text{ b}$ at $N = 10^5$ |

---

## 1. Global Theoretical Implications: Beyond Hardness Conjectures to Zero-Information Authentication Channels

Every mainstream authentication and proof-of-knowledge infrastructure rests on one of two foundational asymmetries: either an observer lacks sufficient *computational time* to invert a trapdoor function or solve a structured algebraic system, or an observer lacks the *statistical information* required to distinguish candidate witnesses regardless of computational power. Nearly the entire deployed cryptographic stack—RSA, finite-field Diffie–Hellman, ECDSA, Ed25519, pairing-based SNARKs, Bulletproofs, and even NIST post-quantum lattice standards (ML-KEM, ML-DSA)—belongs strictly to the first category. Their public artifacts mathematically determine the underlying secret key or witness relation up to an inverse problem whose intractability is conjectured rather than unconditionally proven.

Measured through Claude Shannon's 1949 formalization of secrecy systems, computational public-key constructions inhabit the $U \le 1$ regime of **unicity distance**. Given any valid public key $pk = f(sk)$ and a small set of signatures or zero-knowledge proofs, the conditional Shannon equivocation $H(sk \mid pk)$ drops instantaneously to zero (or a negligible constant), because $pk$ overdetermines $sk$ inside the algebraic group or ring. Security therefore depends entirely on an uncertain temporal gap: the cost of computing $f^{-1}(pk)$ must remain above every adversary's present *and future* algorithmic, algebraic, and quantum budget. Any archive of public keys and transcripts recorded today remains permanently vulnerable to **retroactive exposure**: if integer factorization, elliptic-curve discrete logarithms, bilinear pairings, or structured Module-LWE/SIS lattices yield to quantum period finding, sub-exponential sieves, algebraic geometry attacks, or automated theorem discovery, the historical archive immediately surrenders its secrets.

The **Rosario–Wang Information-Theoretic Proof of Knowledge (ITPoK)** framework alters this structural equilibrium by moving designated-verifier authentication into the **$I(X; L_N \mid B) = 0$ ($U = \infty$) regime**. Rather than attempting to make the inverse map $pk \mapsto sk$ computationally hard while leaving $sk$ algebraically embedded in public messages, the protocol constructs a designated-verifier witness channel over a finite group $\mathbb{Z}_{q}^n$ such that:

1. **Likelihood Flatness Over the Full Candidate Space:** Conditional on public parameters $B$ and per-event geometric challenge $G$, the distribution of every released masked witness word $Z \in \mathbb{Z}_q^n$ is strictly identical for every valid credential $x \in \mathcal{X}$: $\Pr[Z = z \mid X = x, G = g, B = b] = q^{-n}$.
2. **Sequential Filtrations and Data-Processing Invariance:** Extending to $N$ honest events via the chain rule of mutual information yields $I(X; \mathcal{T}_1, \dots, \mathcal{T}_N \mid B) = 0$. By the Data-Processing Inequality (DPI) and Holevo's bound, *no function* $\mathcal{A}(L_N, B)$—whether frequency analysis, spectral correlation, deep statistical learning, symbolic regression, exhaustive enumeration, or quantum unitary measurement over classical transcripts—can extract a single bit of mutual information beyond the prior $H(X \mid B)$.
3. **Elimination of Hardness Obsolescence Without Sacrificing Speed:** Conventional wisdom holds that information-theoretic primitives impose either prohibitive key-distribution costs or millisecond-scale polynomial/hash prover overheads. By realizing fiber projection through L1-resident Bridson Poisson-disk lookups, domain-separated SHA-512 evaluations, and $O(n)$ fixed-limb 256-bit Horner folds, ENI6MA's `ITPOK-POISSON-ETP-HORNER-V1` profile demonstrates that an information-theoretically private witness channel with a $392.27$-bit blind forgery exponent ($70^{-64}$) executes faster on commodity silicon ($22.73\ \mu\text{s}$ end-to-end; $91.6\text{ K}$ cycles) than classical elliptic-curve sign-and-verify round-trips.

This construction does **not** render public-key signatures obsolete for *unacquainted third-party broadcast verification* (such as WebPKI root certificates or trustless public ledgers), because designated-verifier ITPoK relies on a shared private verifier state (snapshot and private permutation). Rather, wherever a verifier enclave and principal share an enrollment relationship—financial clearinghouses, identity authorities, autonomous software agents, hardware root-of-trust attestation, and cloud IAM—relying on computational trapdoors whose $U \le 1$ transcripts decay against future algorithms becomes architecturally unnecessary.

---

## 2. Unicity Bit Size, Mathematical Architecture, and Applied Theory (`ITPOK-POISSON-ETP-HORNER-V1`)

### 2.1 Strict Architectural Separation of Five Cryptographic Objects

A common failure mode in translating finite-field privacy proofs into executable code is state contamination between the challenge substrate, the credential domain, and the wire format. The `ITPOK-POISSON-ETP-HORNER-V1` specification partitions runtime state into five isolated objects:

1. **Poisson-Disk Spatial Reservoir ($\mathcal{P}$):** Generated deterministically using Bridson's 2007 blue-noise algorithm inside the unit square $[0,1]^2$ with parameters $\{d_{\min} = 0.05, w = 1, h = 1, k = 30, n_{\mathrm{limit}} = 256\}$ on a spatial-hash grid of cell width $d_{\min}/\sqrt{2} \approx 0.03536$. At $d_{\min} = 0.05$, the domain comfortably saturates at `disk_len = 256` non-overlapping points $\{(x_i, y_i)\}_{i=0}^{255}$. Each point receives a domain-bound identifier $ID_i = \mathrm{SHA256}(p \parallel \mathrm{seed} \parallel i \parallel x_i \parallel y_i)$ tied to compile-time prime $p$, and cross-architecture determinism (64-bit ARM64/x86-64 vs. 32-bit `wasm32`) is enforced by calling `rr.next_u64() as usize` for active-list indexing rather than architecture-width-dependent indexing.
2. **Pool Hash ($\mathcal{H}_{\mathrm{pool}}$) and Snapshot Tag:** Ordered hash $\mathcal{H}_{\mathrm{pool}} = \mathrm{SHA256}(ID_0 \parallel \dots \parallel ID_{255})$ authenticated with $\mathrm{HMAC\text{-}SHA256}_{\mathrm{SHA256}(p)}$, verifying bit-exact synchronization between twin verifiers without transmitting coordinates $(x_i, y_i)$ on the wire.
3. **Monotonic Microsecond Nonce ($\tau$):** A strictly non-repeating `uint64` microsecond timestamp represented losslessly in canonical decimal string form (`challenge.tau`) paired with its exact $16$-character lowercase hexadecimal encoding (`challenge.nonce`), serving directly as the nonlinear folding modulus parameter in Horner reduction.
4. **$50{,}050$-Entry Four-Track UTF-8 Credential Catalog:** Drawn from a $155{,}666$-codepoint eligible Unicode pool and partitioned into four disjoint tracks of exact sizes:
   $$\texttt{TRACK\_N} = [1{,}400,\; 8{,}400,\; 39{,}900,\; 350], \qquad \sum_{k=1}^{4} \texttt{TRACK\_N}[k] = 50{,}050.$$
   Crucially, **every track cardinality is an exact integer multiple of the fiber modulus $q = 70$** ($20\times 70$, $120\times 70$, $570\times 70$, $5\times 70$), partitioning the catalog into exactly $715$ elements per residue fiber modulo $70$. Thus, conditional on a uniform credential rank $x_j$ within any column $j \in \{0,\dots,63\}$, the unmasked projection residue onto $\mathbb{Z}_{70}$ exhibits **zero baseline modulo bias** prior to masking. Note that the alphabet catalog (from which private ranks are enrolled) and the Poisson disk (which rotates fiber coordinates dynamically at $\tau$) remain strictly disjoint mathematical objects.
5. **Canonical Public Tuple ($\mathcal{T}$):** Exactly one JSON line per ceremony (`~522` bytes):
   $$\begin{aligned}
   \mathcal{T} = \bigl\{\, &\texttt{challenge}: \{\texttt{nonce}, \texttt{tau}, \texttt{offsets}[64]\}, \\
   &\texttt{response}: \{\texttt{witnesses}[64]\},\;\; \texttt{validation}: \{\texttt{bit}: 1, \texttt{binds}: \texttt{"challenge.nonce"}\}\,\bigr\}.
   \end{aligned}$$
   All coordinates $(x_i, y_i)$, unmasked words $W$, fresh masks $M$, secret ranks $X$, and private permutation $d \in S_{70}$ stay inside the authorized boundary and never appear in $\mathcal{T}$.

### 2.2 Unicity Bit Size and Exact Entropy Accounting

To eliminate floating-point underflow at extreme guessing probabilities ($10^{-301}$ to $10^{-649}$) and forbid conflation of wire encoding width with secret entropy, every space capacity $H$ is evaluated from exact unrounded base-2 logarithms, and single-guess uniform probabilities are derived in decimal log-space via $\log_{10} P_{\text{guess}} = -H \log_{10} 2$ (verified programmatically in `tests/test_performance_claims.py`):

| Combinatorial Space Designation | Exact Expression | Unicity Capacity (Bits) | Uniform Single-Guess Probability | Role in Information-Theoretic Model |
|---|---|---:|---:|---|
| AES-128 (Baseline Reference) | $128$ | $128.0000$ | $2.9387 \times 10^{-39}$ | Symmetric computational baseline |
| AES-256 (Baseline Reference) | $256$ | $256.0000$ | $8.6362 \times 10^{-78}$ | Post-quantum Grover-resistant baseline |
| Private Fiber Bijection $d$ | $\log_2(70!)$ | $332.4533$ | $8.3482 \times 10^{-101}$ | Secret $70$-element permutation inside verifier boundary |
| **Public Witness Response Domain** | **$64 \log_2(70)$** | **$392.2741$** | **$8.1983 \times 10^{-119}$** | **Exact blind single-word forgery exponent ($70^{-64}$)** |
| Ideal Fresh Event Masks | $134 \log_2(70)$ | $821.3239$ | $5.7130 \times 10^{-248}$ | Ideal fresh per-ceremony mask reservoir |
| Credential (Padding Excluded) | $64 \log_2(50{,}000)$ | $999.0170$ | $1.8447 \times 10^{-301}$ | Core $50{,}000$-symbol uniform credential prior |
| Credential (Distinct Ranks) | $\log_2\!\bigl((50{,}050)_{64}\bigr)$ | $999.0511$ | $1.8015 \times 10^{-301}$ | Falling factorial without replacement across $64$ positions |
| **Canonical Credential Prior $H(K)$** | **$64 \log_2(50{,}050)$** | **$999.1093$** | **$1.7304 \times 10^{-301}$** | **Canonical uniform prior defining unicity numerator** |
| Combined Static Secret Pair $(K, d)$ | $64\log_2(50{,}050) + \log_2(70!)$ | $1{,}331.5625$ | $1.4446 \times 10^{-401}$ | Static enrollment state assuming independent uniform factors |
| Combined Static + Ideal Event Space | $H(K) + H(d) + 134\log_2(70)$ | $2{,}152.8865$ | $8.2527 \times 10^{-649}$ | Total static state plus one ideal ceremony mask allocation |

Two strict accounting invariants govern this table: (a) the combinatorial ordering capacity of the $50{,}050$-symbol catalog itself ($\sim 799{,}085$ bits) belongs to public background knowledge $B$ and is excluded from $H(K)$, and (b) public wire byte length is **never** equated with withheld pad entropy.

### 2.3 Formal Theorems: Likelihood Invariance, Sequential Unicity Divergence, and Blind Soundness

For each column $j \in \{0, \dots, 63\}$ at nonce $\tau$, the circuit computes a dynamic rotated fiber offset $v_j(\tau) \in \mathbb{Z}_{70}$ and determines the unmasked response $w_j(x_j, v_j, d) \in \mathbb{Z}_{70}$ mapping the secret rank under private bijection $d$. Prior to emission, an independent private mask $m_j \sim \mathrm{Uniform}(\mathbb{Z}_{70})$—drawn via unbiased rejection sampling over uniform bytes satisfying $b < 210 = 3 \times 70$—translates the residue inside the cyclic group $(\mathbb{Z}_{70}, +)$:

$$z_j = (w_j + m_j) \bmod 70.$$

**Theorem 1 (Single-Event Likelihood Invariance).** *If $M = (M_0, \dots, M_{63}) \sim \mathrm{Uniform}(\mathbb{Z}_{70}^{64})$ is sampled independently of $(X, G, B)$ and withheld from the public transcript, then for every candidate credential $x \in \mathcal{X}$, background state $b$, public challenge $g$, and observable vector $z \in \mathbb{Z}_{70}^{64}$:*

$$\Pr[Z = z \mid X = x, G = g, B = b] = 70^{-64} = 2^{-392.2741}.$$

*Proof.* Fixing $(x, g, b)$ uniquely fixes $w(x, g) \in \mathbb{Z}_{70}^{64}$. Because modular addition in $\mathbb{Z}_{70}^{64}$ is a bijection for every fixed $w$, the event $\{Z = z\}$ occurs if and only if $M = (z - w(x, g)) \bmod 70$ componentwise. Since $M$ is uniformly distributed over $70^{64}$ vectors and independent of $(X, G, B)$, this unique mask tuple occurs with probability $70^{-64}$, independent of $x$. $\square$

**Theorem 2 (Rosario–Wang Sequential Privacy and Infinite Unicity Distance).** *Let $\mathcal{T}_i = (G_i, Z_i, V_i, L_i)$ denote the modeled public record of ceremony $i$ and $L_N = (\mathcal{T}_1, \dots, \mathcal{T}_N)$. If for every $i \in \{1,\dots,N\}$ the conditional transcript distribution satisfies $P_{\mathcal{T}_i \mid X, L_{i-1}, B}(t_i \mid x, \ell_{i-1}, b) = P_{\mathcal{T}_i \mid L_{i-1}, B}(t_i \mid \ell_{i-1}, b)$ for all $x \in \mathcal{X}$—in particular, when $Z_i$ satisfies Theorem 1 with fresh withheld masks and honest ceremonies emit constant verdict $V_i = 1$ with credential-independent metadata $L_i$—then:*

$$I(X; L_N \mid B) = \sum_{i=1}^{N} I(X; \mathcal{T}_i \mid L_{i-1}, B) = 0, \qquad H(X \mid L_N, B) = H(X \mid B) = 999.1093\text{ bits}.$$

*Moreover, in Shannon's random-cipher unicity model $U \approx H(K)/D$, vanishing per-record redundancy $D \to 0^+$ drives $U \to +\infty$, yielding zero expected reduction in spurious candidate keys for any finite $N$.*

*Proof.* Each term in the mutual-information chain-rule expansion vanishes identically because conditional likelihood invariance implies $D_{\mathrm{KL}}\!\bigl(P_{\mathcal{T}_i \mid X, L_{i-1}, B} \,\|\, P_{\mathcal{T}_i \mid L_{i-1}, B}\bigr) = 0$. Equivalently, by Bayes' rule on the joint likelihood $P_{L_N \mid X, B}(\ell_N \mid x, b) = \prod_{i=1}^N P_{\mathcal{T}_i \mid L_{i-1}, B}(t_i \mid \ell_{i-1}, b)$, the credential-independent product cancels identically in numerator and denominator, yielding $P_{X \mid L_N, B}(x \mid \ell_N, b) = P_{X \mid B}(x \mid b)$ for every $N \in \mathbb{N}$. $\square$

To contextualize $U = \infty$, Table 2.2 contrasts the canonical `999.1093`-bit ENI6MA channel against counterfactual positive-leakage channels ($D > 0$) and deterministic $U \le 1$ public-key baselines:

| Cryptographic / Channel Regime | Redundancy Rate ($D$) | Unicity Distance ($U \approx H(K)/D$) | First Crossing ($\lceil U \rceil$) | Equivocation After $N = 100{,}000$ Logs |
|---|---:|---:|---:|---|
| Classical Asymmetric (RSA-2048, ECDSA P-256, Ed25519) | $sk$ determined by $pk$ & $\sigma$ | $U \le 1$ | $1$ record | $H(sk \mid pk) = 0$ (computational wall only) |
| Post-Quantum Asymmetric (ML-DSA-65, SLH-DSA-128f) | $sk$ determined by $pk$ & $\sigma$ | $U \le 1$ | $1$ record | $H(sk \mid pk) = 0$ (computational lattice/hash wall) |
| Counterfactual Leaky Circuit ($D = 1.0\text{ bit/proof}$) | $1.0000\text{ b/record}$ | $999.1093$ | $1{,}000$ | Collapsed to $0$ ($100\times$ before $100\text{K}$) |
| Counterfactual Weak Leak ($D = 0.01\text{ bits/proof}$) | $0.0100\text{ b/record}$ | $99{,}910.93$ | $99{,}911$ | Collapsed to $0$ prior to $100{,}000$ |
| **ENI6MA Ideal Withheld-Pad Channel ($D = 0$)** | **$0\text{ bits/record}$** | **$+\infty$ (None)** | **None** | **Full $999.1093\text{ bits}$ conserved** |
| **ENI6MA Deterministic Binary (`itpok-observe`)** | **$D_{\text{gate}} = 0$ empirically** | **No empirical crossing at $100\text{K}$** | **None observed** | $D_0^{\text{corr}} = 0.000015\text{ b}$ (bounded by PRF seed; §2.4) |

**Theorem 3 (Blind-Injection Forgery Soundness).** *In the restricted blind-injection experiment—where an adversary without $X$, without private masks $M$, and without oracle access to the legitimate prover's response submits a single forged word $\hat{z} \in \mathbb{Z}_{70}^{64}$ under fresh whole-candidate verification—any computationally unbounded adversary is accepted with exact probability:*

$$\Pr[\text{accept}] = 70^{-64} = 2^{-392.2741} \approx 8.1983 \times 10^{-119}.$$

*Proof.* Whole-candidate verification checks all $64$ coordinates simultaneously against $z^* = (w(X, G) + M) \bmod 70$. For fixed $w$, exactly one of the $70^{64}$ equiprobable masks $M^* = (\hat{z} - w) \bmod 70$ satisfies $\hat{z} = z^*$. $\square$

### 2.4 Epistemic Boundary: Ideal Withheld-Pad Model vs. Deterministic Binary Reproducibility

Rigorous peer review requires stating one critical architectural boundary explicitly. Literal unconditional infinite unicity ($U = +\infty$ against an adversary with infinite computing time and storage) holds when each ceremony draws fresh, non-reused withheld mask entropy ($\ge 392.27\text{ bits/event}$) that is never compressed into a shorter seed. By contrast, the shipped open-validation CLI executable `bin/itpok-observe` intentionally initializes its Bridson Poisson disk from a deterministic 32-byte ChaCha20 seed (`--seed`) and derives per-nonce rotations and commitments via SHA-512 and HMAC-SHA256 so that any third party can reproduce byte-identical 100,000-proof transcripts (`test_deterministic_seed_reproducibility`). Under a finite 256-bit seed, once cumulative wire observations surpass internal seed entropy, unbounded computational inversion of SHA-512/ChaCha20 would in principle distinguish the seed; thus, the deterministic reproducibility binary achieves **post-quantum symmetric PRF security** (exponential against classical and Grover adversaries, immune to Shor's algorithm) rather than unbounded-memoryless one-time-pad secrecy. Production deployments targeting literal $U = \infty$ against unbounded adversaries provision fresh hardware-TRNG/withheld mask streams per event inside the verifier enclave.

---

## 3. Formal Proof and Empirical Evidence of Attack-Surface Immunity

To satisfy independent validation, every defensive claim must pair **theoretical invariance** with **empirical null-distribution checks** and **positive falsification controls** (demonstrating that the verification harness reliably triggers failures whenever real defects exist). Below we evaluate `ITPOK-POISSON-ETP-HORNER-V1` across the five foundational cryptanalytic attack surfaces.

### 3.1 Frequency Analysis and Higher-Order Correlation Attacks

A classic trap in discrete cryptography is relying on per-column histogram flatness ($\chi^2$ checks) while missing inter-column dependencies, temporal autocorrelation, or secret-correlated verdict bits. Under Theorems 1 and 2, the ideal witness distribution over $\mathbb{Z}_{70}^{64}$ factorizes identically across all $64$ positions and all $N$ timestamps as $\mathrm{Uniform}(\mathbb{Z}_{70})^{\otimes 64N}$, implying zero positional bias ($\mathbb{E}[\chi^2_{69}] = 69.0$), zero lag-1 temporal correlation, and zero cross-column correlation.

We audited the archived $N = 100{,}000$ public log (`logs/proof-100000.ndjson`, `52,171,429 bytes`) alongside a freshly generated $100{,}000$-record benchmark transcript (`logs/benchmark-circuit-arm64.json`) across three independent analyzers (`analyze.py`, `grade.py`, `tools/analyze_public.py`):

| Statistical Audit Gate ($N = 100{,}000$) | Uniform Null ($H_0$) / Threshold | Archived 100K (`proof-100000.ndjson`) | Fresh Benchmark 100K (`benchmark-circuit-arm64.json`) | Verdict |
|---|---|---:|---:|---|
| Schema Integrity & Strict Monotonic Nonce Bind | `100,000 / 100,000` | `100,000 / 100,000` | `100,000 / 100,000` | **PASS** |
| Honest Verdict Constancy (`validation.bit == 1`) | `100,000` | `100,000` | `100,000` | **PASS** |
| Max Position $\chi^2_j$ ($\mathrm{df} = 69$) | $\le 160.0$ | `101.824200` | `99.459600` | **PASS** |
| Mean Position $\chi^2_j$ ($\mathrm{df} = 69$) | $\mathbb{E}[\chi^2_{69}] = 69.0000$ | `69.009272` | `69.866728` | **CONSISTENT** |
| Max Lag-1 Temporal Pearson $\lvert r \rvert$ | $\le 8/\sqrt{N} = 0.02529822$ | `0.00736407` | `0.01029488` | **PASS** |
| Max Cross-Column Pair Pearson $\lvert r \rvert$ ($32$ pairs) | $\le 8/\sqrt{N} = 0.02529822$ | `0.00910773` | `0.00749630` | **PASS** |
| Summed Plug-in Entropy $\sum_{j=0}^{63} \widehat{H}(Z_j)$ | $392.242258\text{ b}$ *(Miller–Madow)* | `392.242243 b` (`99.9919%`) | — | **EXACT NULL** |
| Raw Deficit $D_0^{\text{obs}}$ / Corrected Excess $D_0^{\text{corr}}$ | `0.031855 b` bias / `0.0` excess | `0.031870 b` / `0.000015 b` | — | **ZERO EXCESS** |
| Public Holdout Modal Predictor (Train 1K / Test 99K) | `0.014286` pos / `0` whole hits | `0.014320` pos / `0` whole | `—` / `0` whole | **PASS** |

*Why the Miller–Madow Correction Validates Zero Empirical Redundancy:* On any finite sample of $N = 100{,}000$ truly i.i.d. uniform draws over $q = 70$ bins, the plug-in Shannon entropy estimator $\widehat{H}$ exhibits an exact first-order downward statistical bias of $(q - 1)/(2 N \ln 2) = 69 / (200{,}000 \ln 2) = 0.00049773\text{ bits/column}$, totaling $64 \times 0.00049773 = 0.031855\text{ bits}$ across $64$ independent columns. Subtracting this exact finite-sample expectation from the observed deficit $D_0^{\text{obs}} = 392.274113 - 392.242243 = 0.031870\text{ bits}$ leaves a bias-corrected residual of **$D_0^{\text{corr}} = 0.000015\text{ bits}$** ($2.3 \times 10^{-7}\text{ bits/column}$; observed-to-null deficit ratio `1.0005`), statistically indistinguishable from zero.

*Positive Falsification Proof (Detecting Real Correlation Defects):* A null test passes scientifically only if the same gate suite catches actual structural leaks. Two distinct validations prove gate sensitivity:

1. **Unit-Tested Synthetic Controls (`tests/test_controls.py`, 6 / 6 PASS):** `test_counterexample_5_verdict_moves_and_residue_stays_flat` proves that when residues remain perfectly flat ($\chi^2 < 160$, $\mathrm{MI} < 0.05$) while a verdict bit tracks the secret, plug-in MI spikes above `0.9` bits; `test_counterexample_7_diagonal_correlation` and `test_counterexample_3_uniform_margins_joint_relation` inject uniform margins ($\chi^2 < 160$) whose pairwise Pearson coefficients hit $+1.0$ and $-1.0$; and `test_cleartext_extractor_recovers_constant_word` achieves `80/80` whole-word hits when masking is removed.
2. **In-Vivo Historical Bug Detection (`limb[0]` Linear-Shift Defect):** In an earlier $3$-column prototype whose Horner domain separators differed only in the least-significant 64-bit limb (`SEP_Q = 1`, `SEP_R = 13`, `SEP_S = 43`), marginal $\chi^2$ (`27.85 <= 90`) and lag-1 Pearson (`0.0086 <= 0.0253`) both passed—yet the registered pair Pearson gate immediately rejected the binary (`GRADE FAIL`) at `max_pair_abs_r = 0.0881` native (`+0.3317` WASM). Replacing linear `limb[0]` offsets with SHA-512 domain-separated 512-bit inputs and overflow-free 256-bit Horner reduction dropped `max_pair_abs_r` by nearly an order of magnitude to `0.009108` (`GRADE PASS`).

### 3.2 Immunity to Brute-Force Search and Blind Forgery

Two distinct brute-force threats exist in authentication: **offline/archived witness search for the credential $X$**, and **online trial guessing of a valid response $\hat{z}$**.

- **Exhaustive Credential Enumeration Fails By Posterior Symmetry:** Even an adversary capable of evaluating all $50{,}050^{64} \approx 2^{999.1093}$ candidate credentials across $N$ archived records in the withheld-pad regime computes the *identical* likelihood $70^{-64N}$ for every candidate $x \in \mathcal{X}$. There is no objective function, residual norm, or syndrome that ranks the true secret $x^*$ higher than any of the remaining $50{,}050^{64} - 1$ false candidates. In stark contrast, our synthetic control `test_fiber_index_candidate_set_shrinks` verifies that *unmasked* modular fiber observations over a 20-element universe collapse the consistent candidate set to the unique secret `{7}` within 30 rounds—demonstrating why unbiased fresh masking is essential to block candidate-set elimination.
- **Online Brute-Force Blind Injection Faces a $2^{-392.27}$ Per-Attempt Wall:** By Theorem 3, any blind trial without masks succeeds with exact probability $70^{-64} = 8.1983 \times 10^{-119}$. Under 1-for-1 nonce consumption (burning $\tau$ on validation and rejecting repeated timestamps), even $10^{18}$ adversarial attempts per second for the age of the universe ($\sim 4.3 \times 10^{17}\text{ s}$) achieves expected cumulative success probability $< 10^{-82}$.

### 3.3 Immunity to Quantum Computation (Shor's Algorithm and Grover's Search)

Quantum cryptanalysis accelerates attacks via two distinct algorithmic mechanisms:

1. **Structural Immunity to Shor's Algorithm (No Hidden Subgroup Period):** Shor's polynomial-time quantum algorithm solves order finding and discrete logarithms over finite cyclic or elliptic-curve Abelian groups. Because `ITPOK-POISSON-ETP-HORNER-V1` utilizes neither large-integer RSA moduli nor multiplicative/elliptic-curve cyclic subgroups—instead pairing $64$-column affine modular masking in $\mathbb{Z}_{70}$ with SHA-512/SHA-256 symmetric primitives and Bridson Euclidean geometry—**no periodic subgroup order exists for Quantum Fourier Transform (QFT) sampling to extract**. Furthermore, by Holevo's theorem and the quantum Data-Processing Inequality applied to classical transcript archives $L_N$ in the withheld-pad regime, quantum measurement of any state constructed solely from $(L_N, B)$ satisfies $I(X; Y_{\text{quantum}} \mid B) \le I(X; L_N \mid B) = 0$.
2. **Grover Quadratic Speedup Boundaries:** Grover's amplitude amplification provides at most a quadratic $O(\sqrt{|\mathcal{S}|})$ speedup on unstructured black-box preimage searches. Within the ideal withheld-pad model, an unstructured quantum oracle cannot even distinguish valid from invalid credentials given public transcripts because every $x$ induces $70^{-64N}$. Within the bounded deterministic reproducibility binary (`itpok-observe`, parameterized by a 256-bit ChaCha20 seed) or an offline witness oracle, Grover reduces search complexity cleanly without structural collapse: $O(2^{128})$ quantum queries against a 256-bit ChaCha20/SHA-512 seed and $O(70^{32}) \approx 2^{196.14}$ queries against the 392.27-bit witness space—far exceeding NIST Post-Quantum Security Level 5 symmetric margins, while interactive challenge binding ($\tau$ verified online) forbids non-interactive Grover state preparation altogether.

### 3.4 Immunity to Algorithmic, Algebraic, and Trapdoor Shortcuts

Structured computational cryptography continually contends with algebraic shortcuts exploiting hidden symmetries: lattice basis reduction (BKZ/LLL) in Module-LWE, Coppersmith small-root methods in low-exponent RSA, Weil/Tate pairing transfers, or multivariate Gröbner-basis solvers. `ITPOK-POISSON-ETP-HORNER-V1` blocks algebraic structure exploitation via three interlocking mechanisms:

1. **SHA-512 Column Domain Separation (`derive_horner_domain`):** Instead of deriving multiple column offsets via linear shifts of one 512-bit input (which created the falsified `limb[0]` bias in early prototypes), each column $j \in \{0,\dots,63\}$ hashes the full tuple $(\texttt{HORNER\_DOMAIN} \parallel x_{\mathrm{idx}} \parallel y_{\mathrm{idx}} \parallel p \parallel \tau \parallel j)$ with SHA-512 before modular reduction, eliminating linear/affine algebraic relations across the $64$ projected words.
2. **Overflow-Free 256-Bit Enhanced Horner Folding (`mul_add_2p64_mod`):** The 512-bit SHA-512 word $X = (x_7, \dots, x_0)$ in base $2^{64}$ is reduced from most-significant to least-significant limb via:
   $$a_7 = x_7 \bmod \tau_{\mathrm{enh}}, \qquad a_j = \bigl(a_{j+1} \cdot 2^{64} + x_j\bigr) \bmod \tau_{\mathrm{enh}} \quad (j = 6, \dots, 0),$$
   where `enhance_time_sensitivity` mixes $\tau$ into the enhanced modulus and `create_dynamic_prime` folds dynamic prime limbs without 64-bit integer truncation (`wrapping_mul` overflow removed). Thus consecutive microsecond nonces $\tau$ and $\tau+1$ map identical Bridson coordinates $(x_{\mathrm{idx}}, y_{\mathrm{idx}})$ to uncorrelated offset residues—verified deterministically in `evidence/horner-rotation.log.txt` (`disk_len 256`, `[PASS]`).
3. **Cryptographic Snapshot Binding via ETP Artifacts:** Before any witness verification succeeds, `etp::verify_artifact` recomputes $C = \mathrm{SHA256}(p \parallel \tau \parallel ID)$, $\mathrm{MAC} = \mathrm{HMAC\text{-}SHA256}_{\mathrm{SHA256}(p)}(C \parallel \mathcal{H}_{\mathrm{pool}})$, and $H_{\mathrm{etp}} = \mathrm{SHA256}(C \parallel \mathrm{MAC})$, rejecting substituted pool hashes (`evidence/etp-verify.log.txt`) and timestamp-mismatched offset vectors (`evidence/wrong-tau.log.txt`).

### 3.5 Protocol Integrity, Active-Oracle Boundaries, and Side-Channel Engineering

On the wire and validation interface, `analyze.py` and `tools/analyze_public.py` enforce strict canonical rejection against structural smuggling: duplicate JSON keys, floating-point or negative integer tokens, missing or extra fields, non-unit verdict bits (`validation.bit != 1`), non-matching `nonce == format(tau, "016x")`, repeated `nonce` or `tau` values, and withheld private paths (`path_is_withheld` refusing `enrollment.json` or `grader/` directories) are rejected deterministically (`tests/test_analyze.py`, `7 / 7 PASS`).

From a hardware side-channel perspective, the entire 256-point Poisson disk occupies $\sim 12\text{–}16\text{ KB}$ inside L1 data cache with zero dynamic heap allocation inside the hot proof loop and deterministic 8-limb Horner iteration counts. Two remaining engineering boundaries are explicitly scoped for production deployment: (a) rejection sampling (`b < 210` over uniform bytes, acceptance probability $210/256 \approx 0.8203$) should run inside a constant-time / noise-blinded enclave loop if timing leakage at sub-microsecond physical probing granularity is within threat scope, and (b) active adaptive-query attacks against live verification oracles require rate limiting and monotonic nonce consumption alongside full Universal Composability (UC) active-soundness proofs beyond single-shot Theorem 3.

---

## 4. $O(n)$ Proof Complexity, Silicon Cycles Per Proof, and Comparative Proof Performance

### 4.1 Asymptotic Derivation of $\Theta(n)$ Time Per Proof and $\Theta(N)$ Batch Scaling

Why does `ITPOK-POISSON-ETP-HORNER-V1` achieve linear time complexity with minimal constant overhead? Let $n$ denote the number of witness columns ($n = 64$) and $L = 8$ denote the fixed number of 64-bit limbs in a 512-bit domain-separated word. Per proof at timestamp $\tau$, the circuit performs:

1. **Snapshot Indexing & ETP Check:** $\Theta(1)$ memory lookup into the L1-resident $256$-point Bridson disk plus two fixed-input SHA-256 calls and one HMAC-SHA256 verification.
2. **Per-Column Horner & Projection Loop ($j = 0, \dots, n-1$):** For each column, exactly one fixed-block SHA-512 compression (`derive_horner_domain`), one fixed $L$-step enhanced Horner modular fold ($a_j = (a_{j+1} \cdot 2^{64} + x_j) \bmod \tau_{\mathrm{enh}}$ using widening $64\times 64 \to 128$-bit `MUL`/`UMULH` arithmetic—i.e., $O(L) = O(1)$ operations per column), one residue extraction modulo $q = 70$, one rejection-sampled mask draw ($\mathbb{E}[\text{byte draws}] = 256/210 \approx 1.219$ bytes/col), and one modular addition $z_j = (w_j + m_j) \bmod 70$.
3. **Whole-Candidate Validation, Accumulators & Serialization:** $\Theta(n)$ verification conjunction, $\Theta(n + |\text{pairs}|)$ incremental $\chi^2$/Pearson accumulator updates ($|\text{pairs}| = n/2 = 32$), and $\Theta(n)$ ASCII decimal formatting.

Summing across steps yields total arithmetic work per proof:

$$T_{\text{proof}}(n) = c_{\text{etp}} + n \cdot \bigl(c_{\text{sha512}} + L \cdot c_{\text{horner}} + c_{\text{proj+mask}} + c_{\text{stat+fmt}}\bigr) = \Theta(n).$$

Crucially, **there are zero $O(n^2)$ pairwise constraint polynomials, zero $O(m \log m)$ Number-Theoretic Transforms (NTTs) or Fast Fourier Transforms, zero multi-scalar elliptic-curve point multiplications (MSMs), and zero high-degree lattice rejection retries**. Because consecutive nonces $\tau_k$ do not mutate a growing global accumulator, generating a session of $N$ proofs scales strictly linearly in $N$: $T_{\text{batch}}(N) = T_{\text{init}} + t_{\text{proof}} \cdot N = \Theta(N)$.

### 4.2 Measured Hardware PMU Cycles, Instructions, and Microarchitectural Scaling (Apple M4 Max)

All benchmark runs execute on an **Apple M4 Max** (`arm64`, 14 logical CPUs: 10 performance cores + 4 efficiency cores, `64 KiB` L1D cache, `128 KiB` L1I cache, `4 MiB` L2 cache, Darwin `27.2.0`) running the statically compiled `485,392`-byte binary `bin/itpok-observe` (SHA-256 `b3a6ac3a...91028433`) and zero-import `239,120`-byte WebAssembly module `web/public/observe.wasm` (SHA-256 `d8444c8a...952fb3d1`).

To obtain direct **hardware CPU cycle and retired-instruction telemetry** rather than relying solely on nominal clock-frequency multipliers, we profiled `bin/itpok-observe` end-to-end (including ETP verification, whole-candidate validation, online statistics, and full NDJSON output) via macOS `rusage` / Performance Monitoring Unit (PMU) instrumentation (`/usr/bin/time -l`) across $N \in \{1{,}000;\; 10{,}000;\; 50{,}000;\; 100{,}000;\; 200{,}000\}$:

| Proof Count ($N$) | Elapsed Real / User Time (s) | Cycles Elapsed | Cycles / Proof | Cycles / Col ($n=64$) | Instructions Retired | Insns / Proof | Mean IPC | Peak Memory (Bytes) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $1{,}000$ | `0.02` / `0.02` | `101,282,066` | `101,282.1` | `1,582.5` | `436,503,917` | `436,503.9` | `4.310` | `1,868,184` |
| $10{,}000$ | `0.21` / `0.20` | `930,294,318` | `93,029.4` | `1,453.6` | `4,109,716,811` | `410,971.7` | `4.418` | `1,868,184` |
| $50{,}000$ | `1.04` / `1.02` | `4,574,884,842` | `91,497.7` | `1,429.7` | `20,377,917,680` | `407,558.4` | `4.454` | `1,950,104` |
| $100{,}000$ | `2.08` / `2.04` | `9,149,622,290` | `91,496.2` | `1,429.6` | `40,580,466,828` | `405,804.7` | `4.435` | `1,933,720` |
| $200{,}000$ | `4.21` / `4.10` | `18,329,636,506` | `91,648.2` | `1,432.0` | `81,019,953,274` | `405,099.8` | `4.420` | `1,933,720` |

Ordinary least-squares regression across all five scales isolates fixed startup overhead cleanly:

- **Marginal Hardware Cycles per Proof:** **`91,580.33` CPU cycles/proof** (**`1,430.94` cycles/column**), with `5,043,877` fixed process-startup cycles ($\sim 1.1\text{ ms}$).
- **Marginal Instructions Retired per Proof:** **`404,848.88` instructions/proof** (**`6,325.76` instructions/column**), sustaining **`4.42–4.45` instructions per cycle (IPC)** with **zero page faults and zero swaps** in under **`1.86 MiB`** peak memory footprint.
- **Compute vs. Disk Syscall Breakdown:** Re-running $N = 100{,}000$ directed to `/dev/null` vs. buffered NDJSON file storage yielded `9,065,788,222` cycles (`90,658` cycles/proof; `20.38 µs`) vs. `9,149,622,290` cycles (`91,496` cycles/proof; `20.80 µs`), proving that buffered filesystem write syscalls add $< 1\%$ (`~838` cycles/proof) and confirming that ARMv8.4-A hardware SHA-2 instructions, shallow dependency chains, and $64\text{ KiB}$ L1D residency keep superscalar execution near peak throughput.

Complementing single-run PMU profiling, our pre-registered 5-trial structured harness (`tools/benchmark_circuit.py`, `logs/benchmark-circuit-arm64.json`) captures statistically rigorous wall-clock distributions across single-core native, $14$-core parallel, and single-thread WASM execution:

| Runtime Configuration | Scale / Trials | Mean Latency $\pm$ 95% CI | Mean Throughput $\pm$ 95% CI | Scaling Fit / Speedup |
|---|---|---:|---:|---|
| **Native Single-Core (`bin/itpok-observe`)** | $N = 100{,}000$ (5 trials) | **$22.73 \pm 0.08\ \mu\text{s/proof}$** | **$44,000 \pm 148\text{ proofs/s}$** | OLS slope `22.5509 µs/pf`, **$R^2 = 0.999986$** |
| **Native Single-Core ($N = 200{,}000$)** | $N = 200{,}000$ (5 trials) | $22.57 \pm 0.07\ \mu\text{s/proof}$ | $44,306 \pm 137\text{ proofs/s}$ | Asymptotic ceiling `~44,344 /s` |
| **Native Multi-Core (14 CPUs)** | $N = 700{,}000$ (5 trials) | **$2.19\ \mu\text{s/proof}$ eff.** | **$457,606 \pm 15,388\text{ /s}$** | **$10.414\times$ speedup** (median `461,762 /s`) |
| **Portable WASM (`observe.wasm`)** | $N = 100{,}000$ (5 trials) | **$30.68 \pm 0.08\ \mu\text{s/proof}$** | **$32,596 \pm 83\text{ proofs/s}$** | OLS slope `30.6739 µs/pf`, **$R^2 = 1.000000$** |

### 4.3 Evidence-Based Comparison Against Classical, Post-Quantum, and Zero-Knowledge Proof Systems

To maintain strict epistemic comparability, Table 4.3A reports **same-machine Apple M4 Max empirical benchmarks** executed under identical 5-trial protocol alongside `itpok-observe` using OpenSSL 3.0.16 (`logs/benchmark-circuit-arm64.json`), while Table 4.3B situates ENI6MA against **peer-reviewed zero-knowledge and NIST PQC proof systems** on asymptotic complexity, transcript size, and trust model. Note that `itpok-observe` latency includes *both* generation *and* internal verification + NDJSON serialization (`22.73 µs`), whereas public-key systems require summing Sign + Verify latency for one complete authentication round-trip.

**Table 4.3A — Same-Machine Empirical Benchmarks (Apple M4 Max, OpenSSL 3.0.16, 5-Trial Mean):**

| Primitive / Profile | Trust Model & Quantum Exposure | Latency (Sign / Op) | Latency (Verify) | Full Round-Trip | Cycles Est. (@ 4.44 GHz) | ITPoK Speedup |
|---|---|---:|---:|---:|---:|---|
| **ENI6MA ITPoK (`64×70`, native)** | **Designated-verifier ($U = \infty$ ideal; Shor-immune)** | **22.73 µs** *(Gen+Verify)* | *(included)* | **$22.73\ \mu\text{s}$** | **91,580** *(PMU)* | **$1.00\times$** |
| ENI6MA ITPoK (`64×70`, WASM) | Portable zero-import WASM verifier | $30.68\ \mu\text{s}$ | *(included)* | $30.68\ \mu\text{s}$ | $\sim 136{,}200$ | $0.74\times$ |
| ECDSA P-256 (64 B) | Public-key ECDLP ($U \le 1$; broken by Shor) | $13.63\ \mu\text{s}$ | $35.61\ \mu\text{s}$ | **$49.24\ \mu\text{s}$** | $\sim 218{,}600$ | **ITPoK $2.17\times$ faster** |
| Ed25519 (64 B) | Public-key ECDLP ($U \le 1$; broken by Shor) | $15.77\ \mu\text{s}$ | $37.42\ \mu\text{s}$ | **$53.19\ \mu\text{s}$** | $\sim 236{,}200$ | **ITPoK $2.34\times$ faster** |
| RSA-2048 (64 B) | Public-key factoring ($U \le 1$; broken by Shor) | $321.65\ \mu\text{s}$ | $11.00\ \mu\text{s}$ | **$332.65\ \mu\text{s}$** | $\sim 1{,}477{,}000$ | **ITPoK $14.63\times$ faster** |
| SHA-256 / SHA3-256 (64 B) | Keyless primitive hash (Grover $\sqrt{N}$) | $0.423\ /\ 0.536\ \mu\text{s}$ | — | Single hash | $\sim 1{,}880\ /\ 2{,}380$ | Building block |

**Table 4.3B — Peer-Reviewed Cryptographic & Zero-Knowledge Proof Literature Comparison:**

| Proof / Signature System | Prover Complexity (Circuit/Dim $m$) | Typical Prover Latency | Typical Verifier Latency | Proof / Sig Size | Quantum & Unicity Status |
|---|---|---|---|---|---|
| **ENI6MA ITPoK (`64×70`)** | **$\Theta(n)$ hashes + $L$-limb Horner** | **22.73 µs (incl. verify)** | *(shared cycle)* | **~522 B NDJSON** (~144 B compact) | **Shor-immune; $U = \infty$ ideal** *(designated verifier)* |
| NIST ML-DSA-65 (FIPS 204) | NTT / Module-LWE/SIS sampling | ~120–350 µs *(ARM64 lit.)* | ~60–120 µs | 3,309 B | Lattice PQ conjecture; $U \le 1$ *(public verify)* |
| NIST SLH-DSA-128f (FIPS 205) | WOTS+ & FORS Merkle trees | ~2,000–15,000 µs | ~500–2,000 µs | 17,088 B | Hash PQ conjecture; $U \le 1$ *(public verify)* |
| Groth16 (BN254 / BLS12-381) | $O(m/\log m)$ EC MSM + FFT | ms – multi-s *(by $m$)* | ~1–3 ms *(3 pairings)* | 128–192 B | Broken by Shor; trusted setup *(public ZK-SNARK)* |
| PLONK (KZG) | $O(m \log m)$ FFT + MSM | Tens of ms – s | ~3–6 ms | ~400–800 B | Broken by Shor; universal SRS *(public ZK-SNARK)* |
| Bulletproofs (64-bit range) | $O(m \log m)$ EC ops | ~10–30 ms | ~1–5 ms ($O(m)$) | ~672 B | Broken by Shor; transparent *(public range PoK)* |
| STARKs (FRI / Poseidon) | $O(m \log^2 m)$ field + Merkle | Tens of ms – s | ~2–10 ms | ~40–200 KB | Post-quantum hash; transparent *(public ZK-STARK)* |

Table 4.3B underscores the exact architectural trade-off: general-purpose NP ZK-SNARKs and STARKs support non-interactive, third-party public verification of arbitrary arithmetic circuits, at the cost of millisecond-to-second proving times ($10^2\text{–}10^5\times$ slower than ENI6MA), pairing or hash-tree overheads, and (for elliptic-curve SNARKs) Shor exposure. Conversely, for designated-verifier knowledge proofs of identity/authority over enrolled 64-column catalogs, **ENI6MA delivers linear-time microsecond execution (`22.73 µs`) and $U = \infty$ privacy**.

---

## 5. Validation Laboratory Code Architecture and Independent Reproducibility Protocol

Every empirical metric, theorem constant, falsification control, and artifact digest reported in this paper can be independently audited, re-executed, and tested for failure modes using the open-source validation suite at [`https://github.com/eni6ma/itpok-observation-lab`](https://github.com/eni6ma/itpok-observation-lab) and the browser-accessible WASM verifier at [`https://itpok-observation-lab.wasmer.app/ieee-nist/`](https://itpok-observation-lab.wasmer.app/ieee-nist/).

### 5.1 Repository Code Map for Independent Reviewers

| Component Path | Role in Scientific Validation | Key Verified Artifacts / Entrypoints |
|---|---|---|
| [`bin/itpok-observe`](../bin/itpok-observe) | Native ARM64 prover, ETP verifier, online stats, NDJSON emitter | `485,392 B`, SHA-256 `b3a6ac3a...91028433` (also `linux-amd64` ELF) |
| [`web/public/observe.wasm`](../web/public/observe.wasm) | Portable browser/Node WebAssembly prover (`0` host imports) | `239,120 B`, SHA-256 `d8444c8a...952fb3d1` |
| [`constants.py`](../constants.py) | Pre-registered domain constants, SplitMix64 `PROFILE_PAIRS`, Pearson bounds | $N=64$, $q=70$, $\chi^2_{\max}=160$, $8/\sqrt{N}$ |
| [`analyze.py`](../analyze.py) | Independent public-only analyzer with withheld-field & canonical parser guards | Refuses `grader/` & `enrollment.json`; checks $\chi^2$, lag-1, 32 pairs |
| [`grade.py`](../grade.py) | Cross-checks independent `analyze.py` stats vs. recorder `stats.json` | Requires `GRADE PASS`, `inside_null == True`, `extractor_whole_word_hits == 0` |
| [`tools/analyze_public.py`](../tools/analyze_public.py) | Secondary zero-dependency Python 3.9+ stdlib public analyzer (`horner`/`legacy`) | Computes $D_0$, $\chi^2_j$, Pearson bands, 1K/99K holdout predictor |
| [`tools/benchmark_circuit.py`](../tools/benchmark_circuit.py) | Multi-trial scaling, 14-core parallelism, WASM, & OpenSSL 3.0.16 harness | Outputs [`logs/benchmark-circuit-arm64.json`](../logs/benchmark-circuit-arm64.json) |
| [`tests/test_controls.py`](../tests/test_controls.py) | Six positive falsification controls proving leak/correlation/fiber sensitivity | Verifies `MI > 0.9` verdict leaks, `|r|=1.0` pairs, `80/80` modal recovery |
| [`tests/test_performance_claims.py`](../tests/test_performance_claims.py) | Validates exact log-space constants, `--self-test`, seed determinism, `SHA256SUMS` | Verifies `999.1093` & `392.2741` bits, 10K live `GRADE PASS`, digests |
| [`tests/suite.test.mjs`](../tests/suite.test.mjs) | Node test suite validating public observer, entropy inventory, & motion parity | Runs alongside [`tests/test_analyze.py`](../tests/test_analyze.py) |
| [`logs/proof-100000.ndjson`](../logs/proof-100000.ndjson) | Archived $100{,}000$-record public proof log & summary stats | `52,171,429 B`, SHA-256 `784a2f16...11a34be83` (`stats`: `340deae4...e44e13`) |
| [`evidence/`](../evidence/) | Self-test & audit transcripts (`horner-rotation`, `etp-verify`, `wrong-tau`) | Verified SHA-256 digests in [`web/public/ieee-nist/SHA256SUMS.txt`](../web/public/ieee-nist/SHA256SUMS.txt) |

### 5.2 Exact Replication Commands

Researchers may clone the repository and verify every security, unicity, falsification, and cycle-level claim locally in under two minutes:

```bash
# 1. Verify cryptographic SHA-256 integrity of all public package & evidence artifacts
(cd web/public/ieee-nist && shasum -a 256 -c SHA256SUMS.txt)

# 2. Execute internal circuit integrity self-tests (disk_len=256, Horner rotation, ETP verify, wrong-tau rejection)
./bin/itpok-observe --self-test

# 3. Independently audit the 100,000-proof archive using two separate analyzers + grader
python3 analyze.py logs/proof-100000.ndjson
python3 grade.py logs/proof-100000.ndjson logs/proof-100000.stats.json
python3 tools/analyze_public.py logs/proof-100000.ndjson --profile horner | tail -n 30

# 4. Run full Python & Node validation suites (positive controls, determinism, 10K live gate, WASM, entropy math)
python3 -m unittest discover -s tests -p "test_*.py" -v
node --test tests/*.test.mjs
node tests/suite.test.mjs "$PWD"

# 5. Reproduce multi-trial native, 14-core, WASM, and OpenSSL benchmarks + measure macOS hardware PMU cycles
python3 tools/benchmark_circuit.py --trials 5 --out /tmp/repro-benchmark-arm64.json
/usr/bin/time -l ./bin/itpok-observe --count 100000 --seed $(printf 'a%.0s' {1..64}) --out /tmp/pmu.ndjson --stats /tmp/pmu.stats.json
```

---

## 6. Evidence-Rooted Conclusions, Scientific Invitation to Validate, and Systemic Consequences

### 6.1 Summary of Verified Scientific Findings

Rooted strictly in formal proofs inside the stated channel model, hardware PMU measurements, and independent statistical audits, our evidence establishes four core findings:

1. **Conserved Unicity Equivocation:** Under fresh withheld masks over the exact $70$-divisible $50{,}050$-entry 4-track catalog, the ideal Rosario–Wang channel enforces $\Pr[Z = z \mid X = x, G = g, B = b] = 70^{-64}$ and $I(X; L_N \mid B) = 0$, conserving the full canonical $999.1093$-bit credential prior across arbitrary finite horizons ($U = \infty$) while bounding blind single-shot forgery unconditionally at $70^{-64} \approx 8.1983 \times 10^{-119}$.
2. **Zero Detectable Empirical Redundancy Across $100{,}000$ Proofs:** Both the archived `logs/proof-100000.ndjson` transcript and freshly benchmarked `100K` runs clear every pre-registered gate (`max_chi2 = 101.8242` / `99.4596 <= 160.0`; `max_lag1_abs_r = 0.007364` / `0.010295 <= 0.025298`; `max_pair_abs_r = 0.009108` / `0.007496 <= 0.025298`; `0` whole-word holdout hits), with a Miller–Madow bias-corrected entropy excess of $1.5 \times 10^{-5}\text{ bits}$ across $64$ columns and $6 / 6$ synthetic falsification controls passing.
3. **Sub-100K-Cycle Linear-Time Proof Speed:** Replacing elliptic-curve scalar multiplications, pairings, and lattice NTTs with $64\times$ SHA-512 domain separations and overflow-free 8-limb 256-bit Horner reductions yields $\Theta(n)$ per-proof time: **`91,580.33` hardware cycles/proof** (**`1,430.94` cycles/col**) at **$4.42\text{–}4.45$ IPC**, **`22.73 ± 0.08 µs/proof`** single-core native (`44,000 /s`, $R^2 = 0.999986$), **`457,606 /s`** on 14 cores ($2.19\ \mu\text{s}$ effective), and **`30.68 ± 0.08 µs/proof`** inside zero-import `observe.wasm` ($R^2 = 1.000000$), outperforming same-machine OpenSSL ECDSA P-256, Ed25519, and RSA-2048 sign-plus-verify round-trips by **$2.17\times$**, **$2.34\times$**, and **$14.63\times$**.
4. **Scoped Epistemic Boundaries:** Within the deterministic `itpok-observe` CLI binary, finite ChaCha20/SHA-512 seeding yields post-quantum symmetric PRF security rather than literal unbounded-adversary infinite unicity; literal $U = \infty$ in deployment requires non-reused physical/withheld mask streams per ceremony.

### 6.2 Open Scientific Invitation to Independently Validate and Falsify

We invite researchers in information theory, post-quantum cryptography, zero-knowledge systems, and hardware side-channel security to scrutinize, attack, and replicate every claim in `ITPOK-POISSON-ETP-HORNER-V1`:

- **Statistical & Cryptanalytic Audits:** Download `logs/proof-100000.ndjson` (or generate multi-million-record traces with `bin/itpok-observe`) and apply spectral, NIST SP 800-22, neural mutual-information estimators, or differential distinguishers beyond registered SplitMix64 pairs.
- **Independent Porting & Hardware Profiling:** Benchmark hardware PMU cycle counts and power/EM side-channel traces on x86-64 (AES-NI/SHA-NI), ARM Neoverse servers, and constant-time hardware enclaves, particularly hardening rejection-sampled masking (`b < 210`).
- **Open Formal Milestones:** Complete public release of the Rust prover source for line-by-line Kerckhoffs inspection, machine-checked Universal Composability (UC) proofs for adaptive active-oracle soundness beyond single-shot Theorem 3, and compact binary header framing replacing verbose JSON formatting.

### 6.3 Systemic Implications and Consequences

If designated-verifier authentication channels shift from $U \le 1$ computational trapdoors to unicity-bounded $I(X; L_N \mid B) = 0$ proof generation executing in $\sim 91{,}580$ cycles ($\sim 22.7\ \mu\text{s}$), the security architecture of high-frequency systems undergoes a fundamental transition:

1. **Obsolescence of Harvest-Now-Decrypt-Later Credential Risk:** Long-lived passive interception archives lose value as cryptanalytic targets against enrolled credentials, regardless of future advances in quantum factoring, lattice sieving, or automated mathematical discovery.
2. **Per-Request Ephemeral Proof Economics:** At $44{,}000\text{ proofs/s/core}$ ($457{,}606\text{ /s}$ per $14$-core node), cryptographic proof generation is cheap enough to attach a fresh, nonce-bound, non-replayable proof to every individual transaction, API invocation, or autonomous-agent action rather than minting long-lived bearer session tokens.
3. **Complementary Post-Quantum Defense-in-Depth:** Publicly verifiable NIST standards (ML-KEM, ML-DSA, SLH-DSA) and transparent ZK-STARKs remain indispensable for open third-party broadcast verification, while unicity-bounded $O(n)$ ITPoK secures the high-throughput designated-verifier interior against structural obsolescence.

---

## References

1. C. E. Shannon, "Communication Theory of Secrecy Systems," *Bell System Technical Journal*, vol. 28, no. 4, pp. 656–715, Oct. 1949. DOI: `10.1002/j.1538-7305.1949.tb00928.x`.
2. T. M. Cover and J. A. Thomas, *Elements of Information Theory*, 2nd ed., Wiley-Interscience, 2006.
3. G. A. Miller, "Note on the bias of information estimates," in *Information Theory in Psychology*, H. Quastler, Ed., Free Press, 1955, pp. 95–100.
4. P. W. Shor, "Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer," *SIAM J. Comput.*, vol. 26, no. 5, pp. 1484–1509, 1997.
5. L. K. Grover, "A fast quantum mechanical algorithm for database search," *Proc. 28th ACM Symposium on Theory of Computing (STOC)*, 1996, pp. 212–219.
6. R. Bridson, "Fast Poisson disk sampling in arbitrary dimensions," *ACM SIGGRAPH 2007 Sketches*, 2007.
7. National Institute of Standards and Technology (NIST), *Module-Lattice-Based Digital Signature Standard (ML-DSA)*, FIPS 204, Aug. 2024; *Stateless Hash-Based Digital Signature Standard (SLH-DSA)*, FIPS 205, Aug. 2024.
8. J. Groth, "On the Size of Pairing-Based Non-interactive Arguments," *EUROCRYPT 2016*, LNCS 9666, pp. 305–326.
9. A. Gabizon, Z. J. Williamson, and O. Ciobotaru, "PLONK: Permutations over Lagrange-bases for Oecumenical Non-interactive arguments of Knowledge," IACR ePrint 2019/953.
10. B. Bünz, J. Bootle, D. Boneh, A. Poelstra, P. Wuille, and G. Maxwell, "Bulletproofs: Short Proofs for Confidential Transactions and More," *IEEE S&P 2018*, pp. 315–334.
11. E. Ben-Sasson, I. Bentov, Y. Horesh, and M. Riabzev, "Scalable, transparent, and post-quantum secure computational integrity," IACR ePrint 2018/046 (STARKs/FRI).
12. F. D. Rosario, L. G. Wang, O. Sulea, F. Perez, T. Elgamal, and L. Root, *Rosario–Wang ITPoK Observation Laboratory & Coupled White Paper Series*, `github.com/eni6ma/itpok-observation-lab`, Zenodo DOIs `10.5281/zenodo.24900852`, `10.5281/zenodo.24906268`; Figshare DOIs `10.6084/m9.figshare.35235277.v1`, `10.6084/m9.figshare.35235634.v1`.
