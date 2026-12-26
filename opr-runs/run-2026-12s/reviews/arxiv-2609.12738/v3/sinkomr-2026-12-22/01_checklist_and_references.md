# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques given ad hoc items: in-plane Hall measurement; angular harmonic analysis.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available or reproducible? | C-AVAILABILITY | whole paper |
| P-2 | Do quantities carry uncertainties, with calibration (geometry, field, angle)? | C-UNCERTAINTY | Figs. 3–5, 7 |
| P-3 | Is there a control where the effect should be absent? | C-CONTROLS | MST device, 30 K |
| P-4 | Are ordinary alternatives tested by measurement? | C-CONTROLS | IPAHE, harmonics |
| P-5 | Is each processing step stated and robust (antisymmetrization, background, FFT)? | C-PROCESSING | Figs. 3–5, 7 |
| P-6 | Do tier-3 claims have evidence in proportion, from independent measurements? | C-EVIDENCE | mechanism |
| P-7 | Do conclusions correspond to results? | C-EVIDENCE | abstract, conclusion |
| P-8 | Do the same quantities agree across figures and text; can derived numbers be recomputed? | C-CONSISTENCY | Figs. 1, 3, 5, 7–9 |
| P-9 | Are device numbers stated, and is scatter consistent with noise? | C-STATISTICS | Fig. 5, all devices |
| P-10 | Is the in-plane Hall response compared with what the point group allows for the measured field direction and azimuth, including out-of-plane conduction contamination? | ad hoc; benchmark C-004 | Figs. 1–3, App. D |
| P-11 | Is the threefold dependence tested by rotating B within the ab plane? | ad hoc; benchmark C-005 | Fig. 3 |
| P-12 | Does the harmonic amplitude itself scale with field as the claimed order requires? | ad hoc; unverified judgement (dimensional argument) | Figs. 3–5 |
| P-13 | Is ρxx reported, so that conductivity and intrinsic scaling can be checked? | ad hoc; benchmark C-004 | Fig. 7 |

No core card was dropped.

## Part B: Reference triage
Record check by DOI or arXiv lookup with verify_citations.py (27 identifiers matched). The identifier first tried for [33] was wrong on the reviewer's side; a title search returned doi:10.1038/s41467-024-47823-2, Nat. Commun. 15, 3579, matching the entry. No correction or retraction notice was reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [28] | anisotropy change with Se; sample growth; magnetization | pp. 1, 2, 3, 5 | matches | high |
| [29] | second support for anisotropy claim | pp. 1, 3 | matches | high |
| [26] | theory of IPAHE in MST | pp. 1, 9 | matches | high |
| [25] | symmetry requirements | pp. 1, 9 | matches | high |
| [4] | symmetry statement on C2, C4, C6 | p. 1 | matches | medium |
| [30], [31], [32], [33] | topological Hall in MST | p. 2 | [31]–[33] match; [30] has no identifier, found as arXiv:2512.14298 | low |
| [27] | candidate IPAHE theory | p. 1 | matches (arXiv title differs) | low |
| [34] | presentation of FFT maps | p. 4 | not checked (no identifier given) | low |

Background, low priority: [1]–[3] (not checked, no identifiers), [5]–[23] (matched where an identifier exists), [24] (book, not checked).

Incomplete citations: [30] lacks venue and identifier. Relevant uncited work: none that the review relies on.
