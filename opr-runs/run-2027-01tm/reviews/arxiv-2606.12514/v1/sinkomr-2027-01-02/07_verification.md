# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | van Ruitenbeek et al. 1987 | metadata | could not open | none | kept as unverified; B-06 stays Cannot Evaluate |
| C-006 | Oder and Maxwell 1965 | metadata | could not open | none | kept as unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004 (4 sources; arXiv versions; quotations matched in the text extractions, and the statements attached to them read in place). Records of all six citations and of the reference-list entries with identifiers match (`verify_citations.py`); no retraction or correction was reported.

## 2. Numbers

Recomputed with independent scripts from the vector paths of the PDF's Fig. 4(e,f), not from the review's extracted values.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, C-03 peak fields, p = 1–13 | 4.93 … 13.25 T | 4.93 … 13.25 T | argmax of each path | yes |
| C-03 values at 15 T | 0.17 … 0.71 | same | path end points | yes |
| C-03 derivative-only peaks, p = 9, 10, 12, 13 | 13.2, 14.7, 17.6, 19.0 T | 13.18, 14.65, 17.58, 19.04 T | B = 14.693 p·0.362·0.69 / 2.506 | yes |
| D-05 fitted masses, 5× and 10× at 12 T | 1.24, 2.51 m_e | 1.24, 2.51 m_e | least squares, one free amplitude, 28 points | yes |
| D-05 model peak and residuals | 0.72 K; 0.37, 0.27 | 0.725 K; 0.365, 0.274 | m = p × 0.362 | yes |
| D-03 α1 mass by fit range | 0.34–0.39 m_e | 0.336 (all), 0.392 (<5 K) | same | yes |
| D-03 largest residual of full-range fit | about 0.2 | 0.15–0.16 | same | no; corrected |
| Topic 2 filtering simulation | peaks 10.5–13.7 T; 0.5–0.95 at 15 T; mass shift ≤ 6 % | 10.5–13.7 T; 0.50–0.94; 0.341–0.376 against 0.362 | own FFT/IFFT code | yes |
| E-01 damping threshold | 0.38 K; 5×10⁻⁴ at 1 K | 0.380 K; 5.4×10⁻⁴ | 100·exp(−14.693 T_D 9.9/12) | yes |
| A-03 maximum of the derivative | 0.327 × (14.693 pm*/B) | 0.310 | max of (x coth x − 1)/sinh x | no; corrected |
| A-03 modulated fraction | 1.5 % | 1.47 % | 0.634 × 16/690 | yes |
| D-02 1× values | 0.48 at 0.98 K, 0.24 at 0.49 K | 0.483, 0.236 | path markers | yes |
| E-05 top of mass range | 4.7 m_e | 4.71 | 13 × 0.362 | yes |

New calculations added in this phase: (a) derivative-only amplitude at 15 T relative to the observed peak field, 0.72–0.98 for p = 7–13 at 0.25 m_e per index; (b) apparent mass of pure magnetic-interaction harmonics, fitting |d(R_T^p)/dT| at 12 T: 0.16 and 0.12 m_e per index at p = 5 and 10 for m = 0.362.

## 3. Quotations

All 26 claim texts were matched mechanically: 24 exact. C-03 and E-04 are split by a page or column break in the text extraction; checked by hand, both verbatim and correctly located. Source quotations for C-001 to C-004 match.

## 4. Consistency

`claims.json` was built from the registry and blocks; the synthesis table was updated for the three severity changes. No other difference in verdict, severity or confidence was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | SM IV says a quantitative comparison is not meaningful and that temperature and Dingle damping limit the gain | partly | none: p. 2 states a strong enhancement over conventional dHvA without the ΔT limit | — |
| C-03 | With the mass per index that the harmonics themselves show (0.25 m_e), the observed maxima are not below the derivative-only peaks | no | answered with evidence: the fall to 15 T is still too steep for p = 7–13; block and I-1 restated | — |
| C-04 | Fig. 4(b,c) show the change of weight directly, without the inverse transform | yes (breadth and missing control) | none; headline claim with a narrower form is Major | — |
| D-03 | The range 0.34–0.39 m_e brackets the quoted value and no conclusion states it | partly | severity lowered to Minor | Abstract and Conclusion (p. 5) state no mass value; the comb is judged in D-05, so what D-03 calls for is a wider uncertainty and a comparison |
| D-05 | The 5× and 10× curves give the same mass per index, equal to the published SdH α1 mass, so the comb is linear | no | answered with evidence and text narrowed; severity stays Major (headline; the comb on 0.362 m_e does not hold) | — |
| B-05 | The temperature dependence of the harmonics is not that of magnetic-interaction harmonics | no | severity lowered to Minor | Fig. 4(f), p. 4: equal mass per index at p = 5 and 10, which pure magnetic interaction would not give; the comb's behaviour does not hang on the untested explanation (a mixture is not excluded) |
| E-01 | SM III states that damping is neglected and says it can be added | partly | answered: the block now says so; the abstract ignores the limitation, so severity stays | — |
| E-03 | The claim is worded "may", and SM IV states no quantitative comparison is made | partly | severity lowered to Minor | SM IV: "A direct quantitative comparison … would not be meaningful" and the achievable enhancement "will be limited by the lowest experimental temperature and by the Dingle factor"; the claim is already conditional |
| E-04 | Temperature and field visibly separate harmonics of different effective mass | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Coefficient 0.327 for the maximum of the derivative | 0.31 | group_A | A-03 | no |
| 2 | The field argument rested on the peak positions with m = 0.362 m_e, which the review's own D-05 fits dispute | Argument now rests on the rate of fall for p = 7–13, with peak positions as a conditional second point | group_C, synthesis | C-03 | no |
| 3 | Omitted that the 5× and 10× masses per index agree with each other and with published values | Added; I-2 rewritten; methods topic 3 updated | group_D, 05_methods, synthesis | D-05 | no |
| 4 | Magnetic interaction presented as a live explanation without noting that the data disfavour it alone | Added calculation and qualification | group_B, group_D, synthesis | B-05, D-05 | no |
| 5 | Largest residual of the α1 fit overstated | about 0.16 | group_D | D-03 | no |
| 6 | Severities too high on the rubric's tests | Major to Minor | group_B, group_D, group_E, synthesis, claims.json | B-05, D-03, E-03 | no |
| 7 | Mercure et al.: "signal gain over dHvA" broader than the source, which says very low frequencies against second-harmonic dHvA; "find" a heavy orbit with the derivative form | Reworded | group_E, ref_37, synthesis | E-06 | no |
| 8 | Missing replies in E-01, E-05 | Added | group_E | E-01, E-05 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (B-06, novelty of the β frequency, Cannot Evaluate); C-006 (history of temperature modulation, no verdict).
