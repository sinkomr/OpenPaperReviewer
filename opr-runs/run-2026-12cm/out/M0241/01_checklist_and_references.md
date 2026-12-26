# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards used: availability, uncertainty, controls, processing, evidence, consistency, statistics. Dropped: blinding/randomization (physical metrology, no subjective selection of subjects). Techniques: beam-offset FDTR with line/point heater; thermal-wave slope analysis; multilayer Green's-function fitting. Ad hoc items written for all three; their benchmarks are [C-006] (slope method with losses), [C-002] (SiNx values) and [C-001] (line-heater BO-FDTR).

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | p. 14 |
| P-2 | Do headline values carry complete uncertainties? | C-UNCERTAINTY | D, k |
| P-3 | Is the offset scale calibrated with stated uncertainty? | C-UNCERTAINTY | Sec. 3.1 |
| P-4 | Are there controls with the effect absent? | C-CONTROLS | Secs. 4.1-4.4 |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | low-f artefact |
| P-6 | Are exclusion and fit ranges disclosed? | C-PROCESSING | Sec. 3.3 |
| P-7 | Do results survive fit-range choices? | C-PROCESSING | Figs. 2, 3, 6 |
| P-8 | Do numbers and samples agree across sections? | C-CONSISTENCY | all |
| P-9 | Are repeats and independent spots reported? | C-STATISTICS | all |
| P-10 | Does evidence match claim strength? | C-EVIDENCE | abstract, Sec. 5 |
| P-11 | Are heat losses modelled or excluded at low frequency? [C-006] | ad hoc (slope method) | Figs. 2f, 3c |
| P-12 | Does the transducer's heat capacity and conductance enter the membrane D? | ad hoc (BO-FDTR); benchmark unverified judgement (energy balance) | Sec. 4.2 |
| P-13 | Is the parameter correlation with fixed heat capacities quantified? | ad hoc (multilayer fit); unverified judgement | Sec. 4.4 |
| P-14 | Is the transducerless/line method checked against reference materials? [C-001] | ad hoc (line BO-FDTR) | Sec. 4 |
| P-15 | Is the SiNx value compared with measured SiNx data? [C-002] | ad hoc | Sec. 4.2 |

## Part B: Reference triage

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [25] Xu 2023 | basis of method; comparison | Secs. 1, 3.1, 4.1, 4.2 | matches | none found | high |
| [40] Ftouni 2015 | comparison for SiNx | Sec. 4.2 | matches | none found | high |
| [38] Chávez-Ángel 2014 | comparison and FS number for Si | Sec. 4.1 | matches | none found | high |
| [30] Ishizaki 2019 | edge and thin-film criteria | Table 1 | matches | none found | medium |
| [34] Jacquot 2002 | line-length criterion | Table 1 | matches | none found | medium |
| [22] Pérez 2022 | line heater basis | Sec. 1 | matches | none found | medium |
| [8] Mendioroz 2009 | slope/product method | Secs. 2, 3 | matches | none found | medium |
| [15] Feser 2014 | theoretical basis (with [35]) | Sec. 2.4 | matches | none found | medium |
| [11] Qian 2020 | transducerless sensitivity | Secs. 1, 4.2 | matches | none found | low |
| [39] Kang 2015 | Au island growth | Sec. 4.2 | matches | none found | low |

Background, low priority (not checked; the reference list prints no DOI or arXiv identifier): [1]-[7], [9], [10], [12]-[14], [16]-[21], [23], [24], [26]-[29], [31]-[33], [35]-[37], [41]. The identifiers for the rows above were supplied by the reviewer and checked by lookup.

Incomplete citations: none seen. Uncited relevant work: none that the review can name with confidence.
