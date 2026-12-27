# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookup (`verify_citations.py`) on C-001 to C-011: 11 matches (the record for C-010 lists no authors). For C-003, C-004 and C-009 the script did not find the title in the short reference string; authors, year and the returned titles were compared by hand. Quotations for C-001 to C-004, C-006, C-008 and C-009 were re-matched against the saved source texts; C-005 by hand (the layout text splits it; a plain extraction matches); C-007 against the arXiv abstract opened here.

No source was found in error. Two entries were added for correction notices that the review names and had not listed; they were not read.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | correction to Zaki et al. | metadata | could not open | none | listed as unverified; nothing rests on it |
| C-011 | publisher correction to Willsch et al. | metadata | could not open | none | listed as unverified; nothing rests on it |

Valid: C-001 to C-009 (9 sources). One wording refinement, not a citation error: the statement that vortex stray field alone gives no nonreciprocity comes from the modelling in C-001, and B-04 and the synthesis now say so.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01 | η = 9.8 % | 9.83 % | 6.3/64.1 | yes |
| D-07 | 82 GHz | 82.2 GHz | 2e × 170 µV / h | yes |
| D-09 | 2000 G is about 6 GHz; 82 GHz needs 2.9 T | 5.6 GHz; 2.94 T | 0.2 T × 28 GHz/T; 82.2/28 | yes |
| E-08 | effective I2/I1 ≈ -0.28, c = 0.98 | -0.284, 0.984 | c = 0.3(40² × 0.002 + 20² × 0.0002); Fourier sum of sin θ(φ), φ = θ + c sin θ, plus 0.1 | yes |
| D-08 | IcR ≈ 100 µV; ratio about twice 0.87 | about 105 µV; 170/105 = 1.6 | 35 µA × 3 Ω (slope of Fig. 2a) | yes, as an order estimate |
| Methods Topic 2 | effective thickness about 16 nm | 16 nm | Φ0/(78 G × 16.7 µm) | yes |
| B-05 | maxima near -2 and -5 G; η(-8 G) = -10 % | same | Fig. 2c-d images, pixel positions | yes |
| B-08 | filtered η at 0 G about 2 % | 2.2 % at 0 G, about 3 % at +3 G | Supp. Fig. 3a, (31.3 - 30.0)/61.3 | yes |
| C-03 | peaks -0.07 and -0.13; nodes -1.08, +0.90; η at zero flux about 2 % or less | -0.07, -0.12; -1.09, +0.89; about 1 % | Supp. Fig. 3c-d images | yes |

## 3. Quotations

All 37 claim texts were matched against a plain `pdftotext` extraction: 33 exact. A-01, C-01, D-02 (with an ellipsis) and F-02 were not matched because of line breaks, symbols and the ellipsis; all four were checked by hand and are verbatim.

## 4. Consistency

Verdicts, severities and confidences in the blocks, the synthesis table and `claims.json` were compared by script after the changes; `claims.json` was rebuilt from the blocks. F-01 and F-02 carried Blocked by lines although each fails on its own grounds; the lines were removed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-01 (Critical) | A remanent or uncompensated moment at the interface would give a zero-field diode in Eq. (1) (Fig. 2e shows m+ ≠ 0) | yes: the stated model has no such moment, and no control tests one | none; strongest reading reworded | — |
| B-03 | Stable over 5,000 cycles and to 5 K; field-zero cooled | yes | none | — |
| B-04 | Bulk crystal is centrosymmetric and the device was zero-field cooled | yes | none | — |
| B-05 | The text numbers are a slip; the figures still show offset envelopes and an antisymmetric η | partly | severity lowered to Minor | Fig. 2c-d: offset and approximate antisymmetry hold about -4 G, so no conclusion changes with the corrected numbers |
| B-07 | Offset is measured and the model produces one | yes | none | — |
| B-08 | The filtered envelopes are still offset, so the offset does not depend on the fast component | no | verdict lowered from Contradicted to Partially Supported (confidence Medium); severity stays Major | Supp. Fig. 3a, solid curves: the offset survives; the zero-field size does not |
| C-03 | The simulation is meant to show the sense of the offset | yes | none | — |
| D-02 | The paper says only that the data are consistent with and support magnetism | yes | none | — |
| D-06 | Feature follows Ic and is not a junction cavity mode | yes | none | — |
| D-08 | The frequency is a material parameter and R was not printed | yes | none | — |
| D-09 | Offered as a natural explanation, not a measurement | yes | none | — |
| E-05 | Control simulations in Supp. Fig. 8 | yes | none | — |
| E-07 | No 0-π signature in the temperature data | yes | none | — |
| E-08 | Fig. 4g-h has half steps with intrinsic 0.1, and the printed coupling does enlarge the harmonic | partly | verdict lowered from Unsupported to Partially Supported; severity stays Major, since the fitted +0.7 is not reached | Fig. 4g-h and Eq. (S10): an enhancement in magnitude holds; its size is not shown |
| E-09 | Parameters are rescaled near the node | yes | none | — |
| F-02, F-03, F-04 | Worded as suggestions or a route | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-05 rated Major although the corrected numbers leave conclusions standing | Severity Minor; moved to minor points | group_B, synthesis | B-05 | no (severity only) |
| 2 | B-08 did not answer the surviving envelope offset | Verdict and confidence changed; reply added | group_B, synthesis | B-08 | yes |
| 3 | E-08's own estimate showed an enhancement while the verdict was Unsupported | Verdict changed; reading narrowed | group_E, synthesis | E-08 | yes |
| 4 | Blocked-by lines on claims that fail on their own | Removed | group_F | F-01, F-02 | no |
| 5 | Modelling result in C-001 not identified as modelling | Wording | group_B, synthesis | B-04 | no |
| 6 | Two correction notices named without citation entries | C-010, C-011 added as unverified | citations.json, synthesis | none | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 and C-011 (correction notices on two of the paper's references); only the statement that such notices exist rests on them.
