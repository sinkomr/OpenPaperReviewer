# Checklist and reference triage

## Part A: Checklist

Techniques that carry the headline: matter-wave magnification with absorption imaging; lattice reconstruction and site-occupation fitting; TOF condensate-fraction measurement; mean-field simulation. Ad hoc items written for the first three and the fourth.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available or fully described? | C-AVAILABILITY | whole paper |
| P-2 | Does each headline quantity carry an uncertainty and say how it was obtained? | C-UNCERTAINTY | Figs. 3, 4 |
| P-3 | Are calibrations (trap frequency, magnification, PSF) described? | C-UNCERTAINTY | SM 4, 6 |
| P-4 | Is there a comparison where the claimed freezing should be absent? | C-CONTROLS | Figs. 3, 4 |
| P-5 | Are ordinary alternatives (heating, atom loss, slow dynamics, analysis floor) tested by measurement? | C-CONTROLS | Sec. results |
| P-6 | Is every processing step described and do results survive reasonable changes? | C-PROCESSING | SM 3, 6 |
| P-7 | Does each conclusion match a result, no stronger? | C-EVIDENCE | abstract, conclusion |
| P-8 | Do independent measurements support each headline claim? | C-EVIDENCE | Figs. 3, 4, S6 |
| P-9 | Do text, figures and captions agree in values? | C-CONSISTENCY | whole paper |
| P-10 | Can derived numbers be recomputed? | C-CONSISTENCY | SM |
| P-11 | Is the number of independent repeats stated, and are error bars defined? | C-STATISTICS | Figs. 3, 4 |
| P-12 | Are the magnifier's focusing condition, distortion and resolution characterised? (benchmark: Asteria et al. 2021, [30]) | ad hoc | SM 4, 6 |
| P-13 | Is localization separated from non-adiabatic loading, for example by loading-duration or reversal tests? (benchmark: Yu et al. 2024, [6]) | ad hoc | loading, Fig. 4 |
| P-14 | Is the site-resolved pipeline validated on data of known answer? (benchmark: none verified; reviewer judgement) | ad hoc | SM 6 |
| P-15 | Do simulation inputs match the experiment, and are fitted inputs declared? (benchmark: none; reviewer judgement) | ad hoc | SM 8 |

No core card was dropped. No user concerns (standard review).

## Part B: Reference triage

Record check by `verify_citations.py` on 62 references with identifiers: all matched except [54] (thesis DOI 10.17863/CAM.124083 not found in the registry used) and [60], [61] (year field not given in the check input; titles and identifiers resolve). Notice: [32] carries a correction (background reference). [42] (Beenker 1982) has no identifier: not checked.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [6] Yu et al., Nature 633, 338 | prior SF-BG work; BG at edge; non-adiabaticity | intro, p. 2, p. 5 | matches | high |
| [5] Sbroscia et al., PRL 125, 200604 | critical depth 1.78(2) Er | p. 2 | matches | high |
| [40] Gottlob and Schneider, PRB 107, 144202 | Hubbard model, configuration space, scalings | pp. 2, 5, SM | matches | high |
| [24], [25], [26] | no rare regions in quasiperiodic systems | outlook | match | medium |
| [30] Asteria et al. | magnifier method | pp. 1, 3, SM | matches | medium |
| [41] Song et al. | dephasing; Hubbard model; entropy transport | pp. 2, 3, S6 | matches | medium |
| [16], [17] | interaction shift of transition | p. 2 | match | medium |

Background (low): [1-4], [7-15], [18-23], [27-29], [31-39], [43-53], [55-59], [62-64]; [32] has a correction notice; [54] record not found.

Incomplete citations: none seen.

Relevant work not cited: J. Hur et al., "Stability of many-body localization in two dimensions", arXiv:2508.20699: a site-resolved microscope study of 2D quasiperiodic and random disorder, bearing directly on the MBL outlook.
