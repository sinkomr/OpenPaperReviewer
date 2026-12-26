# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: (1) time-of-flight absorption imaging with atom counting and noise subtraction; (2) number-difference squeezing analysis; (3) Kapitza–Dirac calibration; (4) photon counting on the cavity output; (5) parametric-amplification modelling. Ad hoc items were written for 1, 2, 4 and 5.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | Data statement |
| P-2 | Do headline quantities carry uncertainties including calibration and noise-model terms? | C-UNCERTAINTY | Figs. 3, 4 |
| P-3 | Is there a comparison in which the claimed correlation should be absent? | C-CONTROLS | ΔN_H, seeded runs |
| P-4 | Are background removal and noise subtraction described and is the result robust to them? | C-PROCESSING | Sec. II A |
| P-5 | Does evidence match the size of each claim? | C-EVIDENCE | abstract, conclusion |
| P-6 | Do numbers agree between abstract, text, figures and Methods, and can they be recomputed? | C-CONSISTENCY | all |
| P-7 | Are shots per bin, exclusions and best-value selection disclosed? | C-STATISTICS | Figs. 3f, 4g |
| P-8 | Is squeezing shown with and without detection-noise subtraction, with the atom scale calibrated independently? (benchmark: sub-shot-noise analyses in doi:10.1103/PhysRevLett.105.190402, doi:10.1038/nphys1992) | ad hoc | Fig. 3, M1 |
| P-9 | Is the shot-noise reference checked against a channel with uncorrelated partition noise? (same benchmarks) | ad hoc | Fig. 3c,e |
| P-10 | Are vacuum-seeded statistics shown for the pair modes (thermal), since seeds change them strongly? (benchmark: doi:10.1103/PhysRevLett.104.195303, doi:10.1103/PhysRevA.103.L031302) | ad hoc | Fig. 4d–g |
| P-11 | Is the quoted dynamical regime consistent with the model's own dimensionless parameters (growth rate times pulse length, Raman–Nath condition)? (benchmark: doi:10.1364/OE.17.019173) | ad hoc | pp. 2, 4 |
| P-12 | Is the intracavity field characterised by a measurement able to see a coherent amplitude? (unverified judgement) | ad hoc | p. 4, Fig. M3 |

No core card was dropped. Within C-CONTROLS, randomisation and blinding are not customary for this kind of experiment and are not counted against the paper.

## Part B: Reference triage

Record checks were run with `verify_citations.py` on 22 references with DOIs; all 22 match. Ref. [40] shows a "correction" flag whose DOI is the article's own; a web search on 2026-12-26 found no erratum.

| Ref. | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [35] Finger 2024 | prior experiment in the same geometry; thermal statistics; detuning comparison | pp. 2, 10 | matches | none | high |
| [40] Kim & Heller 2022 | comparison: classically fluctuating grating | p. 4 | matches | correction flag, not found | high |
| [34] Baumann 2010 | self-organization | p. 2 | matches | none | medium |
| [43] Klempt 2010 | vacuum-triggered amplification | p. 5 | matches | none | medium |
| [42] Evrard 2021 | coherent seeding restores mean field | p. 4 | matches | none | medium |
| [37] Gadway 2009 | Kapitza–Dirac calibration, recoil limit | pp. 2, 12 | matches | none | medium |
| [22] Jaskula 2010, [23] Bücker 2011 | detection of correlations by sub-shot-noise fluctuations | p. 1 | matches | none | medium |

Background, low priority, records match: [14], [20], [25], [26], [32], [33], [36], [38], [39], [41], [45], [51], [57], [58]. Background, not checked (no identifier looked up): [1]–[13], [15]–[19], [21], [24], [27]–[31], [44], [46]–[50], [52]–[56].

**Incomplete citations:** none seen.

**Uncited work a reader would expect:** C. Greve et al., "Entanglement-enhanced matter-wave interferometry in a high-finesse cavity", Nature 610, 472 (2022), arXiv:2110.14027: earlier cavity-mediated squeezing between atomic momentum states, relevant to the closing statement about squeezed matter waves for interferometry.
