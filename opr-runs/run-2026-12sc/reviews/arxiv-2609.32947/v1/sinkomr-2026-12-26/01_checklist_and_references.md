# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply; C-CONSISTENCY 4 and C-CONTROLS 2 are kept):

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and their location available? | C-AVAILABILITY | p. 4 |
| P-2 | Is analysis described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | p. 2, 6 |
| P-3 | Uncertainties stated, explained and carried into Tc and α? | C-UNCERTAINTY | Figs. 2, 3, S2 |
| P-4 | Is thermometry/field calibration described for both setups? | C-UNCERTAINTY | p. 6, 8 |
| P-5 | Is there a control where the effect should be absent? | C-CONTROLS | samples |
| P-6 | Are alternatives excluded by measurement? | C-CONTROLS | p. 3 |
| P-7 | Were analysis choices protected against expectation? | C-CONTROLS | fits |
| P-8 | Robust to fit range and frequency selection? | C-PROCESSING | Fig. S4 |
| P-9 | Is evidence in proportion to tier-3 claims? | C-EVIDENCE | abstract |
| P-10 | Independent lines of evidence? | C-EVIDENCE | Figs. 2, 3 |
| P-11 | Conclusions no stronger than results? | C-EVIDENCE | p. 4 |
| P-12 | Values beyond established limits? | C-EVIDENCE | model inputs |
| P-13 | Same samples and values everywhere? | C-CONSISTENCY | all |
| P-14 | Do derived numbers recompute? | C-CONSISTENCY | p. 4, 8, 11 |
| P-15 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3, S6 |
| P-16 | Do separate panels show separate data? | C-CONSISTENCY | all |
| P-17 | Number of independent samples/runs? | C-STATISTICS | all |
| P-18 | Effect sizes judged against uncertainties? | C-STATISTICS | Fig. 3 |
| P-19 | Exclusions and choices disclosed? | C-STATISTICS | fits |
| P-20 | Does scatter fit the stated errors? | C-STATISTICS | Fig. 3 |

Ad hoc items. Techniques: broadband FMR damping, magnetotransport of vortex states, fluctuation/vortex theory.

| Item | Question | Source and benchmark |
|---|---|---|
| P-21 | Is damping separated from field-dependent inhomogeneous broadening in the superconducting state? | ad hoc; Jeon et al., arXiv:1810.08443 (C-010) |
| P-22 | Are Meissner/trapped-flux field effects on Py quantified? | ad hoc; C-010 |
| P-23 | Is the vortex state established at the fields and temperatures of the FMR measurement? | ad hoc; judgement, no verified benchmark |
| P-24 | Is the proposed force compatible with the spin polarization and film geometry? | ad hoc; Adachi et al., arXiv:2402.12758 (C-012) |
| P-25 | Is a proximity/triplet or coherence-peak origin tested for this stack? | ad hoc; Jeon et al. 2018 (C-002), Inoue et al. (C-004) |

## Part B: Reference triage

Records checked with Crossref-derived DOIs and `verify_citations.py`: 16 match; no notices reported. Ref. 18 was located on arXiv by title and author (arXiv:2012.03471).

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 5, 10 | support for "reduction below Tc" | p. 1, 3 | matches | medium |
| 6 | support for "reduction below Tc"; freeze-out | p. 1, 3 | matches | high |
| 8 | support for reduction; coherence effects | p. 1, 3 | matches | high |
| 11, 12, 13, 14 | what coherence/bound-state theory predicts | p. 1, 3 | matches | high (11, 13), medium |
| 18, 19 | theoretical basis of mechanism and model | p. 1, 3, 4, 11 | 19 matches; 18 located | high |
| 23 | Meissner/flux origin of H_an | p. 2, 7 | matches | high |
| 25, 26 | vortex-glass temperature scale | p. 4 | matches | medium |
| 27 | impurity-scattering enhancement | p. 3 | matches | medium |
| 30, 31 | vortex-spin coupling experiments | p. 4 | matches | high |
| 20 | vortex-liquid spin transport theory | p. 1 | matches | low |

Background, low priority, records not checked (no identifier looked up): 1-4, 7, 9, 15-17, 21, 22, 24, 28, 29, 32-36.

Incomplete citations: Ref. [21] "at link" has no link; the data availability sentence has no location.

Relevant work not cited: none beyond what is cited. Ref. 6 is cited, but its central result (enhancement below Tc with Pt spin sinks) is not discussed as an alternative.
