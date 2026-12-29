# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all apply). Dropped: the randomization and blinding item (C-CONTROLS 2) is kept only as "analysis choices" under P-11; the p-value and effect-threshold item (C-STATISTICS 2) does not apply (no significance tests).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the decay data and structures available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to rewrite it? | C-AVAILABILITY | 2.4, 3.2.3 |
| P-3 | Are samples, compositions and values the same everywhere? | C-CONSISTENCY | text, figures, tables |
| P-4 | Do derived numbers recompute? | C-CONSISTENCY | Tables 3, 4; 3.2.4–3.2.7 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2, 5, 6, 9, 10 |
| P-6 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 2, 5, 6 |
| P-7 | Is there a comparison where CR should be absent (dilute reference for W_R)? | C-CONTROLS | 3.2.3 |
| P-8 | Are ordinary alternatives (surface quenching, migration, composition) tested by measurement? | C-CONTROLS | 3.1, 3.2 |
| P-9 | Is every processing step (normalisation, baseline, binning) described? | C-PROCESSING | 3.2.3 |
| P-10 | Are unprocessed data shown or available? | C-PROCESSING | Fig. 6 |
| P-11 | Do the results survive changes of fit window and other choices? | C-PROCESSING, C-STATISTICS | Tables 2, 4 |
| P-12 | Is the number of independent samples stated? | C-STATISTICS | 2.1, 2.3 |
| P-13 | Is the scatter and residual structure consistent with noise? | C-STATISTICS | Fig. 6 |
| P-14 | Does each fitted value carry a realistic uncertainty? | C-UNCERTAINTY | Tables 2–4 |
| P-15 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY | Table 3, Fig. 10 |
| P-16 | Are time base, response and composition calibrated? | C-UNCERTAINTY | 2.2, 2.3 |
| P-17 | Is the evidence in proportion to each claim? | C-EVIDENCE | abstract, conclusions |
| P-18 | Is more than one kind of measurement behind each headline? | C-EVIDENCE | whole paper |
| P-19 | Do conclusions match results? | C-EVIDENCE | abstract, Sec. 4 |
| P-20 | Is any value beyond an established limit? | C-EVIDENCE | Tables 1–4 |

Techniques used: time-resolved luminescence with model fitting of decays (ad hoc items written); XRD, SEM, excitation and emission spectroscopy (no ad hoc items; they do not carry a headline).

| Item | Question | Source and benchmark | Where |
|---|---|---|---|
| P-21 | Is t = 0, the normalisation and scattered light handled so the fitted shape is not set by them? | ad hoc; unverified judgement | Figs. 6, 9 |
| P-22 | Is the actual dopant content measured (ICP or EDS), since transfer rates depend on it? | ad hoc; unverified judgement | 2.1, 3.2.3 |
| P-23 | Is the exponent s shown to be identifiable, given that decay curves alone may not separate mechanisms? | ad hoc; Luxbacher et al., J. Phys.: Condens. Matter 7, 9683 (1995), doi:10.1088/0953-8984/7/49/029 | 3.2.3 |
| P-24 | Is energy migration tested by its concentration dependence? | ad hoc; unverified judgement | 3.2.6 |

## Part B: Reference triage

Records were checked with verify_citations.py: 36 match, 1 mismatch ([17], year; the volume is also wrong), 1 without identifier ([30], not checked). No correction or retraction notices were reported.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [14] | continuum comparison; yield benchmark for K2YF5 | 1, 3.2.3, 3.2.7 | matches | none | high |
| [15] | continuum and migration comparison; yield benchmark for LiYF4 | 1, 2.4, 3.2.3, 3.2.7 | matches | none | high |
| [16] | earlier statistical model; s = 8 agreement | 1, 2.4, 3.2.3 | matches (title lacks "nanocrystals") | none | high |
| [17] | spectroscopy of K2YF5 | 1, 3.2.1 | mismatch: cited 2025, vol. 161; record year 2026 (Crossref) or 2025 vol. 169 (OpenAlex) | none | medium |
| [31] | screening and indistinguishability | 2.4 | matches | none | medium |
| [1], [34] | dielectric screening changes the distance law | 2.4 | matches | none | medium |
| [35] | IH formula | 2.4.2 | matches | none | medium |
| [28] | exact product formula | 2.4.1 | matches | none | low (the formula can be derived directly) |

Background, low priority (records match; [30] not checked): [2]–[13], [18]–[27], [29], [30], [32], [33], [36]–[38].

Incomplete or placeholder citations: none seen.

Relevant work not cited: none named; no specific omission could be established.
