# Verification log

Done in a fresh context: yes. An earlier verification pass had been cut off by a usage limit after editing files and left no log; its edits (read from its edit script) were checked here as ordinary content and are listed in Section 6.
Web access: yes

## 1. Sources

Record lookup (verify_citations.py): 10 of 10 records match. Abstracts of C-001, C-002, C-004, C-005 and C-008 were fetched again (OpenAlex, Semantic Scholar) and contain the recorded quotations or the statements attached to them. C-003 and C-006 were checked against the downloaded texts.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Martin-Linares et al. 2020 | abstract | error (found by the earlier pass), then valid as reworded | unsupported | A-07 sentence reworded; status corrected |
| C-005 | Wei et al. 2023 | abstract | error (found by the earlier pass), then valid | misattributed | author list corrected; status corrected |
| C-007 | Kang et al. 2025 | metadata | could not open | — | stays unverified; no verdict rests on it |
| C-009 | Audoly and Hutchinson 2016 | metadata | could not open | — | stays unverified; no verdict rests on it |
| C-010 | iDICs guide 2018 | metadata | could not open | — | stays unverified; P-14 marked unverified judgement |

Valid: C-001, C-002, C-003, C-006, C-008 (5 sources).

## 2. Numbers

Figure values were read again from Figs. 1(c), 1(d), 4(a), 4(b) and 4(c).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, I-2: width exponent | -0.30 ± 0.07 | -0.30 ± 0.06 | log-log least squares on means of loading and unloading at x = 0.0815, 0.131, 0.148, 0.194, 0.227: y = 0.662, 0.558, 0.503, 0.520, 0.479 | yes |
| D-03: range and ratios | factor 2.7; predicted 1.65, observed about 1.4 | 2.8; 1.67; 1.38 | 0.227/0.0815; √2.8; 0.662/0.479 | yes, within reading error |
| I-2: -1/2 not excluded | stated | best -1/2 line differs from the means by 0.02 to 0.07, comparable with the error bars (about ±0.06) | chi-square about 3 for 4 degrees of freedom, approximate | yes |
| I-2: coefficient at 35 °C | about three times | 0.10 against 0.03–0.045 | Fig. 4(b) inset | yes |
| I-3: model stresses | 0.12 MPa at 40 °C; peak 0.70 at 25 °C | 0.115; 0.70 | Fig. 4(c) inset | yes |
| I-3: measured stresses | 0.035–0.039; about 0.30 MPa | same | Fig. 1(d) | yes |
| I-3: residual strain | 0.21, 0.11, 0.07 between about 30 and 36 °C | same | Fig. 1(c) | yes |
| B-03 | about 12% below | 11.8% | 1 - 1.94/2.2 | yes |
| C-03 | up to about 0.25 | 0.25 | 2.15 - 1.90 (values from the extraction) | yes |

## 3. Quotations

Claim texts (build_claims.py against raw.txt): 23 of 27 matched exactly. Checked by hand and found verbatim: A-01 (hyphenation "phaseboundary"), A-05 (the ellipsis omits the figure and supplement reference), D-02 and E-01 (symbols). Quoted strings in the scrutiny blocks, methods and synthesis were matched mechanically. One shortened quotation in E-02 ("observed between Tc and TNI") was not verbatim and was corrected. The remaining non-matches are the A-05 claim with its ellipsis and a quotation from source [1].

## 4. Consistency

claims.json was rebuilt from the registry and blocks. Synthesis table rows for D-01 (confidence) and D-03 (severity) were updated with the blocks. The validator result is the final check.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 (Major) | Appendix A gives the mechanism (Eq. A3), the parameters and Fig. S7 are in the supplement, and the measured stress peak and plateau in Fig. 1(d) is what a nonconvex response looks like | yes: rate-dependent drawing is an alternative, and the verdict is Cannot Evaluate, not a finding of error | none | — |
| D-01 (Major) | p.3 says openly that the coefficient is estimated from the profiles and calls the profile a reference | partly: the summary says regularization 'determines' the width and the abstract 'accounts for' it, with no independent test | severity kept; confidence High to Medium, since experts may weigh a fitted description differently | — |
| D-03 (Major) | the text says only 'broadly', states the constant-coefficient assumption, and the points agree with -1/2 within their error bars | yes, the block concedes that -1/2 is not excluded | severity lowered to Minor | p.4, "broadly follow the inverse-square-root scaling" and "The reference exponent assumes limited variation"; Fig. 4(a) error bars. The abstract and summary rest nothing on the exponent, so they stand with that caveat |
| E-02 (Major) | p.4 calls the switching description idealized, and Appendix D says recovery also needs an accessible path and driving force | yes, I-3: the stated idealization does not disclose that the localized branch unloads about three times above the measured stress | none | — |
| C-05 (Major before the earlier pass) | p.3 defines Δgc openly at the measured stress and the sentence asserts no cause | yes | severity lowered to Minor by the earlier pass; agreed on re-rating | p.3, Eq. (4) and the definition of Δgc before it; Appendix B (reverse-transformation resistance). Clearer wording and a rate caveat leave the conclusion standing |

## 6. Corrections made

Rows 1–7 are the earlier pass's edits, identified from its script and checked here; rows 8–11 are from this pass.

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-05 rated Major, with a separate main problem; the sign wording was called reversed outright | Minor; wording described as confusing unless it means resistance; main problem moved to minor points and later items renumbered | group_C, 06 | C-05 | no |
| 2 | A-07 attributed hysteresis with shape recovery to [C-004] | reworded to rate-dependent hysteresis | group_A, citations | A-07 | no |
| 3 | [C-005] given as "Chen et al." with an incomplete author list | Wei et al., full author list | 01, 06, citations | C-02, C-05 | no |
| 4 | D-01 and D-03 did not record the paper's own caveats or the error bars | added; D-03 summary and I-2 reworded | group_D, 06 | D-01, D-03 | no |
| 5 | E-02 did not record Appendix D's further condition | added, with why the stress mismatch still matters | group_E, 06 | E-02 | no |
| 6 | the correction marker on [C-003] was not recorded consistently | noted; the notice itself was not opened | ref_12, citations | F-02 | no |
| 7 | synthesis source table showed C-004 and C-005 as confirmed | corrected | 06 | — | no |
| 8 | D-03 severity | Minor (Section 5) | group_D, 06 | D-03 | no |
| 9 | D-01 confidence | Medium | group_D, 06 | D-01 | no |
| 10 | E-02 quotation shortened inside quotation marks | made verbatim | group_E | E-02 | no |
| 11 | A-06 said the source showed rate and temperature dependence of the stress response; the abstract reports temperature dependence only as a measurement of storage modulus | says rate dependent | group_A | A-06 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its erroneous form.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (the constitutive model's source, reference [8]; C-01 is Cannot Evaluate regardless); C-009 (basis of the gradient model, noted under D-01); C-010 (DIC reporting benchmark in item P-14 and methods Topic 2, marked as unverified judgement). The correction notice for [C-003] and its supplementary files were not opened; F-02 rests on the article text.
