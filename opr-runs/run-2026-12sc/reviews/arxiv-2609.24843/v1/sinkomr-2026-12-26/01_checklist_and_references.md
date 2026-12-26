# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: He-lamp ARPES, laser/CD-ARPES, transport/Hall, DFT/eDMFT. Ad hoc items written for ARPES, CD-ARPES, transport and topology calculations. No user concerns.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available where stated? | C-AVAILABILITY | Data statement |
| P-2 | Is the fitting/analysis described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | Figs. 2, 3 |
| P-3 | Do headline quantities carry uncertainties with a stated origin? | C-UNCERTAINTY | 2 meV, kF, 0.24 e/Fe |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY | masses, Luttinger count |
| P-5 | Is instrument calibration (EF, resolution) described? | C-UNCERTAINTY | ARPES |
| P-6 | Is there a control where the claimed effect is absent (as-grown laser ARPES)? | C-CONTROLS | TSS |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS | S1, Lifshitz, CD |
| P-8 | Are processed features visible in unprocessed data and robust? | C-PROCESSING | B1, M3/4 |
| P-9 | Does evidence match the size of tier-3 claims? | C-EVIDENCE | topology, platform |
| P-10 | Do conclusions match results in scope? | C-EVIDENCE | Abstract, Discussion |
| P-11 | Is there a second independent line for each headline claim? | C-EVIDENCE | all |
| P-12 | Same samples and values everywhere? | C-CONSISTENCY | Figs. 1-3, text |
| P-13 | Can derived numbers be recomputed? | C-CONSISTENCY | 0.24 e/Fe, masses |
| P-14 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1-4 |
| P-15 | Is the number of independent films stated? | C-STATISTICS | ARPES, transport |
| P-16 | Is scatter consistent with stated error bars, and data selection disclosed? | C-STATISTICS | Figs. 2d, 3e |
| P-17 | Is the Fermi surface checked against the Luttinger theorem for each composition, with kz considered? | ad hoc (ARPES); benchmark Luttinger counting as used by the paper [40,41] (unverified judgement) | Figs. 2, 3 |
| P-18 | Are surface states identified by photon-energy (kz) independence? | ad hoc (ARPES); unverified judgement | Fig. 4 |
| P-19 | Is circular dichroism shown to reflect OAM rather than geometry/final state? | ad hoc (CD-ARPES); benchmark Sidilkover et al. [52] | Fig. 4h |
| P-20 | Is multiband Hall data analysed with a multiband model? | ad hoc (transport); benchmark Watson et al. [44] | Fig. 3f |
| P-21 | Is topology tested with correlations and against observed renormalisation? | ad hoc (topology); benchmark Kim et al. [23], [47] | Fig. 4 |
| P-22 | Are transport and ARPES specimens shown to be equivalent? | ad hoc (transport); unverified judgement | cycles |

No core-card items dropped (animal/clinical elements such as blinding are folded into P-16).

## Part B: Reference triage

Record checks were run with verify_citations.py on the DOIs/arXiv ids below (all match unless said).

| Ref | Role; where | Record / notices | Priority |
|---|---|---|---|
| 1 Yan et al., Nature (2026) | sole support: Te annealing gives stoichiometric superconducting FeTe | matches | high |
| 34 Xu et al., ACS Nano (2026) | cited for annealing-induced superconductivity | matches | high |
| 23 Kim et al., PRL (2026) | TSS in FeTeSe family | matches | high |
| 47 Kim et al., PRL (2024) | xy− band label; correlation and topology | matches | high |
| 39 Huang et al., Commun. Phys. (2022) | orbital-selective Mott comparison | matches | high |
| 22 Lin et al., Nat. Commun. (2025) | TSS in FTS; eDMFT setup | matches | medium |
| 44 Watson et al., PRL (2015); 45 Yoshikawa et al., PRB (2019) | hole vs electron scattering in FeSe | matches | medium |
| 29 Xia et al., PRL (2009) | compensated FS in Fe1+xTe | matches | medium |
| 31 Liu et al.; 32 Kim et al. (2023); 30, 33 | prior ARPES of FeTe | match; ref 32 has an Author Correction (doi:10.1038/s41467-024-46779-7) | medium |
| 52 Sidilkover et al. (2025) | CD from local OAM | matches (doi:10.1103/g9d4-qls9) | high |
| 58 Li et al., arXiv:2609.08116; 60 Hua et al., arXiv:2608.23467 | d-wave pairing | match | medium |
| 37, 38, 36 | incipient-band pairing theory | match | medium |

Background, low priority (records match where checked: 2, 3, 4, 20, 21, 42, 43, 46, 56; others not checked, no identifier given in the paper): 2-19, 20, 21, 24-28, 40-43, 46, 48-51, 53-57, 59, 61-85. No record mismatch or retraction found among those checked.

- Incomplete or placeholder citations: none seen. Ref. 77 (Haule, eDMFT) has no venue.
- Uncited relevant work: none identified beyond what is cited; the relevant prior ARPES on Te-annealed FeTe (ref. 34) is cited but not for its ARPES results.
