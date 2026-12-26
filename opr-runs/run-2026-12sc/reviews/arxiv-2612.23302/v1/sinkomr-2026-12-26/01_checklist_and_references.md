# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: ZF/WTF muon-spin rotation (ad hoc items written), resistivity under pressure (ad hoc items written), mean-field and DFT theory (one ad hoc item).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY 2 | II.C, III |
| P-3 | Do quantities carry uncertainties, with their origin? | C-UNCERTAINTY 1 | Figs. 1, 3, 4; Eq. 4 |
| P-4 | Are uncertainties carried into derived values (Tcr, slopes)? | C-UNCERTAINTY 2 | Eq. 4 |
| P-5 | Are pressure and instrument calibrations described? | C-UNCERTAINTY 3 | II.B |
| P-6 | Is there a comparison in which the effect should be absent? | C-CONTROLS 1 | Figs. 3, 4 |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | V |
| P-8 | Are processing and fitting steps described, with constraints? | C-PROCESSING 1 | II.C, III |
| P-9 | Is unprocessed data shown for headline results? | C-PROCESSING 2 | Figs. 2, 4 |
| P-10 | Do features survive other processing choices? | C-PROCESSING 3 | Tcr, fractions |
| P-11 | Is evidence in proportion to each claim? | C-EVIDENCE 1 | abstract |
| P-12 | Does more than one kind of measurement support headlines? | C-EVIDENCE 2 | all |
| P-13 | Are conclusions no stronger than results? | C-EVIDENCE 3 | abstract, VI |
| P-14 | Same samples and values everywhere? | C-CONSISTENCY 1 | II.A, V |
| P-15 | Can quoted numbers be recomputed? | C-CONSISTENCY 2 | Eq. 4 |
| P-16 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 3, 4, 5 |
| P-17 | Are sample size and replication stated? | C-STATISTICS 1 | II |
| P-18 | Are effect sizes and intervals given for "no change" statements? | C-STATISTICS 2 | III, V |
| P-19 | Are analysis choices (windows, exclusions) disclosed? | C-STATISTICS 3 | Tcr, Tρ |
| P-20 | Is the scatter consistent with the error bars? | C-STATISTICS 4 | Figs. 3, 4 |
| P-21 | muSR: are relaxation rates, fit quality and covariance between overlapping components reported? | ad hoc; benchmark Blundell, Contemp. Phys. 40, 175 (1999), arXiv:cond-mat/0207699 (general muSR analysis; the specific requirement is the reviewer's judgement) | II.C |
| P-22 | muSR: is the powder 2/3 + 1/3 decomposition and background treatment stated? | ad hoc; same benchmark | II.C |
| P-23 | muSR: is a null result on a field change given with a detection limit? | ad hoc; unverified judgement | V.B, V.C |
| P-24 | Transport: is the anomaly temperature robust to its definition? | ad hoc; unverified judgement | III.C |
| P-25 | Theory: does a comparison between structures test a prediction rather than an input? | ad hoc; unverified judgement | IV, V |

The statistics card items on null-hypothesis testing do not apply beyond P-18.

## Part B: Reference triage

Record check: scripts/verify_citations.py was run on the 43 references with a DOI or arXiv id (all except [30], a Supplemental Material placeholder, and [35], a book with no identifier in the paper): 43 matched. Notices returned: correction on [15] (doi:10.1038/s41467-024-54993-6) and on [44] (doi:10.1103/j6hl-t2sh). Neither correction's text was read.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 9 Khasanov, Nat. Phys. 21, 430 | source of TSDW and Tρ data, fit exponents, interpretation of f4, stripe signatures | throughout | matches | none | high |
| 10 Plokhikh, PRResearch 8, 033151 | sample characterisation; moments; dipole fields; q1/q2 | II.A, V.A, IV.A, Fig. 6 | matches | none | high |
| 37 Braz, arXiv:2611.34471 | method of Hartree-Fock and Am2m model | II.D, IV.A | matches | none | high |
| 24 Misawa, arXiv:2603.25119 | basis of Am2m charge order | I, IV.A | matches | none | high |
| 14 Yashima, arXiv:2610.20446 | supports Am2m large-tiny stripe | I, V.A | matches | none | medium |
| 45 Lee, JPSJ 95, 104712 | TA about 115 K spin reconfiguration | V.D | matches | none | medium |
| 7 Liu, SCPMA 66, 217411 | no thermodynamic anomaly near 120 K | I, V.B | matches | none | medium |
| 22 Khasanov, PRResearch 8, L012055 | isotope effect on Tρ | I | matches | none | medium |
| 44 Wu, PRB 112, 235110 | two optical responses | V.B | matches | correction | medium |
| 21 Liu, arXiv:2607.26990 | pressure dependence of Tρ | I, III | matches | none | medium |
| 25 Sasaki, arXiv:2607.27607 | Am2m support under pressure | I | matches | none | medium |
| 19 Zhao; 20 Khasanov; 23 Liu; 42 Zhou | comparisons | I, III.D, V.B | match | none | low-medium |

Background, low priority, record matches: [1-6, 8, 11-13, 15 (correction), 16-18, 26-29, 31-34, 36, 38-41, 43]. [35] not checked.

Placeholders: Ref. [30] "[URL will be inserted by publisher]" and "Ref. [? ]".

Uncited work: none named.
