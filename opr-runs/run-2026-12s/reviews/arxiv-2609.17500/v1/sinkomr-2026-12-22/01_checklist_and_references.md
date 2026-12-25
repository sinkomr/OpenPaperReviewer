# Checklist and reference triage

## Part A: Checklist
Techniques with ad hoc items: circular-dichroism Tr-ARPES (double-helicity), Floquet modelling.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Data available with an identifier? | C-AVAILABILITY | p. 5, [43] |
| P-2 | Analysis code or enough detail to redo? | C-AVAILABILITY | methods, SM |
| P-3 | Uncertainties on headline quantities, and carried through? | C-UNCERTAINTY | Figs. 3E, 4D-F |
| P-4 | Fluence, field, time zero calibrated and described? | C-UNCERTAINTY | p. 5, SM III |
| P-5 | A control where D should vanish, shown to vanish? | C-CONTROLS | Fig. S1; negative delay |
| P-6 | Alternatives for D tested by measurement? | C-CONTROLS | Figs. 2-4 |
| P-7 | Every processing step described; raw data shown? | C-PROCESSING | symmetrization, curvature, subtraction |
| P-8 | Features robust to processing choices? | C-PROCESSING | ROI boxes, peak fits |
| P-9 | Evidence in proportion to tier-3 claims; independent lines? | C-EVIDENCE | Berry-curvature claim |
| P-10 | Conclusions no stronger than results? | C-EVIDENCE | abstract |
| P-11 | Same samples and values everywhere? | C-CONSISTENCY | all |
| P-12 | Quoted numbers recompute from inputs? | C-CONSISTENCY | fields, gaps, photon energy |
| P-13 | Figures show what the text says? | C-CONSISTENCY | Figs. 2-4 |
| P-14 | Separate measurements show separate data? | C-CONSISTENCY | Figs. 2, 4, S1 |
| P-15 | Number of independent measurements stated; scatter plausible? | C-STATISTICS | all |
| P-16 | Analysis choices (boxes, fit model) disclosed and fixed? | C-STATISTICS | Figs. 3E, 4C-E |
| P-17 | Is the CD-ARPES to orbital-momentum link checked against photon-energy and final-state dependence? Benchmark: Scholz et al., PRL 110, 216801 (2013); Sidilkover et al., PRR 7, 033027 (2025) | ad hoc (CD-ARPES) | SM I |
| P-18 | Are Floquet-Volkov interference terms in D addressed? Benchmark: Mahmood et al. 2016 | ad hoc (CD-ARPES) | SM I |
| P-19 | Is the calculation run with stated, reproducible parameters, and compared quantitatively with data? Benchmark: unverified judgement | ad hoc (Floquet) | Fig. 3 |
| P-20 | Are measured gaps compared with the gap predicted for the field? Benchmark: Wang et al. 2013 | ad hoc (Floquet) | Fig. 4D |

No core card dropped.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 12 Wang 2013 | prior Floquet gaps; refractive index | p. 1, 3, SM III | matches | none seen | high |
| 15 Schüler 2020 (PRX) | basis of CD method, Berry relation, dephasing | p. 1-5 | matches | none seen | high |
| 29 Schüler 2020 (Sci. Adv.) | theoretical basis of OAM-Berry relation | p. 1, 3, SM | matches | none seen | high |
| 37 Sidilkover 2025 | extrinsic CD contributions | p. 3 | DOI not resolved by the lookup (the paper prints none; arXiv 2503.10388 found) | none seen | high |
| 30 Fragkos 2025 | CD on Floquet states | p. 1, 3 | matches | none seen | medium |
| 18 Mahmood 2016 | Floquet-Volkov | p. 1, 3, SM | matches | none seen | medium |
| 21 Merboldt 2025 | Volkov and replicas, dephasing | p. 1, 5, SM | matches | none seen | medium |
| 45 Martinez 2017 | refractive index | SM III | matches | none seen | medium |

Background, low priority: [1] is the supplement itself; records looked up and matching: 10, 13, 16, 17, 19, 31, 36, 38, 40; all other entries print no identifier and were not checked (2-9, 11, 14, 20, 22-28, 32-35, 39, 41-44).

Incomplete citations: [43] has no DOI or URL.

Relevant work not cited: Scholz et al., Phys. Rev. Lett. 110, 216801 (2013), which reports photon-energy sign reversals of CD-ARPES on a topological insulator surface state and bears directly on reading dichroism as orbital texture.
