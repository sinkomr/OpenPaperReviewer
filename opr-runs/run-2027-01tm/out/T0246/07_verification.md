# Verification log

Done in a fresh context: yes (a separate agent with the skill, the output files and the paper, not the reasoning behind them)
Web access: yes (through the session's proxy; some hosts refused, not worked around)

## 1. Sources

`verify_citations.py` on `citations.json`: 16 of 16 records match (first author and year; titles compared where the reference gives one).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Paul et al., Phys. Rev. B 112, 094427 (2025) | metadata | could not open | | stays unverified; E-05 stays Cannot Evaluate |
| C-013 | Gautam et al., J. Solid State Chem. 354, 125740 (2026) | metadata | could not open | | stays unverified |
| C-016 | Singh et al., J. Appl. Phys. 139, 225103 (2026) | metadata | could not open | | stays unverified |

Valid: C-001 to C-011, C-014, C-015 (13 sources). Quotations of C-002, C-004, C-005, C-006, C-007, C-009, C-011 and C-015 were matched mechanically in the downloaded copies; C-003 and C-008 by hand across line breaks; C-001, C-010 and C-014 against the abstracts at OpenAlex, fetched again. The sources behind Major findings (C-004, C-005, C-009, C-015) were opened. C-015 models strongly inhomogeneous semiconductors; two sentences that applied it more broadly were narrowed.

The record check of the remaining bibliography (Phase 1) was not re-run.

## 2. Numbers

Fig. 5(c) was also re-read by eye from a 700 dpi render, and Figs. 2 to 5 were compared with the recovered points.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, I-1 | Eq. (4) at 3 K: −0.048, −0.058, +0.020 µΩ cm | same | Fig. 5(c) values in Eq. (4), SI | yes |
| D-04, I-1 | 10 K, 8.9 T: −0.38; 300 K, 5 T: −6.1 µΩ cm | −0.38; −6.05 | same | yes |
| D-04, I-1 | zero-field ρ 36, 60, 69, 53 µΩ cm at 30, 50, 100, 300 K | 36.3, 59.7, 69.5, 52.8 | 1/[e(ne µe + nh µh)] | yes |
| D-04, C-09 | MR 4.9% (3 K), 0.5% (100 K), H^2 | 4.91%, 0.52%, exponent 1.96–2.00 | inverse of isotropic two-band σ tensor | yes |
| D-05, I-1 | alternative sets within 0.006 µΩ cm | 0.0056, 0.0048 with refined values; the printed (0.79, 45) set gave 0.008 | max difference over 0–9 T | corrected (values) |
| D-05 | rounded mobilities give −0.17 µΩ cm at 9 T | −0.173 | Eq. (4) | yes |
| D-06 | compensated pair ne ≈ nh ≈ 2e20 fits | no: equal densities give a straight line | R∞ − R0 = ne nh (µe+µh)² / [e(nh−ne)Σ²], Σ = ne µe + nh µh | **no** |
| C-04 | exponents 1.47 (0–3 T), 0.88 (3–9 T) | 1.47, 0.88 | A + B H^n refit | yes |
| C-08 | MR at H/R = 2500: 3.9–4.4, 3.6, 2.4% | 3.9–4.4, 3.6, 2.4 | recovered points | yes |
| B-02 | RRR 3.41, 3.31 | same | 70.9/20.8, 76.8/23.2 | yes |
| B-04 | α = 2.185 | 2.185 | refit 3–40 K | yes |
| B-06 | A ≈ 129 µΩ cm | 128.7 | 53.4 / 0.416 | yes |
| B-08 | 5 T MR −1.7% at 99 K | −1.68% | Fig. 2(b) points | yes |
| A-06 | no La–La vector of 8.32 Å along a | 5.96–6.06, 8.41–8.52 Å | Pbcm operations on Table II | yes |
| D-01 | apparent densities 2.7, 3.2, 1.6e22 cm^-3 | 1.58e22 at 300 K from −0.197 µΩ cm at 5 T; others likewise | n = B/(e ρxy) | yes |

## 3. Quotations

`build_claims.py` matched 48 of 50 claim texts exactly. A-09 and C-03 are split by column breaks; both were checked by hand in `paper.txt` and are verbatim.

## 4. Consistency

Scrutiny blocks, the synthesis appendix and `claims.json` were rebuilt and agree after the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 | H ∥ a visibly straightens at high field | yes, narrowed form kept | none | — |
| C-08 | The paper already says the deviation is "slight" and grows with temperature; the violation stands for H ∥ a | partly | severity lowered, Major to Minor | Sec. III.C, "a slight deviation from this scaling is observed"; the abstract's violation stands on Fig. 3(c), and the inference drawn from it is rated under C-09 |
| C-09 | Multiple bands are shown independently by the Hall curvature; the text says "suggests" | yes; the claim is "corroborated by" the violation, which does not identify the mechanism | none | — |
| D-04 | The plotted fit curves follow the data | yes: the printed parameters do not produce those curves; ρ(T) comparison caveated | answered with evidence | — |
| D-05 | The authors may have constrained the fit with ρ(T) | yes: one parameter is still free | none | — |
| D-06 | Nonlinear ρxy itself shows nh ≠ ne, and an upward bend shows nh > ne | no; the review's compensated counter-example was wrong | verdict changed, Unsupported to Supported | Eq. (4) with Fig. 5(b): the curvature has the sign of nh − ne, so the inequality holds for every two-band set that fits; only the ratio is open |
| D-07 | The trend is in Fig. 5(c), and the curves not matching does not show the opposite trend | no | verdict changed, Contradicted to Unsupported; severity stays Major | Fig. 5(c) shows the trend, but its parameters do not regenerate Fig. 5(a,b) |
| E-02 | The wording is hedged ("possible"), and Sec. III.C asks for more work | yes: "strongly indicates" is stronger than the data | none | — |
| E-03 | All fits give small densities | no | answered with evidence: a set with nh = 1.0e22 cm^-3 also matches the 3 K curve | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A compensated pair was said to fit the curved 3 K Hall data; it gives a straight line | Block rewritten; synthesis no longer calls "uncompensated" undetermined | group_D, synthesis | D-06 | yes: Unsupported/Major to Supported |
| 2 | Parameters that do not regenerate the curves were treated as contradicting the trend | Trend rated not established | group_D, synthesis | D-07 | yes: Contradicted to Unsupported |
| 3 | Severity of the location of the Kohler deviation too high | Lowered; reason added | group_C, synthesis | C-08 | severity: Major to Minor |
| 4 | Alternative parameter sets printed too coarsely to meet the stated 0.006 µΩ cm | Refined values; large-density set added | group_D, synthesis | D-05 | no |
| 5 | Missing caveats on the ρ(T) and MR comparisons; apparent single-band density not labelled as such | Added | group_D, group_E | D-04, E-03 | no |
| 6 | Disorder model for semiconductors applied as if it covered this metal | Narrowed | group_E, synthesis | E-02 | no |
| 7 | Ref. 29 not noted as observing no nodal-line features | Added | group_D | D-10 | no |
| 8 | Ref. 18 described from its record without a citation entry | Sentence removed | group_B | B-07 | no |
| 9 | Ref. 28 missing from the references summary; stray page number in ref. 13 entry; doubled "et al." | Fixed | synthesis, citations, 04_references/ref_13 | none | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (ref. 14; E-05, Cannot Evaluate), C-013 (ref. 23; references summary only), C-016 (published version; the notice that it was not reviewed). No Major finding rests on an unverified source.

Verdicts after verification: 18 Supported, 13 Partially Supported, 9 Unsupported, 8 Contradicted, 2 Cannot Evaluate. Severity: 0 Critical, 7 Major, 25 Minor.
