# Outreach Letter: Darknet Diaries

- **Classification:** Cluster 8 — Mathematics, Executive Daily Briefings, Privacy & Narrative Security
- **To:** Jack Rhysider (`darknetdiaries.com`)
- **Subject:** `Story Preview & Open Cryptanalysis Challenge: Inside Breaking Our Own Unicity Protocol Before the World Could`
- **Campaign Timing Note:** Hold formal episode booking until independent third-party cryptanalysis, bug-bounty engagement, or NIST/IEEE peer-review milestones yield a full narrative arc; keep this ready as an early hook or post-audit pitch.
- **Core Anchors:** Live Proof (`https://itpok-observation-lab.wasmer.app/ieee-nist/` · `https://proof.eni6ma.net/ieee-nist/performance.html`) · Repo & Kit (`https://github.com/eni6ma/itpok-observation-lab`) · Journal Paper ([Zenodo `10.5281/zenodo.24950834`](https://doi.org/10.5281/zenodo.24950834)) · Part I ([Zenodo `10.5281/zenodo.24906268`](https://doi.org/10.5281/zenodo.24906268))
- **Tailored Attachments:** `tests/test_controls.py` regression story + `itpok-verification-kit.zip` + live browser demo

---

Hi Jack,

We are huge admirers of **Darknet Diaries**—nobody captures the real human tension, high-stakes brinksmanship, and hidden technical turning points inside cybersecurity quite like you do. Your listeners understand that cryptography history is usually written years after the fact, when attackers quietly crack an assumption the world trusted—harvesting encrypted traffic today for AI models or quantum machines tomorrow. What makes this story resonate deeply with your audience is not only what happens globally if pairwise authentication refuses to play computational guessing games ($U \to \infty$), but what happened inside our own lab when we tried ruthlessly to break our own creation before the world could.

Our newly archived work (**Zenodo DOI:** `10.5281/zenodo.24950834` | **Part I:** `10.5281/zenodo.24906268`) introduces **`ITPOK-POISSON-ETP-HORNER-V1`**, pairwise zero-information authentication running at **`22.73 µs`** native (`91,580` CPU cycles) and **`30.68 µs`** in a `234 KB` browser WebAssembly lab—`14.63x` faster than RSA-2048. While building our open test harness (`tests/test_controls.py`) to challenge outside cryptanalysts to break us, our own controls caught a real, hidden `limb[0]` mathematical correlation (`-0.34`) lurking inside our polynomial shift—so we documented the failure transparently, fixed it down to `0.007364` noise floor (`GRADE PASS`), and published the entire verification kit for the world to attack next.

Anyone can test the proof live in 30 seconds or download `itpok-verification-kit.zip` right now. As independent cryptanalysts and standards bodies put it through the wringer over the coming months, we would be honored to stay in touch for a future **Darknet Diaries** interview sharing how we built it, its global implications, and the real-world consequences for your listeners and an entire security industry if computational assumptions stop being the default.

- Try the Live Proof: https://itpok-observation-lab.wasmer.app/ieee-nist/ · https://proof.eni6ma.net/ieee-nist/performance.html  
- Download Kit & Regression Story: https://github.com/eni6ma/itpok-observation-lab

Best regards,  
Frank Dylan Rosario & Lin Grant Wang  
ENI6MA / Rosario Cybernetics · `[Sender Contact / Scheduling Link]`
