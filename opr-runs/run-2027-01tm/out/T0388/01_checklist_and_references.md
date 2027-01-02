# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply): C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS. Dropped within them: the blinding and randomisation question of C-CONTROLS (a single-device transport measurement), and the image-duplication question of C-CONSISTENCY beyond checking Fig. 2 panels.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and fitting code available? | C-AVAILABILITY | whole paper |
| P-2 | Do quoted quantities carry uncertainties that include model and geometry assumptions? | C-UNCERTAINTY | Table I |
| P-3 | Is there a control in which non-chiral states should be present or absent? | C-CONTROLS | Sec. IV |
| P-4 | Is the step from field sweeps to fitted values described? | C-PROCESSING | Fig. 2, Fig. 6 |
| P-5 | Is the evidence proportionate to the wording of title and abstract? | C-EVIDENCE | title, abstract |
| P-6 | Do text, figures, equations and table agree, and do numbers recompute? | C-CONSISTENCY | whole paper |
| P-7 | Is the number of independent data and of devices stated correctly? | C-STATISTICS | Sec. III-IV |
| P-8 | Are residuals compared with the measurement uncertainty before a model is called adequate? | ad hoc (least-squares fitting) | Sec. IV |
| P-9 | Is the nested-model test applied with the right degrees of freedom to an adequate model? | ad hoc (least-squares fitting) | Eq. 13 |
| P-10 | Do the measured data satisfy the exact linear identities that reciprocity, linearity and symmetry require? | ad hoc (multiterminal transport) | Fig. 2 |
| P-11 | Do the analytic LB results agree with a direct solution of the stated transmission matrix? | ad hoc (Landauer-Buttiker) [C-001] | Sec. III |
| P-12 | Is linear response (V proportional to I) shown at the measurement current? | ad hoc (multiterminal transport) | Sec. II |

Techniques with ad hoc items: multiterminal nonlocal DC transport, Landauer-Buttiker modelling, weighted least-squares model comparison. Benchmark status: P-11 rests on the transport relation and sum rule stated in C-001 (opened). P-8, P-9, P-10 and P-12 have no external benchmark opened in this run (the NIST statistics handbook was refused by the network settings) and stand as unverified judgement; P-8 to P-10 are tested by direct calculation.

## Part B: Reference triage

Record check by DOI lookup (`verify_citations.py`): [1]-[5], [7], [8], [11]-[20], [22]-[26] match as cited. [12] carries an erratum (doi:10.1038/nphys1779); no claim depends on the erratum.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [11] | theoretical basis of the non-chiral model | Sec. I, III | matches | none found | high |
| [17] | basis of the Ohm model | Sec. I, III | matches | none found | high |
| [13], [14] | support for non-chiral states in thick devices | Sec. I | matches | none found | medium |
| [15] | support for non-chiral transport at 4 QL | Sec. I | matches | none found | medium |
| [19] | counter-evidence, thick films | Sec. I | matches | none found | medium |
| [16], [18] | bulk dissipation | Sec. I | matches | none found | medium |
| [22], [23] | Curie temperature | Sec. V | matches | none found | medium |
| [24] | gap inhomogeneity | Sec. V | matches | none found | medium |
| [26] | bulk transport at higher T | Sec. V | matches | none found | medium |
| [7] | activation scale, localisation length | Sec. I, II, V | matches | none found | medium |
| [20], [21] | textbook method | Sec. III, IV | [20] matches; [21] book, not checked | none found | low |

Background, low priority: [1], [2], [3], [4], [5], [6] (no identifier given, not checked), [8], [9] (a note), [10] (not checked), [12] (erratum noted), [25].

Incomplete citations: none; [6] and [10] carry no volume-independent identifier in the list.

Uncited work: none identified. No systematic literature search for uncited work was done.
