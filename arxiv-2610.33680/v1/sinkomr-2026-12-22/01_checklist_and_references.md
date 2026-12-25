# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: Co K XANES, EXAFS shell fitting, LDA+U supercell calculations, powder XRD. Ad hoc items were written for the first three; XRD is covered by P-9.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are EXAFS k range, constraints, independent points, coordination numbers and goodness of fit given? | ad hoc; this review's judgement | Table II, Fig. 3 |
| P-2 | Are second sites or phases fitted or bounded? | ad hoc; this review's judgement | Sec. III D |
| P-3 | Are differences between samples larger than their fit errors? | C-UNCERTAINTY 1–2 | Table II, Sec. IV |
| P-4 | Is valence assigned with a stated edge definition, calibration and uncertainty? | ad hoc; this review's judgement | Fig. 2 |
| P-5 | Are vacancies measured directly? | C-EVIDENCE 2; C-CONTROLS 3 | Sec. III D, IV |
| P-6 | Is each mechanism isolated by a control calculation or measurement? | C-CONTROLS 1, 3 | Sec. IV, Fig. 4 |
| P-7 | Is sensitivity of spin states and energies to U and cell size tested? | ad hoc; this review's judgement | Table I |
| P-8 | Does each concluding statement correspond to a result? | C-EVIDENCE 3 | Abstract, Sec. V |
| P-9 | Is the XRD phase analysis complete and consistent with the text? | C-CONSISTENCY 3 | Fig. 1 |
| P-10 | Do text, tables and figures give the same values? | C-CONSISTENCY 1–2 | all |
| P-11 | Are data, fit inputs and structures available? | C-AVAILABILITY 1–2 | whole paper |
| P-12 | Are processing steps stated (normalization, background, averaging)? | C-PROCESSING 1–3 | Sec. II |
| P-13 | Is the number of independent samples stated? | C-STATISTICS 1 | Sec. II |
| P-14 | Do any values exceed established limits? | C-EVIDENCE 4 | Tables I, II |

Dropped: C-CONTROLS 2 (randomization and blinding), C-STATISTICS 2–3 (significance thresholds, stopping rules), C-CONSISTENCY 4 as a separate item (no panel presented twice was seen).

## Part B: Reference triage

Record check by `verify_citations.py` on the 28 references with DOIs (refs 2–29). 24 matched; ref 16 was flagged on first author only (the registry record writes the name with initials after the surname, the same author); the remaining lookups failed with HTTP 429 and are not checked. No notices were reported for the matched records. Ref 1 (book, no identifier): not checked.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 19 | reference-sample fits; earlier structural models | I, III C, III D | matches | high |
| 18 | Co-only lattice parameter; models | I, III | matches | high |
| 26 | equilibration time behind a vacancy argument | IV | matches | high |
| 8 | theory of vacancies and ferromagnetism | I | matches | medium (brought in for C-02) |
| 7 | theory of vacancies | I | matches | medium (brought in for G-02) |
| 29 | strain and spin state | IV | matches | medium |
| 28 | crystal field versus Hund coupling | IV | matches | medium |
| 27 | polarizability model | IV | matches | low |
| 6 | Nb co-doped films | I | matches | low |

Background, low priority: refs 2–5, 9–17, 20–25 (record notes above).

Incomplete citations: the sentence on "Calculations previously performed by other authors" (Sec. IV) has no reference. "Experimentally observed paramagnetism" (Sec. III C) cites only the authors' earlier work. Uncited relevant work: none named.
