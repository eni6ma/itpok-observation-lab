# Beyond Computational Hardness: Why Artificial Intelligence Cannot Discover Information That Does Not Exist in the Channel

## ENI6MA, the Rosario–Wang Construction, and HTTP6: A New Foundation for Human and Automated Authentication in the Post-Quantum and Post-AI Era

*December 6, 2026 | Technology and society*

**The central thesis:** An artificial intelligence system, however intelligent, cannot extract information about a private credential from observations whose complete probability distribution is independent of that credential. The Rosario–Wang construction investigates how to establish this property for authentication. ENI6MA brings the construction into a proposed verification technology, and [HTTP6.org](https://www.http6.org) extends its principles toward continuous, single-use, policy-bound authority for people, software, and autonomous machines.

## 1. The week artificial intelligence challenged the foundations of digital trust

On December 5, 2026, [OpenAI and Anthropic issued a joint statement](https://openai.com/index/joint-statement-recent-advances-cryptography/) confirming that researchers at both companies had independently identified weaknesses in cryptography used to protect the internet while testing unreleased artificial intelligence models. The discoveries concerned underlying mathematical relationships, rather than newly introduced programming errors. Both companies accelerated their own post-quantum migrations, targeting the first half of 2027, with critical systems moving earlier.

The announcement followed a [December 2 advisory from the National Security Agency](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) urging national security system operators to accelerate modernization. On December 3, the [Google Chrome security team](https://blog.google/security/keeping-https-connections-safe-in-chrome/) announced plans to distrust certificate authority keys using ECDSA P-256 beginning March 15, 2027. BleepingComputer subsequently [reported](https://www.bleepingcomputer.com/news/security/google-chrome-to-block-ecdsa-p-256-ca-certs-amid-cryptography-warnings/) that cryptographer Bruce Schneier had received information suggesting a break involving P-256. The details and connection between these developments remained unconfirmed.

The laboratories emphasized that the undisclosed findings do not affect NIST's post-quantum standards and do not constitute an immediate public threat. A separate set of lattice research papers, disclosed November 30, was [assessed by the Cryptography Incident Review Group](https://cirg.org/statements/1/) as having no practical attack against today's standardized parameters.

The significance of the week's news therefore extends beyond any single algorithm. Artificial intelligence can help discover mathematical shortcuts that alter the difficulty of attacking security systems. Quantum computers can change the capabilities available to execute certain attacks. Together, they place new pressure on the assumptions used to estimate how long cryptographic protections will remain effective.

This is the context in which the ENI6MA Rosario–Wang construction and HTTP6 deserve examination. Their research direction asks whether the fundamental protection of a private credential can rest on the information available to an observer rather than the difficulty of processing that information.

## 2. Two fundamentally different ways to protect a secret

Modern digital security can be understood through two different questions. The first is: how much work would someone need to recover a secret? The second is: what does the information available to that person reveal about the secret in the first place?

Computational cryptography addresses the first question. RSA, for example, exploits mathematical relationships involving large integers. Multiplying two primes is straightforward; recovering the original primes from their product can be extraordinarily difficult. Elliptic curve cryptography uses different relationships in which calculating a public value from a private scalar is easy, while reversing the operation is believed to require substantial effort.

These constructions are remarkable achievements. They make communication between strangers practical on a global network. Nevertheless, their protection depends on the best algorithms and computational capabilities available to an adversary. A breakthrough can alter the cost of an attack without changing the information already published.

Information-theoretic security addresses the second question. Imagine a sealed envelope containing a confidential number. An observer receives a randomly generated number whose distribution is identical regardless of the number inside the envelope. More powerful computers may analyze the observation more quickly, but the observation provides no evidence favoring one possible secret over another.

This distinction is the foundation of the Rosario–Wang privacy argument. The aim is to construct an authentication exchange whose public evidence satisfies a private verification relationship while its released statistical distribution remains independent of the protected credential.

| Characteristic | Computational security | Information-theoretic credential privacy |
|---|---|---|
| Fundamental protection | Computational difficulty | Statistical independence |
| Adversary considered | Computationally bounded | Computationally unbounded within the observation model |
| New algorithm | May reduce attack cost | Cannot create secret-dependent information from an independent view |
| Quantum computation | May change the difficulty of a problem | Cannot improve inference from the same independent classical record |
| Additional recordings | May supply useful attack evidence | Preserve prior uncertainty when the sequential privacy conditions hold |

The most important difference is that a successful information-theoretic argument is a statement about the evidence itself. It remains true across changes in the intelligence of the observer.

## 3. Why a more intelligent machine cannot manufacture missing evidence

Claude Shannon's 1949 paper, [Communication Theory of Secrecy Systems](https://doi.org/10.1002/j.1538-7305.1949.tb00928.x), formalized perfect secrecy. An observer learns nothing from a protected communication when receiving it leaves the probability of every possible secret unchanged.

Suppose there are four equally probable credentials. Before observing an authentication exchange, an outsider assigns each a 25 percent probability. If the entire exchange is statistically independent of the credential, the probabilities remain 25 percent afterward. The same is true after any number of further exchanges satisfying the same conditional independence requirements.

Information theory expresses this as:

$$I(X;O)=0.$$

Here $X$ represents the private credential, $O$ represents the observable information, and $I$ denotes mutual information. The equality states that knowing the observations does not reduce uncertainty about the credential. More generally, prior knowledge $B$ can be included, giving $I(X;O\mid B)=0$: the observations add nothing to what the adversary already knows.

A frontier language model can discover a remarkable new relationship in a dataset. It can invent better statistical tests, automate mathematical reasoning, and propose efficient algorithms. Yet any inference it makes from an independent record must ultimately rely on information already present in that record, its prior knowledge, or another source.

This is why the argument extends beyond language models to statistical programs, future supercomputers, and quantum algorithms receiving the same classical archive. The observer can compute an unlimited number of functions of the observations. None can make those observations favor a particular secret when their conditional distributions are identical.

The conclusion is not a forecast of how long an attack will take. It is a statement that the specified evidence supplies no informational advantage.

## 4. The Rosario–Wang construction: proving a private relationship

The [ENI6MA description of the Rosario construction](https://www.eni6ma.io/technology/rosario) presents a changing authentication ceremony involving a participant, a designated verifier, and an outside observer. A participant responds to a changing geometric configuration using a private relationship established during enrollment. The verifier checks the required membership conditions against protected reference information.

Conceptually, a changing arrangement of symbols can be divided into equally sized geometric regions. A privately selected symbol occupies one of these regions in a particular round. The participant determines the appropriate region, translates it into a private response vocabulary, and applies the required protected transformation before releasing a witness. The legitimate verifier can evaluate the corresponding relationship using its own private resources.

The geometry and the private naming relationship define the verification problem. Fresh protected randomness supplies the essential privacy mechanism. Balanced regions alone can make simple frequency patterns less revealing, but the stronger result arises from proving that the complete released distribution is identical across candidate credentials.

A changing challenge is public information. A witness is evidence generated in response to that challenge. The enrollment secret, protected mask values, and any private material needed to interpret the evidence remain within the authorized boundary.

The construction thus separates what is needed to perform verification from what is visible to someone recording the exchange. The observer need not be denied access to the public challenge or released witness. The privacy proof is designed to account for those observations directly.

## 5. How the channel loses its secret-dependent information

The [Rosario–Wang mathematical formalization](https://www.http6.org/research/information-theoretic-security/) gives a compact illustration. A legitimate unmasked response $w$ belongs to a finite set of $H$ possible values. A private mask $m$, sampled uniformly and independently from the same set, transforms the released witness $z$:

$$z=(w+m)\bmod H.$$

The modulo operation wraps values around the finite response set. With four possible response values, the operation works like a four-position clock. Every possible unmasked response can produce every possible released response with the same probability.

| Private response | Probability of released 0 | Released 1 | Released 2 | Released 3 |
|---|---:|---:|---:|---:|
| 0 | 25% | 25% | 25% | 25% |
| 1 | 25% | 25% | 25% | 25% |
| 2 | 25% | 25% | 25% | 25% |
| 3 | 25% | 25% | 25% | 25% |

For each possible private response and released value, exactly one mask produces that result. Because all four masks are equally likely, the released value is uniformly distributed regardless of the private response.

For $T$ released responses, the formal argument extends to:

$$\Pr[Z=z\mid X=x,G=g]=H^{-T}.$$

Here $G$ describes the public challenges, $Z$ is the entire released response sequence, and $X$ is the credential. Under the fresh jointly uniform mask and challenge conditions, every possible credential induces the same probability for the observed sequence. The number of possible witness sequences may be enormous, yet every sequence has the same likelihood under each credential.

The authorized verifier can reverse the protected transformation. An observer without that private resource cannot use the public sequence to discriminate among candidate secrets. The mathematical relationship supporting verification is still present inside the private system; the secret-dependent information has been excluded from the released statistical view.

## 6. A billion recorded authentications remain uninformative

The most compelling implication concerns an adversary who records authentication traffic over years. Rather than attacking one exchange, such an adversary may assemble a vast archive of public challenges, released witnesses, and successful validation results, then train a powerful AI system to discover recurring patterns.

The Rosario–Wang [sequential privacy theorem](https://www.http6.org/read/docs/nist-markdown/Rosario_Wang_Consolidated_Formalization/c/13/) addresses precisely this form of accumulation. Let $\mathcal T_1,\ldots,\mathcal T_N$ denote the modeled public records of $N$ authentication events, and let $B$ represent permitted prior information. If each new event has a credential-independent conditional distribution given the previous public history, then:

$$I(X;\mathcal T_1,\ldots,\mathcal T_N\mid B)=0.$$

The entire finite archive preserves the observer's prior uncertainty. This works because each event contributes a likelihood that is the same for every possible secret. Multiplying those likelihoods across events produces a common likelihood for the entire recording. Bayes' rule then leaves the relative probabilities of the candidate secrets unchanged.

This is stronger than saying that individual responses appear random or that a statistical test failed to detect a pattern. Two individually harmless observations can reveal a secret when combined. The theorem requires independence of the joint view, maintained as successive sessions occur.

A histogram, a correlation matrix, a neural network, an exhaustive search, and a future mathematical discovery are all transformations of the recorded evidence. The data-processing inequality ensures that processing this record cannot increase its information about the credential. A quantum computer given the same classical record faces the same informational limit.

The result applies to the modeled archive, not merely a chosen statistical attack. This is the central post-AI argument: there is no need to predict which correlation or frequency-analysis algorithm will be developed tomorrow when the theorem already quantifies over computations of the independent record.

## 7. Why validation responses belong in the security proof

Authentication must produce a decision. An institution needs to know whether a participant satisfied the required relationship, so an adversary could also record the verifier's acceptance or rejection.

ENI6MA's proposed whole-candidate verification combines the required membership conditions and releases an overall outcome. For completed, error-free honest ceremonies the acceptance bit is constant: every successful authentication yields an acceptance regardless of which enrolled credential was used. Adding that constant result to an otherwise independent transcript does not reveal the credential.

More generally, the complete observation must be analyzed jointly. Let $V$ represent the released verdicts and $L$ represent observable metadata, such as timing and errors. The desired complete-view property is:

$$I(X;G,Z,V,L\mid B)=0.$$

It follows when the joint additional observations, conditional on the protected transcript and public context, have a credential-independent distribution. This is the condition that allows the same argument to cover combined challenge, witness, and validation logs.

An attacker-driven trial is a different experiment from recording honest sessions. Variable feedback can help test guesses, while a camera, device log, or exposed mask can add information that was never intended to enter the public view. The formal [active-attack analysis](https://www.http6.org/read/docs/nist-markdown/Rosario_Wang_Consolidated_Formalization/c/17/) makes that distinction explicit.

For engineers, the implication is practical: privacy must extend to the actual interface. Uniform private randomness, protected local computation, controlled error reporting, and joint observation analysis preserve the mathematical guarantee when the system becomes a real product.

## 8. The answer to quantum computing and frontier AI

The [NIST post-quantum cryptography program](https://csrc.nist.gov/Projects/post-quantum-cryptography) provides important standards designed to resist known quantum attacks. ML-KEM supports key establishment, while ML-DSA and SLH-DSA support digital signatures. These standards deserve immediate adoption where appropriate, especially in infrastructure requiring long-term protection.

Their objective differs from the Rosario–Wang privacy theorem. Post-quantum computational cryptography aims to maintain a sufficiently high attack cost even against quantum adversaries. Information-theoretic credential privacy establishes a property independent of that cost.

A breakthrough against an elliptic curve discrete logarithm problem could undermine systems relying on that problem. A new algorithm against a lattice problem could change the assessment of a lattice-based scheme. Neither discovery changes the probability identity for independently masked Rosario–Wang transcripts. A computation that recovers a conventional private key from its public mathematical counterpart has no analogous secret-dependent public evidence to exploit in this modeled channel.

That is the sense in which the native privacy construction addresses both classical and quantum cryptanalysis: it removes reliance on the computational hardness of recovering the credential from its declared public observations. It is not necessary to assume that frontier models will remain less capable than a hypothetical attacker.

ENI6MA and HTTP6 pursue a broader objective of post-quantum completeness across the security stack. Realizing it means extending independent guarantees to every relevant component, including verification soundness, private randomness provisioning, integrity, communication, recovery, and endpoint security. The privacy result provides a mathematically distinct foundation on which that work can build.

## 9. Privacy is one foundation; authentication is another

A private credential and an authenticated participant are related, but they are not mathematically identical concepts. A system can hide a secret perfectly while failing to reject unauthorized requests. Effective authentication requires both privacy and an independently justified verification guarantee.

The Rosario–Wang construction is described by its developers as an information-theoretic proof of knowledge, or ITPoK, within its private-reference model. The [formal research](https://www.http6.org/read/docs/nist-markdown/Rosario_Wang_Consolidated_Formalization/c/15/) develops completeness, passive privacy, and privileged recovery from accepted transcripts under stated conditions. It separately identifies universal knowledge extraction and broader active soundness as formal targets.

One concrete result shows the difference. In the restricted blind-injection experiment, an adversary submits one full response word for a fresh event without the private masks or access to that event's legitimate response. With $q$ independent uniform masks and $H$ response values, exact whole-word verification gives:

$$\Pr[\text{accept}]=H^{-q}.$$

The probability follows from counting the equally probable mask assignments: exactly one makes the attacker's chosen word correct. This is an information-theoretic bound in the specified experiment, not an estimate of processor speed. Other attack interfaces, including access to a legitimate masking component, require their own bounds.

The combination is important: the transcript does not improve knowledge of the credential, while the native verification experiment constrains blind forgery. These are distinct contributions toward a more durable authentication foundation.

## 10. Removing the authority that attackers steal

Many successful cyberattacks do not require breaking mathematical cryptography. A stolen session cookie, API key, or bearer access token can sometimes be used directly. When the receiving service treats possession of a reusable credential as sufficient authority, the thief inherits the access it conveys.

HTTP6 approaches this problem through [request-specific authority](https://www.http6.org/architecture/). Each protected action is connected to a particular operation and fresh evidence that the presenter is entitled to perform it. The receiving resource evaluates the request and records the use of its authorization identifier.

ENI6MA's privacy construction and HTTP6's operational controls address different surfaces. The former prevents the specified transcript from teaching an outsider about the credential. The latter aims to prevent recorded evidence from becoming portable permission. A fresh nonce, holder verification, operation binding, and atomic consumption of authority are the mechanisms that make the architectural difference.

In a [published controlled HTTP6 demonstration](https://www.http6.org/developers/adversarial-tests/stolen-jwt/), a copied token succeeded against a deliberately bearer-only comparison service. The proof-bound counterpart rejected copied presentations without the requisite fresh holder evidence, and the legitimate operation completed once. The experiment illustrates the authorization pattern rather than establishing superiority over every existing security design; conventional systems can also implement proof of possession and replay protection.

The desired result is an internet where collecting proof records is neither a method of recovering root knowledge nor a method of acquiring reusable transaction authority.

## 11. Human authentication becomes continuous, private, and action-specific

Consider a person accessing a bank, a hospital, or a government service. Instead of treating authentication as a single gateway followed by a long-lived session, a participating system can require fresh evidence for particularly sensitive actions. The evidence can be tied to the destination, operation, amount, or approved purpose.

A person who approves a transfer of $100 should authorize that transfer, not every transaction that someone might later submit using a copied session credential. A patient who authorizes access to one medical document should be able to distinguish that permission from access to their complete medical history.

A designated-verifier authentication system offers a way to keep underlying private enrollment relationships away from public traffic. HTTP6's resource-side verification pattern adds the context in which a valid proof may be used. Together, these mechanisms aim to preserve both private knowledge and the scope of a person's decision.

Worldwide adoption would require accessible enrollment, reliable recovery, interoperability, revocation, and independently audited custody of private verification resources. These are essential design responsibilities when authentication systems serve people across different institutions, devices, languages, and circumstances.

The societal objective is to establish digital participation in which people can prove their entitlement to act without unnecessarily turning their private credentials into recoverable artifacts of routine online activity.

## 12. The authentication of autonomous AI and hereditary human authority

Autonomous AI changes the scale of authentication. An agent can invoke services continuously, delegate work, and initiate operations without a person observing each individual decision. A compromised credential may therefore be exploited at machine speed. Even an authorized agent can act outside human intentions if its instructions are manipulated.

Suppose a human authorizes an agent to pay a named supplier $100 every Friday. The agent encounters malicious text instructing it to send $10,000 to another recipient on Wednesday. A general-purpose access credential may establish the agent's identity without deciding whether the new payment conforms to the original authorization.

The HTTP6 pattern places that decision at the resource. It checks the amount, recipient, schedule, and relevant policy against request-bound proof before executing the operation. A model may propose an action, but the service determines whether it is permitted. Persuasive language cannot expand a policy independently enforced outside the model.

This idea becomes especially significant when agents create other agents. Hereditary authority describes a chain in which each delegated permission remains within its parent's limits. A procurement agent may delegate research to a worker without giving it payment rights. A software agent may delegate testing without granting production deployment permissions.

The machine's ability to reason and its authority to act become separate properties. Combined with fresh evidence and consumption state, this approach creates a basis for tracing an operation back to its originating permission while constraining delegated authority across organizations and automated workflows.

## 13. From a mathematical construction to worldwide infrastructure

The worldwide opportunity is substantial because authentication occurs throughout finance, healthcare, manufacturing, cloud services, telecommunications, and critical infrastructure. Long-lived systems benefit from separating durable private knowledge from the repeated public evidence used to conduct business.

A comprehensive implementation must preserve the assumptions of the mathematical proof across that infrastructure. Fresh randomness must remain private and sufficient for the number of responses released. Verifiers must be protected. Request binding and consumption must be enforced consistently. When a transport channel, signature, or key provisioning mechanism still relies on computational cryptography, that dependency needs its own protection.

HTTP6's documented W1 profile currently uses Ed25519-signed requests over HTTPS. Its native-channel research pursues a broader replacement of computational dependencies. This distinction allows organizations to adopt improved authorization patterns alongside standardized post-quantum migration while evaluating the native construction independently.

The idea of a post-quantum-complete information-theoretic proof-of-knowledge architecture is a significant research objective. Its distinguishing contribution is the integration of private geometric verification, the specified zero-information credential channel, and request-bound hereditary authority. Other information-theoretic authentication techniques already exist, and global exclusivity or complete-stack security would require additional evidence. The Rosario–Wang privacy theorem stands on its own mathematical merits.

## Conclusion: Intelligence cannot overcome an absence of information

The December 2026 news should prompt a distinction between improving computational defenses and changing the mathematical category of a defense. Established post-quantum standards offer an important practical response to emerging cryptanalytic capabilities. The Rosario–Wang research asks a complementary, more foundational question: can repeated public authentication evidence be constructed so that it never improves an observer's knowledge of the enrolled secret?

Under the specified conditional privacy theorem, the answer is yes. A frontier AI laboratory can invent a new frequency-analysis method. A quantum computer can evaluate a new algorithm. An adversary can accumulate a billion honest transcripts. If their complete joint record remains independent of the credential, those computations cannot provide information about it beyond what was already known.

ENI6MA and HTTP6 seek to connect that durable privacy property to a second transformation: authority that is fresh, specific, verifiable, and constrained by human intent. The result would be a new way to think about the security of digital civilization, encompassing people, organizations, connected devices, and autonomous machines.

The future of authentication should increasingly be defined by what an adversary is mathematically capable of learning and what a participant is actually authorized to do, rather than by a prediction of how long humanity can stay ahead of its most intelligent computers.

**The fundamental opportunity is to make intelligence irrelevant to the recovery of a credential from the protected channel, and to make possession of recorded evidence insufficient to obtain unauthorized power.**

---

## Sources and further reading

1. [OpenAI and Anthropic, joint statement on recent advances in cryptography](https://openai.com/index/joint-statement-recent-advances-cryptography/), December 5, 2026.
2. [NSA, immediate transition to post-quantum cryptography](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/), December 2, 2026.
3. [Google Chrome Security Team, Keeping HTTPS Connections Safe in Chrome](https://blog.google/security/keeping-https-connections-safe-in-chrome/), December 3, 2026.
4. [BleepingComputer, Google Chrome to block ECDSA P-256 CA certs amid cryptography warnings](https://www.bleepingcomputer.com/news/security/google-chrome-to-block-ecdsa-p-256-ca-certs-amid-cryptography-warnings/), December 4, 2026.
5. [Cryptography Incident Review Group, initial assessment of Anthropic's findings on lattice cryptography](https://cirg.org/statements/1/), November 30, 2026.
6. [NIST, Post-Quantum Cryptography](https://csrc.nist.gov/Projects/post-quantum-cryptography).
7. [Claude E. Shannon, Communication Theory of Secrecy Systems](https://doi.org/10.1002/j.1538-7305.1949.tb00928.x), 1949.
8. [ENI6MA, How Rosario works](https://www.eni6ma.io/technology/rosario).
9. [HTTP6, Information-theoretic security: research and equations](https://www.http6.org/research/information-theoretic-security/).
10. [Rosario–Wang, Information-theoretic privacy: consolidated formalization](https://www.http6.org/read/docs/nist-markdown/Rosario_Wang_Consolidated_Formalization/), neutral reading edition, especially [sequential privacy](https://www.http6.org/read/docs/nist-markdown/Rosario_Wang_Consolidated_Formalization/c/13/), [knowledge and soundness](https://www.http6.org/read/docs/nist-markdown/Rosario_Wang_Consolidated_Formalization/c/15/), and [active experiments](https://www.http6.org/read/docs/nist-markdown/Rosario_Wang_Consolidated_Formalization/c/17/).
11. [HTTP6, Architecture](https://www.http6.org/architecture/) and [Rebuilding the Foundations of Digital Security](https://www.http6.org/moonshot/).
12. [HTTP6, adversarial demonstration of a copied bearer JWT](https://www.http6.org/developers/adversarial-tests/stolen-jwt/).
