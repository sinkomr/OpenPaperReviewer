# Checklist and reference triage

## Part A: Checklist

Techniques: VSM magnetometry with sample rotation (M(α), M(H), remanence); Hall measurement on a flake; powder XRD. Ad hoc items are written for magnetometry of milligram crystals and for Hall measurements.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data and the analysis available? | C-AVAILABILITY | all |
| P-2 | Do measured values carry uncertainties and calibration? | C-UNCERTAINTY | Figs. 2–5 |
| P-3 | Is there an empty-holder or reference measurement showing the effect absent? | C-CONTROLS | Sec. II |
| P-4 | Are ordinary alternatives to each interpretation tested by measurement? | C-CONTROLS | Sec. IV |
| P-5 | Are processing steps (background, offset, antisymmetrization) described? | C-PROCESSING | Figs. 2–5 |
| P-6 | Does evidence for the tier-3 claims exclude ordinary explanations? | C-EVIDENCE | Sec. IV, V |
| P-7 | Are samples, mounts and conditions the same everywhere, and do separately labelled panels show separate data? | C-CONSISTENCY | Figs. 2–5 |
| P-8 | Do text statements match what the figures show? | C-CONSISTENCY | Secs. III–V |
| P-9 | How many independent samples, and can two support a scaling with size? | C-STATISTICS | Sec. III, IV |
| P-10 | Is the signal from holder and grease measured in absolute units and small against the sample signal, with the same mounting? (Benchmark: the group's own holder reading, arXiv:2403.15348, Sec. II.) | ad hoc | Sec. II |
| P-11 | Are instrumental offsets and remanent field checked (a zero-field signal that does not rotate with the sample)? (Benchmark: unverified judgement from rotation geometry.) | ad hoc | Figs. 3c, 4, 5d |
| P-12 | Is the absolute susceptibility compared with published single-crystal CrSb values? (Benchmark: Urata et al., arXiv:2403.19233.) | ad hoc | Figs. 2–5 |
| P-13 | Is the measured anisotropy consistent with crystal and magnetic symmetry, with the crystal orientation known? (Benchmark: Urata et al., arXiv:2403.19233.) | ad hoc | Sec. III |
| P-14 | Is the Hall signal antisymmetrized, with geometry, field direction and reversal checks given? (Benchmark: Urata et al., arXiv:2403.19233.) | ad hoc | Fig. 2c |

No core card was dropped.

## Part B: Reference triage

Record checks with an identifier were run through verify_citations.py; others were checked when a copy was opened.

| Ref | Role | Cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 37 | sole support for holder control and for surface-state hysteresis | pp. 2, 3, 5 | matches (10.1134/S0021364024600605) | none found | high |
| 40, 41, 42 | theoretical basis for the diamagnetic surface response | p. 5 | 42 matches (arXiv:2512.04798); 40, 41 opened on arXiv | none found | high |
| 34 | topological surface states on CrSb | pp. 1, 5 | opened on arXiv (2405.14777) | none found | high |
| 35 | topological surface states on CrSb | pp. 1, 5 | opened on arXiv (2407.13497) | none found | medium |
| 20, 21 | behaviour of MnTe (comparison) | pp. 1, 3, 5 | match (10.1134/S0021364024602926; 10.1103/br1r-bjzk) | none found | medium |
| 26, 27 | altermagnetic splitting in CrSb | p. 1 | 27 matches (10.1038/s41467-024-46476-5); 26 opened on arXiv (2405.12575) | none found | medium |
| 28, 29 | crystal and magnetic structure | p. 1 | not checked | not checked | medium |
| 36 | positive magnetization in ferromagnets | pp. 3, 5 | matches (10.1016/j.jmmm.2023.170668) | none found | low |
| 23, 38, 39 | symmetry of AHE; weak ferromagnetism | pp. 3, 4 | not checked | not checked | low |

Background, low priority: refs 1–19, 22, 24, 25, 30–33. Those with identifiers (3–9, 17–19, 22) match; for 18 and 42 the lookup reported only a year difference because the year was not in the text submitted. The others are not checked.

Incomplete citations: none in the text. Ref. 10–16 and others carry no identifiers.

Relevant work not cited: published single-crystal CrSb magnetization (Urata et al., arXiv:2403.19233, which reports linear M(H), χ larger for H⊥c, and a magnetic point group incompatible with ferromagnetism). A reader would expect it because it is a direct benchmark for the present data.
