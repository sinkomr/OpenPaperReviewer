# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven applied; none dropped). Techniques: (i) dc pulsed V(J) critical-current nonreciprocity (ad hoc items written), (ii) magnetotransport to locate phase boundaries (ad hoc items written), (iii) phenomenological GL modelling (ad hoc items written). Symmetry analysis: covered by C-EVIDENCE and C-CONSISTENCY.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind the figures available? | C-AVAILABILITY | Data availability |
| P-2 | Is analysis/model code available or described enough? | C-AVAILABILITY | App. A, B |
| P-3 | Is an uncertainty given for Jc, η and boundaries? | C-UNCERTAINTY | Figs. 1, 3 |
| P-4 | Are uncertainties carried into η? | C-UNCERTAINTY | Fig. 1(e) |
| P-5 | Is thermometry/field calibration described? | C-UNCERTAINTY | App. A |
| P-6 | Is there a comparison where the effect should be absent, and is it absent? | C-CONTROLS | Figs. 2, 6 |
| P-7 | Were ordering/repeat protections used against history effects? | C-CONTROLS | App. A |
| P-8 | Is each ordinary alternative tested by measurement? | C-CONTROLS | §IV |
| P-9 | Is the Jc extraction described? | C-PROCESSING | Figs. 1, 3 |
| P-10 | Are unprocessed V(J) shown? | C-PROCESSING | Figs. 1–3 |
| P-11 | Does η survive reasonable changes of criterion? | C-PROCESSING | Fig. 1(e) |
| P-12 | Is evidence strong enough for the tier-3 claims? | C-EVIDENCE | abstract |
| P-13 | Is there an independent second line of evidence? | C-EVIDENCE | whole |
| P-14 | Do conclusions match results? | C-EVIDENCE | abstract, §V |
| P-15 | Do values exceed established limits or prior results, and is this said? | C-EVIDENCE | §II |
| P-16 | Same samples and values everywhere? | C-CONSISTENCY | whole |
| P-17 | Can quoted numbers be recomputed? | C-CONSISTENCY | Fig. 1(e), model |
| P-18 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–7 |
| P-19 | Are separate measurements separate data? | C-CONSISTENCY | figures |
| P-20 | How many samples, sweeps, cooldowns? | C-STATISTICS | App. A |
| P-21 | Effect sizes with uncertainties? | C-STATISTICS | Fig. 1(e) |
| P-22 | Are data selection choices disclosed? | C-STATISTICS | figures |
| P-23 | Does scatter fit the noise? | C-STATISTICS | Figs. 1–3 |
| P-24 | Are extrinsic vortex diode sources (edge/surface barriers, geometry, self-field) tested, e.g. by changing geometry or contacts? | ad hoc; benchmark Hou et al., PRL 131, 027001 [C-007] | §IV |
| P-25 | Is nonreciprocity checked against both field signs and both current signs? | ad hoc; benchmark C-007 | Fig. 3 |
| P-26 | Is a metamagnetic field Hm located by its defining signature (magnetization jump or main resistivity step), in the same sample? | ad hoc; benchmarks Miyake et al. [C-001], Knebel et al. [C-002] | Fig. 2 |
| P-27 | Is the claimed overlap of SC with the polarized state compared with prior reports that SC ends at Hm for H∥b? | ad hoc; benchmarks C-002, Ran et al. [C-003] | §II |
| P-28 | Are model parameters fixed by independent data, and is the sensitivity of the key result to them shown? | ad hoc; unverified judgement | App. B |

## Part B: Reference triage

Records of all 98 entries with a link were checked in one run of `verify_citations.py` on reference strings cut at 260 characters; the year and title "mismatches" it raised all trace to the cut (the records agree on authors and title). Ref. 2 has no link (not checked); ref. 96 (PyMeasure, Zenodo) was not found in the registry. Ref. 49 carries a publisher correction (doi:10.1088/1361-6633/adb04d); no claim here turns on the corrected item as far as seen. No retraction was reported.

| Ref. | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 49 | basis for SC1/SC2 and field-angle behaviour | §II, App. A | matches | correction | high |
| 51 | source of Hm and magnetization jump | §II | matches | none | high |
| 55 | basis of phase diagram and GL model [55] | Figs. 1, 5; §III | matches | none | high |
| 97 | angle dependence of Hm | App. A | matches | none | high |
| 38 | extrinsic thin-film vortex diode | §I, §IV | matches | none | high |
| 35 | extrinsic vortex diode | §I, §IV | matches | none | medium |
| 54 | magnetization jump (co-cited) | §II | matches | none | medium |
| 34, 39 | bulk geometry vortex diode | §I, §IV | matches | none | medium |
| 83 | SDE in organic superconductors | §V | matches | none | medium |
| 84, 85 | SDE in Ru–Sr2RuO4 | §V | matches | none | low |
| 16, 17, 40–43 | other nonuniform-SC signatures in UTe2 | §I | matches | none | low |

Background, low priority (records match or differ only by the string cut): 1–15, 18–33, 36, 37, 44–48, 50, 52, 53, 56–82, 86–95, 96 (not found), 98.

**Incomplete or placeholder citations:** none found.

**Relevant work not cited:** G. Knebel et al., J. Phys. Soc. Jpn. 88, 063707 (2019) [C-002]: reports for H∥b that superconductivity disappears abruptly at Hm ≈ 35 T and shows ρ(H) steps used to define Hm; a reader would expect the coexistence claim to be set against it.
