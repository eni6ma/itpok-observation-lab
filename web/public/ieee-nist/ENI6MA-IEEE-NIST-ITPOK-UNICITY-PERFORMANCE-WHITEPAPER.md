# Information-Theoretic Unicity Security and Microsecond-Scale Proof Generation in ENI6MA: Theoretical Foundations, Empirical Validation, and Architectural Positioning of the Rosario–Wang ITPoK Construction

**Authors:** Frank Dylan Rosario¹ (ORCID: `0009-0008-2740-6840`), Lin Grant Wang, Octavia Sulea, Francisco Perez, Taher Elgamal, and Lucas Root  
**Affiliation:** ENI6MA and Rosario Cybernetics  
**¹Corresponding Author:** Frank Dylan Rosario (`https://orcid.org/0009-0008-2740-6840`)  
**Document Classification:** IEEE / NIST Technical White Paper & Empirical Evidence Monograph  
**Submission & Archival Targets:** Institute of Electrical and Electronics Engineers (IEEE) · National Institute of Standards and Technology (NIST) · Zenodo (`CC BY-NC 4.0`) · Figshare (`CC BY 4.0`)  
**Cryptographic Profile:** `ITPOK-POISSON-ETP-HORNER-V1` (Unified `64 × 70` Fiber Projection over 50,050-Entry UTF-8 Catalog)  
**Empirical Benchmark Scope:** $N = 100{,}000$ Verified End-to-End Proofs (Apple Silicon ARM64 Native)  
**Public Proof Archive:** `https://itpok-observation-lab.wasmer.app/ieee-nist/` · `https://github.com/eni6ma/itpok-observation-lab`  
**Date:** December 6, 2026  
**Version:** 2.1 (Pre-Publication Review Edition for Zenodo & Figshare)  

---

## Abstract

Contemporary digital authentication rests almost universally upon computational hardness assumptions—the conjectured intractability of integer factorization, elliptic curve discrete logarithms, or structured lattice problems. While computational cryptography enabled global commerce among mutually untrusted parties, the convergence of fault-tolerant quantum computation and frontier artificial intelligence capable of automated mathematical discovery introduces systemic uncertainty regarding the multi-decade durability of hardness-based credentials. This white paper presents a unified theoretical and empirical investigation of **ENI6MA** and the underlying **Rosario–Wang Information-Theoretic Proof of Knowledge (ITPoK)** construction, instantiated in the reproducible `ITPOK-POISSON-ETP-HORNER-V1` engineering profile. Rather than estimating the computational work required to invert a secret-dependent public artifact, the Rosario–Wang paradigm constructs a designated-verifier authentication channel whose complete public transcript—challenges, released witnesses, and constant-accept honest verdicts—is provably statistically independent of the enrolled credential $X$. Under the sequential root-independent conditional observation law, mutual information vanishes identically across arbitrary finite observation horizons, $I(X; \mathcal{T}_1, \dots, \mathcal{T}_N \mid B) = 0$, preserving full prior equivocation $H(X \mid L_N) = H(X)$ and driving Shannon's random-cipher unicity distance $U \approx H(K)/D$ toward infinity ($U \to \infty$ as $D \to 0$). Within the unified `64 × 70` fiber projection over a 50,050-entry UTF-8 catalog, this yields a canonical credential entropy prior of $H(K) = 64 \log_2(50{,}050) \approx 999.1093$ bits (uniform single-guess probability $1.7304 \times 10^{-301}$), a 392.2741-bit response domain ($70^{64}$), and an exact blind-injection forgery bound of $\Pr[\text{accept}] = 70^{-64} \approx 2^{-392.2741}$ in the restricted blind-submission experiment.

Critically, this monograph demonstrates that information-theoretic credential privacy need not incur prohibitive computational latency. Empirical benchmarking of the native ARM64 `itpok-observe` binary (`485 KB`) on Apple Silicon produces **100,000 complete 64-column NDJSON proofs in 2.58 seconds**, corresponding to a sustained single-threaded throughput of **38,759.69 proofs/second** and a mean per-proof latency of **25.80 microseconds**—outperforming single-core ECDSA P-256 signing by roughly an order of magnitude and remaining faster than single-core Ed25519 and NIST FIPS 204 ML-DSA operations while providing a 392.27-bit witness space. All 100,000 generated records pass every pre-registered statistical gate without post-hoc correction (`GATE APPLIED — INSIDE NULL HYPOTHESIS SPACE`): maximum position chi-square reaches $101.8242 \le 160.0$ with a 64-column mean of $69.0093$ against the exact theoretical expectation $\mathbb{E}[\chi^2_{69}] = 69.0$; maximum lag-1 temporal Pearson correlation is $|r|_{\max} = 0.007364$ and maximum SplitMix64-registered cross-column pair correlation is $|r|_{\max} = 0.009108$, both well beneath the $8/\sqrt{N} = 0.025298$ threshold; and modal word extraction yields zero whole-word hits with a per-position match rate of $0.014295$ versus the exact uniform null $1/70 = 0.014286$. By integrating Shannon unicity theory, overflow-free 256-bit Horner modular folding over Bridson Poisson-disk snapshots, rigorous falsification testing, and HTTP6 request-bound hereditary authority, this paper establishes an actionable scientific and engineering foundation for IEEE and NIST review.

**Index Terms:** Information-Theoretic Security, Unicity Distance, Information-Theoretic Proof of Knowledge (ITPoK), Rosario–Wang Construction, ENI6MA, Shannon Perfect Secrecy, Sequential Privacy, Poisson-Disk Sampling, Horner Polynomial Folding, Post-Quantum Authentication, Post-AI Cryptography, HTTP6 Hereditary Authority, Statistical Null-Band Validation.

---

## Nomenclature and Core Symbols

| Symbol | Formal Definition | Profile Value / Scope |
|---|---|---|
| $X$, $K$ | Private enrolled credential (64-rank vector over 50,050-entry UTF-8 catalog) | $H(K) = 64\log_2(50{,}050) \approx 999.1093$ bits |
| $d$ | Private permutation / bijection over the 70-fiber alphabet | $H(d) = \log_2(70!) \approx 332.4533$ bits |
| $q$, $H$ | Per-column fiber modulus / response alphabet cardinality | $q_j = 70$ for all $j \in \{0, \dots, 63\}$ |
| $N_{\text{col}}$, $T$ | Number of witness positions (columns) per authentication event | $64$ columns; response space $70^{64} \approx 2^{392.2741}$ |
| $\tau$ | Monotonic one-use microsecond nonce timestamp (canonical decimal string / 16-hex) | $\tau_0 = 1{,}700{,}000{,}000{,}000{,}000$ |
| $G$, $Z$, $V$, $L$ | Public challenges, released witnesses, verifier verdicts, and observable metadata | Complete public transcript $\mathcal{T}_i = (G_i, Z_i, V_i, L_i)$ |
| $L_N$ | Cumulative public observation archive across $N$ events | $L_N = (\mathcal{T}_1, \dots, \mathcal{T}_N)$ |
| $B$ | Adversary's permitted prior background knowledge | Conditioned in $I(X; L_N \mid B) = 0$ |
| $H(X \mid L_N)$ | Posterior equivocation of the credential given $N$ public transcripts | Equals $H(X)$ under root-independent law |
| $U$ | Shannon unicity distance in the random-cipher comparison model | $U \approx H(K)/D$; $U \to \infty$ as $D \to 0$ |
| $D_0$, $D_1$ | Empirical frequency and correlation diagnostic readings on public residues | Distinct from formal channel leakage $D$ |
| $\mathcal{P}$ | Bridson Poisson-disk configuration $\{d_{\min}, w, h, k, n_{\mathrm{limit}}\}$ | $\{0.05, 1, 1, 30, 256\}$, `disk_len = 256` |
| $\mathcal{H}_{\mathrm{pool}}$ | SHA-256 digest over ordered Poisson-disk point identifiers $ID_i$ | Bound into ETP artifact and snapshot HMAC |

---

## Table of Contents

- **Chapter I:** Introduction — Beyond Computational Hardness in the Post-Quantum and Post-AI Era
- **Chapter II:** Information-Theoretic Foundations — Shannon Secrecy, Equivocation, and Unicity Distance
- **Chapter III:** The Rosario–Wang ITPoK Construction — Sequential Privacy, Joint Verdicts, and Authentication Soundness
- **Chapter IV:** Cryptographic Engineering of the Poisson–ETP–Horner Circuit Architecture
- **Chapter V:** Empirical Proof-Generation Performance, Microarchitecture, and Scalability Analysis
- **Chapter VI:** Pre-Registered Statistical Validation, Hypothesis Testing, and Falsification Methodology
- **Chapter VII:** Cross-Benchmark Positioning Against Classical and NIST Post-Quantum Primitives
- **Chapter VIII:** Production Architecture, HTTP6 Hereditary Authority, Governance, and Standardization Roadmap
- **Appendices A–C:** Reproducibility Protocol, Mathematical Inventory, and Statistical Gate Definitions
- **References**

---

## Chapter I: Introduction — Beyond Computational Hardness in the Post-Quantum and Post-AI Era

### 1.1 The Structural Fragility of Hardness-Based Authentication

For nearly half a century, the security architecture of the global internet has been anchored to a single epistemological wager: that specific algebraic problems—integer factorization in RSA, the discrete logarithm problem over finite fields and elliptic curves in Diffie–Hellman and ECDSA, and more recently the Learning With Errors (LWE) and Module-LWE problems in lattice-based post-quantum cryptography—will remain computationally infeasible for any realistic adversary over the operational lifetime of the secrets they protect. That wager produced extraordinary civilizational dividends. Public-key cryptography enabled strangers across continents to establish encrypted sessions, authenticate institutional identities, and sign legally binding digital artifacts without prior physical key exchange. Yet from an information-theoretic perspective, every conventional public-key signature and authentication transcript shares an unavoidable structural vulnerability: the public artifacts released on the wire are mathematically determined by, and therefore statistically dependent upon, the underlying private key. A public key $pk = f(sk)$ and a sequence of signatures $\sigma_1, \dots, \sigma_N$ contain more than enough Shannon information to uniquely identify the private key $sk$—in Shannon's terminology, their unicity distance is tiny, frequently equal to a single key-pair publication. The secret survives solely because the inverse map $f^{-1}$ is conjectured to demand exponential computational effort.

Events in late 2026 underscored how rapidly the boundary of conjectured computational infeasibility can shift. On December 2, 2026, the National Security Agency (NSA) issued an advisory urging national security system operators to execute an immediate transition toward post-quantum cryptography. One day later, on December 3, 2026, the Google Chrome security team announced a schedule to distrust certificate authority keys utilizing ECDSA P-256 starting March 15, 2027, amid widespread industry reporting regarding potential cryptanalytic pressures against elliptic curve parameters. On December 5, 2026, OpenAI and Anthropic released a joint public statement confirming that researchers at both frontier artificial intelligence laboratories had independently discovered previously unknown mathematical weaknesses in cryptographic mechanisms deployed across internet infrastructure while evaluating unreleased AI models, prompting both organizations to accelerate their own post-quantum migrations into the first half of 2027. Although those laboratories clarified that their undisclosed findings did not affect NIST's standardized post-quantum algorithms (FIPS 203 ML-KEM, FIPS 204 ML-DSA, and FIPS 205 SLH-DSA) and posed no immediate public compromise, the broader strategic lesson transcends any single curve or parameter set. For the first time in the history of cryptology, adversaries combine two orthogonal accelerators: quantum computation, which collapses entire complexity classes via Shor's and Grover's algorithms, and autonomous mathematical-reasoning AI systems, which can systematically explore algebraic structures, discover hidden linear or geometric shortcuts, and synthesize novel cryptanalytic attacks at speeds inaccessible to human researchers alone.

This dual acceleration exposes a profound temporal asymmetry inherent in computational authentication. Every authentication transcript transmitted across a public network today can be passively recorded, archived indefinitely at negligible storage cost, and subjected to future cryptanalytic breakthroughs—a threat widely recognized for confidentiality as "harvest now, decrypt later," but equally dangerous for long-lived identity credentials, signing keys, and behavioral authentication traces as "harvest now, recover later." When an algorithm's security rests exclusively on computational work factors, any unexpected mathematical advance retroactively compromises the secrecy of every historical archive containing secret-dependent public transcripts. NIST's post-quantum cryptography standardization program represents an essential and urgent engineering defense within the computational paradigm, raising the conjectured attack cost against known quantum algorithms. Nevertheless, lattice, code-based, multivariate, and isogeny assumptions remain conjectures about worst-case-to-average-case reductions and algorithmic complexity—not proofs that the public channel lacks the information required to recover the secret.

### 1.2 The ENI6MA Paradigm Shift: Information-Theoretic Proof of Knowledge (ITPoK)

This white paper examines a fundamentally different category of cryptographic defense: **Information-Theoretic Proof of Knowledge (ITPoK)** as formulated in the **Rosario–Wang construction** and engineered within the **ENI6MA** verification architecture. Rather than asking *how many CPU cycles, qubits, or neural-network FLOPs an adversary must expend to invert a public transcript*, the Rosario–Wang paradigm asks a logically prior question rooted directly in Claude Shannon's 1949 *Communication Theory of Secrecy Systems*: **can an authentication protocol be constructed such that the complete joint probability distribution of its public channel observations is strictly independent of the enrolled private credential?**

When the answer to that question is affirmative within a formally specified designated-verifier observation model, the consequences for post-quantum and post-AI security are dramatic. If the mutual information between the private credential $X$ and the cumulative public archive $L_N = (\mathcal{T}_1, \dots, \mathcal{T}_N)$ conditioned on permitted prior background knowledge $B$ equals zero—that is, $I(X; L_N \mid B) = 0$—then by the Data-Processing Inequality of information theory, *no* deterministic or randomized computation applied to $L_N$ can extract a single bit of advantage regarding $X$. A frontier language model equipped with novel algebraic-geometry heuristics, a fault-tolerant quantum computer executing arbitrary circuits over the classical archive, or an unbounded Bayesian supercomputer evaluating every conceivable hypothesis all confront the exact same mathematical wall: **intelligence cannot discover information that does not exist in the channel.** Even after observing one million, one billion, or $10^{100}$ valid honest authentication transcripts satisfying the sequential root-independent conditional observation law, the observer's posterior distribution over candidate credentials remains identically equal to the prior distribution, and the credential's conditional entropy (equivocation) remains invariant: $H(X \mid L_N) = H(X)$. In the language of Shannon unicity theory, the channel exhibits zero credential redundancy ($D = 0$), pushing the unicity distance $U \approx H(K)/D$ to infinity.

Crucially, academic rigor demands immediate clarity regarding what information-theoretic credential privacy *is* and *is not*. ENI6MA is a **designated-verifier, private-reference** architecture, not a drop-in public-key replacement for globally verifiable certificates where any unprivileged third party verifies signatures using a public key alone. Just as Shannon's one-time pad achieves perfect secrecy only by withholding fresh, uniformly distributed key material from the eavesdropper's channel, the Rosario–Wang construction achieves zero-information credential privacy by partitioning what is necessary to verify membership (an authorized verifier holding protected private reference state and synchronized Poisson-disk snapshot resources) from what is visible on the public wire (nonce timestamps, Horner-folded projective offsets, uniformly masked witness residues, and constant-accept validation bits). Equally important, credential privacy ($I(X; L_N \mid B) = 0$) is mathematically distinct from authentication soundness: hiding a secret perfectly does not automatically prevent unauthorized forgery. As developed in Chapter III, the Rosario–Wang formalization treats both properties separately, establishing an exact information-theoretic blind-injection forgery bound of $\Pr[\text{accept}] = H^{-q} = 70^{-64} \approx 2^{-392.2741}$ in the restricted blind-submission experiment while explicitly delimiting active-oracle interfaces and implementation boundaries.

### 1.3 Bridging Theory and Silicon: Why Performance Matters for Information-Theoretic Security

Historically, information-theoretic cryptographic constructions have suffered from a perception among systems engineers and standards bodies that they are either purely theoretical curiosities or operationally unwieldy—burdened by massive key-management overheads, sluggish execution, or fragile statistical behavior when translated into finite-precision software. A central contribution of the empirical evidence presented in this white paper is demonstrating that a high-dimensional, 64-column ITPoK engine can execute at **microsecond latency on commodity silicon** while satisfying stringent, pre-registered statistical uniformity and independence gates.

