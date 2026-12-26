# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001 to C-009 (9 sources). Record lookup: 9 of 9 match; titles the script could not compare because of markup (C-002, C-004, C-006, C-007) were compared by hand. Quotations of C-001, C-002, C-003, C-005, C-007 and C-008 were matched mechanically against the downloaded PDFs. C-004, C-006 and C-009 are abstract level; their recorded quotations support the statements attached to them and were not fetched again. C-001, C-002 and C-003 were re-read for the smearing, q grids, relaxation, supplement thickness series and the 46 nm film.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, C-01 | 0.05 Ry = 0.68 eV; 34 times 20 meV | 0.680 eV; 34 | 0.05 x 13.606; 680/20 | yes |
| I-1, D-01 | λ factor 2.5 (1.97 against 0.78) | 2.1 (1.97 against 0.95) | Ruf's cell is -4.7% [001]; the matching film is 3 nm (-4.65%) | no, corrected |
| I-2, D-02 | -35%, +41%, -14% | -35.0, +40.6, -14.4 | (calc - meas)/meas | yes |
| I-2, D-02 | µ* 0.23, 0.27, 0.24; 20/30 ratio 2.2 | 0.230, 0.271, 0.243; 2.16 | Eq. (3) solved for µ*; 2.77/1.28 | yes |
| D-02, D-06 | 5.7 K at µ* 0.20; bound 0.215; 4.7 K | 5.71; 0.215; 4.74 | Eq. (3), Table V | yes |
| D-01 | 0.045, 2.85, 0.79 K | 0.045, 2.85, 0.79 | Eq. (3) at µ* 0.25 | yes |
| B-02 | 0.77%, 0.59% | 0.77, 0.59 | (6.51-6.46)/6.46; (6.51-6.472)/6.472 | yes |
| A-02 | -4.54%, -4.73%, +2.27% | same | Table I | yes |
| C-06 | 1.84 K per %, R² 0.99, residual 0.28, intercept -2.9 | 1.84, 0.987, 0.28, -2.90 | least squares on four (110) rows | yes |
| C-05 | 2.8, 3.1, 3.2, 2.9; 2.5, 2.8 | 2.75, 3.08, 3.21, 2.88; 2.46, 2.80 | Fig. 6 values / strain | yes |
| D-03 | 2.53, 2.45 K | as read | Fig. 8(a) image looked at again | yes |

## 3. Quotations

All 39 claim texts were matched against the column-order text: 34 exact, 2 as words only and 3 not found before repair. A-11, C-04 and E-01 were checked by hand against the paper; the differences are hyphenation at line breaks, symbols and superscript layout. Text extraction had dropped λ, ≥ and ≤ from C-04, D-01, D-02, D-08 and D-10; they were restored, so the tool can report these as matching on words only.

## 4. Consistency

No claim differed between block, synthesis table and `claims.json` before repair. `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | Plotted branches are real, R mode well above zero; our 4x4x6 grid is denser than the earlier 2x2x3 | no | answered with evidence; wording narrowed; verdict and severity kept (broad smearing untested) | — |
| D-01 | The values are reported as calculated; Ruf used a coarser grid and dropped modes | partly | comparison corrected to the 3 nm cell; kept | — |
| C-03 | "Needed" is not "enough"; a methods remark | no | verdict Contradicted to Unsupported; severity Major to Minor | Sec. IV, p. 6 states necessity only, which the earlier relaxed-but-unstable cells do not refute; Sec. VII reports stability as a calculated result and does not repeat the explanation, so every conclusion stands without the sentence |
| D-02 | 40% is good for McMillan estimates; Sec. VI.A says Tc depends on µ* | partly; abstract and Sec. VII drop the caveat | kept Major; confidence High to Medium, since experts may weigh "agree well" differently | — |
| E-03 | Strain tuning is shown with earlier work; calculations support phonons; "other thin films" is outlook | yes, I-3 | none (headline claim holding only in narrower form is Major) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ruf's λ (-4.7% strain) was compared with the 20 nm film | compared with the 3 nm film: factor 2.1 | group_D, synthesis | D-01 | no |
| 2 | Omitted that the earlier calculations used coarser q grids; Ruf's called "dense" | stated | group_C, group_D, ref_18, methods, synthesis | C-01, D-01 | no |
| 3 | "Cannot display an imaginary branch" overstated | path frequencies are real; limits of the plot stated | group_C, methods, synthesis | C-01 | no |
| 4 | C-03 treated insufficiency as contradicting necessity | Unsupported, Minor; moved from Major problems to Section 4; Major problems renumbered | group_C, ref_18, ref_23, synthesis | C-03 | yes |
| 5 | D-02 confidence too high | Medium | group_D, synthesis | D-02 | no (confidence) |
| 6 | Symbols missing from claim texts | restored | registry, group_C, group_D | C-04, C-05, D-01, D-02, D-08, D-10 | no |
| 7 | Verification line "partial" although all sources are confirmed | "all" | synthesis, run.json | — | no |

Final sweep: no source is marked as an error; a search of the phase files found no remaining use of the superseded factor or of C-03 as Contradicted.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-004, C-006 and C-009 were read as abstracts only, and several sources as preprints (see Limits in the synthesis).
