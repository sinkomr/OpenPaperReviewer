# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error, and none cited in the review was unreachable beyond the access levels recorded.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

Valid: C-001 to C-010 (10 sources). Supporting text was compared in this phase with the working copies of C-001 to C-005 (preprints or PubMed Central manuscript); C-006, C-007 and C-008 against the OpenAlex abstract, C-009 against OpenAlex and Crossref, C-010 against the arXiv listing, all fetched again. Two descriptions of what a source says were tightened (corrections 9 and 10).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, E-02 | 0.5408 vs 0.0730, factor 7.4 | 0.5408 vs 0.0730 | Monte Carlo of Eqs. 1-2, windows 1.27, 15.75, 220.82 Ω | yes |
| E-02 | nonnegative priors, factor 6.6 | 0.363/0.0551 = 6.6 | same | yes (value of 0.36 now given as 0.363) |
| C-04 | 7.11e-4, 100 times low | 7.11e-4; ratio 103 | 0.5408 × 2/1521 | yes |
| I-3, A-06 table, measured | >0.999, 0.77, 0.37, 0.073, 0.0097, 0.00087 | same except 0.0098 at 3 Ω | Monte Carlo | corrected |
| I-3, A-06 table, ideal | 5.9e-3, 4.1e-5, 2.6e-6, 7.1e-8, 2.6e-9, 7.1e-11 | 5.9e-3, 4.3e-5, 2.2e-6, 6.7e-8, 2.6e-9, 7.0e-11 | direct integration; the old values at 0.3 and 1 Ω were Eq. 4 scaled | corrected |
| I-2, A-02 | 1 Ω arm fault: 1, 1 or 0, 40 Ω; all pass | same | S′ applied to δ = (1,0,0) against 1.27, 15.75, 220.82 Ω | yes |
| E-02, Table S1 | at most 45 times | 45.4 like with like; about 4000 for a variant row against the Design 1 series row | 7.677e-8/1.691e-9; 7.677e-8/1.850e-11 | statement qualified |
| D-05 | µ = 0.1 Ω: 2e-5 and 8e-4 | 6.6e-6 and 1.6e-4 | direct integration; small-window scaling does not hold at 0.1 Ω | corrected |
| A-09 | factor 19; 7.05e-8 vs 1.34e-8 | 19; same (exact integrals 6.7e-8 and 1.25e-8) | 760.5 × 40/1599 | yes; premise of p. 9 had been missed |
| A-04 | nonnegative prior gives larger small-window P(A) | smaller: 0.055 vs 0.073, 7.5e-9 vs 6.7e-8 | Monte Carlo | no, removed |
| B-05 | 0.99 µΩ/Ω; +0.86 and +6.5 µΩ/Ω | same | 1/1,006,706; Fig. 4 | yes |
| D-02 | 28.5-fold should be 2.85 | 2.85 | 1.469e-11/5.157e-12 | yes |
| D-04 | 46 and 19,000 | 45.5 and 19,100 | Table S1 | yes |

## 3. Quotations