Specifically, the unified `ITPOK-POISSON-ETP-HORNER-V1` profile maps a 50,050-entry UTF-8 credential catalog across a four-track fiber projection into 64 independent witness columns of modulus $q = 70$, giving a canonical credential entropy prior of $H(K) = 64 \log_2(50{,}050) \approx 999.1093$ bits and a per-event public witness domain of $64 \log_2(70) \approx 392.2741$ bits. Each authentication event derives its dynamic alphabet rotation from a Bridson Poisson-disk geometric snapshot (`disk_len = 256`, $d_{\min} = 0.05$) folded against a one-use microsecond nonce timestamp $\tau$ through an exact, overflow-free 256-bit Horner modular reduction over SHA-512 domain-separated 512-bit words, bound cryptographically via an Exponential Time Probability (ETP) artifact and verified on every single emission. When benchmarked natively on Apple Silicon ARM64 via the compact 485 KB `itpok-observe` executable, this full end-to-end pipeline generates **100,000 complete NDJSON proof records in 2.58 seconds**—an average of **25.80 microseconds per proof** (`38,759.69 proofs/second` on a single execution core).

That performance envelope reshapes how researchers and standards committees can view information-theoretic authentication. At 25.80 microseconds per proof, interactive user-facing ceremonies of 1,000 to 50,000 proofs complete in 25.8 milliseconds to 1.29 seconds; batch archival generation of 1,000,000 proofs finishes in 25.8 seconds; and single-threaded projection to 100,000,000 proofs requires approximately 43 minutes—scaling down to under a single minute on a 64-core ARM64 cloud server. Moreover, this speed is achieved without sacrificing empirical channel cleanliness: across all 64 columns and 100,000 sequential proofs, every pre-registered chi-square frequency test, lag-1 temporal autocorrelation test, 32-pair SplitMix64 cross-column correlation test, and modal extraction test remains comfortably inside the theoretical null hypothesis space. Even more compelling for scientific reviewers, the engineering development record of the profile documents a concrete falsification victory: an earlier prototype carrying a subtle linear-shift bug in its Horner domain separators (`limb[0]` offsets `1, 13, 43`) was *caught and rejected* (`GRADE FAIL`) by the exact same pre-registered statistical gates, leading directly to the overflow-free SHA-512 domain-separated rebuild that now achieves `GRADE PASS` across native ARM64, Linux x86-64, and portable WebAssembly (`observe.wasm`) targets.

### 1.4 Scope, Scientific Discipline, and Organization of This White Paper

To meet the evidentiary standards expected by IEEE peer reviewers and NIST cryptographic working groups, this white paper enforces strict epistemic discipline throughout all eight chapters. First, we maintain an explicit boundary between *mathematical theorems within a formal channel model* (such as $I(X; L_N \mid B) = 0$ and infinite theoretical unicity) and *finite-sample empirical diagnostics* (such as $\chi^2$ and Pearson $r$ measurements over $N = 100{,}000$ records), emphasizing that passing statistical gates characterizes public-channel uniformity and catches implementation regressions without by itself proving root independence or universal active soundness. Second, we preserve exact mathematical precision across all entropy calculations, log-space guessing probabilities, and cross-benchmark throughput comparisons, explicitly correcting and reconciling single-core versus parallel cluster projections so that every table withstands independent recalculation. Third, we situate ENI6MA within the broader operational architecture of **HTTP6**—where information-theoretic credential privacy is paired with request-specific, atomically consumed, policy-bound hereditary authority for both human principals and autonomous AI agents.

The remainder of this monograph proceeds as follows. **Chapter II** develops the information-theoretic foundations of ENI6MA from Shannon's 1949 framework, deriving the complete mathematical entropy inventory and proving the unicity-distance divergence under zero redundancy. **Chapter III** formalizes the Rosario–Wang ITPoK construction, sequential privacy across unlimited archives, joint verdict privacy, and blind-injection soundness bounds. **Chapter IV** dissects the cryptographic engineering of the `ITPOK-POISSON-ETP-HORNER-V1` circuit, including Bridson Poisson-disk snapshots, overflow-free 256-bit Horner folding, ETP artifact commitments, and the domain-separator falsification case study. **Chapter V** presents the ARM64 empirical performance benchmark, microarchitectural analysis, and rigorous single-core and multi-core scalability projections. **Chapter VI** examines the pre-registered statistical validation suite, the 100,000-record `GRADE PASS` evidence, and the ten synthetic falsification controls. **Chapter VII** benchmarks ENI6MA against RSA-2048, ECDSA P-256, Ed25519, AES-128/256, SHA-2/3, and NIST FIPS 203/204/205 post-quantum standards. Finally, **Chapter VIII** synthesizes production deployment architecture, HTTP6 hereditary authority, operational threat boundaries, and a multi-phase IEEE/NIST standardization roadmap.

---

## Chapter II: Information-Theoretic Foundations — Shannon Secrecy, Equivocation, and Unicity Distance

### 2.1 From Computational Work Factors to Channel Mutual Information

Every rigorous security proof begins by specifying what the adversary can observe and what computational or physical resources the adversary commands. In classical and post-quantum computational cryptography, security is defined asymptotically or concretely against probabilistic polynomial-time (PPT) or bounded quantum polynomial-time (QPT) adversaries. An encryption or signature scheme is declared secure if the probability that any resource-bounded adversary breaks a defined security game is bounded by a negligible function $\epsilon(\lambda)$ of a security parameter $\lambda$, under the unproven assumption that a foundational problem—such as factoring a semiprime $n = pq$, finding $x$ given $g^x \bmod p$, or solving Short Integer Solution (SIS) / Module-LWE—admits no efficient algorithm. Because the public key and protocol transcripts mathematically constrain the secret key, the conditional entropy of the secret key given the public transcript drops rapidly toward zero. Security exists strictly in the gap between *information-theoretic identifiability* and *algorithmic tractability*.

Information-theoretic security operates in a strictly stronger adversarial model first axiomatized by Claude E. Shannon in his landmark 1949 paper, *Communication Theory of Secrecy Systems* [1]. Instead of bounding the adversary's computation time, Shannon modeled an adversary with *unbounded computational power*—capable of instantaneous exhaustive search, arbitrary algebraic manipulation, and optimal Bayesian inference over the entire hypothesis space—and bounded instead the **statistical information present in the adversary's observation channel**. Let $X$ denote a discrete random variable representing the private enrolled credential drawn from a finite credential space $\mathcal{X}$ according to a prior probability distribution $P_X(x) = \Pr[X = x]$. The adversary's initial uncertainty regarding $X$ before observing any authentication exchange is quantified by the Shannon entropy:

$$H(X) = -\sum_{x \in \mathcal{X}} P_X(x) \log_2 P_X(x) \quad \text{(bits)}.$$

When the credential prior is uniform over $\mathcal{X}$, this simplifies to $H(X) = \log_2 |\mathcal{X}|$. Now suppose the adversary also possesses some permitted background knowledge $B$ (for instance, public protocol parameters, the 50,050-entry UTF-8 catalog structure, column moduli, or prior institutional metadata) and subsequently observes a public transcript variable $O \in \mathcal{O}$ generated by the authentication system. Following observation of a concrete realization $O = o$ alongside $B = b$, the optimal unbounded adversary updates its belief over candidate credentials via Bayes' theorem:

