# Checklist and reference triage

## Part A: Checklist
Techniques: He-FIB junction writing; R(T) transport; IV analysis (IC, R, excess current); IC(B) modulation; Shapiro steps. Ad hoc items written for IV analysis, barrier transport, IC(B) and Shapiro steps.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data behind the main results available? | C-AVAILABILITY | all |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | III |
| P-3 | Do headline quantities carry uncertainties? | C-UNCERTAINTY | III-B |
| P-4 | Are uncertainties carried into IC R and Iexc? | C-UNCERTAINTY | III-B, III-C |
| P-5 | Are instruments calibrated (current source, voltage, field)? | C-UNCERTAINTY | II-C |
| P-6 | Is there a control in which the effect is absent (unirradiated bridge)? | C-CONTROLS | Fig. 2 |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS | III-B |
| P-8 | Is every processing step (fits, criteria) described and consistent with the raw curves? | C-PROCESSING | III-B |
| P-9 | Do results survive other fit windows and definitions? | C-PROCESSING | III-B |
| P-10 | Do conclusions match results, with the same scope? | C-EVIDENCE | abstract, IV |
| P-11 | Is there more than one independent line of evidence for each headline? | C-EVIDENCE | III |
| P-12 | Same values everywhere (text, figures, conclusion)? | C-CONSISTENCY | all |
| P-13 | Can derived numbers be recomputed? | C-CONSISTENCY | III |
| P-14 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3–6 |
| P-15 | Do separate measurements of one quantity agree? | C-CONSISTENCY | Figs. 4a, 5, 6 |
| P-16 | How many junctions were made and measured? | C-STATISTICS | all |
| P-17 | Is selection of junctions and samples disclosed? | C-STATISTICS | II |
| P-18 | Is Rn extracted by a stated model that describes the IV (RSJ fit or linear asymptote), with excess current reported from the same? | ad hoc, benchmark C-003 | III-B |
| P-19 | Is a barrier-transport mechanism tested against a functional form in T, against SNS alternatives? | ad hoc, benchmark C-006 | III-B |
| P-20 | Is the barrier length fixed by measurement or simulation before using sheet resistance? | ad hoc, benchmark C-006 | III-B |
| P-21 | Is IC(B) measured with a known field zero and compared with shielded IC? | ad hoc, benchmark C-003 | III-C |
| P-22 | Are Shapiro steps shown versus power before conclusions about the current-phase relation? | ad hoc, benchmark C-005 | III-D |

Dropped: protection against expectation (C-CONTROLS 2; not a practical requirement for transport on one device); significance thresholds (C-STATISTICS 2); scatter vs noise is covered by P-15.

## Part B: Reference triage
| Ref | Role | Cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [11] White 1988 | 10 kΩ/sq MIT (with [13]); history | I, III-B | matches | none found | high |
| [13] Cybart 2014 | 10 kΩ/sq MIT | III-B | matches | none found | high |
| [12] Cybart 2015 | method; first demonstration | I, III-E | matches | none found | medium |
| [14] Cho 2018 | comparison | III-E | matches | none found | medium |
| [15] Pröpper 2026 | comparison | III-E | matches | none found | medium |
| [23] Mott 1969 | variable-range hopping | III-B | matches | none found | high |
| [25] Müller 2019 | comparison | III-E | matches (DOI) | none found | high |
| [26] Chen 2022 | comparison | III-E | matches | none found | medium |
| [24] Parachikunnumal 2026 | drive frequency remark | III-D | matches | none found | medium |
| [21] Ambegaokar–Baratoff | Eq. (2) | III-B | matches | erratum noted in the paper | medium |
| [22] Ambegaokar–Halperin | thermal rounding | III-B | record confirmed via OpenAlex (Crossref lookup rate-limited) | none found | low |

Background, low priority: [1]–[10], [16]–[20]. Records looked up match for [1]–[8], [16], [17], [19], [20]; [18] record not checked (search did not return the cited article under the first query; a later query found doi:10.1109/tasc.2019.2898778 with matching title and year); [9], [10] books without identifier, not checked.

Incomplete citations: none found. Relevant work not cited: Misawa et al., arXiv:2608.20109 (C-006), which analyses He-FIB YBCO IC(T) and IC Rn with a diffusive SNS model and so bears directly on the III-B interpretation.
