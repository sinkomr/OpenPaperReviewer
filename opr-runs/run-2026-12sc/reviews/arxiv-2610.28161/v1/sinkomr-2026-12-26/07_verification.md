# Verification log

Done in a fresh context: yes
Web access: yes (record lookup by `verify_citations.py`; source texts were the copies read in Phase 4)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Arnaboldi et al., arXiv:1011.5415 | full_text | error | misattributed | year in the reference corrected from 2011 to the arXiv record's 2010; argument unaffected |
| C-007 | Carlin et al., arXiv:2409.13226 | full_text | error | other | recorded quotation was a title from the source's reference list; replaced with a sentence of its text; argument unaffected |

Valid: C-001, C-002, C-003, C-004, C-006, C-008 (6 sources). Records: 7 matched, 1 mismatch (C-005, year). C-008 has a registered correction, not read.

## 2. Numbers

All degeneracy and refit calculations were redone independently from Eq. 4.11 and the rounded values of Table 4 (numpy; the model was rebuilt from the three-node rate matrix, and sources fitted on noise-free curves).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Methods topic 2; I-1; C-01: size of degeneracy | 9 observables, 10 unknowns (one direction) | 7 observables, 10 unknowns (three directions) | total numerator (s+1/τn′)N_A + (s+1/τℓ)N_B has 4 coefficients; Jacobian rank 7 | no: corrected |
| same: one-direction example (Gec/Ce 0.11–0.48, a2 286–67, b2 0.071–0.017) | identical pulses | identical to <1e-14 | Newton solution at fixed Gec/Ce | yes (a sub-family) |
| same: "ξ, ε, η change little" | little change | ε 0–1, η 0.01–1, ξ 0.004–0.069 | scan of the full family with non-negative sources | no: corrected |
| same: peak A/B stable | stable | 82–84, 3.0–3.2, 1.6–1.8 | same scan | yes |
| same: τn′ replaced, only b1–b3 refitted | about 3 % of Part B; S 0.059, 0.006 | misfit reproduced, but b1 and b3 come out negative (ε<0, η>1) | least squares | numbers yes, method no: redone with all ten parameters positive |
| same, redone | — | residual ≤0.03 % of peak (NaIce2), ≤0.45 % (NaIce6) at 10^4–10^5 ms; NaIce2 S = 0.35, 0.17, 0.059, 0.006 | Levenberg–Marquardt on the total pulse | conclusion holds |
| C-03: lower limit on τn′ | a lower limit is established | pulses reproduced to ≤1.6 % of peak at 100 ms | same | no: corrected |
| Methods: Ca/Cc | 0.64, 1.4 | 0.64, 1.42 at quoted values; 0.6–4 over the family | Gac/Cc ÷ Gac/Ca | yes, range added |
| B-02: peak A/B and Efit | 82.95, 3.18, 1.78; 12.95, 1992, 275 | same | Table 4 into Eq. 4.11 | yes |
| B-05: thermal times, lifetime ratio | 0.62, 3.5, 14.8 ms; about 950 | same; 2960/3.12 = 949 | eigenvalues | yes |
| C-08: S ratio | 7.5 | 0.172/0.023 = 7.48 | | yes |
| C-10 | 28, 49 | 28.2, 49.2 | 83.7/2.97, 83.7/1.7 | yes |
| C-02: LY/κ | 0.75, 0.6, band at 0.8 | 0.75, 0.58, 0.78 | r/(1+r) | yes |
| I-2, D-01: Fig. 6a ranges | neutron 170–240 mV, e−/γ 310–2100 mV; A/B 0.85–2.15 and 2.4–4.3 | same, ten points each | Fig. 6a re-read at 300 dpi | yes |

The image `figures/fig6a_energy_ranges.png` showed a corner of page text and not Fig. 6a; it was cropped again from the PDF.

## 3. Quotations

The 37 claim texts were matched by `build_claims.py`: 31 exact, 2 as words only (C-09, E-07), 4 not found (C-05, D-01, D-02, D-05). All six were compared by hand with the layout text of p.13–16 and are verbatim; the misses come from subscripts, fractions and page breaks. Quoted passages in the scrutiny, Methods and synthesis were matched the same way. One was not verbatim: the quotation from [16] in A-01 ("the carrier and the crystal" for "the carrier and the absorber crystal"); corrected.

## 4. Consistency

No difference between blocks, Appendix A and `claims.json` before the changes below. `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01, E-07 (I-1) | The paper states strong degeneracies and uses Bayesian sampling that accounts for correlations (Sec. 5, p.11) | no | answered: quoted errors are far narrower than the degeneracy, priors are not reported, and the results are presented as physical | — |
| C-03 | Only "very long" is claimed | partly | answered with evidence: much shorter values fit too | — |
| C-05, C-07 | The separation is so large that details do not matter | partly | answered: a separation holds, its size and origin do not | — |
| C-08 | The ratio agrees with the carrier optics | yes (C-09) | none | — |
| A-04 | This reports an earlier observation that motivates the work | yes | none: Sec. 6 claims to explain it | — |
| B-05, E-01, E-06 (I-3) | "Can explain" is modest and the model has the extra exponential | yes | none | — |
| C-02 | NaIce2 A/B is 84 and stable | yes | none | — |
| D-01, E-08 (I-2) | The e−/γ ratio rises toward low energy | yes (D-01) | none | — |
| D-04 | The paper says more data are needed (p.15) | no | answered: Sec. 6 still counts the outlier toward a demonstration | — |
| E-03 (I-4) | Time scale, carrier dependence and neutron tags support a light origin | yes | none | — |
| E-04 (I-5) | Priority is meant for nuclear recoils via carrier light | yes | none | — |

No severity was lowered.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Degeneracy counted as one-dimensional, treating the two pulse parts as separately observed | three-dimensional; table of allowed ranges | 05, 06, group_C, group_E | C-01, C-04, C-06, C-08, E-07 | see 3, 4 |
| 2 | τn′ test gave negative efficiencies, and a lower limit on τn′ was asserted | redone with positivity; no lower limit claimed | 05, 06, group_C | C-03, C-05 | no |
| 3 | C-06 judged Supported although neither efficiency is determined | Unsupported, Major, High, blocked by C-01 | group_C, 06 | C-06 | yes (was Supported, none, Medium) |
| 4 | C-04 rested on a small ε that is not determined | Unsupported, Major, High, blocked by C-01 | group_C, 06 | C-04 | yes (was Partially Supported, Minor, Medium) |
| 5 | "ξ, ε, η survive" in I-1 and Section 2 | only the peak ratio and a large time-scale separation survive | 06 | — | no |
| 6 | Figure crop showed page text | cropped again | figures | D-01 | no |
| 7 | Misquotation of [16] | corrected | group_A | A-01 | no |
| 8 | C-005 year; C-007 quotation | corrected | citations.json, 06 | E-04, D-05 | no |
| 9 | A-02 (Contradicted) had no Basis line | added | group_A | A-02 | no |
| 10 | Citation verification marked partial although every tabled source was opened | set to all | 06, run.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its uncorrected form.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in the citations table; all eight are confirmed or corrected. Recalled, unverified values remain behind the heat-capacity flag (Methods topic 2, synthesis Section 7) and the sapphire reflectance remark (A-05 alternatives); no verdict rests on them. [18] was not opened (B-04 is a numerical check of the appendix, not of [18]).

Not rechecked: the transmittance read from Fig. 3 (A-05, Minor).
