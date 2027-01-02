# 01 Checklist and reference triage

## Part A: checklist

Techniques: laser ARPES with EDC fitting (ad hoc items written), spin-resolved ARPES (ad hoc), synchrotron photon-energy ARPES, DFT surface Green-function calculations (ad hoc), neutron diffraction (core cards only), polarised microscopy (core only). No core card dropped.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, code and supplementary material available? | C-AVAILABILITY | whole paper |
| P-2 | Does each headline quantity carry an uncertainty that includes model and sample-to-sample terms? | C-UNCERTAINTY | 17 ± 2 meV, 12 meV, ΔHyb |
| P-3 | Is energy, momentum and temperature calibration described? | C-UNCERTAINTY | Methods |
| P-4 | Is there a control where the gap should be absent, shown to be gapless? | C-CONTROLS | PM phase, aged surface |
| P-5 | Are ordinary alternatives for the gap tested by measurement? | C-CONTROLS | Figs. 3, 5 |
| P-6 | Are fits, curvature plots and backgrounds described and robust? | C-PROCESSING | Figs. 3b,e, S9, S11 |
| P-7 | Is the strength of evidence proportionate to tier-3 claims? | C-EVIDENCE | abstract, Discussion |
| P-8 | Do conclusions match specific results? | C-EVIDENCE | abstract, Discussion |
| P-9 | Do values, times and labels agree across text, figures and SI? | C-CONSISTENCY | whole paper |
| P-10 | Is the number of independent cleaves stated, with data, per result? | C-STATISTICS | Supp. Note 11, Methods |
| P-11 | Is the gap extraction tested against line shape, background, width constraint and momentum cut? | ad hoc; benchmark Sobota et al., Rev. Mod. Phys. 93, 025006 (2021) | Fig. S9 |
| P-12 | Is a claimed magnetic Dirac gap tracked through TN, since gaps can have non-magnetic origins? | ad hoc; benchmark Sánchez-Barriga et al., Nat. Commun. 7, 10559 (2016) | abstract, Fig. 5 |
| P-13 | Are final-state and matrix-element spin effects addressed in spin-ARPES? | ad hoc; benchmark Jozwiak et al., Phys. Rev. B 84, 165113 (2011) | Figs. 3g,h, S11 |
| P-14 | Is the resolution of the spin measurement adequate for the features claimed? | ad hoc; unverified judgement (arithmetic on the paper's stated resolutions) | Methods p. 12 |
| P-15 | Is the DFT gap tested against U and other choices, and compared in energy position as well as size? | ad hoc; unverified judgement | Methods, Fig. S10 |

## Part B: references

Records checked with `verify_citations.py`.

| Ref | Role | Where cited | Record | Notice | Priority |
|---|---|---|---|---|---|
| 30 Honma 2023 | source of the 125 and 80 meV values and the prior AFM-TI identification | pp. 2-3, 7-9, SI Note 7 | matches | none found | high |
| 46 Yamamoto 2025 | prior laser spin-ARPES on NdBi | p. 5 | matches | none found | high |
| 44 Schrunk 2022 | prior NdBi surface states and temperature dependence | p. 5 | matches | correction (doi:10.1038/s41586-022-04705-1) | medium |
| 45 Wang 2023 | basis of U, J; prior NdBi calculation | pp. 5, 12 | matches | none found | medium |
| 13 Deng 2020 | < 3 meV and ∼1.4 K | p. 11 | matches | none found | medium |
| 20 Rienks 2019 | "> 50 meV" gap of early studies | p. 2 | matches | none found | medium |
| 22 Hao 2019 | gapless MnBi2Te4 | pp. 2, 7 | matches | none found | medium |
| 31 Honma 2024 | second source for 125 meV | pp. 7, 11 | matches | none found | low |

Other references checked and matching, background or low priority: 9, 10, 21, 23, 24, 25, 36, 43, 47, 55. Reference 61 (lattice constant) has no DOI: not checked. The remaining references are background and were not checked.

Reference 44 carries a correction; no claim of this review rests on the corrected content, which was not examined.

Incomplete or placeholder citations: none found. Relevant uncited work: none named.
