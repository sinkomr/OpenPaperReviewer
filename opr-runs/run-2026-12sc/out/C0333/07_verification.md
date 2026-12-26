# Verification log

Done in a fresh context: yes
Web access: yes (hal.science and hdl.handle.net refused by the network policy)

## 1. Sources

No source was found in error, and none cited by the review could not be opened at least at abstract level.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-013, C-014, C-016, C-018, C-019 (16 sources).

How they were checked: record lookup on all entries (16 match; the titles it did not match by string differ only in markup); recorded quotations matched mechanically against the downloaded preprint texts; the passages of C-001 to C-005 and C-009 behind Major findings re-read, and the C-013 passage behind D-07; C-007, C-014 and C-011 re-fetched from OpenAlex. C-011 was upgraded from abstract to full_text (arXiv:1808.01590v2, opening pages). C-007 and C-014 remain abstract only: the repository copies listed are on hosts the network policy refuses.

The paper's Ref. [24] (C-014) could not be checked as the source of the Pm and Pmn21 starting structures. The review does not rely on it for that; it is listed under limits.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, activation estimate | 40 to 700 | 39 to 720 | exp(0.095/0.02585), exp(0.170/0.02585) | yes |
| I-1, measured ratio | about 55 (300 K), 1000 (200 K) | same order | read from Fig. 2 | yes |
| D-04, I-1 | factor about 4 | 4.4, 4.2 | 5.61/1.28, 7.06/1.70 | yes |
| D-06 block | 2-3 averaged | 2.3, 3.0 | 2.05/0.90, 2.55/0.84 | yes |
| D-02 | 19-24 | 18.7 to 24.3 | 5.61/0.30, 5.61/0.25, 7.06/0.29 | yes |
| E-02 block | S gaps over 15 times measured | 17 to 21 | 1.19/0.07, 1.26/0.06 | yes |
| I-1, U = 0 gaps (added) | 0.13 and 0.47 eV | 720 (estimate, not quoted in the synthesis) | exp(0.34/(2 x 0.02585)) | from Table I(a) |

## 3. Quotations

All 51 claim texts were matched against the plain-text extraction: 41 exact, 1 as words only (F-07), 9 not found (A-05, B-05, B-06, B-07, C-01, C-11, D-08, D-09, E-02). None of the nine carries a Critical or Major finding. They were read in the extraction and differ only by hyphenation, symbols, or a table or figure caption interrupting the sentence. Figs. 2, 5, 6 and 8 were re-inspected.

## 4. Consistency

After the changes below, verdict, severity and confidence agree for all 51 claims between blocks, Appendix A and claims.json. claims.json was rebuilt with build_claims.py.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-06 | Table I(a): the observed selenide state has a larger U = 0 gap than the observed sulfide state; the explanation is only claimed as qualitative | no; the block said the gaps do not help, looking at U = 3 eV only | verdict Unsupported to Partially Supported; severity Critical to Major; confidence High to Medium | Table I(a) (0.13 and 0.47 eV), Table II: a narrower statement, consistency in sign, survives; the mechanism does not |
| E-01 | GGA gives both contrasting magnetic states and a gap contrast | partly | verdict Unsupported to Partially Supported; severity Critical to Major; confidence High to Medium | Sec. IV B and Table I(a): the magnetic and gap contrast follows from the calculations; orbital and transport origin does not |
| B-10 | Table I(a) gives both observed ground states; the U = 3 eV failure is stated | partly | verdict Partially Supported to Supported (severity Major to none) | Table I(a); Sec. IV B (U = 3 failure); Sec. V (functional named for each compound) |
| E-02 | All states are insulating; no conclusion uses the gap size | no | severity Major to Minor | Table I, both U values; Sec. IV C (levels set relative to band edges): the conclusions stand with a caveat on gap size |
| C-10 | Fig. 8(f) shows the staggered distortion in Block-B | yes, in the block | verdict Unsupported to Partially Supported (the rubric's narrower-form case); severity kept | Fig. 8(f) |
| D-07 | Worded as an expectation; Fig. 5(a) shows y2-z2 in a Cmcm structure | yes | none: Fig. 5(a) is Neel order, not stripe | |
| B-08 | GGA misses the proposed distortion, GGA+U gives a lower symmetry | yes | none: neither functional gives the reported groups, and U = 0 also gives a low symmetry | |
| B-11 | Framed as a prediction awaiting experiment, at the stated U | yes | none: the U = 0 and Pm-start results limit the prediction, and no coordinates are given | |
| C-07 | P21/c symmetry permits the alternation | yes | none: Fig. 5(c) shows the same density on every site | |
| C-08 | Site-to-site differences in Figs. 5(d), 8(f) | yes | none | |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | U = 0 gap contrast in Table I(a) overlooked | D-06 and E-01 narrowed; Critical issue I-1 recast as Major; summary and headline table updated | group_D, group_E, 06_synthesis, claims.json | D-06, E-01 | yes |
| 2 | B-10 judged against a limitation the paper states | Supported | group_B, 06_synthesis, claims.json | B-10 | yes |
| 3 | E-02 severity above what it does to conclusions | Minor | group_E, 06_synthesis, claims.json | E-02 | severity only |
| 4 | C-10 verdict Unsupported although part is shown | Partially Supported | group_C, 06_synthesis, claims.json | C-10 | yes |
| 5 | C-011 access understated; C-007 note incomplete | Updated | citations.json, 06_synthesis | none | no |
| 6 | Citation verification marked partial with every relied-on source confirmed | all | run.json, 06_synthesis | none | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-007 and C-014 were read as abstracts only.