All 30 claim texts were matched by script: 18 exact and 4 as words only. The 8 not matched (A-04, A-07, A-09, C-02, C-04, C-05, D-02, D-04) contain symbols or ellipses; each was read against the extracted text and no wording or location error was found. A-04 joins two places (p. 5 and p. 23), as its location says.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks; the script reports no mismatch. The synthesis table was updated to the new values for A-06, A-09, C-03, D-03 and E-02.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 (Critical) | The direction holds: the grounded-shunt measurement lowers P(A), by 7 measured and up to 45 in projection; p. 9 premise and variant rows of Table S1 give larger factors | partly | verdict Contradicted → Partially Supported; severity Critical → Major | Sec. IV.B p. 15 and SM p. 31 give 0.5408 and 0.0730, so a narrower form (a factor of about 7) stands; the rubric's Critical test needs no narrower form to stand. The larger factors do not rescue the wording: the sentence is about experimental comparisons |
| A-02 | P(A) is defined as the share of defect space inside the windows (SM pp. 22, 24) | partly | answered with evidence; unchanged (Major) | — |
| A-03 | At the projected floors the arm faults would be detected | yes | unchanged (Major) | — |
| A-05 | µ marks a phase transition; a mΩ threshold would be arbitrary (SM p. 28) | no | answered; unchanged (Major) | — |
| A-06 | Breakdown takes ρxx far beyond the ohm range (SM p. 26), so 1 Ω understates visibility and is conservative | no | block and I-3 rewritten; verdict and severity unchanged, confidence High → Medium | — |
| B-02 | The floor is a cited instrument property | yes | unchanged (Major) | — |
| B-05 | Offsets belong in an uncertainty budget | partly | answered; unchanged (Major) | — |
| C-03 | The sentence states only the value of the integral, which is correct | no: the objections were to its meaning, judged under A-02 | verdict Partially Supported → Supported; severity Major → none | SM p. 31 (0.0730), reproduced; meaning remains under A-02, A-06, B-05 |
| C-04 | The main text uses the direct integral, not the scaled value | yes | unchanged (Major): the scaled value is the only experimental support for a gain of orders | — |
| D-05 | Labelled theoretical, at ideal floors (Sec. IV.C) | yes | unchanged (Major); a statement about contacts corrected | — |
| E-01 | Star-mesh does lower P(A) for the measured device and two designs | yes | unchanged (Major) | — |
| E-03 | The 5σ statements refer to projections labelled as ideal | yes | unchanged (Major): the abstract does not say so | — |
| A-09 (Major) | The hypothesis is conditional on windows of similar magnitude in ohms (p. 9), where the factor is 760 | no | verdict Contradicted → Partially Supported; severity Major → Minor | Sec. III.B p. 9: "expected to take on ideally similar orders of magnitude". It is a stated hypothesis, not a conclusion; the conclusion drawn from it is judged under E-02 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-02 rated Critical although a narrower form stands | Partially Supported, Major; no Critical finding remains | group_E, synthesis, claims.json | E-02 | yes |
| 2 | A-09 ignored the premise stated on p. 9 | Partially Supported, Minor; issue I-6 removed, moved to Sec. 4 | group_A, synthesis | A-09 | yes |
| 3 | C-03 penalised for points judged elsewhere | Supported | group_C, synthesis | C-03 | yes |
| 4 | "Spare contacts of the shunt elements reach internal nodes": wrong for current terminals, which would add one RH | Design 2A protocols need nodes A and B, which have no contact; external-only series sets still pass 5σ (P ≈ 6e-9) | group_D, group_E, 05, synthesis | D-03, D-05, E-01 | D-03: Supported → Partially Supported, Minor |
| 5 | A-06 did not answer the paper's abrupt-transition argument | Argument stated and answered; confidence Medium | group_A, synthesis | A-06 | no |
| 6 | µ table and D-05 figures partly from small-window scaling | Recomputed | group_A, group_D, synthesis | A-06, D-05 | no |
| 7 | Nonnegative prior said to give larger P(A) | Removed; it gives smaller | group_A | A-04 | no |
| 8 | "No design favours star-mesh by more than 45" without the variant rows | Qualified as like with like | group_E, synthesis | E-02 | no |
| 9 | Companion guide said to verify "arrays and devices" | "devices" | group_A | A-03 | no |
| 10 | [13] advantage said to be "at equal bridge noise"; 5σ called the discovery convention on the strength of C-010 alone | Restated as each source shows | group_E | E-01, E-03 | no |
| 11 | "Each run starts with a high point" | True of the 78-element and Y-Δ runs only | 05 | B-04 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several were read only as abstracts (C-006 to C-010) or as preprint or accepted manuscript (C-002 to C-005), so what the published full texts say about a 1 Ω scale (A-05) or a 100 nΩ/Ω floor (B-02) remains unchecked. The line was changed from partial to all, the rubric's value when every source relied on was opened and confirmed.
