# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Ulrichs et al. 2011 (ref. 29) | metadata | could not open | — | stays unverified; C-09 (Cosmetic) rests on the title |
| C-013 | Søndenå et al. 2006 (ref. 60) | metadata | could not open | — | stays unverified; no verdict rests on it |

Valid: C-001 to C-011 (11 sources). The record lookup was run on all 13. Its first run flagged C-001, C-002, C-003 and C-008 because the reference text lacked a first author or year, and could not check C-004 (no DOI); the references were completed, and all 13 records then matched (C-013 title compared by hand: the record carries markup). Quotations of the full-text sources (C-001 to C-005, C-008) were matched against the saved copies. For the abstract-level sources (C-006, C-007, C-009 to C-011) the recorded quotation was compared with the statement it is attached to, without re-fetching. No arXiv copy of C-012 or C-013 was found by title search. The publisher version of the reviewed paper was not accessed.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-06 ratio per cycle | 2.1-2.9 | 2.1-2.9 | 16.25/7.75=2.1; 14.3/4.9=2.9; 14.9/6.8=2.2 (values re-read from Fig. 5) | yes |
| B-06 Fig. 4b | 2.2 | 2.23 | 0.49/0.22 | yes |
| A-05 K-alpha-2 offsets | 0.12, 0.22, 0.20 deg | same | 2 tan(theta) x 0.00248 rad at theta = 23.3, 37.6, 34.6 deg | yes |
| A-05 Si inset read | 69.47, 69.68 | same | re-read from the embedded image, 69.7 px/deg | yes |
| A-06 ratios | 0.9974, 0.9973; 0.9975 | same | 3.88/3.89; 3.77/3.78; 1.54059/1.54441 | yes |
| A-07 strains | +0.77/-0.26, +0.53/-0.26% | same | (a_film - a_sub)/a_sub | yes |
| A-08 strains | +0.56, +0.19% | same | 0.03/5.40; 0.01/5.40 | yes |
| C-04 eps_r | about 7, 16, 29 | 6.7, 16.2, 29.0 | 1.44e-9 V m / (70e-9 m x (s x 0.02585)^2), s = 2.15, 1.38, 1.03; slopes re-read from Fig. 6c,d | yes |
| A-14 attenuation | 6e-8 | 5.8e-8 | exp(-25/1.5) | yes |
| B-02 | factor 7.6 | 7.7 | 1.15e-4/1.5e-5 | yes (rounding) |
| A-13 splittings | 11.48, 10.61 eV | same | 653.37-641.89; 654.62-644.01 | yes |

## 3. Quotations

All 39 claim texts were matched by script against the plain-text extraction. A-06 had a spacing error ("aLSM O") and was corrected in the registry and block. A-01, A-02 and A-03 are not matched because a figure or a line-end hyphen interrupts the sentence in the extraction; compared by hand, they are verbatim.

## 4. Consistency

No verdict, severity or confidence differed between blocks and synthesis table before the changes below. `claims.json` was rebuilt from the registry and blocks. B-07 and B-08 (Contradicted) had no Basis line; added. A-07, A-08 and D-02 listed blocked-by although each also fails on its own evidence; the line was removed (dependencies remain in the registry).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | Three orders of film-compatible (h00) lines on oxide substrates make epitaxy by PLD very likely | yes (out-of-plane only) | none; Major | — |
| A-03 | With the paper's 5.43 A cell the 33 deg feature is film (200) and the 69 deg shoulder (400), grown unrotated | partly | answered with evidence; Critical kept | — |
| A-05 | A K-alpha-1 monochromated beam has no substrate doublet | partly | answered; Contradicted, Medium confidence kept | — |
| A-06 | LSMO values come from a distinct line | yes (no uncertainty; SMO values follow from K-alpha-2) | none | — |
| A-07 | Strains may use bulk reference constants | yes (none stated; quoted data do not give them) | none | — |
| A-08 | The parameters refer to a larger cell | partly | wording corrected; the unequal parameters still cannot give equal strain | — |
| A-09 | The rotations are right for a cell of about sqrt(2) x 3.86 A, as quoted in the introduction and drawn in Fig. 1e,f | no | verdict lowered (Contradicted to Partially Supported); severity lowered (Major to Minor) | Introduction, p.2 (LSMO a about 5.461 A, SMO a = 5.454 A); Sec. III.A, p.4; Fig. 1e,f. The geometry holds for that cell, so only the naming of the cell and the lack of an in-plane measurement (already under A-02) remain |
| A-10 | 434 cm-1 can be the LSMO mode the paper quotes near 426 cm-1 | no | answered with evidence; 302 cm-1 still has no film assignment | — |
| A-11 | Refs 31, 32 predict modes only for hexagonal SMO | yes (no peak assigned) | none | — |
| B-06 | "Around 10" is an order of magnitude, or applies at another voltage (about 4-5 in Fig. 3a inset and Fig. 6a) | partly | answered with evidence. Lowering to Major was considered: the two states stand (B-04), but the stated value is reached nowhere, and a headline claim judged Contradicted is Critical | — |
| C-02 | "Type mechanism" is already hedged and the power laws are shown | yes | none; Major | — |
| C-04 | A linear ln I vs V^1/2 tail is shown | yes (dielectric check) | none; Major | — |
| C-05 | Exponents above 2 indicate traps, and behaviour changes with substrate | yes (compatible with trap-affected transport somewhere; substrate dependence is D-01) | none; Critical kept: neither disorder nor traps in SMO are shown | — |
| C-06 | It is offered as a model | yes | none | — |
| D-01 | The contrast in Fig. 2 is large | yes (one sample each, confounds) | none; Major | — |
| D-02 | Behaviour differs between substrates of different mismatch | yes (LAO does not switch; other variables change) | none; Critical kept | — |
| D-03 | Only "potential" and "memristive" are claimed; bipolar reset could restore the high state | yes (reset occurs at negative bias before zero, Fig. 3a,b) | none; Major | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-09 called the 45 deg / 0 deg assignments reversed; they are consistent with the sqrt(2) cell the paper quotes | Rewritten: Partially Supported, Minor, Medium; removed "reversed" from synthesis | group_A, 06, claims.json | A-09 | yes |
| 2 | A-08 called 5.43 A "not a perovskite cell" | Reworded as a sqrt(2)-cell value mislabelled pseudo-cubic | group_A | A-08 | no |
| 3 | A-03, A-05, A-10, B-06 did not state or answer the best reply | Replies and answers added | group_A, group_B, 06 | A-03, A-05, A-10, B-06 | no |
| 4 | Synthesis called the 33 deg feature "a known forbidden Si reflection" and stated the K-alpha-2 match without its condition | Worded as position match; condition stated | 06 | A-03, A-05 | no |
| 5 | Missing Basis lines | Added | group_B | B-07, B-08 | no |
| 6 | Blocked-by on claims that fail independently | Removed | group_A, group_D | A-07, A-08, D-02 | no |
| 7 | Claim text of A-06 not verbatim | Corrected | 02, group_A, claims.json | A-06 | no |
| 8 | Incomplete reference text (C-001, C-002, C-003, C-008); no DOI for C-004 | Completed | citations.json, 06 | — | no |

Final sweep: no source was found to be in error in its content, so none needed to be taken out of use; a search of the phase files for "reversed" found no remaining use of the withdrawn A-09 finding.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (ref. 29 is by its title about magnetic dots; C-09, Cosmetic) and C-013 (ref. 60, not read; no verdict rests on it). Recollection not tied to a source: silicon Raman features other than 303 and 434 cm-1 (A-10).
