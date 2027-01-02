# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Suhl, Matthias, Walker, PRL 3, 552 (1959) | metadata | could not open | — | stays unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-011 (9 sources). Record lookup: C-001 to C-009 match. C-011 is a DataCite DOI that the Crossref lookup does not list; it was confirmed from the deposit files themselves. Quotations were matched against the downloaded preprint texts (two, C-003 and C-007, by hand because of line breaks). All are preprints; published versions were not compared.

## 2. Numbers

Recomputed with this phase's own code on the deposit unless noted.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04 | 2.97, 3.24, 3.29 | same | 2Δ/(0.08617×4.3) for 0.55, 0.60, 0.61 | yes |
| B-02 | plotted entropy 0.79 / 0.82 of γTc | 0.78–0.79 / 0.81–0.82 | trapezoid of 55 digitized points | yes |
| B-03 | red curve 0.83 γTc | 0.83 | red pixels of Fig. 1(b), γ=8.2, to 4.39 K | yes |
| B-03 | model 20–21 vs curve 17.6 | 20.0–21.3 vs 17.6 | α-model at 4.39 K, Tc 4.4 K | yes |
| B-02 | γn 5.0–5.4 in field | 5.0–6.2 | γ+αT²+βT⁴ on 20 points; fits from 1.5–2 K give 6.1–6.2 | no: range widened |
| B-03 | single gap near BCS, two gaps modest | holds only for fits that include the lowest points | α-model refits, four windows | partly: reworded |
| C-02 | rms single → two gaps, printed gaps | same to 0.0001 | own BTK refit, five contacts | yes |
| C-03 | ΔS flat for #4, #5 | same | profile over fixed ΔS | yes |
| D-03 | Δ(T) free and fixed | same | own refit; fixed-barrier rms 4–6 times larger at 1–2 K | yes; reading changed |
| D-06 | 0.28, 0.32, 0.49; Δ=0.40 gives rms 0.044 | same | own refit; holds for other normalization windows | yes |
| D-06, I-4 | three files byte-identical | same | md5sum | yes |
| E-02 | d-wave rms 0.0089, 0.0076 | same | review's d-wave code, formula checked | yes |
| E-07, E-08 | 71%, 23–27%; 0.92, 0.93 eV; 59%, 28% | 71%, 23–27%; 0.93, 0.84 eV (near-EF median); 59%, 27% | own reading of EIGENVAL; ⟨vz²⟩/⟨vx²⟩ ≈ 2 added | yes, conclusion unchanged |
| E-07 summary | 19–28% | 23–27% | as above | no: corrected |
| C-06 | Fig. 4(c) 3.59 not reproduced | 3.06 | 2×0.58/(0.08617×4.4) | yes |
| D-05 | 47 small, 26 large | same | bar heights of Fig. 5(a) | yes |
| B-02, E-11 | deposit 4–12% below figure | about 5–13% over most of the range | deposit / digitized total | no: corrected |

## 3. Quotations

All 36 claim texts were matched mechanically: 35 exact, 1 (C-03) as words only, none missing. C-03 was compared by hand with the Results text: numbers agree; the difference is spacing at a line break.

## 4. Consistency

claims.json is built from the registry and blocks. The synthesis table was changed for D-03 to match its block. No other difference found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | The formula fits the data above Tc | yes: entropy balance of the plotted data | answered with evidence; γn range widened | — |
| B-03 | Curve is a two-gap fit to the plotted points | yes: no α-model can integrate to 0.83 γTc | answered with evidence; re-analysis wording narrowed | — |
| B-04 | Heat capacity agrees with PCS | yes, depends on B-02, B-03 | none | — |
| C-02 | Fig. 2 shows shoulders and visibly poor single-gap curves | yes for #2, #3 | none | — |
| C-03 | Two values recur over contacts | yes: fit profiles | none | — |
| C-04 | 3.7 comes from heat capacity | yes, but that fit fails (B-03) | none | — |
| C-05 | Histogram and deposited small-gap spectra span 0.2–0.4 | in part (E-10) | none; flat profiles and #9 remain | — |
| D-03 | Free fits follow the data; signal persists above 2.7 K | no | severity lowered, Major to Minor | Figs. 3(c), 4(d) points with error bars; Fig. 4(b), 4 K trace: the deviation stands, only the tail's exact values are uncertain |
| D-05 | Fig. 5(a) gives the counts | yes: values and inclusion rule absent | none | — |
| D-06 | #9 value depends on the fit code | yes: holds in an independent refit; a series resistance could still raise voltages, confidence stays Medium | none | — |
| D-07 | All four series fall below BCS alike | yes: they split into two groups | none | — |
| E-01 | Shoulders, literature and bands support multiband | yes: kept as narrower form | none | — |
| E-02 | Wording is "seem to favor"; no zero-bias peak seen | yes, but the title asserts nodeless | none | — |
| E-03 | The text only says "may suggest" | in part | considered for lowering; kept Major because a headline claim judged Partially Supported must be Major; finding rewritten | — |
| E-04 | Offered as a proposal; orientations said to be unknown | yes: the 2D/3D premise fails (E-08), which the caveat does not cover | answered with evidence | — |
| E-08 | Calculation supports a quasi-2D sheet in a supplement not supplied | yes: eigenvalues disperse along kz; velocities checked | answered with evidence | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | γn ≈ 5.0–5.4 stated as the measured value; said incomplete suppression would lower it (the reverse) | range 5.0–6.2 with the caveat on 2000 Oe | group_B, 05, 06 | B-02, B-03, B-04, C-04 | no |
| 2 | Entropy match of the two runs presented as support for the in-field normal state | stated as required in either state | group_B, 05, 06 | B-02 | no |
| 3 | "Near single gap, modest improvement from two" | depends on background | group_B, 06 | B-03, B-04 | no |
| 4 | D-03 size called model-dependent on the strength of fits the data reject | deviation supported; severity Minor | group_D, 06 | D-03 | severity only |
| 5 | Synthesis I-4 built on D-03 | rewritten around E-03 | 06 | E-03 | no |
| 6 | E-07 summary 19–28% | 23–27% | group_E | E-07 | no |
| 7 | Deposit offset 4–12% | about 5–13% | group_B, group_E, 05, 06 | B-02, E-11 | no |
| 8 | "Not #1 or #4, only slightly #5" | only slightly #1 and #5, hardly #4 | 06 | C-02 | no |
| 9 | Doubled "et al." in source table; figure label called 2000 Oe "normal state" | fixed | 06, figure | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (Suhl, Matthias, Walker), named in E-03 and the reference list as the mechanism the paper cites; no verdict or severity rests on its content.
