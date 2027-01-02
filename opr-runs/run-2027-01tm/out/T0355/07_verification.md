# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Every outside source cited in phases 1 to 6 has an entry in `citations.json`. The record lookup matched all nine (first author and year; titles with markup compared by hand). Quotations of the eight opened sources were found in the downloaded copies.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Bi et al., Infrared Phys. Technol. 132, 104765 (2023) | metadata | could not open | — | keep as unverified; E-09 stays Cannot Evaluate |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009 (8 sources). Read for the Major findings and Contradicted verdicts: C-001 (Fig. 4c, Fig. 5c and text), C-004, C-008, C-009.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03 (F/3, Bi2Te3; Sb2Te3) | -4; +50 | -2 to +5 at z_Te 0.210-0.212 (about -3.4 at 0.2097); +50 to +57 | 52(1+2cos 18πz_Te) + 2f_M cos(18π·0.400), f_Bi = 83, f_Sb = 51 | partly; range now stated |
| Topic 4, table | 42 values | 40 agree; two differ by 1 point | thin-film formula, n_s = 1.40, d = 20 nm, 8-13 um mean | fixed |
| Topic 4, E-07, I-1: Sb2Te3 minus Bi2Te3 | 9-19 points (ε∞ ≤ 50) | 13-21 points | same formula, m* 0.07-0.15, ε∞ 1-50 (9 points only at ε∞ = 85) | no; fixed |
| F-02 (former issue I-3): FOM ratios | 2.3-2.7 | 2.28, 2.74 | 12.2/5.35, 14.8/5.41 | yes |
| F-02 (former issue I-3): margin | 1.6 "rather than about 4" | 1.59 rather than 2.49 | 2.35/1.48; 2.35/0.942 (best value the paper quotes) | no; fixed |
| F-01 | 2.36×10^-2; 1.2×10^-2 absolute | 2.36×10^-2; 1.21×10^-2 | σt/(-ln T), T = 0.923 or 0.923×0.927 | yes |
| F-04 | 2.1×10^-3 | 2.10×10^-3 | same, x = 0.62 | yes |
| C-05 | 630; 400 cm²/Vs | 623; 400 | σ/(ne) | yes |
| E-04 | factors 6.3, 1.16, 2.7 | 6.30, 1.16, 2.68 | 945/150; 92.3/79.4; 20.6/7.7 | yes |
| G-03 | about 30 times | 33 (300 K), 24 (2 K) | 5×10^20 / 1.5×10^19 or 2.05×10^19 | yes |
| B-09 | µB ≤ 0.062 | 0.0624 | 624 cm²/Vs × 1 T | yes |

Ref. 16 Fig. 5c (bars) and Fig. 4c (about 44 and 33) were looked at again and agree with the values used. Eq. 1 was looked at on the page image and is as the review describes.

## 3. Quotations

All 43 claim texts were matched against the paper's text: 41 exact, 2 as words only (A-02, C-06, because of numbers and symbols; both checked by hand and verbatim), none missing.

## 4. Consistency

`claims.json` was built from the registry and the blocks with `build_claims.py`. The synthesis appendix was updated for the two severity changes; `validate_review.py` compares the three.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-03 | The paper says density "is not the only factor" (p. 9), and its abstract and conclusion attribute the tuning to band engineering, which the data show | partly | none: the claim is a headline claim, and the rubric makes a narrowed headline claim Major. The effect on the paper's other conclusions is limited to this wording | — |
| E-07 | εopt is taken from a previous report and labelled as such in the abstract and conclusion | yes, E-07 and E-08 | none: the conclusion goes on to call εopt essential without measuring it | — |
| G-02 | Ref. 16 gives the physical basis for raising εopt and τ, and Sb2Te3 has the best σ and T | yes | none | — |
| F-02 | Sb2Te3 still exceeds every corrected value, and neither abstract nor conclusion makes a benchmark claim | yes, in part | severity lowered, Major to Minor | p. 10, FOM paragraph ("compared to all other samples, outperforming values reported in materials such as"): the ranking survives the corrected numbers on the paper's definition; Abstract and Conclusions (pp. 2, 10) rest nothing on the benchmark |
| G-03 | It is a proposal that "warrants further investigation" | partly | severity lowered, Major to Minor | Conclusions, p. 10, "and warrants further investigation": the sentence states that it is untested, and no result or other conclusion depends on it |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Margin over the best earlier FOM given as "about 4" | 2.5 times on the paper's list, 1.6 corrected | group_F, 06_synthesis | F-02 | no |
| 2 | Contrast in the thin-film estimate given as 9-19 points | 13-21 points, model overshoots the observed 8.8; two table cells corrected | 05_methods, group_E, 06_synthesis | E-07, G-02 | no |
| 3 | Structure factor of (009) in Bi2Te3 given as a single value, -4 | range -4 to +5 (near cancellation) | group_A | A-03 | no |
| 4 | Like-for-like limit of the FOM benchmark not stated: ref. 16 normalisation unstated, and it reports both selenides above 90 % transmittance | added | group_F, ref_16, 05_methods, 06_synthesis | F-02 | no |
| 5 | Second Bi2Te3 model in C-008 not mentioned | added; order of ε values unchanged | group_E, citations.json | E-08 | no |
| 6 | F-02 severity | Major to Minor | group_F, 06_synthesis | F-02 | no |
| 7 | G-03 severity | Major to Minor | group_G, 06_synthesis | G-03 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (ref. 35), on which only the Cannot Evaluate verdict of E-09 rests. Ref. 16's supplementary information was not opened; C-06 (Cannot Evaluate) and the limit noted under F-02 depend on it.
