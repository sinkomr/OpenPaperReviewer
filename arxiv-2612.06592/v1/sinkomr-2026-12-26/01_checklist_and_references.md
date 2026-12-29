# Checklist and reference triage

## A. Checklist

Techniques: laser ramp compression with VISAR and characteristics analysis; nanosecond powder x-ray diffraction; mixing models. Ad hoc items cover the first two and the third.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY | Data statement |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Sec. 2–3 |
| P-3 | Do values and samples agree across the paper? | C-CONSISTENCY | all |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY | Table 1, Sec. 4 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 4–7 |
| P-6 | Are separate measurements shown by separate data? | C-CONSISTENCY | Fig. 4 |
| P-7 | Is there a control in which the effect should be absent? | C-CONTROLS | loss of lines |
| P-8 | Are ordinary alternatives tested for headline interpretations? | C-CONTROLS | structure assignments |
| P-9 | Is evidence in proportion, and are conclusions no stronger than results? | C-EVIDENCE | Sec. 5 |
| P-10 | Are processing steps described and raw data shown? | C-PROCESSING | XRD |
| P-11 | Is the sample size stated and the replication adequate? | C-STATISTICS | 14 shots |
| P-12 | Are uncertainties stated, propagated and calibrations described? | C-UNCERTAINTY | stress, density, 9.9 wt% |
| P-13 | Does a diamond-window shot carry an independent or stated systematic stress uncertainty? Benchmark: Coppari et al., Phys. Rev. B 106, 134105 (2022) [C-005] | ad hoc | shots above 450 GPa |
| P-14 | Is each structure assignment supported by the line positions, with alternatives compared, when few lines are seen? Benchmark: static structure determination of the same phase [C-003] | ad hoc | Secs. 3.1, 3.2 |
| P-15 | Is a mixture density built by a stated additivity rule? Benchmark: derivation, specific volume of a mixture is the mass-fraction-weighted sum of specific volumes (unverified judgement; no outside source) | ad hoc | Secs. 4.2, 4.3 |

Dropped: blinding and randomization (part of C-CONTROLS), which do not apply to shot campaigns of this kind.

## B. Reference triage

Record check of the reference list by identifier (verify_citations.py): 82 match, 4 have no identifier, 1 mismatch, 2 not found. Mismatch: Monkhorst and Pack (1976) is printed with doi:10.1103/PhysRevB.16.1748, which is the 1977 reply by Pack and Monkhorst. Not found: the PREM DOI (line break in extraction; not counted as an error) and the Mendeley dataset DOI. Notices: corrections exist for Smith et al. 2018 (Nature Astronomy author correction, doi:10.1038/s41550-018-0477-1) and Rygg et al. 2020 (doi:10.1063/5.0311870); their contents were not read.

| Reference | Role | Where | Record | Priority |
|---|---|---|---|---|
| Bykova et al. 2016 | basis of θ-Fe2O3 assignment and densities | Sec. 3.2 | matches | high |
| Zurkowski et al. 2022 | basis of Th3P4 assignment; 70 GPa | Secs. 3.1, 4.3 | matches | high |
| Umemoto et al. 2017 | Mg2SiO4 density and transition | Sec. 4.3 | matches | high |
| Coppari et al. 2021 | FeO endmember | Sec. 4.2 | matches | high |
| Smith et al. 2018 | Fe endmember | Sec. 4.2 | matches; correction | high |
| Crépisson et al. 2026 | comparison for broad feature | Sec. 3.2 | matches | high |
| Amouretti et al. 2024 | shock data to 700 GPa | Sec. 4.1 | matches | medium |
| Zurkowski et al. 2026 | MgFe2O4 argument | Sec. 4.3 | matches | medium |
| Rygg et al. 2020 | analysis method | Sec. 2 | matches; correction | medium |
| Jiang et al. 2026; Liu et al. 2023; Jang et al. 2023 | inner-core background | Secs. 1, 4.2 | match | low |

All other references: background, low priority; records match or have no identifier.

Incomplete citations: "Dutta et al., 2026, in press" has no identifier. No placeholder citations. No uncited work is proposed beyond the above.