$$P_{X \mid O, B}(x \mid o, b) = \frac{P_{O \mid X, B}(o \mid x, b)\, P_{X \mid B}(x \mid b)}{\sum_{x' \in \mathcal{X}} P_{O \mid X, B}(o \mid x', b)\, P_{X \mid B}(x' \mid b)}.$$

The adversary's remaining uncertainty—termed the **equivocation** of the credential given the observed transcript—is the conditional Shannon entropy:

$$H(X \mid O, B) = -\sum_{b, o, x} P_{X, O, B}(x, o, b) \log_2 P_{X \mid O, B}(x \mid o, b).$$

The exact quantity of information that the public transcript $O$ reveals about the credential $X$, beyond what was already contained in $B$, is the **conditional mutual information**:

$$I(X; O \mid B) = H(X \mid B) - H(X \mid O, B) = \sum_{b, o, x} P_{X, O, B}(x, o, b) \log_2 \frac{P_{O \mid X, B}(o \mid x, b)}{P_{O \mid B}(o \mid b)} \ge 0.$$

By the non-negativity of Kullback–Leibler divergence, $I(X; O \mid B) = 0$ holds **if and only if** the conditional likelihood $P_{O \mid X, B}(o \mid x, b)$ is identical for every candidate credential $x \in \mathcal{X}$ having positive prior probability $P_{X \mid B}(x \mid b) > 0$. Whenever that likelihood invariance holds, the factor $P_{O \mid X, B}(o \mid x, b)$ cancels identically from the numerator and denominator of Bayes' theorem, yielding the exact posterior invariance identity:

$$P_{X \mid O, B}(x \mid o, b) = P_{X \mid B}(x \mid b) \quad \forall x \in \mathcal{X}, \forall o \in \mathcal{O}.$$

### 2.2 The Data-Processing Inequality and Post-AI / Post-Quantum Invariance

To appreciate why this identity generates profound excitement in the post-quantum and post-AI era, consider any conceivable analytical attack an adversary might deploy against an archived public transcript $O$. Whether the adversary runs classical frequency analysis, higher-order spectral correlation tests, deep neural representation learning, transformer-based symbolic regression, brute-force hypothesis enumeration, or a future quantum algorithm taking the classical record $O$ as input and producing an output measurement $Y = \mathcal{A}(O, B, R)$ (where $R$ is local adversarial randomness independent of $X$), the triple $(X, O, Y)$ forms a Markov chain $X \to (O, B) \to Y$ conditioned on $B$. By the **Data-Processing Inequality (DPI)** of information theory:

$$0 \le I(X; Y \mid B) \le I(X; O \mid B).$$

Whenever the protocol satisfies $I(X; O \mid B) = 0$, the sandwich inequality forces $I(X; Y \mid B) = 0$ identically for *every* computable or even uncomputable function $\mathcal{A}$. Notice the extraordinary strength of this universal quantification: unlike computational security proofs, which must either track specific known attack families or reduce to conjectured hard problems that an AI mathematician might eventually crack, an information-theoretic zero-mutual-information proof simultaneously defeats *every algorithm that has ever been invented or will ever be invented*, provided the adversary's evidence is restricted to the modeled channel $O$. Even a quantum computer possessing millions of logical qubits cannot extract mutual information from a classical record whose conditional distribution is independent of $X$, because unitary evolution and projective measurement over states prepared solely from $(O, B)$ obey Holevo's bound and the quantum data-processing inequality, preserving $I(X; Y \mid B) = 0$.

### 2.3 Shannon's Unicity Distance and the Zero-Redundancy Limit

In Section 15 of his 1949 paper, Shannon introduced the concept of **unicity distance** $U$ to characterize how much ciphertext an unbounded adversary must intercept before a computational or classical cipher yields a unique solution for the secret key. In Shannon's random-cipher approximation, a cipher mapping plaintext redundancy $D$ (measured in bits per symbol or bits per intercepted message) with a secret key of entropy $H(K)$ leaks information progressively with each observed block. After observing $N$ records, the expected number of spurious keys—incorrect candidate keys that remain consistent with all $N$ intercepted observations—decays exponentially as roughly $2^{H(K) - N D} - 1$. The **unicity distance** $U$ is defined as the observation horizon at which the expected number of spurious keys drops to zero (equivalently, where conditional equivocation $H(K \mid L_N)$ collapses to zero):

$$U \approx \frac{H(K)}{D}, \qquad \text{with first whole-record crossing } N_{\text{cross}} = \lceil U \rceil.$$

For conventional ciphers and public-key systems, $D > 0$ is strictly positive. In standard English text encrypted under a classical substitution cipher ($D \approx 3.2$ bits/character), unicity is reached in fewer than 30 characters. In modern asymmetric cryptography, where a public key or signature deterministically binds the private key to a single algebraic solution, $D$ is so large relative to $H(K)$ that $U \le 1$: a single intercepted public key suffices in principle to uniquely pin down the secret key for an unbounded observer. Even in a hypothetical weakly leaking authentication channel that reveals just $D = 1$ bit of credential information per authentication event against a 999.1093-bit credential prior, the unicity model predicts exact collapse at $U \approx 999.1093$ records—a first whole-record crossing at $N = 1{,}000$ events, easily accumulated by any passive network observer over days or weeks.

In stark contrast, ENI6MA and the Rosario–Wang construction are engineered to operate at the **exact zero-redundancy boundary** ($D = 0$). Under the sequential root-independent conditional observation law—established formally in Chapter III—each additional public transcript $\mathcal{T}_i$ contributes zero incremental mutual information given the prior history $L_{i-1}$:

$$I(X; L_N \mid B) = \sum_{i=1}^{N} I(X; \mathcal{T}_i \mid L_{i-1}, B) = 0 \implies H(X \mid L_N, B) = H(X \mid B) \quad \forall N \in \mathbb{N}.$$

In the Shannon unicity framework, taking $D \to 0^+$ causes the unicity distance to diverge without bound:

$$\lim_{D \to 0^+} \frac{H(K)}{D} = +\infty.$$

This divergence is the precise meaning of **Unicity Information-Theoretic Security**: for any non-degenerate prior $H(X) > 0$, *no finite unicity point exists* from passive observation of the modeled channel. Whether an adversary collects $N = 10^5$, $N = 10^9$, or $N = 10^{100}$ valid honest transcripts, the equivocation curve $H(X \mid L_N)$ remains a flat horizontal line at $H(X)$ rather than sloping downward toward zero. As emphasized in the ITPoK Observation Laboratory's interactive models, it is essential to keep this mathematical limit distinct from finite engineering capacities such as the width of a 64-bit microsecond nonce namespace: the mathematical theorem governs every admissible sequence length within the defined protocol domain, whereas real deployments must additionally enforce non-repeating nonce lifetimes and key-rotation policies.

### 2.4 Complete Mathematical Entropy Inventory of ENI6MA (`64 × 70` over 50,050 UTF-8)

A recurring pitfall in cryptographic white papers is conflating distinct combinatorial spaces—treating total wire length, catalog size, mask randomness, and credential entropy as interchangeable proxies for "security bits." Following the exact mathematical inventory established in the ITPoK Observation Laboratory (Equation 7 and the canonical space table), ENI6MA separates every structural space rigorously, computing each value from exact unrounded logarithmic expressions rather than sums of truncated decimals.

In the unified `ITPOK-POISSON-ETP-HORNER-V1` profile, an enrolled credential $K$ consists of $N_{\text{col}} = 64$ independent secret ranks drawn from a canonical 50,050-entry UTF-8 catalog (partitioned across four tracks of sizes $[1{,}400;\ 8{,}400;\ 39{,}900;\ 350]$, summing to $50{,}050$ and each exactly divisible by the column fiber modulus $q = 70$). Under the canonical uniform prior, the credential entropy is:

$$H(K) = \log_2\!\left(50{,}050^{64}\right) = 64 \log_2(50{,}050) \approx 999.1093 \text{ bits}.$$

The probability of a single blind uniform guess hitting the exact enrolled credential is computed in log-space as $10^{-H(K)\log_{10} 2}$ to avoid IEEE 754 floating-point underflow, yielding $1.7304 \times 10^{-301}$. Table 2.1 compiles the full hierarchy of spaces relevant to the Rosario–Wang / ENI6MA model alongside standard NIST symmetric references.

| Space Designation | Exact Mathematical Expression | Capacity (Bits) | Uniform Single-Guess Probability | Semantic Role in Model |
|---|---|---:|---:|---|
| AES-128 (Reference) | $128$ | $128.0000$ | $2.9387 \times 10^{-39}$ | Standard symmetric computational benchmark |
| AES-256 (Reference) | $256$ | $256.0000$ | $8.6362 \times 10^{-78}$ | Post-quantum Grover-resistant symmetric reference |
| Private Bijection $d$ | $\log_2(70!)$ | $332.4533$ | $8.3482 \times 10^{-101}$ | Secret 70-fiber permutation held within verifier boundary |
| Public Response Domain | $64 \log_2(70)$ | $392.2741$ | $8.1983 \times 10^{-119}$ | Witness space per event; blind single-word guess exponent |
| Ideal Fresh Masks (One Event) | $134 \log_2(70)$ | $821.3239$ | $5.7130 \times 10^{-248}$ | Fresh event masking randomness in full ideal model |
| Credential (Padding Excluded) | $64 \log_2(50{,}000)$ | $999.0170$ | $1.8447 \times 10^{-301}$ | Core 50,000-symbol uniform credential prior |
| Credential (Distinct Ranks) | $\log_2\!\left((50{,}050)_{64}\right)$ | $999.0511$ | $1.8015 \times 10^{-301}$ | Falling factorial without replacement across 64 ranks |
| **Canonical Credential $H(K)$** | **$64 \log_2(50{,}050)$** | **$999.1093$** | **$1.7304 \times 10^{-301}$** | **Default canonical uniform credential prior (Eq. 7)** |
| Static Secret Pair $(K, d)$ | $64\log_2(50{,}050) + \log_2(70!)$ | $1{,}331.5625$ | $1.4446 \times 10^{-401}$ | Joint static enrollment state (independent uniform factors) |
| Static + Ideal Event Masks | $H(K) + H(d) + 134\log_2(70)$ | $2{,}152.8865$ | $8.2527 \times 10^{-649}$ | Combined static enrollment plus single-event ideal mask space |

*Table 2.1: Exact mathematical entropy inventory of ENI6MA (`ITPOK-POISSON-ETP-HORNER-V1`) versus AES reference benchmarks. Only the credential rows represent credential priors; joint capacities assume independent uniform factors and are not conflated with universal forgery bounds.*

In addition, the combinatorial configuration capacity of the full 50,050-entry catalog ordering exceeds $799{,}084.77$ bits; however, ENI6MA explicitly excludes catalog configuration capacity from credential entropy calculations because the catalog definition is treated as public background knowledge $B$, not secret root entropy. This rigorous accounting guarantees that no artificial entropy inflation enters the security analysis.

### 2.5 The Withheld-Pad Condition and Epistemic Discipline

A cornerstone of Shannon's 1949 theorem—and an explicit standard enforced by NIST cryptographic reviews—is the **withheld-pad condition**: perfect secrecy ($P(M = m \mid C = c) = P(M = m)$) requires a secret key $K$ satisfying $H(K) \ge H(M)$, distributed uniformly and independently of the message $M$, and *strictly absent from the adversary's observation tape*. In a one-time pad $C = M \oplus K$, every bit of $K$ must be withheld from the channel and never reused.

ENI6MA's technical documentation carefully articulates how this principle applies to the `ITPOK-POISSON-ETP-HORNER-V1` observation profile so that academic reviewers encounter zero ambiguity. First, **transmission length is not key entropy**: symbols that appear publicly on the observation tape are part of the ciphertext/transcript $C$, never part of $H(K)$. Likewise, if a future protocol extension introduces prover-selected bookend turns to obscure structural alignment, the alignment entropy is bounded strictly by $\log_2$ of the bookend count range—the bookend count is *not* a cryptographic pad, and bookend turns are explicitly deferred in `ITPOK-POISSON-ETP-HORNER-V1`. Second, in the published `itpok-observe` educational recorder binary, the Poisson-disk snapshot is embedded inside the local executable so that independent researchers can run deterministic self-tests and reproduce exact benchmark logs; therefore, the zero-mutual-information statement is formally scoped to the **public observation tape** (timestamps, 64 offsets, 64 witnesses, and the pass bit), whereas production deployments must isolate the snapshot, private bijection, enrollment secret, and fresh mask entropy inside a protected hardware or enclave boundary inaccessible to the observer. Third, empirical histogram uniformity and vanishing Pearson correlations on a finite tape confirm the absence of detectable marginal and pairwise redundancy ($D_0, D_1$), which is a *necessary* engineering diagnostic for a healthy implementation, but statistical testing alone never substitutes for the formal algebraic and probabilistic proof of $I(X; L_N \mid B) = 0$. Chapter III now develops that formal construction and its security theorems in full detail.

---

## Chapter III: The Rosario–Wang ITPoK Construction — Sequential Privacy, Joint Verdicts, and Authentication Soundness

### 3.1 The Designated-Verifier Geometric Relationship

Conventional authentication protocols force a stark trade-off between usability and information leakage. Static passwords transmit the secret directly (or a deterministic hash of it, inviting offline dictionary attacks); challenge-response schemes based on HMAC or digital signatures compute a deterministic or randomized algebraic function of the secret key whose output mathematically links back to that key, yielding a finite—and typically very small—unicity distance. The **Rosario–Wang construction** resolves this tension by introducing an interactive designated-verifier ceremony built upon three separated layers: (1) a **dynamic geometric challenge configuration** $G$ that changes on every authentication event, (2) a **private fiber-projection and naming bijection** $d$ established during enrollment that relates the participant's secret ranks $X$ to response regions, and (3) a **freshly sampled uniform modular mask** $m$ that completely erases credential-dependent marginal and joint structure before any witness symbol $z$ touches the public wire.

Consider the unified `64 × 70` parameterization over the 50,050-entry UTF-8 catalog. The catalog is partitioned deterministically into four disjoint tracks of cardinalities:

$$\texttt{TRACK\_N} = [1{,}400,\; 8{,}400,\; 39{,}900,\; 350], \qquad \sum_{k=1}^{4} \texttt{TRACK\_N}[k] = 50{,}050.$$

Observe a crucial algebraic invariant: every track cardinality is an exact integer multiple of the column fiber modulus $H = q = 70$:

$$1{,}400 = 20 \times 70, \qquad 8{,}400 = 120 \times 70, \qquad 39{,}900 = 570 \times 70, \qquad 350 = 5 \times 70.$$

Summing across all four tracks gives exactly $20 + 120 + 570 + 5 = 715$ elements per residue fiber modulo 70. This exact divisibility is not an aesthetic accident—it is a strict information-theoretic requirement. If the catalog cardinality were not divisible by $H = 70$, projecting a uniform secret rank onto $\mathbb{Z}_{70}$ would induce a non-uniform residual imbalance (modulo bias) across fibers, creating nonzero baseline mutual information before masking even began. Because every track partitions cleanly into equal-cardinality fibers of modulus 70, every fiber residue $r \in \{0, 1, \dots, 69\}$ enjoys identical multiplicity under the catalog structure.

During an authentication round $t \in \{0, 1, \dots, T-1\}$ (with $T = 64$ columns in the canonical profile), a fresh public challenge configuration $G_t$ defines a nonce-bound projective offset $v_t \in \mathbb{Z}_{70}$. Using the enrolled private credential rank $x_t$ and the private 70-element permutation $d \in S_{70}$ (carrying $\log_2(70!) \approx 332.4533$ bits of private naming entropy), the legitimate prover determines an unmasked internal response symbol $w_t \in \mathbb{Z}_{70}$ representing the membership of the secret symbol within the dynamic geometric partition defined by $G_t$. Crucially, $w_t$ is *never* transmitted directly on the public channel. Instead, the prover draws a fresh, private, uniformly distributed mask $m_t \sim \mathrm{Uniform}(\mathbb{Z}_{70})$ (implemented in silicon via unbiased rejection sampling on uniform bytes satisfying $b < 210 = 3 \times 70$, eliminating the $256 \bmod 70 = 46$ wrap-around bias) and releases the masked witness:

$$z_t = (w_t + m_t) \bmod H, \qquad H = 70.$$

Because $\mathbb{Z}_H$ is a finite additive Abelian group, translation by a uniform group element $m_t \sim \mathrm{Uniform}(\mathbb{Z}_H)$ acts transitively and regularly on $\mathbb{Z}_H$: for every fixed pair $(w_t, z_t) \in \mathbb{Z}_H \times \mathbb{Z}_H$, there exists **exactly one** mask value $m_t = (z_t - w_t) \bmod H$ that maps $w_t$ to $z_t$. Consequently, the conditional distribution of $z_t$ given any private response $w_t$—and therefore given any enrolled credential $X = x$ and public challenge $G_t = g_t$—is strictly uniform over $\mathbb{Z}_H$:

$$\Pr[Z_t = z_t \mid X = x, G_t = g_t] = \Pr[M_t = (z_t - w_t(x, g_t)) \bmod H] = \frac{1}{H} = \frac{1}{70}.$$

### 3.2 Single-Event Uniform Likelihood and the Sequential Privacy Theorem

Extending from a single column to an entire $T$-column authentication event ($T = 64$), let $Z = (Z_0, \dots, Z_{T-1}) \in \mathbb{Z}_H^T$ denote the complete released witness vector and $G = (G_0, \dots, G_{T-1})$ denote the public challenge offsets. When the $T$ event masks $(M_0, \dots, M_{T-1})$ are sampled jointly uniformly and independently from $\mathbb{Z}_H^T$ (independent of $X$, $G$, and prior background knowledge $B$), the joint conditional likelihood of the entire witness vector factors cleanly into a constant independent of $x$:

**Theorem 3.1 (Single-Event Likelihood Invariance).** *Under fresh jointly uniform and independent masks $M \sim \mathrm{Uniform}(\mathbb{Z}_H^T)$ withheld from the public channel and independent of $(X, G, B)$, every candidate credential $x \in \mathcal{X}$ induces the identical conditional probability over every observable witness word $z \in \mathbb{Z}_H^T$:*

$$\Pr[Z = z \mid X = x, G = g, B = b] = H^{-T} = 70^{-64} \approx 2^{-392.2741}.$$

*Proof Sketch.* For fixed $(x, g, b)$, the deterministic internal response vector $w(x, g) \in \mathbb{Z}_H^T$ is uniquely determined. The event $\{Z = z\}$ occurs if and only if $M = (z - w(x, g)) \bmod H$ componentwise. Because $M$ is independent of $(X, G, B)$ and uniform over $\mathbb{Z}_H^T$ of cardinality $H^T$, this event has exact probability $H^{-T}$, containing zero dependence on $x$. $\square$

While single-event privacy is already attractive, the decisive threat in real-world authentication—especially against adversaries armed with frontier AI models—is **longitudinal traffic accumulation**. An eavesdropper can silently archive millions or billions of authentication exchanges $\mathcal{T}_1, \mathcal{T}_2, \dots, \mathcal{T}_N$ over months or years, searching for subtle higher-order cross-session correlations, frequency drifts, or latent geometric invariants that would never manifest in a single round. Individual marginal uniformity does *not* imply joint privacy: as demonstrated by the synthetic hidden-joint-dependence falsification control in Chapter VI, two variables that are each perfectly uniform marginally can leak nearly a full bit of mutual information when examined jointly!

The Rosario–Wang **Sequential Privacy Theorem** directly closes this multi-session loophole by imposing a conditional independence invariant across the entire filtration of public histories. Let $\mathcal{T}_i$ represent the complete modeled public transcript of the $i$-th authentication event, and let $L_k = (\mathcal{T}_1, \dots, \mathcal{T}_k)$ denote the cumulative public archive through event $k$ (with $L_0 = \varnothing$).

**Theorem 3.2 (Rosario–Wang Sequential Privacy Theorem).** *Suppose that for every event index $i \in \{1, \dots, N\}$, the conditional distribution of the $i$-th public transcript $\mathcal{T}_i$ given the prior archive $L_{i-1}$, background knowledge $B$, and private credential $X$ is invariant across all candidate credentials $x \in \mathcal{X}$:*

$$P_{\mathcal{T}_i \mid X, L_{i-1}, B}(t_i \mid x, \ell_{i-1}, b) = P_{\mathcal{T}_i \mid L_{i-1}, B}(t_i \mid \ell_{i-1}, b).$$

*Then the cumulative mutual information across the entire $N$-event archive vanishes identically, and credential equivocation is strictly conserved:*

$$I(X; L_N \mid B) = \sum_{i=1}^{N} I(X; \mathcal{T}_i \mid L_{i-1}, B) = 0, \qquad H(X \mid L_N, B) = H(X \mid B).$$

*Proof Sketch.* By the chain rule of mutual information, $I(X; \mathcal{T}_1, \dots, \mathcal{T}_N \mid B) = \sum_{i=1}^N I(X; \mathcal{T}_i \mid L_{i-1}, B)$. By hypothesis, for every $i$, $\mathcal{T}_i$ is conditionally independent of $X$ given $(L_{i-1}, B)$, so every summand satisfies $I(X; \mathcal{T}_i \mid L_{i-1}, B) = 0$. Equivalently, multiplying the event likelihoods telescopes into a joint archive likelihood $P_{L_N \mid X, B}(\ell_N \mid x, b) = \prod_{i=1}^N P_{\mathcal{T}_i \mid L_{i-1}, B}(t_i \mid \ell_{i-1}, b)$ that is strictly independent of $x$. Substituting into Bayes' rule yields $P_{X \mid L_N, B}(x \mid \ell_N, b) = P_{X \mid B}(x \mid b)$ for all $x$ and all $\ell_N$, whence $H(X \mid L_N, B) = H(X \mid B)$. $\square$

Notice the elegance of this inductive telescoping property: as long as fresh, independent, withheld masks and root-independent public challenges are enforced at each ceremony, a billion recorded authentications ($N = 10^9$) carry *no more information* about the enrolled credential than zero authentications ($N = 0$).

### 3.3 Joint Verdict Privacy and Observable Side-Channel Boundaries

An authentication protocol does not terminate when the witness $Z$ arrives; the designated verifier must evaluate membership against its protected private reference state and emit an authorization verdict $V \in \{0, 1\}$. If an academic analysis omitted $V$—or ignored operational metadata $L$ such as response latency, packet length, or error codes—the security claim would be incomplete. Indeed, a classic cryptographic pitfall occurs when a masked payload appears perfectly uniform on its own, yet the verifier's acceptance bit or timing side channel correlates with a predicate of the hidden credential $X$.

The Rosario–Wang consolidated formalization incorporates both the verdict $V$ and modeled observable metadata $L$ directly into the joint observation tuple $\mathcal{T} = (G, Z, V, L)$, demanding the **complete-view privacy criterion**:

$$I(X; G, Z, V, L \mid B) = 0.$$

By the chain rule of mutual information, this decomposes cleanly into:

$$I(X; G, Z, V, L \mid B) = \underbrace{I(X; G, Z \mid B)}_{=\,0 \text{ (Theorem 3.1)}} + \underbrace{I(X; V, L \mid G, Z, B)}_{\text{Verdict \& metadata leakage}}.$$

For completed, error-free honest ceremonies under whole-candidate verification, every validly enrolled credential $x \in \mathcal{X}$ produces the identical deterministic acceptance verdict $V = 1$ (specifically, `validation.bit = 1` bound explicitly to `challenge.nonce`). Because a constant random variable has zero entropy and is statistically independent of every other variable, $I(X; V \mid G, Z, B) = 0$ holds automatically on honest transcripts. By contrast, if a defective verifier emitted a verdict bit $V = \phi(X)$ reflecting some non-constant predicate of the credential rank, then even with perfectly uniform masked witnesses $Z$, the joint transcript would immediately leak $I(X; V) = H(\phi(X)) > 0$. This is precisely why ENI6MA's public NDJSON schema retains the `validation` object inside every logged line rather than stripping it away, and why the independent public verification pipeline explicitly enforces `validation.bit == 1` across 100% of records in the passive honest-channel archive.

At the same time, complete-view modeling clarifies the strict boundary between **passive observation** and **active adversarial probing**. If an active attacker submits forged or perturbed witnesses $Z'$ to a live verification oracle and observes variable accept/reject decisions $V'$ or timing differences $L'$, each rejected trial eliminates or informs hypotheses within an active-query experiment that is mathematically distinct from passive recording of honest ceremonies. Similarly, an out-of-band compromise—such as a compromised endpoint leaking $w_t$, a camera observing human input, or an exposed snapshot/mask generator—injects evidence outside $(G, Z, V, L)$. Engineering a production ENI6MA verifier therefore requires constant-time arithmetic, uniform error handling, rate-limited authentication attempts, and strict hardware isolation of the verification enclave so that real-world $L$ preserves $I(X; V, L \mid G, Z, B) = 0$.

### 3.4 Decoupling Privacy from Soundness: The Blind-Injection Forgery Bound

A common misconception among newcomers to information-theoretic cryptography is equating zero-information privacy with authentication security. A trivial protocol that always outputs random noise and always accepts every request achieves perfect credential privacy ($I(X; O) = 0$), yet offers zero protection against impersonation. Effective authentication therefore requires two orthogonal guarantees: **credential privacy** (an observer learns nothing about $X$) and **authentication soundness** (an unauthorized prover lacking $X$ and the private reference material cannot trigger acceptance except with negligible probability).

Within the Rosario–Wang private-reference model, soundness is analyzed cleanly via explicit adversarial experiments. Consider the **restricted blind-injection experiment**: an adversary who possesses neither the enrolled credential $X$ nor the private masks $M = (M_0, \dots, M_{T-1})$—and has no access to the legitimate prover's response for the fresh challenge event $G$—attempts to forge a complete response word $\hat{z} = (\hat{z}_0, \dots, \hat{z}_{T-1}) \in \mathbb{Z}_H^T$ that passes exact whole-candidate verification at the designated verifier. Because exact whole-candidate verification checks all $T = 64$ fiber residues simultaneously against the verifier's privately computed target $z^* = (w(X, G) + M) \bmod H$, the adversary succeeds if and only if $\hat{z} = z^*$.

**Theorem 3.3 (Information-Theoretic Blind-Injection Forgery Bound).** *In the restricted blind-injection experiment over $T = 64$ independent uniform masked columns of modulus $H = 70$, any computationally unbounded adversary submitting a single forged word $\hat{z} \in \mathbb{Z}_{70}^{64}$ succeeds with exact probability:*

$$\Pr[\text{accept}] = H^{-T} = 70^{-64} = 2^{-64 \log_2(70)} \approx 2^{-392.2741} \approx 8.1983 \times 10^{-119}.$$

*Proof Sketch.* Conditioned on the adversary's view prior to submission, the $T$ fresh masks $(M_0, \dots, M_{T-1})$ are uniformly distributed across $H^T$ equally likely assignments. For any fixed legitimate unmasked word $w(X, G)$ and any adversarial guess $\hat{z}$, there exists exactly one mask tuple $M^* = (\hat{z} - w(X, G)) \bmod H$ that causes $\hat{z}$ to equal the verifier's expected witness $z^*$. Counting equally probable mask assignments immediately gives $\Pr[\text{accept}] = 1 / H^T = 70^{-64}$. $\square$

Even if an adversary possesses arbitrary quantum computing power or executes trillions of blind guesses per second against rate-limited online verifiers, an information-theoretic single-shot success probability of $8.20 \times 10^{-119}$ exceeds the cryptographic forgery security of 128-bit and 256-bit computational MACs by over 136 bits of raw exponent—without invoking any unproven computational hardness conjecture. Importantly, as the Rosario–Wang consolidated formalization transparently notes, Theorem 3.3 governs the specified blind-injection model; stronger active-attack interfaces (such as adversaries who obtain partial access to a legitimate masking oracle or conduct adaptive concurrent queries) require dedicated active-soundness proofs and universal knowledge-extraction analyses, which remain active formal research targets alongside the proven completeness, passive sequential privacy, and privileged-recovery guarantees.

---

## Chapter IV: Cryptographic Engineering of the Poisson–ETP–Horner Circuit Architecture

### 4.1 Architectural Separation of the Five Cryptographic Objects

Translating an information-theoretic authentication theorem into a deterministic, portable, microsecond-scale binary requires disciplined systems engineering. If the geometric challenge generator, the credential alphabet, the timestamp nonce, or the public log leak state across boundaries, subtle implementation correlations can silently invalidate the independence assumptions of Chapter III. The `ITPOK-POISSON-ETP-HORNER-V1` circuit architecture enforces a strict separation of concerns among **five distinct cryptographic objects**, summarized in Table 4.1.

| Object | Mathematical Structure & Contents | Residency Boundary | Permissible Operations |
|---|---|---|---|
| **1. Poisson Disk** | 256 Bridson-sampled 2D points $(x_i, y_i)$ with SHA-256 identifiers $ID_i$ | Protected pool snapshot inside circuit/enclave | Indexed lookup by entropy index; source of 512-bit words folded by Horner at $\tau$ |
| **2. Pool Hash ($\mathcal{H}_{\mathrm{pool}}$)** | SHA-256 digest over ordered identifiers $(ID_0 \parallel \dots \parallel ID_{255})$ | Pool snapshot + ETP artifact | Snapshot HMAC integrity check; ETP artifact commitment verification |
| **3. Nonce Timestamp ($\tau$)** | Monotonic 64-bit microsecond counter (`tau` decimal string & 16-char lowercase hex) | Public challenge + NDJSON wire record | Dynamic folding modulus in enhanced Horner reduction; strict one-use binding |
| **4. 50,050 UTF-8 Alphabet** | 4-track catalog (`[1400, 8400, 39900, 350]`), exact 70-fiber modulus per column | Enrollment secret space (ranks withheld) | Secret ranks $X$ drawn here; dynamic offsets rotate fiber mapping at $\tau$ |
| **5. Public NDJSON Tuple** | `{challenge: {nonce, tau, offsets[64]}, response: {witnesses[64]}, validation: {bit, binds}}` | Public wire / archival observation log | Sole admissible input to independent statistical analyzers and observers |

*Table 4.1: Separation of the five architectural objects in `ITPOK-POISSON-ETP-HORNER-V1`. The private coordinates $(x_i, y_i)$, raw unmasked word $W$, masks $M$, secret ranks $X$, and private bijection $d$ never appear in the public NDJSON tuple.*

A vital clarification emphasized in the circuit specification is that **the alphabet and the Poisson disk are completely different mathematical objects**. The 50,050-entry UTF-8 catalog (drawn from an eligible Unicode pool of 155,666 code points) defines the symbol space from which secret credential ranks are enrolled. The Bridson Poisson disk, by contrast, supplies a well-spaced deterministic geometric reservoir of 256 spatial points whose coordinates seed the dynamic, nonce-dependent projective rotation of those fibers at each microsecond $\tau$. Neither the disk coordinates nor the catalog ranks are ever serialized onto the public wire.

### 4.2 Bridson Poisson-Disk Snapshot Generation and Cryptographic Authentication

Why does ENI6MA anchor its challenge substrate to a **Poisson-disk point set** rather than a trivial linear counter? In computational geometry and blue-noise sampling, Bridson's 2007 algorithm constructs a maximally uniform, isotropic spatial distribution of points within a bounded domain $[0, w] \times [0, h]$ subject to a strict minimum-distance separation constraint $\|p_i - p_j\|_2 \ge d_{\min}$ for all $i \neq j$. Unlike uniform random sampling (which exhibits spatial clustering and voids) or regular lattices (which suffer from periodic aliasing), blue-noise Poisson-disk geometry guarantees uniform local spacing while eliminating low-frequency spectral regularity.

Within the reference entropy-engine implementation, the unified `ITPOK-POISSON-ETP-HORNER-V1` profile instantiates Bridson sampling with parameters:

$$\mathcal{P} = \bigl\{\, d_{\min} = 0.05,\quad w = 1,\quad h = 1,\quad k = 30,\quad n_{\mathrm{limit}} = 256 \,\bigr\},$$

using a background spatial-hash grid of cell width $d_{\min}/\sqrt{2} \approx 0.03536$ so that each grid cell contains at most one accepted point. Driven deterministically by a ChaCha20 cryptographic stream initialized from a 32-byte seed, the sampler draws up to $k = 30$ candidate points inside the annulus $[d_{\min}, 2d_{\min}]$ around each active point and accepts a candidate only when it lies within $[0, 1]^2$ and respects the $d_{\min} = 0.05$ Euclidean exclusion radius against all neighboring cells. Under $d_{\min} = 0.05$, the unit square comfortably saturates the full point limit, yielding `disk_len = 256` distinct points. Critically, to guarantee bit-for-bit cross-platform reproducibility between 64-bit native binaries (`darwin-arm64`, `linux-amd64`) and 32-bit WebAssembly (`wasm32`), active-list indexing explicitly calls `rr.next_u64() as usize` rather than architecture-dependent `rr.gen::<usize>()`.

Once the 256 points $\{(x_i, y_i)\}_{i=0}^{255}$ are placed, `generate_snapshot` binds each point into a cryptographically authenticated identity using the compile-time prime $p$:

$$ID_i = \mathrm{SHA256}\!\left(p \mathbin{\|} \mathrm{seed} \mathbin{\|} i \mathbin{\|} x_i \mathbin{\|} y_i\right), \qquad \mathcal{H}_{\mathrm{pool}} = \mathrm{SHA256}\!\left(ID_0 \mathbin{\|} ID_1 \mathbin{\|} \dots \mathbin{\|} ID_{255}\right).$$

The complete `PoolSnapshot` bundles the seed, Bridson parameters, coordinates, point identifiers, pool hash $\mathcal{H}_{\mathrm{pool}}$, and an `HMAC-SHA256` authentication tag keyed by $\mathrm{SHA256}(p)$. Any tampering with a single bit of a point coordinate or identifier is immediately rejected by `validate_snapshot`. In a twin-verifier deployment, both prover/issuer and designated verifier load the identical authenticated snapshot, allowing them to synchronize on the exact geometric state without transmitting coordinates across the network.

### 4.3 Overflow-Free 256-Bit Horner Folding and SHA-512 Domain Separation

At the heart of the circuit's computational efficiency—and its resilience against cross-column correlation—lies the **enhanced Horner modular fold** over the microsecond nonce timestamp $\tau$. Given a 512-bit word $X = (x_7, x_6, \dots, x_0)$ represented as eight 64-bit limbs in base $2^{64}$, classical Horner polynomial evaluation reduces $X \bmod \tau$ in $O(L)$ linear steps from the most-significant limb down to the least-significant limb:

$$a_7 = x_7 \bmod \tau, \qquad a_j = \bigl(a_{j+1} \cdot 2^{64} + x_j\bigr) \bmod \tau \quad (j = 6, 5, \dots, 0).$$

To ensure that adjacent microsecond timestamps $\tau$ and $\tau + 1$ induce completely decorrelated alphabet rotations—preventing linear drift across consecutive transactions—`mod_u128_horner_enhanced` mixes $\tau$ into an enhanced modulus via `enhance_time_sensitivity` (combining $\tau$ with the first two limbs of the prime $p$) and generates a timestamp-modulated dynamic prime via `create_dynamic_prime`, folding a dynamic prime limb into every Horner step. Crucially, the rebuilt unified profile implements **exact, overflow-free 256-bit modular multiplication-addition** (`mul_add_2p64_mod`) at every limb step, completely eliminating any intermediate `wrapping_mul(1 << 64)` truncation.

To project a disk point into $N_{\text{col}} = 64$ independent fiber offsets $v_j \in \mathbb{Z}_{70}$ without introducing algebraic relations among columns, the circuit applies **SHA-512 domain separation** (`derive_horner_domain`). For each column index $j \in \{0, \dots, 63\}$, the circuit derives a cryptographically independent 512-bit input word from the disk point coordinates, prime, timestamp $\tau$, and explicit column domain separator via SHA-512, folds that 512-bit word through the overflow-free enhanced Horner reduction at $\tau$, and reduces the resulting residue modulo $q_j = 70$:

$$v_j(\tau) = \mathrm{HornerEnhanced}\!\bigl(\mathrm{SHA512}(\texttt{HORNER\_DOMAIN} \mathbin{\|} x_{\mathrm{idx}} \mathbin{\|} y_{\mathrm{idx}} \mathbin{\|} p \mathbin{\|} \tau \mathbin{\|} j),\; \tau_{\mathrm{enh}}\bigr) \bmod 70.$$

Because SHA-512 acts as a strong pseudorandom domain separator across all 64 columns and the dynamic Horner fold depends nonlinearly on $\tau$ in every limb, two core security properties hold simultaneously: (1) the same disk point evaluated at $\tau$ and $\tau + 1$ yields completely distinct offset vectors (`horner-rotation` self-test: `[PASS]`), and (2) all 64 column offsets behave as mutually uncorrelated uniform residues over $\mathbb{Z}_{70}$.

### 4.4 ETP Artifact Commitment, Two-Way Verification, and Canonical Wire Schema

Each challenge issuance further binds the selected Poisson-disk point identifier $ID$ and timestamp $\tau$ to the authenticated snapshot via an **Exponential Time Probability (ETP)** cryptographic artifact (`etp::issue_artifact`):

$$\begin{aligned}
C &= \mathrm{SHA256}\!\left(p \mathbin{\|} \tau \mathbin{\|} ID\right), \\
\mathrm{MAC} &= \mathrm{HMAC\text{-}SHA256}_{\mathrm{SHA256}(p)}\!\left(C \mathbin{\|} \mathcal{H}_{\mathrm{pool}}\right), \\
H_{\mathrm{etp}} &= \mathrm{SHA256}\!\left(C \mathbin{\|} \mathrm{MAC}\right).
\end{aligned}$$

During the interpretation and validation phase (`validate_proof_payload`), the verifier executes a strict three-part conjunction on every single proof record before permitting emission:

1. **ETP Artifact Integrity (`etp::verify_artifact`)**: Recomputes $(C, \mathrm{MAC}, H_{\mathrm{etp}})$ against the locally loaded snapshot's $\mathcal{H}_{\mathrm{pool}}$ and prime $p$, immediately rejecting any proof referencing an unauthorized or substituted disk (`etp-verify wrong pool hash rejected`: `[PASS]`).
2. **Horner Timestamp Reconstruction (`validate_response`)**: Recomputes the 64 enhanced Horner offsets at `session_tau` from the named point identifier's coordinates and verifies exact equality against `challenge.offsets`, rejecting any replay or timestamp substitution (`wrong-tau offsets from tau+1 do not validate at tau`: `[PASS]`).
3. **Whole-Candidate Witness Verification (`validate_witness_proof`)**: Reconstructs the projected 4-track 50,050 UTF-8 fiber relation and verifies all 64 masked witness residues together with the row commitment $\mathcal{H}_{\mathrm{row}} = \mathrm{SHA256}(\texttt{TWO\_WAY\_ROW\_HASH} \parallel \mathrm{idx} \parallel \mathrm{values} \parallel i \parallel p \parallel \tau)$.

Only when all checks succeed does the recorder emit a canonical, single-line NDJSON object containing strictly the three permitted top-level keys (`challenge`, `response`, `validation`), lossless decimal-string `tau` matched to its exact 16-character lowercase hexadecimal `nonce`, 64-element integer arrays `offsets` and `witnesses` in $[0, 69]$, and `validation: {"bit": 1, "binds": "challenge.nonce"}`. Any duplicate JSON keys, extra fields, repeated nonces, out-of-range residues, or non-canonical number types cause immediate deterministic parser rejection.

### 4.5 Case Study in Scientific Falsification: Detecting and Resolving the Linear-Shift Bug

Nothing inspires greater confidence in a cryptographic engineering program among IEEE and NIST evaluators than verifiable proof that its pre-registered test harness actually *fails* when a real mathematical defect is present. The empirical development history of `ITPOK-POISSON-ETP-HORNER-V1` preserves a textbook case study of falsification working exactly as designed.

In an earlier three-column prototype (`moduli = (30, 30, 12)`), Bridson sampling used $d_{\min} = 0.25$ (which saturated the unit square early at `disk_len = 13` points), and the Horner domain separators `SEP_Q = 1`, `SEP_R = 13`, and `SEP_S = 43` differed *solely* in the least-significant limb `limb[0]`. Because modular reduction preserves additive shifts in the lowest limb, the outputs across columns 0 and 1 inherited a deterministic linear shift modulo `enhanced_tau`, compounded by 64-bit wrapping truncation in the Horner accumulation step and 32-bit vs. 64-bit RNG divergence in WebAssembly. When the pre-registered statistical suite ran against 100,000 proofs from that prototype, the marginal chi-square test passed (`27.85 <= 90`), and lag-1 temporal correlation passed (`0.0086 <= 0.0253`)—**but the cross-column pair Pearson gate immediately caught the defect**, reporting `max_pair_abs_r = 0.0881` on native ARM64 (and `+0.3317` on WASM), over $3.4\times$ above the $8/\sqrt{N} = 0.0253$ band, and emitted a hard `GRADE FAIL` (`inside_null = False`).

Crucially, the research team did *not* relax the threshold or rationalize away the failure. Instead, root-cause diagnosis identified all three architectural flaws simultaneously: (1) replacing linear `limb[0]` separators with SHA-512 domain-separated 512-bit words (`derive_horner_domain`) and overflow-free 256-bit Horner reduction (`mul_add_2p64_mod`), (2) tightening $d_{\min}$ from `0.25` to `0.05` (`disk_len = 256`) with portable 64-bit RNG indexing (`next_u64() as usize`), and (3) unifying onto the 4-track 50,050 UTF-8 `64 × 70` fiber projection with rejection-sampled masks (`b < 210`) and per-line ETP verification. Upon rebuilding all native and WASM artifacts, cross-column correlation collapsed by an order of magnitude—from `0.0881` down to `0.009108` across all 32 SplitMix64-registered pairs—yielding a clean `GRADE PASS` and `231 / 231` browser suite `BLOCKED` status. This closed-loop falsification cycle validates both the circuit's current implementation and the diagnostic power of the observation laboratory's statistical gates.

---

## Chapter V: Empirical Proof-Generation Performance, Microarchitecture, and Scalability Analysis

### 5.1 Experimental Platform, Binary Provenance, and Benchmark Protocol

A recurring barrier to adopting information-theoretic or high-dimensional cryptographic primitives in production infrastructure is the assumption that expanding witness dimensionality to 64 columns and nearly 1,000 bits of credential prior entropy must exact a severe runtime penalty. To test this hypothesis rigorously on commodity hardware, the ITPoK Observation Laboratory executed a full end-to-end empirical benchmark under the unified `ITPOK-POISSON-ETP-HORNER-V1` profile, generating and independently auditing a continuous 100,000-proof canonical NDJSON archive alongside its pre-registered summary statistics.

The benchmark hardware platform is an Apple Silicon ARM64 workstation running macOS Darwin, executing the statically compiled, native ARM64 reference binary `itpok-observe` (`485 KB`, SHA-256 `b3a6ac3aa779881cbf55713a42e2b134a3197b7e609c69dd4922b69e91028433`) with zero emulation or binary translation overhead. Crucially, the exact same Rust circuit codebase also compiles cleanly to two companion deployment targets: a static-pie Linux x86-64 ELF executable (`itpok-observe-linux-amd64`, linked via `x86_64-linux-musl-gcc` 14.2.0, SHA-256 `27022b7699303dbd58a11e2b62f30cea3b83e63a5090c2cc19fd7ec5a94ba31a`) verified inside `alpine:3.20` containers, and a compact WebAssembly module (`observe.wasm`, SHA-256 `d8444c8a86e569401502b4d7b07487e91e1fde3e1f32c61e9c3afafc952fb3d1`) enabling zero-install browser and edge verification.

The benchmark invocation executed a complete, unbroken generation, internal ETP verification, whole-candidate witness validation, statistical aggregation, and sequential NDJSON disk serialization pass for $N = 100{,}000$ proofs:

```bash
./itpok-observe --count 100000 \
  --out proof-100000.ndjson \
  --stats proof-100000.stats.json
```

It is essential to highlight what this wall-clock timing includes. The measured elapsed duration of **2.58 seconds** is *not* a synthetic microbenchmark isolating a single inner loop in memory. Rather, each of the 100,000 iterations performs the complete protocol lifecycle: advancing the monotonic microsecond nonce $\tau$, selecting the Bridson Poisson-disk point, computing 64 SHA-512 domain-separated 512-bit words, executing 64 overflow-free 256-bit enhanced Horner modular reductions modulo 70, projecting the 4-track 50,050 UTF-8 credential ranks into fibers, drawing 64 unbiased rejection-sampled masks (`b < 210`), issuing and verifying the ETP cryptographic artifact (`SHA-256` + `HMAC-SHA256`), validating the full witness conjunction, updating running online chi-square and Pearson accumulators, and formatting and streaming a ~522-byte canonical NDJSON record to disk (`52,171,429 bytes` total across the 100,000-record archive).

### 5.2 Measured Throughput, Latency, and Serialization Bandwidth

Table 5.1 summarizes the raw empirical telemetry from the 100,000-proof native ARM64 benchmark run.

| Performance Metric | Measured Value | Derivation / Engineering Significance |
|---|---:|---|
| Total generated & validated proofs ($N$) | $100{,}000$ records | Full pre-registered gate checkpoint |
| Elapsed wall-clock execution time | $2.58\text{ s}$ | Single-process ARM64 native execution (end-to-end) |
| Mean per-proof latency | $25.80\ \mu\text{s}$ | $2.58\text{ s} / 100{,}000 = 0.0258\text{ ms}$ per full 64-column proof |
| Sustained proof throughput | $38{,}759.69\text{ proofs/s}$ | $100{,}000 / 2.58\text{ s}$ single-core rate |
| Effective witness-residue throughput | $2{,}480{,}620\text{ residues/s}$ | $38{,}759.69 \times 64$ independently folded & masked columns/s |
| Effective bit-space emission rate | $15.20\text{ Mbit/s}$ | $38{,}759.69 \times 392.2741\text{ bits/proof}$ witness domain capacity |
| Serialized NDJSON archive size | $52.17\text{ MB}$ | $52{,}171{,}429\text{ bytes}$ ($\approx 521.71\text{ bytes/record}$) |
| Sustained serialization + I/O bandwidth | $20.22\text{ MB/s}$ | Sequential buffered write stream with zero random seeks |

*Table 5.1: Raw empirical performance measurements for `ITPOK-POISSON-ETP-HORNER-V1` on Apple Silicon ARM64 (`itpok-observe`, $N = 100{,}000$).*

A single core emitting **38,760 fully verified 64-column proofs per second**—at **25.80 microseconds per ceremony**—immediately transforms the ergonomics of information-theoretic authentication. To place $25.80\ \mu\text{s}$ in human and network context: a typical transcontinental HTTPS round-trip requires $20{,}000$ to $150{,}000\ \mu\text{s}$, and a single 60 Hz display frame lasts $16{,}667\ \mu\text{s}$. ENI6MA's proof generation consumes less than **0.15% of a single UI frame** and less than **0.13% of a 20 ms regional network round-trip**. Even generating an interactive batch of 1,000 proofs takes just 25.8 milliseconds—imperceptible to a human operator—while a 50,000-proof live telemetry dashboard renders in 1.29 seconds.

### 5.3 Microarchitectural Analysis: Why Poisson–ETP–Horner Excels on Modern Silicon

Why is a 64-column, 392.27-bit witness ITPoK construction so dramatically faster than many developers expect? A microarchitectural dissection reveals four mutually reinforcing hardware-affinity properties on modern ARM64 and x86-64 processors:

1. **Compact Working-Set Residency in L1 Data Cache:** The entire authenticated Bridson Poisson-disk snapshot (`disk_len = 256` points, each carrying $(x_i, y_i)$ coordinates and a 32-byte SHA-256 identifier) occupies roughly 12–16 KB of contiguous memory—fitting comfortably inside a single CPU core's L1 data cache (typically 64 KB to 128 KB on Apple Silicon and ARM Neoverse cores). Every point lookup and fiber projection executes with near-100% L1 cache hit rates and zero main-memory DRAM stalls, standing in sharp contrast to memory-hard primitives or large lattice key matrices (such as ML-DSA or McEliece public keys) that frequently spill across L2/L3 cache hierarchies.
2. **Linear $O(L)$ Arithmetic vs. Superlinear Group/Lattice Algebra:** Each enhanced Horner fold executes a tight, deterministic loop of 8 fixed-width limb iterations using 64-bit $\times$ 64-bit $\to$ 128-bit widening integer multiplies (`MUL`/`UMULH` on ARM64) and branchless modular reductions. There are *no* elliptic-curve point doublings or scalar multiplications over 256-bit prime fields, *no* multi-thousand-bit Montgomery modular exponentiations as in RSA-2048, and *no* degree-256 Number Theoretic Transforms (NTT) or rejection-sampling polynomial loops over module lattices. Arithmetic complexity is strictly $O(1)$ per column and $O(N_{\text{col}})$ per proof with tiny constant factors.
3. **Hardware Cryptographic Acceleration for SHA-2:** Modern ARMv8.2-A/ARMv8.4-A cores (Apple Silicon, AWS Graviton3/4) and x86-64 CPUs with SHA-NI provide dedicated hardware instructions for SHA-256 and SHA-512 compression rounds. Consequently, the 64 SHA-512 domain-separation calls (`derive_horner_domain`) and per-record ETP `SHA-256`/`HMAC-SHA256` commitments execute at multi-gigabyte-per-second pipeline rates rather than becoming computational bottlenecks.
4. **Sequential Streaming I/O and Minimal Dynamic Allocation:** During batch generation, `itpok-observe` formats NDJSON lines sequentially into buffered output streams without random disk seeks, lock contention, or heap fragmentation. Profiling indicates that JSON ASCII integer formatting and output buffering account for a non-trivial fraction of the $25.80\ \mu\text{s}$ total—meaning that a binary wire representation (such as CBOR, Protobuf, or fixed 144-byte packed frames for HTTP6 headers) can drive raw cryptographic proof-generation latency even further below $20\ \mu\text{s}$ per proof!

### 5.4 Multi-Scale Single-Core and Horizontal Cluster Extrapolations

Because every authentication event at distinct monotonic nonce $\tau_i$ is mathematically independent of every other event once the authenticated snapshot is loaded, proof generation exhibits **embarrassingly parallel linear scalability** across both time (sequential batching) and space (multi-core / multi-node sharding over disjoint reserved nonce intervals $[\tau_{\text{start}}, \tau_{\text{end}})$). Table 5.2 presents exact, internally consistent throughput projections across eight orders of magnitude—distinguishing clearly between measured single-core ARM64 execution, linear single-core extrapolation, and realistic 64-core ARM64 cloud server deployment (e.g., AWS Graviton3/Graviton4 assuming conservative 85% multi-core parallel efficiency accounting for I/O and nonce-range coordination, i.e., effective speedup $64 \times 0.85 = 54.4\times$, yielding $\approx 2.11\text{ million proofs/second}$ per node).

| Proof Volume ($N$) | Single-Core ARM64 Time ($25.80\ \mu\text{s}$/proof) | Single-Core Human Scale | 64-Core ARM64 Server (85% eff., ~2.11M/s) | Practical Operational Use Case |
|---:|---:|---|---:|---|
| $1{,}000$ | $0.0258\text{ s}$ | $25.8\text{ ms}$ | $< 1\text{ ms}$ | Instant interactive UI / API handshake |
| $10{,}000$ | $0.2580\text{ s}$ | $258\text{ ms}$ | $4.7\text{ ms}$ | Pre-registered checkpoint 1; real-time streaming |
| $50{,}000$ | $1.2900\text{ s}$ | $1.29\text{ s}$ | $23.7\text{ ms}$ | Interactive observation dashboards |
| **$100{,}000$** | **$2.5800\text{ s}$** | **$2.58\text{ s}$ (Measured)** | **$47.4\text{ ms}$** | **Pre-registered checkpoint 2 (Empirical Baseline)** |
| $200{,}000$ | $5.1600\text{ s}$ | $5.16\text{ s}$ | $94.9\text{ ms}$ | Pre-registered checkpoint 3 |
| $1{,}000{,}000$ | $25.80\text{ s}$ | $25.8\text{ s}$ | $0.47\text{ s}$ | Enterprise batch audit / minute-scale aggregation |
| $10{,}000{,}000$ | $258.00\text{ s}$ | $4.30\text{ min}$ | $4.74\text{ s}$ | High-frequency financial / AI-agent telemetry |
| $50{,}000{,}000$ | $1{,}290.00\text{ s}$ | $21.50\text{ min}$ | $23.71\text{ s}$ | Regional daily clearinghouse authentication |
| **$100{,}000{,}000$** | **$2{,}580.00\text{ s}$** | **$43.00\text{ min}$ (Projected)** | **$47.43\text{ s}$** | **National-scale daily authentication archive** |
| $1{,}000{,}000{,}000$ | $25{,}800.00\text{ s}$ | $7.17\text{ hours}$ | $7.90\text{ min}$ | Global cloud-scale continuous verification |

*Table 5.2: Multi-scale latency and throughput projections derived from the measured $25.80\ \mu\text{s}$/proof Apple Silicon ARM64 baseline. Note: While the 100M single-core projection (43.00 minutes) follows directly from linear scaling ($10^8 \times 25.80\ \mu\text{s} = 2{,}580\text{ s}$), multi-core horizontal execution over disjoint nonce shards reduces 100M-proof generation to under one minute on a single 64-core ARM64 server—correcting earlier informal draft estimates that understated multi-core parallelism.*

### 5.5 Engineering Caveats for Billion-Scale Production Validation

Scientific rigor requires distinguishing between *measured* benchmarks ($N = 100{,}000$, 2.58 s) and *projected* large-scale runs ($N = 10^8$ to $10^9$). Linear extrapolation holds reliably for the CPU-bound Horner, SHA-512, and ETP computations because each proof operates on constant-size L1-resident state. However, three system-level bottlenecks emerge at $10^8$–$10^9$ scale and must be engineered explicitly during Phase II empirical validation:

1. **Storage and Serialization I/O:** At $\sim 521.7\text{ bytes/proof}$ in verbose NDJSON text format, $10^8$ proofs occupy $\sim 52.2\text{ GB}$ and $10^9$ proofs occupy $\sim 522\text{ GB}$. Sustaining $2.11\text{ million proofs/s}$ on a 64-core server generates $\sim 1.10\text{ GB/s}$ of NDJSON output—saturating ordinary single-disk SATA/network volumes unless switched to striped NVMe storage, streaming compression, or compact binary framing (which cuts payload size by $>3.5\times$ to $\sim 144\text{ bytes/proof}$).
2. **Global Nonce-Reservation Coordination:** In multi-node production verifiers, each worker thread or server must reserve disjoint contiguous blocks of monotonic microsecond nonces $\tau$ (e.g., leases of $10^6$ nonces from a consensus-backed coordinator) rather than contending on a single global mutex per proof, preserving strict one-use nonce uniqueness without throttling throughput.
3. **WebAssembly Runtime Overhead:** In browser-based interactive laboratory sessions (via the portable `observe.wasm` module), WASM execution introduces JIT compilation warm-up and JS-to-WASM marshaling overhead relative to native ARM64, saturating at tens of thousands of proofs per second depending on browser engine—more than ample for interactive 10,000-proof browser verification (`BLOCKED`, 231/231 checks), while native binaries remain the recommended target for high-volume server infrastructure.

---

## Chapter VI: Pre-Registered Statistical Validation, Hypothesis Testing, and Falsification Methodology

### 6.1 Epistemic Role of Statistical Gates in Cryptographic Assurance

In NIST cryptographic validation programs (such as NIST SP 800-22 for pseudorandom bit generators and NIST SP 800-90B for entropy sources), statistical testing plays a carefully defined scientific role: **no finite battery of statistical tests can mathematically prove cryptographic secrecy, yet a disciplined, pre-registered battery of tests can decisively falsify flawed implementations**. Following this exact epistemological standard, the ITPoK Observation Laboratory decouples theoretical privacy proofs (Chapters II–III) from empirical channel audits executed by independent public statistical auditors (specified formally in Appendix C).

Crucially, **every threshold, sample checkpoint, and correlation pair is pre-registered before data generation** to eliminate multiple-testing fishing ("p-hacking") and post-hoc threshold tuning. Moreover, the public auditing specification enforces a strict information-barrier policy at the input layer: the auditor refuses to read any privileged enrollment state or private grading artifact, guaranteeing that the statistical audit operates strictly on the public observation tuple `(nonce, tau, offsets[64], witnesses[64], validation)`—the exact channel visible to a passive network adversary.

### 6.2 Pre-Registered Gate Architecture and Mathematical Specifications

Under profile `ITPOK-POISSON-ETP-HORNER-V1`, formal pass/fail gates apply exclusively at three pre-registered sample horizons: $N \in \{10{,}000;\; 100{,}000;\; 200{,}000\}$. Smaller excerpts (such as a 19-record illustrative sample) are scored descriptively as `INCONCLUSIVE`, never as passing gates. Four orthogonal statistical families interrogate the public transcript:

1. **Per-Column Frequency Uniformity ($D_0$ Chi-Square Gate):** For each of the 64 witness columns $j \in \{0, \dots, 63\}$ over alphabet modulus $q_j = 70$, let $O_{j,a}$ denote the observed frequency of residue $a \in \{0, \dots, 69\}$ across $N$ records, and let $E_j = N / q_j$ denote the exact uniform expectation ($E_j = 1{,}428.57$ per bin at $N = 100{,}000$, far exceeding the minimum sparsity floor of 5 expected counts per bin). The Pearson chi-square statistic for column $j$ is:

$$\chi^2_j = \sum_{a=0}^{q_j - 1} \frac{(O_{j,a} - E_j)^2}{E_j}, \qquad \mathbb{E}[\chi^2_j \mid H_0] = \mathrm{df} = q_j - 1 = 69.$$

Under the uniform null hypothesis $H_0$, $\chi^2_j$ follows a chi-square distribution with $\mathrm{df} = 69$ degrees of freedom (mean $69$, standard deviation $\sqrt{2 \times 69} \approx 11.747$). To control the family-wise false-alarm rate across 64 simultaneous columns while preserving high sensitivity to structural bias, the pre-registered acceptance threshold is $\max_{0 \le j < 64} \chi^2_j \le 160.0$ (corresponding to a $>7.7\sigma$ conservative upper tail gate, with single-column $p$-value $< 2 \times 10^{-9}$). The empirical frequency detection scale is $\delta_{\text{det}} = \sqrt{q / N} = \sqrt{70 / 100{,}000} \approx 0.02645751$.

2. **Lag-1 Temporal Autocorrelation ($D_1$ Sequential Gate):** To detect temporal state persistence, counter wrap-around, or inter-event memory between consecutive proofs $i$ and $i+1$, the analyzer computes the exact sample Pearson correlation coefficient $r_j^{(1)}$ between consecutive witness residues $(z_{i,j}, z_{i+1,j})$ for every column $j \in \{0, \dots, 63\}$:

$$r_j^{(1)} = \frac{(N-1)\sum x_i y_i - (\sum x_i)(\sum y_i)}{\sqrt{\bigl[(N-1)\sum x_i^2 - (\sum x_i)^2\bigr]\bigl[(N-1)\sum y_i^2 - (\sum y_i)^2\bigr]}}.$$

Under $H_0$ (independent identically distributed uniform draws), $r_j^{(1)}$ has mean $0$ and standard error $1/\sqrt{N}$. The pre-registered gate enforces an $8\sigma$ acceptance band:

$$\max_{0 \le j < 64} \bigl|r_j^{(1)}\bigr| \le \frac{8}{\sqrt{N}} = \frac{8}{\sqrt{100{,}000}} \approx 0.02529822.$$

Note also a subtle safeguard built into the independent public auditing implementations (both the standalone command-line auditor and the WebAssembly browser worker): if any column were degenerate (zero variance, causing an undefined Pearson denominator), it is explicitly rejected rather than coerced to `0.0` as a false pass.

3. **Cross-Column Spatial Independence ($D_1$ Registered SplitMix64 Pairs Gate):** Evaluating all $\binom{64}{2} = 2{,}016$ column pairs post-hoc without pre-registration invites cherry-picking; conversely, inspecting only adjacent pairs can miss long-range algebraic couplings across distant columns. ENI6MA solves this cleanly by pre-registering **32 deterministic column pairs** drawn without replacement using the canonical SplitMix64 generator seeded with the ASCII hexadecimal representation of `"ITPOK"` (`PAIR_SEED = 0x4954504F4B`). All 32 registered pairs $(j_1, j_2)$ must simultaneously satisfy $|r_{(j_1, j_2)}| \le 8/\sqrt{N} = 0.02529822$. (In addition, the interactive laboratory provides an exploratory view of the full $64 \times 64$ correlation matrix to assist human diagnostics without conflating exploratory inspection with the pre-registered gate.)

4. **Modal Extractor and Schema Integrity Checks:** Alongside distributional moments, the grader verifies strict schema compliance on 100% of rows (exact keys, lossless `tau` matching 16-hex `nonce`, zero duplicate nonces, `validation.bit == 1` on every line, `validation.binds == "challenge.nonce"`) and evaluates a baseline modal symbol extractor that predicts the secret word from per-position empirical modes. Under a uniform channel, per-position modal match rate converges to $1/70 \approx 0.01428571$ (pre-registered band $1/70 \pm 0.005$), and whole-word match probability is $70^{-64} \approx 8.20 \times 10^{-119}$ (`extractor_whole_word_hits == 0`).

### 6.3 Empirical Validation Results for the 100,000-Record ARM64 Benchmark

Running both the native recorder's embedded statistical engine and the completely independent Python audit and grading pipeline against the 100,000-record canonical NDJSON benchmark archive (SHA-256 `784a2f168b3d3c8602c85adf0261c9a7c92600eba99b584130c68aa11a34be83`) yields **exact numerical agreement** within floating-point tolerance (`1e-4` for $\chi^2$, `1e-6` for Pearson $r$) and an unambiguous **`GRADE PASS`** (`GATE APPLIED — INSIDE NULL HYPOTHESIS SPACE`). Table 6.1 compiles every measured validation statistic alongside its theoretical null expectation and utilization margin relative to the pre-registered threshold.

| Statistical Diagnostic | Measured Value ($N = 100{,}000$) | Null Expectation ($H_0$) | Pre-Registered Gate Threshold | Margin Ratio (Measured / Limit) | Verdict |
|---|---:|---:|---:|---:|---|
| Schema & Nonce Uniqueness | $100{,}000 / 100{,}000$ valid | $100\%$ canonical | Exact match; 0 duplicates | $1.000$ | **PASS** |
| Validation Bit Consistency | $100{,}000 / 100{,}000$ (`bit = 1`) | Constant $1$ (honest) | $100\%$ (`validation_ones == N`) | $1.000$ | **PASS** |
| Max Position $\chi^2_j$ (64 cols) | **$101.824200$** | Extreme of 64 $\chi^2_{69}$ ($\approx 95\text{–}105$) | $\le 160.000000$ | **$0.636\times$** | **PASS** |
| Mean Position $\chi^2_j$ (64 cols) | **$69.009272$** | **$69.000000$** ($\mathrm{df} = 69$) | Consistent with $\mathrm{df} = 69$ | $+0.013\%$ dev. | **CONSISTENT** |
| Max Lag-1 Temporal $\lvert r_j^{(1)} \rvert$ | **$0.00736407$** | $\approx 0$ ($\sigma = 0.00316$) | $\le 0.02529822$ ($8/\sqrt{N}$) | **$0.291\times$** | **PASS** |
| Max Pair Spatial $\lvert r_{(j_1,j_2)} \rvert$ (32 pairs) | **$0.00910773$** | $\approx 0$ ($\sigma = 0.00316$) | $\le 0.02529822$ ($8/\sqrt{N}$) | **$0.360\times$** | **PASS** |
| Extractor Whole-Word Hits | **$0$** | $0$ ($70^{-64} \approx 10^{-118}$) | $= 0$ | $0.000$ | **PASS** |
| Extractor Mean Position Match | **$0.01429469$** | **$0.01428571$** ($1/70$) | $1/70 \pm 0.005$ | $+8.97 \times 10^{-6}$ | **PASS** |
| Frequency Detection Scale $\sqrt{q/N}$ | $0.02645751$ | — | Scale reference | Applied | **LOGGED** |
| Composite Gate Outcome | **`INSIDE_NULL = True`** | `True` | All gates satisfied | — | **`GRADE PASS`** |

*Table 6.1: Complete pre-registered statistical validation evidence for the 100,000-record `ITPOK-POISSON-ETP-HORNER-V1` transcript (recorder statistics independently reproduced by the standalone public auditing and grading pipeline).*

Look closely at two remarkable statistical details in Table 6.1 that resonate immediately with mathematically trained reviewers:

- **Exact Mean Chi-Square Alignment:** Across 64 independent columns with 69 degrees of freedom each, the theoretical expectation of the sample mean $\overline{\chi^2} = \frac{1}{64}\sum_{j=0}^{63} \chi^2_j$ is exactly $69.000000$, with standard error $\sqrt{2 \times 69 / 64} \approx 1.468$. The empirically observed mean is **$69.009272$**—deviating from exact mathematical theory by just $0.0093$ ($0.0063$ standard errors, or $0.013\%$). Furthermore, the maximum across 64 independent $\chi^2_{69}$ draws has an expected value near $98\text{–}103$; the observed maximum of **$101.8242$** sits squarely in the median heart of the extreme-value distribution, far below the 160 gate ($0.636\times$ threshold) and showing neither over-dispersion (bias) nor suspicious under-dispersion (artificial smoothing).
- **Sub-Noise-Floor Correlation Structure:** At $N = 100{,}000$, a single independent standard normal correlation statistic $r \sqrt{N}$ has standard deviation $1.0$, so the maximum absolute value across 64 independent lag-1 tests typically falls near $2.4\text{–}3.1 / \sqrt{N} \approx 0.0076\text{–}0.0098$. The observed maximum lag-1 correlation is **$0.007364$** ($2.33\sigma$, $0.291\times$ the $8\sigma$ gate), and the maximum across the 32 SplitMix64 pairs is **$0.009108$** ($2.88\sigma$, $0.360\times$ the $8\sigma$ gate). Every single diagnostic behaves indistinguishably from an idealized independent uniform channel over $\mathbb{Z}_{70}^{64}$.

### 6.4 Independent Multi-Toolchain Verification and the Ten Synthetic Falsification Controls

To guard against single-implementation bugs or blind spots in the test harness itself, the ENI6MA validation suite spans **three independent codebases and ten adversarial synthetic falsification controls**:

- **Cross-Implementation Verification:** Beyond the native Rust recorder's internal statistics, the archived NDJSON is independently parsed and graded by (a) a standalone Python statistical auditor and transcript grader (`13/13` unit tests passing, including a 10,000-line `GRADE PASS` gate), (b) an additive public-only command-line analyzer enforcing strict schema and non-degenerate Pearson rules, and (c) a pure-JavaScript/WebAssembly browser worker verified via automated Node test harnesses (`12/12` module tests passing) and live headless Chromium Playwright runs generating 10,000 proofs directly from `observe.wasm` and returning **`BLOCKED` across `231 / 231` registered checks**.
- **Ten Reproducible Synthetic Falsification Controls:** A statistical test suite is scientifically credible only if it demonstrates power against concrete failure modes—and transparently reveals its own blind spots. The laboratory ships ten clearly labeled synthetic control generators injecting: marginal residue bias, lag-1 temporal correlation, cross-column linear correlation, delayed lag effects, duplicate nonces, malformed schemas, and a particularly instructive **hidden joint-dependence leak**. In the 10,000-row synthetic full-injection joint-leak experiment, individual marginal histograms and registered linear Pearson pairs can remain *inside* their nominal bands while a secret binary label is encoded cleanly into a nonlinear joint difference—where the laboratory's plug-in mutual information estimator measures $\widehat{I} \approx 0.999983\text{ bits}$ and executes exact toy label recovery (`HACKED`, deliberately isolated in a distinct red synthetic card).

This transparency is a signature strength for IEEE and NIST review. It proves simultaneously that (1) the pre-registered gates possess sharp power against real bias, correlation, and replay defects (as already demonstrated in vivo by catching the Chapter IV linear-shift bug), and (2) the authors explicitly acknowledge that finite public marginal/pairwise tests cannot by themselves rule out arbitrary hidden joint leaks—which is precisely why ENI6MA anchors its zero-information security claim on the formal Rosario–Wang probabilistic theorems (Chapters II–III) and uses statistical validation as continuous implementation verification rather than a substitute for proof.

---

## Chapter VII: Cross-Benchmark Positioning Against Classical and NIST Post-Quantum Primitives

### 7.1 Establishing an Apples-to-Apples Comparative Taxonomy

Comparing an information-theoretic designated-verifier authentication construction against classical asymmetric digital signatures, symmetric block ciphers, cryptographic hashes, and NIST post-quantum algorithms requires careful methodological discipline. Naive side-by-side tables frequently conflate incompatible security models—treating a public-key signature's computational security level, a symmetric cipher's key length, and a witness space's encoding bit-width as identical scalars, or mixing single-core latency against GPU/SIMD-batched throughput. To give IEEE and NIST reviewers a clear, unassailable engineering comparison, this chapter evaluates ENI6MA `ITPOK-POISSON-ETP-HORNER-V1` across **five orthogonal axes**: (1) security paradigm and adversary class, (2) credential prior / response capacity versus computational security strength, (3) single-operation ARM64 latency, (4) mathematically consistent single-core and 64-core 100M-operation scaling, and (5) architectural trust and verification model.

Table 7.1 situates `ITPOK-POISSON-ETP-HORNER-V1` alongside the primary classical, symmetric, hashing, and standardized NIST post-quantum primitives deployed across modern internet infrastructure.

| Cryptographic System | Underlying Mathematical Paradigm | Security Category / Adversary | Key / Response Capacity or Security Level | Typical Single-Op Latency (ARM64, 1 Core) | Verification Trust Model |
|---|---|---|---|---:|---|
| **ENI6MA ITPoK Horner (`64×70`)** | **Bridson Poisson + Horner + Uniform Mask** | **Information-Theoretic Privacy ($I=0$); Blind-Injection $70^{-64}$** | **999.11-bit prior; 392.27-bit witness space** | **25.80 µs** (Measured, incl. NDJSON I/O) | **Designated-Verifier (Private Reference)** |
| Ed25519 (RFC 8032) | Curve25519 Twisted Edwards EdDSA | Classical Computational (ECDLP; broken by Shor) | ~128-bit classical (0-bit CRQC) | 35–80 µs (sign) | Publicly Verifiable Asymmetric |
| ECDSA (NIST P-256) | Weierstrass Prime-Field ECC | Classical Computational (ECDLP; broken by Shor) | ~128-bit classical (0-bit CRQC) | 150–500 µs (sign, RFC 6979) | Publicly Verifiable Asymmetric |
| RSA-2048 (PSS/PKCS#1) | Integer Factorization ($\mathbb{Z}_n^*$) | Classical Computational (NFS; broken by Shor) | ~112-bit classical (0-bit CRQC) | 800–2,500 µs (sign) | Publicly Verifiable Asymmetric |
| NIST ML-DSA-65 (FIPS 204) | Module-LWE / Module-SIS Lattices | Post-Quantum Computational (NIST Level 3) | ~192-bit classical / PQ category 3 | 120–350 µs (sign, ARM64) | Publicly Verifiable Asymmetric |
| NIST SLH-DSA-128f (FIPS 205) | Stateless Hash-Based Signatures | Post-Quantum Computational (Hash Preimage) | ~128-bit classical / PQ category 1 | 2,000–15,000 µs (sign) | Publicly Verifiable Asymmetric |
| NIST ML-KEM-768 (FIPS 203) | Module-LWE Key Encapsulation | Post-Quantum Computational (NIST Level 3) | ~192-bit classical / PQ category 3 | 25–60 µs (encaps/decaps) | Public-Key Key Establishment |
| AES-128 / AES-256 | Substitution-Permutation Network | Symmetric Computational (Grover $\sqrt{N}$) | 128 / 256 bits (64 / 128-bit Grover) | < 0.1 µs (1 block, ARMv8-AES) | Shared Symmetric Key |
| SHA-256 / SHA-3 (Keccak) | Merkle–Damgård / Sponge Compression | Collision / Preimage Resistance | 128–256 bits collision/preimage | 0.2–2 µs (short msg); 40–200 µs (bulk/framed) | Keyless / HMAC Primitives |

*Table 7.1: Cross-benchmark technical positioning of ENI6MA `ITPOK-POISSON-ETP-HORNER-V1` against classical asymmetric signatures, NIST post-quantum standards (FIPS 203/204/205), symmetric encryption, and cryptographic hash primitives on ARM64 hardware.*

### 7.2 Single-Operation Latency and Consistent 100-Million-Proof Scaling Analysis

One of the most striking findings of the ARM64 empirical benchmark is that **ENI6MA's complete end-to-end 64-column proof ceremony (`25.80 µs`, including ETP verification, online statistical tracking, and 522-byte NDJSON serialization) executes faster per single operation than every widely deployed asymmetric signature primitive—both classical and post-quantum**. On a single ARM64 core:

- Compared with **Ed25519** (`35–80 µs/sign`), ITPoK Horner is **$1.36\times$ to $3.10\times$ faster** per single proof while operating over a 392.27-bit witness domain and a 999.11-bit credential prior (versus Ed25519's ~128-bit classical curve security and zero quantum resistance).
- Compared with **ECDSA P-256** (`150–500 µs/sign`, currently targeted for CA distrust by Chrome beginning March 2027), ITPoK Horner is **$5.81\times$ to $19.38\times$ faster** per single proof.
- Compared with **NIST FIPS 204 ML-DSA-65** (`120–350 µs/sign` on ARM64 due to polynomial matrix multiplication, NTTs, and rejection-sampling loops), ITPoK Horner is **$4.65\times$ to $13.57\times$ faster** per single proof, and produces ~522-byte text (or ~144-byte binary) transcripts compared to ML-DSA-65's 3,309-byte raw signature footprint.
- Compared with **NIST FIPS 205 SLH-DSA-128f** (`2,000–15,000 µs/sign`), ITPoK Horner is **$77\times$ to $581\times$ faster**, while avoiding multi-kilobyte stateless hash-tree signatures (17,088 bytes for SLH-DSA-128f).
- Compared with **RSA-2048** (`800–2,500 µs/sign`), ITPoK Horner is **$31\times$ to $97\times$ faster**.

To eliminate unit discrepancies present in preliminary draft notes (where single-core seconds and multi-node batched times were juxtaposed in a single column), Table 7.2 provides a strictly harmonized, mathematically verified **100,000,000-proof scaling comparison** across both single-core and 64-core ARM64 deployments using identical concurrency assumptions (85% parallel scaling efficiency, effective $54.4\times$ speedup across 64 cores).

| System | Single-Op Latency (ARM64) | Single-Core Throughput | 100M Operations (1 Core) | 100M Operations (64-Core Server, 85% eff.) | Speedup Advantage of ENI6MA |
|---|---:|---:|---:|---:|---:|
| **ENI6MA ITPoK Horner** | **$25.80\ \mu\text{s}$** | **$38{,}760\text{ / s}$** | **$2{,}580\text{ s}$ (43.0 min)** | **$47.4\text{ s}$ (< 1 min)** | **Baseline ($1.0\times$)** |
| Ed25519 (median $55\ \mu\text{s}$) | $55.0\ \mu\text{s}$ | $18{,}182\text{ / s}$ | $5{,}500\text{ s}$ (91.7 min) | $101.1\text{ s}$ (1.7 min) | $2.13\times$ faster |
| ML-DSA-65 (median $220\ \mu\text{s}$) | $220.0\ \mu\text{s}$ | $4{,}545\text{ / s}$ | $22{,}000\text{ s}$ (6.11 hr) | $404.4\text{ s}$ (6.7 min) | $8.53\times$ faster |
| ECDSA P-256 (median $300\ \mu\text{s}$) | $300.0\ \mu\text{s}$ | $3{,}333\text{ / s}$ | $30{,}000\text{ s}$ (8.33 hr) | $551.5\text{ s}$ (9.2 min) | $11.63\times$ faster |
| RSA-2048 (median $1{,}500\ \mu\text{s}$) | $1{,}500.0\ \mu\text{s}$ | $667\text{ / s}$ | $150{,}000\text{ s}$ (41.67 hr) | $2{,}757.4\text{ s}$ (46.0 min) | $58.14\times$ faster |
| SLH-DSA-128f (median $8{,}000\ \mu\text{s}$) | $8{,}000.0\ \mu\text{s}$ | $125\text{ / s}$ | $800{,}000\text{ s}$ (9.26 days) | $14{,}705.9\text{ s}$ (4.08 hr) | $310.08\times$ faster |

*Table 7.2: Harmonized single-core and 64-core ARM64 throughput comparison at $N = 100{,}000{,}000$ proofs/signatures. Every cell satisfies $\text{Time}_{1\text{-core}} = 10^8 \times \text{Latency}$ and $\text{Time}_{64\text{-core}} = \text{Time}_{1\text{-core}} / (64 \times 0.85)$.*

When a Bitcoin or enterprise PKI pipeline attempts to sign and broadcast 100 million transactions using classical ECDSA (compounded by network consensus, mempool propagation, and RFC 6979 deterministic nonce hashing), wall-clock latency stretches across hours to days of compute. By contrast, ENI6MA's network-independent, stateless-per-nonce Horner pipeline completes 100 million proofs in 43 minutes on a single Apple Silicon core—and in **47.4 seconds** on a single 64-core ARM64 server—without ever invoking elliptic-curve arithmetic or lattice rejection loops.

### 7.3 Security Capacity, Quantum Resilience, and AI-Cryptanalysis Immunity

Latency alone would be unremarkable if achieved by weakening security margins. What makes ENI6MA genuinely exciting to the academic community is the **co-occurrence of microsecond latency with an elevated information-theoretic security category**.

First, examine raw combinatorial and cryptographic capacity. In the `ITPOK-POISSON-ETP-HORNER-V1` profile, the public response domain spans $64 \log_2(70) \approx 392.2741$ bits—**$3.06\times$ larger** than AES-128 / Ed25519 / ECDSA P-256 (128 bits), **$3.50\times$ larger** than RSA-2048's classical security (~112 bits), and **$1.53\times$ larger** than AES-256 (256 bits). Simultaneously, the canonical enrolled credential prior spans $H(K) = 64 \log_2(50{,}050) \approx 999.1093$ bits—nearly **$4\times$ AES-256** and **$7.8\times$ AES-128**—while the static enrollment state $(K, d)$ spans $1{,}331.5625$ bits. As Chapter II emphasized, space capacities must never be naively equated with equivalent computational security levels; nevertheless, in the blind-injection experiment (Theorem 3.3), the 392.2741-bit witness domain translates directly into an *exact, unconditional* single-shot forgery bound of $2^{-392.2741}$ that no quantum speedup (not even Grover's quadratic search, which cannot accelerate online rate-limited blind queries and would still face a $2^{196.1}$-query barrier even if an offline oracle existed) can breach.

Second, examine **cryptanalytic shelf life against future AI and quantum breakthroughs**. All public-key signatures in Table 7.1—including NIST's admirable FIPS 204 ML-DSA and FIPS 205 SLH-DSA—publish public keys and signatures that are mathematically dependent on the secret signing key. If a frontier AI system in 2029 discovers a sub-exponential lattice basis-reduction shortcut against Module-LWE, or if a quantum cryptanalytic breakthrough degrades structured lattice parameters, every historical archive of ML-DSA public keys and signatures becomes retroactively exposed to key-recovery attacks. Under the Rosario–Wang sequential privacy theorem ($I(X; L_N \mid B) = 0$), **no algorithmic breakthrough in algebraic number theory, lattice reduction, or quantum circuit design can recover $X$ from an archive of independently masked ENI6MA transcripts**, because the mathematical relationship needed to distinguish candidate credentials was never placed into the public statistical distribution in the first place.

### 7.4 Strategic Complementarity with NIST Post-Quantum Cryptography

A mature standards white paper must never frame information-theoretic designated-verifier authentication as an adversary to NIST's post-quantum cryptography program; rather, **ENI6MA and NIST PQC are architecturally complementary pillars of a defense-in-depth post-quantum stack**.

Publicly verifiable asymmetric signatures (ML-DSA, SLH-DSA) and public-key key encapsulation (ML-KEM) solve an indispensable global problem: establishing initial trust and non-repudiable third-party verification among mutually unacquainted entities across the open internet (DNSSEC, WebPKI certificate transparency, software supply-chain signing, and TLS 1.3 handshakes). ENI6MA does *not* attempt to replicate public-key broadcast verification without shared private verifier state. Instead, ENI6MA excels in the vast domain of **designated-verifier, high-frequency, high-consequence authentication**—banking and payment networks, healthcare identity portals, sovereign government access, cloud IAM, critical-infrastructure telemetry, and continuous autonomous AI-agent authorization—where an enrolled relationship already exists between a principal and an authorized verification service (or federated verifier enclave).

In a hybrid deployment (exemplified by HTTP6's layered architecture), organizations deploy NIST ML-KEM and ML-DSA immediately for transport security and external interoperability while routing recurring credential authentication over ENI6MA's zero-information channel. Doing so achieves two synergistic wins: (1) immediate compliance with NSA and NIST PQC migration mandates, and (2) permanent elimination of long-lived credential leakage across billions of recorded authentication transcripts—insulating enrolled root identities from any future mathematical or AI-driven break against computational assumptions.

---

## Chapter VIII: Production Architecture, HTTP6 Hereditary Authority, Governance, and Standardization Roadmap

### 8.1 From Zero-Information Credentials to Action-Specific Human and AI Authority (HTTP6)

Establishing that a passive eavesdropper cannot learn a private credential from a billion archived transcripts solves the *credential-recovery* problem—yet modern cyberattacks routinely bypass mathematical cryptanalysis altogether by stealing **reusable bearer authority**. A copied session cookie, OAuth bearer JWT, or static API key grants an attacker full impersonation power without ever cracking the underlying cryptographic primitive. Recognizing that credential privacy and operational authorization govern distinct attack surfaces, the ENI6MA architecture pairs directly with **HTTP6** (`http6.org`), an authorization paradigm built upon **continuous, single-use, request-specific, policy-bound authority**.

In an ENI6MA + HTTP6 deployment, authentication ceases to be a one-time login gateway that mints a long-lived portable bearer token. Because `ITPOK-POISSON-ETP-HORNER-V1` executes in $25.80\ \mu\text{s}$ per proof, every sensitive action—transferring USD 100 to a named beneficiary, releasing a specific patient laboratory report, approving a firmware deployment, or executing an industrial control command—can carry its own fresh, nonce-bound, cryptographically verified proof directly tied to the exact target resource, operation, monetary ceiling, and schedule. Upon validating the proof, the receiving resource atomically consumes (burns) the monotonic nonce identifier $\tau$, rendering any replayed transcript inert. As demonstrated in HTTP6's published controlled adversarial test (`stolen-jwt`), copying an intercepted authorization artifact succeeds trivially against a conventional bearer-token endpoint while being deterministically rejected by a proof-bound, nonce-consuming endpoint.

This combination acquires transformative urgency in the era of **autonomous AI agents**. Unlike human operators who execute dozens of authenticated actions per day, fleets of autonomous software agents invoke APIs thousands of times per second, chain multi-step tool executions, and spawn subordinate sub-agents across organizational boundaries. Two catastrophic risks emerge immediately when agents rely on ambient bearer credentials: (1) a compromised agent credential can be weaponized at machine speed, and (2) prompt injection or untrusted external text can manipulate an *authorized* agent into proposing an unauthorized action (e.g., diverting a USD 100 Friday supplier payment into a USD 10,000 Wednesday wire transfer to an attacker's account).

HTTP6 introduces **hereditary human authority** enforced *outside* the language model at the receiving resource boundary. A human principal authorizes a bounded policy envelope—specifying recipient, cap, schedule, and permitted sub-delegations—anchored to a fresh verification chain. When a procurement agent spawns a research sub-agent, the delegated authority is strictly monotonically attenuated: the child inherits research permissions without inheriting payment rights. When any agent proposes an action, the resource independently evaluates the action's parameters against the verifiable hereditary policy chain and fresh proof before execution. Persuasive adversarial text inside a model's context window can alter what the model *proposes*, but it can never expand cryptographic authority enforced outside the model. Combined with ENI6MA's $25.80\ \mu\text{s}$ zero-information credential channel, this separates *machine reasoning* from *verifiable entitlement to act* at internet scale.

### 8.2 Operational Security Engineering and Threat-Model Hardening

Preserving the mathematical guarantees of Theorems 3.1–3.3 when moving from an academic observation laboratory to global critical infrastructure demands strict engineering controls across five operational planes:

1. **Centralized Atomic Nonce Reservation and Burn Ledgers:** Local single-host persistence layers—such as a client-side JSON nonce ledger or browser origin-local IndexedDB store—are strictly single-client experimental safeguards, *not* a global multi-client verifier ledger. Production ENI6MA deployments must operate a high-availability, strongly consistent nonce-lease coordinator (or partitioned consensus ledger) that assigns disjoint monotonic $\tau$ ranges to provers/issuers and atomically records burned nonces at verifiers so that no timestamp $\tau$ is ever reused across concurrent sessions or cluster failover events.
2. **Cryptographically Strong, Continuously Audited Mask Entropy (NIST SP 800-90B/90C):** The zero-mutual-information identity $I(X; L_N \mid B) = 0$ hinges fundamentally on fresh, uniform, secret masks $M_t \in \mathbb{Z}_{70}$ withheld from the observer. Production implementations must draw mask randomness from hardware-backed True Random Number Generators (TRNGs) or NIST SP 800-90B validated entropy sources feeding SP 800-90A/90C DRBGs with continuous health tests (Repetition Count and Adaptive Proportion Tests) and unbiased rejection sampling (`b < 210`). Any reuse of mask state across two distinct events breaks the sequential privacy premise just as key reuse breaks a one-time pad.
3. **Hardware Isolation of Private Reference State:** In production, the Bridson Poisson-disk snapshot coordinates $(x_i, y_i)$, snapshot HMAC key, enrolled credential ranks $X$, private bijection $d$, and mask generator must reside strictly inside tamper-resistant Hardware Security Modules (HSMs) or attested Trusted Execution Environments (TEEs). Unlike the public `itpok-observe` reproducibility binary (which embeds a demonstration disk locally so reviewers can verify deterministic self-tests), production binaries must never ship embedded private snapshots to untrusted client environments.
4. **Side-Channel and Active-Oracle Hardening ($I(X; V, L \mid G, Z, B) = 0$):** To ensure observable operational metadata $L$ introduces zero leakage, all Horner modular arithmetic, fiber projections, and ETP comparisons must execute in constant time without secret-dependent branches or cache-index lookups. Furthermore, failed authentication ceremonies must emit uniform, rate-limited, non-diagnostic rejection responses—preventing adaptive chosen-witness probing from turning the verifier into a partial-match oracle.
5. **Lifecycle Governance (Enrollment, Rotation, Recovery, and Revocation):** Worldwide institutional deployment across finance, healthcare, and public services requires auditable out-of-band enrollment ceremonies, seamless snapshot and bijection epoch rotation (re-keying before nonce namespaces or disk pools approach utilization bounds), threshold-protected account recovery, and immediate revocation lists synchronized across federated verifier enclaves.

### 8.3 Production Readiness Assessment Matrix

Synthesizing the ARM64 empirical performance measurements (Chapter V), cross-architecture rebuild verification (Chapter IV), and multi-toolchain statistical audit suites (Chapter VI), Table 8.1 presents an unvarnished Production Readiness Assessment for IEEE and NIST stakeholders.

| Evaluation Criterion | Readiness Status | Supporting Empirical / Architectural Evidence | Remaining Action for Full Enterprise Deployment |
|---|---|---|---|
| Deterministic Proof Reproduction | **PASS** | Bit-exact self-tests across ARM64, Linux x86-64, and WASM (`disk_len = 256`, `horner-rotation`, `etp-verify`, `wrong-tau`) | Publish independent third-party reference implementation in a second language (e.g., C or Go) |
| Distributional Uniformity ($D_0$) | **PASS** | $\max \chi^2 = 101.8242 \le 160$; $\overline{\chi^2} = 69.0093 \approx \mathrm{df} = 69$ at $N = 100{,}000$ | Execute $N = 200{,}000$ and $N = 10{,}000{,}000$ archival gate runs |
| Temporal Independence ($D_1$ lag-1) | **PASS** | $\max \lvert r^{(1)} \rvert = 0.007364 \le 0.025298$ ($0.291\times$ threshold) | Extend lag tests to lags $k \in \{2, \dots, 64\}$ on 10M-record archives |
| Spatial Pairwise Independence ($D_1$ pairs) | **PASS** | All 32 SplitMix64 pairs $\max \lvert r \rvert = 0.009108 \le 0.025298$ ($0.360\times$ threshold); prior linear-shift bug caught & resolved | Add full 2,016-pair family-wise Bonferroni/Holm audit report |
| Interactive-Scale Performance (1K–100K) | **PASS** | $25.80\ \mu\text{s}$/proof; 50K proofs in $1.29\text{ s}$; 100K proofs in $2.58\text{ s}$ on ARM64 | Benchmark compact binary wire framing (CBOR/fixed-frame) vs. NDJSON |
| Large-Scale Production Throughput (100M–1B) | **PROJECTED** | $43.0\text{ min}$ single-core / $47.4\text{ s}$ on 64-core ARM64 (linear extrapolation) | Run physical 100M-proof multi-node benchmark on AWS Graviton4 + NVMe |
| Cross-Architecture Portability | **PASS** | Native macOS ARM64, Linux x86-64 static-pie ELF, and browser `observe.wasm` (`231/231 BLOCKED`) | Add formal CI matrix covering ARM64 Linux, Windows x64, and FIPS-boundary HSM targets |
| Global Nonce & Active-Soundness Hardening | **IN PROGRESS** | Blind-injection bound $70^{-64}$ proven; local ledger guards implemented | Standardize distributed atomic nonce-burn protocol & formalize active-oracle soundness proofs |

*Table 8.1: Consolidated Production Readiness Assessment for `ITPOK-POISSON-ETP-HORNER-V1` (as of December 6, 2026). Verdict: **PRODUCTION READY for interactive observation, audit telemetry, and designated-verifier pilot interfaces**; Phase II–IV hardening required for billion-scale multi-node critical infrastructure.*

### 8.4 Four-Phase IEEE and NIST Standardization Roadmap

To advance the Rosario–Wang ITPoK construction and ENI6MA from verified empirical submission to formal international standardization, we propose a transparent, milestone-driven **four-phase IEEE/NIST evaluation roadmap**:

- **Phase I — Open Reproducibility and Third-Party Cryptanalysis (Q1–Q2 2027):** Release the complete normative specification of `ITPOK-POISSON-ETP-HORNER-V1` alongside public test vectors, SHA-256 artifact manifests, and open-source independent auditing codebases (standalone statistical auditor, transcript grader, and WebAssembly observer suite) for independent academic review. Invite adversarial cryptanalysis targeting both the enhanced 256-bit Horner fold and active-query oracle interfaces.
- **Phase II — Physical 100M–1B Empirical Validation and Compact Wire Profiling (Q2–Q3 2027):** Execute and publish raw telemetry from physical 100-million-proof and 1-billion-proof runs across multi-node ARM64 (AWS Graviton3/4) and x86-64 clusters, validating multi-core scaling efficiency, NVMe storage pipelines, and a binary wire profile (`ITPOK-POISSON-ETP-HORNER-BIN-V1`) designed for sub-20-microsecond HTTP6 header transport.
- **Phase III — Machine-Checked Formal Verification and Active Soundness Proofs (Q3–Q4 2027):** Formalize the sequential privacy theorem ($I(X; L_N \mid B) = 0$), joint verdict privacy ($I(X; G, Z, V, L \mid B) = 0$), blind-injection bound ($70^{-64}$), and extended active-soundness / knowledge-extraction theorems in machine-checked proof assistants (e.g., EasyCrypt, Coq/Rocq, or Lean 4), paired with formal constant-time verification of the Rust circuit implementation.
- **Phase IV — Joint Standards Drafting and Hybrid PQC/ITPoK Profiles (2028+):** Submit formal draft profiles to NIST Cryptographic Technology Group working groups, IEEE P-series security standards committees, and IETF HTTP/Auth working groups defining hybrid deployment blueprints that integrate NIST FIPS 203/204/205 transport security with ENI6MA ITPoK designated-verifier channels and HTTP6 hereditary authority.

### 8.5 Concluding Vision

The trajectory of modern computing—defined simultaneously by quantum algorithms and autonomous artificial intelligence—demands that cryptology expand beyond exclusive reliance on computational hardness conjectures. This white paper has demonstrated that **Unicity Information-Theoretic Security is neither a theoretical abstraction nor a performance liability**. Through the Rosario–Wang construction, ENI6MA establishes a rigorous mathematical foundation where repeated public authentication transcripts carry strictly zero mutual information about the enrolled private credential ($I(X; L_N \mid B) = 0$), conserving full 999.1093-bit credential equivocation across unlimited observation horizons and eliminating any finite Shannon unicity distance while enforcing a $70^{-64} \approx 2^{-392.2741}$ information-theoretic blind-injection bound. Through the `ITPOK-POISSON-ETP-HORNER-V1` engineering profile, that theoretical foundation executes on commodity ARM64 silicon in **25.80 microseconds per proof** (`38,760 proofs/second`), outpacing classical ECDSA and post-quantum lattice signatures while satisfying every pre-registered uniformity, correlation, and extractor gate inside the null hypothesis space. Paired with HTTP6's request-specific hereditary authority, ENI6MA points toward a resilient post-quantum and post-AI authentication architecture defined not by how long humanity can outrun its most intelligent machines, but by what an adversary is mathematically capable of learning and what a principal is provably authorized to do.

---

## Appendices

### Appendix A: Reproducibility Protocol, Public Proof Archive, and Verified Artifact Checksums

All primary empirical records supporting this white paper—the 100,000-proof canonical NDJSON transcript, pre-registered summary statistics, independent analyzer/grader audit logs, cryptographic self-test logs, portable WebAssembly module, and companion empirical performance submission—are permanently archived as a public verification record at two mirrored public endpoints:

- **Public Proof Record Website:** `https://itpok-observation-lab.wasmer.app/ieee-nist/` (interactive observation lab at `https://itpok-observation-lab.wasmer.app/lab/`)
- **Public GitHub Proof Repository:** `https://github.com/eni6ma/itpok-observation-lab`

Independent reviewers on Apple Silicon macOS (ARM64) or Linux x86-64 can reproduce the exact empirical benchmark and statistical grading results directly from the published `ITPOK-POISSON-ETP-HORNER-V1` release bundle:

```bash
# 1. Verify binary self-tests (disk_len=256, horner-rotation, etp-verify, wrong-tau)
./itpok-observe --self-test

# 2. Reproduce 100,000-proof generation benchmark and summary statistics
./itpok-observe --count 100000 \
  --out repro-100000.ndjson \
  --stats repro-100000.stats.json

# 3. Verify artifact digests against the canonical release manifest below
shasum -a 256 itpok-observe observe.wasm repro-100000.ndjson repro-100000.stats.json
```

**Expected Verification Criteria (at $N = 100{,}000$):**

- **Self-Test Status:** `disk_len 256`, `[PASS]` on `horner-rotation`, `etp-verify` (valid acceptance and wrong-pool-hash rejection), and `wrong-tau`.
- **Execution Envelope (Apple Silicon ARM64):** $\sim 2.5\text{–}3.0\text{ s}$ total elapsed time ($\approx 25.80\ \mu\text{s}$/proof), $100{,}000$ valid canonical NDJSON records (`52,171,429 bytes`).
- **Pre-Registered Gate Compliance:** $\max \chi^2 \le 160.0$ (mean $\approx 69$), $\max \lvert r^{(1)} \rvert \le 0.025298$, $\max \lvert r_{\text{pair}} \rvert \le 0.025298$, `extractor_whole_word_hits == 0`, and `GRADE PASS` (`INSIDE_NULL = True`).

**Canonical Verified Release Artifact Manifest (Unified `64 × 70` Profile, December 6, 2026):**

| Published Artifact | Platform / Format | SHA-256 Cryptographic Digest |
|---|---|---|
| `itpok-observe-darwin-arm64` (485 KB) | Native macOS ARM64 Mach-O | `b3a6ac3aa779881cbf55713a42e2b134a3197b7e609c69dd4922b69e91028433` |
| `itpok-observe-linux-amd64` | Static-PIE Linux x86-64 ELF | `27022b7699303dbd58a11e2b62f30cea3b83e63a5090c2cc19fd7ec5a94ba31a` |
| `observe.wasm` | Portable WebAssembly (`wasm32`) | `d8444c8a86e569401502b4d7b07487e91e1fde3e1f32c61e9c3afafc952fb3d1` |
| `proof-100000.ndjson` (52,171,429 bytes) | 100,000-line Canonical NDJSON Archive | `784a2f168b3d3c8602c85adf0261c9a7c92600eba99b584130c68aa11a34be83` |
| `proof-100000.stats.json` (732 bytes) | Pre-Registered Statistics Summary JSON | `340deae479a6edefb88d7f813e3cbc263a35d0d9285f73567d35e015bce44e13` |
| `analyze-100000.log.txt` (892 bytes) | Independent Python Analyzer & Grader Audit Log | `f1f8df0c4c0a760be0844a1bb97a17616f36c1951db5fc5060fb301b74704cc0` |
| `proof-200.ndjson` (104,330 bytes) | 200-line Canonical NDJSON Sample Transcript | `6ed37cf8271ccb760b182e3d6d9ab52deb4986691daa8610dfae5cd0b304da29` |
| `proof-200.stats.json` (729 bytes) | 200-line Sample Statistics JSON | `19adab725c2f57d05551d20ebf116fd11de07b8ac7ff9df9e2d172d7a04d311f` |
| `horner-rotation.log.txt` (96 bytes) | Circuit Self-Test: Horner $\tau \to \tau + 1$ Rotation | `3df95e885102ef48f32d1fe9f53c8e5632f7ced6511a3764a45f20f1019055cf` |
| `etp-verify.log.txt` (86 bytes) | Circuit Self-Test: ETP Verification & Rejection | `c2c3fa36c561ec8e2610b0cecb6253ae86d2be3537fe01ff7045aaa212379a7d` |
| `wrong-tau.log.txt` (59 bytes) | Circuit Self-Test: Wrong-Timestamp Rejection | `1ab35764c50de9f9cda77649842f0571482f00ab00c015230f1227ef405705a1` |
| `IEEE-NIST-PROOF-GENERATION-PERFORMANCE-SUBMISSION.md` | Companion Empirical Performance Analytics Report | `f288ea9abcb0dec26376c40ea4300c27cc7123b6af568402bafa20f05858319a` |

---

### Appendix B: Exact Logarithmic Formulations of the ENI6MA Entropy Inventory

All inventory values reported in Chapter II (Table 2.1) are computed from exact unrounded base-2 logarithms and converted to decimal single-guess probabilities via $\log_{10} p = -H \log_{10} 2$ to prevent IEEE 754 double-precision underflow below $10^{-308}$:

1. **Canonical Credential Prior (Eq. 7):** $H(K) = 64 \log_2(50{,}050) = 999.109250\ldots \approx 999.1093\text{ bits}$; $p_{\text{guess}} = 10^{-999.109250 \times 0.3010299957} \approx 1.7304 \times 10^{-301}$.
2. **Distinct-Rank Credential Prior (Falling Factorial):** $H_{\text{dist}}(K) = \sum_{k=0}^{63} \log_2(50{,}050 - k) \approx 999.0511\text{ bits}$.
3. **Public Witness Response Domain:** $H(Z) = 64 \log_2(70) = 392.274100\ldots \approx 392.2741\text{ bits}$; blind single-word forgery probability $70^{-64} \approx 8.1983 \times 10^{-119}$.
4. **Private Fiber Bijection Space:** $H(d) = \sum_{k=1}^{70} \log_2(k) = \log_2(70!) \approx 332.4533\text{ bits}$.
5. **Ideal Single-Event Fresh Masks:** $H(M_{\text{ideal}}) = 134 \log_2(70) \approx 821.3239\text{ bits}$.
6. **Combined Static + Ideal Event Capacity:** $H_{\text{total}} = 64\log_2(50{,}050) + \log_2(70!) + 134\log_2(70) \approx 2{,}152.8865\text{ bits}$; $p_{\text{guess}} \approx 8.2527 \times 10^{-649}$.

---

### Appendix C: Pre-Registered Gate Constants, Public Schema Rules, and SplitMix64 Pair Selection

To ensure full self-contained auditability without reliance on external source code, all normative constants and selection rules governing `ITPOK-POISSON-ETP-HORNER-V1` are reproduced verbatim below:

- **Column and Profile Structure:** `PROFILE_ID = "ITPOK-POISSON-ETP-HORNER-V1"`, $N_{\text{col}} = 64$, `COLUMN_MODULI = (70,) * 64`, `NONCE_BIND = "challenge.nonce"`, initial public timestamp `PUBLIC_TAU0 = 1700000000000000` (microseconds since Unix epoch).
- **Pre-Registered Gate Checkpoints:** `PAGE_COUNTS = (10000, 100000, 200000)`, `COUNT_MAX = 200000`.
- **Statistical Acceptance Bands:** `POSITION_CHI_MAX = 160.0` ($\mathrm{df} = 69$), `PEARSON_SIGMA = 8.0` (gate threshold $8/\sqrt{N}$, evaluating to $0.0252982213$ at $N = 100{,}000$), `MATCH_NULL = 1/70 = 0.0142857143`, `MATCH_BAND = 0.005`, detection scale $\sqrt{70/N} = 0.0264575131$ at $N = 100{,}000$.
- **Strict Public Wire Schema Validation:** Each LF-terminated NDJSON line must contain *exclusively* top-level keys `{"challenge", "response", "validation"}` with nested keys `challenge: {"nonce", "tau", "offsets"}`, `response: {"witnesses"}`, and `validation: {"bit", "binds"}`. `tau` must be a canonical positive base-10 integer string with no leading zero; `nonce` must equal `format(int(tau), "016x")` (16 lowercase hex characters) and appear uniquely across the archive; `offsets` and `witnesses` must each contain exactly 64 integers in $[0, 69]$; and `validation` must satisfy `bit == 1` and `binds == "challenge.nonce"`.
- **Deterministic SplitMix64 Pair Selection (`N_PAIRS = 32`):** Starting from 64-bit state `PAIR_SEED = 0x4954504F4B` (ASCII `"ITPOK"`), each step updates $s \leftarrow (s + \texttt{0x9E3779B97F4A7C15}) \bmod 2^{64}$ and outputs $z = ((z_2 \oplus (z_2 \gg 31)) \bmod 2^{64})$ where $z_1 = ((s \oplus (s \gg 30)) \cdot \texttt{0xBF58476D1CE4E5B9}) \bmod 2^{64}$ and $z_2 = ((z_1 \oplus (z_1 \gg 27)) \cdot \texttt{0x94D049BB133111EB}) \bmod 2^{64}$. Uniform draws modulo $64$ reject values $\ge \lfloor (2^{64}-1)/64 \rfloor \cdot 64$; pairs $(j_1, j_2)$ with $j_1 \neq j_2$ are canonicalized as $(\min(j_1, j_2), \max(j_1, j_2))$ and collected without duplicates until 32 distinct column pairs are obtained.

---

## References

1. C. E. Shannon, "Communication Theory of Secrecy Systems," *Bell System Technical Journal*, vol. 28, no. 4, pp. 656–715, Oct. 1949. DOI: `10.1002/j.1538-7305.1949.tb00928.x`.
2. T. M. Cover and J. A. Thomas, *Elements of Information Theory*, 2nd ed. Hoboken, NJ, USA: Wiley-Interscience, 2006.
3. R. Bridson, "Fast Poisson Disk Sampling in Arbitrary Dimensions," in *ACM SIGGRAPH 2007 Sketches*, San Diego, CA, USA, Aug. 2007, Art. no. 22.
4. F. D. Rosario, L. G. Wang, O. Sulea, F. Perez, T. Elgamal, and L. Root, "Information-Theoretic Proof of Knowledge (ITPoK): Foundational Specification," Zenodo, 2026. DOI: `10.5281/zenodo.24693000`.
5. F. D. Rosario, L. G. Wang, O. Sulea, F. Perez, T. Elgamal, and L. Root, "Rosario–Wang Information-Theoretic Privacy: Observation Preprint," Zenodo, 2026. DOI: `10.5281/zenodo.24900852`; Figshare DOI: `10.6084/m9.figshare.35235277.v1`.
6. F. D. Rosario, L. G. Wang, O. Sulea, F. Perez, T. Elgamal, and L. Root, "Beyond Computational Hardness: Why Artificial Intelligence Cannot Discover Information That Does Not Exist in the Channel (ENI6MA Public White Paper)," Zenodo, Dec. 6, 2026. DOI: `10.5281/zenodo.24906268`; Figshare DOI: `10.6084/m9.figshare.35235634.v1`.
7. F. D. Rosario and L. G. Wang, "Information-Theoretic Privacy: Consolidated Formalization (Sequential Privacy, Knowledge and Soundness, and Active Experiments)," HTTP6 Research Documentation, 2026. Available: `https://www.http6.org/read/docs/nist-markdown/Rosario_Wang_Consolidated_Formalization/`.
8. ITPoK Observation Laboratory, "ITPoK Poisson ETP Horner Proof Generation: Empirical Performance Analytics Report (Profile `ITPOK-POISSON-ETP-HORNER-V1`)," Public Proof Record Archive, Version 1.0, Dec. 6, 2026. Available: `https://itpok-observation-lab.wasmer.app/ieee-nist/` and `https://github.com/eni6ma/itpok-observation-lab`.
9. National Institute of Standards and Technology (NIST), *Module-Lattice-Based Key-Encapsulation Mechanism Standard (ML-KEM)*, Federal Information Processing Standards Publication (FIPS) 203, Aug. 2024.
10. National Institute of Standards and Technology (NIST), *Module-Lattice-Based Digital Signature Standard (ML-DSA)*, Federal Information Processing Standards Publication (FIPS) 204, Aug. 2024.
11. National Institute of Standards and Technology (NIST), *Stateless Hash-Based Digital Signature Standard (SLH-DSA)*, Federal Information Processing Standards Publication (FIPS) 205, Aug. 2024.
12. A. Rukhin et al., *A Statistical Test Suite for Random and Pseudorandom Number Generators for Cryptographic Applications*, NIST Special Publication 800-22, Rev. 1a, Apr. 2010.
13. M. S. Turan, E. Barker, J. Kelsey, K. A. McKay, M. L. Baish, and M. Boyle, *Recommendation for the Entropy Sources Used for Random Bit Generation*, NIST Special Publication 800-90B, Jan. 2018.
14. National Security Agency (NSA), "NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems," Press Release, Dec. 2, 2026.
15. Google Chrome Security Team, "Keeping HTTPS Connections Safe in Chrome," Google Security Blog, Dec. 3, 2026.
16. OpenAI and Anthropic, "Joint Statement on Recent Advances in Cryptography," Dec. 5, 2026.
17. HTTP6 Architecture Group, "HTTP6: Request-Specific, Policy-Bound, Hereditary Authority and Adversarial Stolen-JWT Evaluation," 2026. Available: `https://www.http6.org/architecture/`.
