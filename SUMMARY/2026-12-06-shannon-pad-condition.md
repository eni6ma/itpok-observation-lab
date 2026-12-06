# Shannon pad condition

Date: 2026-12-06

The observation-lab README and the public Shannon academy section now state the withheld-pad condition. The producer, the public log, the chi-square and Pearson bands, and the Horner profile are unchanged. Bookend turns are not implemented.

## Statement

Perfect secrecy requires a withheld key \(K\) with \(H(K)\ge H(M)\), uniform and independent of the message \(M\), and absent from the observer tape, so that \(P(M=m\mid C=c)=P(M=m)\). The one-time pad is \(C=M\oplus K\) with that withheld \(K\).

The prover may choose a bookend count. That count hides alignment. Its entropy is at most \(\log_2\) of the size of the count range. The count is not the pad.

Symbols that appear on the tape are part of \(C\). Transmission length is not \(H(K)\).

On this published profile the tape is the timestamp, three labeled offsets, three labeled witnesses, and the pass bit. Bookends are deferred. The histogram result on the labeled residues is a different mechanism from a withheld pad. Frequency and correlation on that tape do not open the commitment. They also do not, by themselves, prove \(I(M;C)=0\) for a pad that this profile does not apply.

Classical and quantum evaluation of a function of a tape independent of \(M\) leaves the posterior on \(M\) equal to the prior. That statement is scoped to this tape. It does not say the published binary, which contains the disk, is outside the observer experiment.

## Where it appears

- `README.md`, section “Withheld pad”, after the research-scope paragraph and the Shannon 1949 citation.
- `web/public/lab/index.html`, card “Withheld pad”, in section `06 / Shannon information theory`.

## Bound

The published tape on this profile is the timestamp, three labeled offsets, three labeled witnesses, and the pass bit. Bookend length is not \(H(K)\). The page does not claim that a bookend count, or the length of the transmission, establishes \(I(M;C)=0\).

## Report correction

`SUMMARY/observation-report.md` had said the unicity rule prints \(U\approx H(K)/(D_0+D_1)\) when a term leaves its band. The frequency card reports \(D_0^{\mathrm{obs}}\) and states that this sum is not the redundancy \(D\) in Shannon's approximation. The correlation card reports Pearson coefficients against \(8/\sqrt{N}\). `web/public/lab/app.js` computes the labeled comparison \(U\approx H(K)/D\) from the entropy slider and the hypothetical comparison control. A term outside its band does not set that denominator to \(D_0+D_1\).

## Wasmer

`wasmer deploy --non-interactive --publish-package` from `web/` published `soltrinox/itpok-observation-lab` version `0.1.7`. An attempt at `0.1.6` returned `The version 0.1.6 already exists for package soltrinox/itpok-observation-lab`. The live URL is [https://itpok-observation-lab.wasmer.app](https://itpok-observation-lab.wasmer.app). GET `/lab/` returned HTTP/2 200, request id `b5bc1ef3-11ee-4297-a813-7b7a349caff0`, edge `dav_RLmILtmu6add`. That response contains the withheld-pad card, including “Bookends are deferred” and “The count is not the pad”.
