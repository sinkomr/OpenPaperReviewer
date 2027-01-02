# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: ARPES with in situ alkali dosing; DFT slab and monolayer calculations with Wannier-based topology. Ad hoc items were written for both.

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis (MDC fits, momentum conversion, symmetrization) described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | Figs. 3, 4, S7, S8 |
| P-3 | Do headline quantities carry uncertainties, with calibration stated? | C-UNCERTAINTY | gaps, Dirac fits, Y-Y shift |
| P-4 | Are there controls and nulls for the claimed effects? | C-CONTROLS | Figs. S8, S5 |
| P-5 | Is each ordinary alternative tested by a measurement? | C-CONTROLS | inversion, lattice shift, surface origin |
| P-6 | Does the evidence match the size of the claim, with independent lines? | C-EVIDENCE | structural driver, 2D TI |
| P-7 | Is each abstract and conclusion statement matched by a result? | C-EVIDENCE | pp. 1, 7 |
| P-8 | Is every processing step shown, with raw data for key results? | C-PROCESSING | Figs. 3, 4 |
| P-9 | Do values agree across text, captions, figures and supplement? | C-CONSISTENCY | gap size, angles, dispersion |
| P-10 | Do figures carry axes, scales and labels that allow checking? | C-CONSISTENCY | Figs. 3, 4, S7, S11 |
| P-11 | Do panels presented as separate measurements show different data? | C-CONSISTENCY | Figs. 3, S7-S9 (repeats are declared in captions) |
| P-12 | How many samples and dosing runs, and how was the shown one chosen? | C-STATISTICS | pp. 4, 13 |
| P-13 | Are band edges and inversion established by energy-resolved analysis (EDCs at Y, linewidths) and not only by extrapolating MDC fits? EDC and MDC analysis are described in Damascelli et al., RMP 75, 473 (2003); the requirement is the reviewer's own | ad hoc | Figs. 3, 4 |
| P-14 | Is the polarization selection rule applied with a geometry in which it holds (light and detector in the mirror plane)? Same benchmark | ad hoc | Fig. S4(a) |
| P-15 | Is surface origin separated from a quasi-two-dimensional bulk state, given that both lack k_z dispersion? Same benchmark | ad hoc | Fig. 3(i) |
| P-16 | Is the momentum scale calibrated across dosing (work-function change, alignment)? Same benchmark | ad hoc | Figs. S7, S8 |
| P-17 | Are spin-orbit coupling, Gd 4f treatment and a full gap stated for the Z2 and edge-state results? Benchmark: Soluyanov and Vanderbilt, PRB 83, 235401 (2011) | ad hoc | Figs. 4(j), S3 |

No core card was dropped. Statistical-test items of C-STATISTICS (effect thresholds) do not apply.

## Part B: Reference triage

Record checks were made by DOI with `verify_citations.py`; all records checked match, with corrections noted on [5] (doi:10.1038/ncomms12505) and [10] (doi:10.1038/s41563-021-01056-6).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [30] | basis of the distortion-gap argument; source for DFT | pp. 2-3, 6 | matches | none | high |
| [9], [10] | sole support for strain-induced transitions and their reversibility limits | p. 2 | matches | [10] correction | high |
| [17] | comparison; novelty is stated against it | pp. 2, 6-7 | matches | none | high |
| [22] | comparison with K-driven square-net switching | p. 6 | matches | none | high |
| [35] | monolayer K coverage | p. 4 | matches | none | medium |
| [27] | symmetry argument | p. 3 | matches | none | medium |
| [23], [38] | supporting examples | pp. 2, 6 | matches | none | low |

Background, low priority: [1]-[8], [11]-[16], [18]-[21], [24]-[26], [28], [29], [31]-[33], [36], [37] (records of those with DOIs match; [5] carries a correction); [39]-[48] are method references, not checked (method citations).

**Incomplete citations.** [34] is "Supplementary Material at [link]": the link is a placeholder.

**Relevant work not cited.** None added.
