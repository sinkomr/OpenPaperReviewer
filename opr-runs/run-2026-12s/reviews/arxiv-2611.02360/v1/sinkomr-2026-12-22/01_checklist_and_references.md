# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: SdH oscillation analysis (FFT, short-time FFT, LK fits), DFT Fermi surface, high-field magnetoresistance. Ad hoc items written for all three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and a location for them stated? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | backgrounds, FFT, STFT, LK |
| P-3 | Do frequencies and masses carry uncertainties, carried through? | C-UNCERTAINTY | Table I |
| P-4 | Is field/angle calibration described? | C-UNCERTAINTY | Methods |
| P-5 | Is there a comparison where the effect should be absent? | C-CONTROLS | Fig. 4 |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Lifshitz claim |
| P-7 | Is unprocessed data shown? | C-PROCESSING | Fig. 1a, 4c |
| P-8 | Do features survive reasonable processing choices? | C-PROCESSING | Fig. 4b |
| P-9 | Is evidence in proportion to the claim; is there a second independent line? | C-EVIDENCE | Lifshitz |
| P-10 | Do conclusions match results in scope? | C-EVIDENCE | abstract |
| P-11 | Same samples and values everywhere? | C-CONSISTENCY | Methods, Table I |
| P-12 | Do derived numbers recompute? | C-CONSISTENCY | masses, harmonics, windows |
| P-13 | Do figures show what the text says? | C-CONSISTENCY | Fig. 3, 4 |
| P-14 | Is the number of independent samples stated per result? | C-STATISTICS | all |
| P-15 | Does scatter fit the measurement? | C-STATISTICS | Fig. S4 |
| P-16 | Are new high-field frequencies tested against harmonics, breakdown orbits and breakdown-field dependence? | ad hoc: Shoenberg, Magnetic Oscillations in Metals (1984), unverified here; arXiv:2503.11525 | Fig. 4 |
| P-17 | Is a field-induced Lifshitz transition corroborated by an independent quantity (magnetization, Hall carrier number, mass change) or calculation? | ad hoc: Aoki et al., PRL 116, 037202 (2016); Kozlova et al., PRL 95, 086403 (2005) | Fig. 4 |
| P-18 | Is STFT window consistent with the resolution and record length, and robust? | ad hoc: unverified judgement (Fourier resolution) | Fig. 4b |
| P-19 | Is each frequency-to-orbit assignment tested by angle dependence and mass, against the density of predicted orbits? | ad hoc: Wilde et al., Nature 594, 374 (2021) | Fig. 3b, Table I |
| P-20 | Are LK mass fits shown with the field value used and without unexplained offsets? | ad hoc: Shoenberg (unverified) | Fig. S4 |

No core card dropped as a whole; blinding and randomization (C-CONTROLS 2) do not apply.

## Part B: Reference triage

Records looked up with `verify_citations.py` using identifiers found by the review (the paper prints no DOIs), or by search.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [3] Matsuda 2021 | magnetic structure, basis of calculation | p. 1-2 | matches | none found | high |
| [6] Kotegawa 2023 | AHE value, calculation | p. 1-2 | matches | none found | high |
| [8] Arai 2024 | AHC intrinsic, crystal growth | p. 1-2 | matches | none found | high |
| [9] Terada 2026 | calculation and AHC | p. 1-2 | arXiv:2601.08317 matches title and authors; journal record not found by identifier | none found | medium |
| [17] Wilde 2021 | MnSi mass enhancement | p. 2 | matches | none found | medium |
| [19] Changdar 2023 | Mn3Ge enhancement | p. 2 | matches (doi:10.1088/1361-648x/ad1303) | none found | medium |
| [21] Kozlova 2005 | heavy-fermion Lifshitz example | p. 5 | matches | none found | medium |
| [23] Aoki 2016 | Lifshitz example | p. 5 | matches | none found | medium |

Background (low), records match unless said: [1], [2], [7], [16], [18], [22], [25] match; [4] matches doi:10.3390/magnetism2020013; [15] matches doi:10.1143/JPSJ.47.531; [5], [10]-[14], [20], [24], [26]-[31] not checked.

Incomplete citations: ref. [5] gives "[URL]" for the Supplemental Material.

Relevant uncited work: none named with confidence.
