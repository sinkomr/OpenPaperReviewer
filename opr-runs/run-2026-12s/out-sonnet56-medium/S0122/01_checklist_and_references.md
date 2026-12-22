# Checklist and reference triage

## Part A: Checklist
Techniques: XRD, SAED/HR-TEM, EDS, XPS, STM/STS, sealed-ampoule growth, electron-beam damage. Ad hoc items were written for all. Core items dropped: C-CONTROLS 2 (blinding) as not applicable to these measurements; C-AVAILABILITY 2 (code) folded into P-10. Ad hoc items name no verified benchmark unless one is given; those without are unverified judgement.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are stated conditions consistent with each other? | C-CONSISTENCY | growth |
| P-2 | Can quoted numbers be recomputed from the inputs? | C-CONSISTENCY | all |
| P-3 | Do figures show what the text says, with scales and labels? | C-CONSISTENCY | Figs. 1-9 |
| P-4 | Are claimed features visible in data without overlays or processing? | C-PROCESSING | Figs. 3, 4 |
| P-5 | Are processing and fitting steps described? | C-PROCESSING | Figs. 7-9 |
| P-6 | Is there a control for each main effect? | C-CONTROLS | beam, air |
| P-7 | Do reported quantities carry uncertainties and calibration? | C-UNCERTAINTY | all |
| P-8 | Is replication stated and shown? | C-STATISTICS | STS, XPS |
| P-9 | Do independent methods support each headline? | C-EVIDENCE | headlines |
| P-10 | Are data and code available? | C-AVAILABILITY | paper |
| P-11 | Are conclusions stated no more strongly than the results? | C-EVIDENCE | abstract, summary |
| P-12 | Is the growth pressure measured or calculated, with a comparison batch? | ad hoc | Sec. II |
| P-13 | Is composition measured, given an off-stoichiometric charge? | ad hoc | Sec. II, IV |
| P-14 | Is the structure refined with off-axis reflections? | ad hoc | XRD |
| P-15 | Is SAED calibrated and indexed? | ad hoc | Fig. 3 |
| P-16 | Are beam dose and dose rate reported? (dose as the key variable: Rothmann et al.) [C-014] | ad hoc | Sec. IV.ii |
| P-17 | Are HR-TEM fringes indexed against candidate phases? | ad hoc | Fig. 4 |
| P-18 | Is a new phase or superlattice assigned from measured positions? | ad hoc | Fig. 3b |
| P-19 | Are chemical products identified by a bonding-sensitive probe? | ad hoc | EDS |
| P-20 | Do cited sources say what they are cited for? | C-EVIDENCE | text |
| P-21 | Are all EDS peaks identified and spectra comparable? | ad hoc | Fig. 5 |
| P-22 | Is the XPS source the same and stated for compared spectra? | ad hoc | Figs. 6, 8 |
| P-23 | Is XPS binding energy referenced and fitting constrained? | ad hoc | Figs. 7, 8 |
| P-24 | Are STM images, scan sizes and roughness statistics shown? | ad hoc | Sec. IV.v |
| P-25 | Are STS set-points, dI/dV and ranges given? | ad hoc | Fig. 9 |
| P-26 | Is the gap extraction consistent with thermal broadening, 3.5 kT [C-011]? | ad hoc | Fig. 9 |
| P-27 | Is conventionally grown TiTe2 measured the same way? | ad hoc | contrast claims |

## Part B: Reference triage
Record check: 45 of 46 references with a DOI (found by Crossref title search) matched by verify_citations.py; [42] is flagged on first-author spelling ("Sky Zhou" in the record, "J. S. Zhou" in the paper), title and year agree. No retraction or correction notices were reported. [41] is a handbook without a DOI (Crossref returns an unrelated journal item): not checked. [45] was not checked (lookup rate-limited).

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [5] | number (gap), lattice parameters, CDW | IV.i, IV.v | matches | none found | high |
| [15] | structure | Intro | matches | none found | medium |
| [23], [42] | 1.5 K statement, air stability | Intro, IV.v | [23] matches; [42] name variant | none found | medium |
| [24] | air stability | Intro | matches | none found | medium |
| [31], [32] | lattice parameters | IV.i | matches | none found | high |
| [34], [35] | pressure transitions | IV.ii | matches | none found | medium |
| [36] | beam damage in graphene | IV.ii | matches | none found | medium |
| [43] | no transitions in TiTe2 | IV.v | matches | none found | medium |
| [41] | XPS assignment | IV.iv | not checked | not checked | medium |

Background, low priority: [1]-[4], [6]-[14], [16]-[22], [25]-[30], [33], [37]-[40], [44]-[48] ([45] not checked).

Incomplete citations: none as placeholders; [41] is garbled (journal-style volume numbers on a handbook). Uncited work expected: none named.
