# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards used: C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS. Dropped: blinding and randomisation (C-CONTROLS 2), image duplication (C-CONSISTENCY 4, no repeated image panels expected between simulation and experiment), values beyond established limits (C-EVIDENCE 4).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available with an identifier? | C-AVAILABILITY | p. 23 |
| P-2 | Do reported values carry uncertainties, propagated through the inversion? | C-UNCERTAINTY | pp. 6-10 |
| P-3 | Is each calibration described and validated? | C-UNCERTAINTY | pp. 6-7 |
| P-4 | Is there a measurement where the effect should be absent? | C-CONTROLS | pp. 6-10 |
| P-5 | Are alternatives to each headline reading tested? | C-CONTROLS | pp. 6-8 |
| P-6 | Is every processing step described and robust? | C-PROCESSING | pp. 6-8 |
| P-7 | Does each headline claim have independent lines of evidence? | C-EVIDENCE | pp. 6-10 |
| P-8 | Are abstract and conclusions matched to results? | C-EVIDENCE | abstract, pp. 10-11 |
| P-9 | Do values agree across text, figures and data? | C-CONSISTENCY | all |
| P-10 | How many samples and repeats stand behind each result? | C-STATISTICS | pp. 6-10 |
| P-11 | Are reconstructed couplings and on-site terms compared with an independent expectation? | ad hoc (response-matrix Hamiltonian tomography; benchmark C-004) | p. 7 |
| P-12 | Is the mode side of the correspondence obtained independently of the shell side, and is the shell gap shown to be open? | ad hoc (mode-shell measurement; benchmark C-001) | pp. 6-7 |
| P-13 | Is the designed signed coupling verified on the fabricated sample, with on-site detuning bounded? | ad hoc (coupled-cavity acoustic lattices; benchmark C-006) | pp. 3-4 |

Techniques with ad hoc items: response-matrix tomography, mode-shell reconstruction, coupled-cavity design. P-13 benchmark gives the signed-coupling method; the requirement to verify on the sample is the reviewer's judgement.

## Part B: Reference triage

| Ref | Role | Cited at | Record | Notices | Priority |
|---|---|---|---|---|---|
| 43 | theoretical basis (Eqs. 2-3) | pp. 2, 5-7 | matches | none found | high |
| 44 | theoretical basis (higher dimension) | pp. 2, 9-11 | matches | none found | high |
| 53 | related theory (shells) | p. 5 | matches | none found | high (contains a closely related model) |
| 54 | basis of the tomography method | p. 7 | matches | none found | high |
| 25 | defect index vanishes | p. 4 | matches | none found | medium |
| 50 | signed-coupling calibration | p. 4 | matches | none found | medium |
| 45-48 | real-space invariants | p. 2 | 46, 47, 48 match; 45 identified through arXiv:2509.03632 | none found | low |
| 14 | valley kink modes | pp. 1, 10 | not checked by lookup; read as arXiv:1709.05920 | not checked | low |
| 60 | data and code | p. 23 | confirmed through the Zenodo API | none found | medium |

Background, low priority, not checked (no identifier in the reference list): 1-13, 15-24, 26-42, 49, 51, 52, 55-59. Of these, 27 and 30 were looked up and match.

Incomplete or placeholder citations: none seen. Ref. 39 is cited for the index theorem; not checked.

Relevant work not cited: R. Cote, M. Pachebat, A. Coutant, arXiv:2507.05095 [C-012], reports acoustic defect modes arising in pairs where the usual invariants vanish. It is relevant context for "trivial bulk, paired zero modes"; it does not measure a shell invariant.
