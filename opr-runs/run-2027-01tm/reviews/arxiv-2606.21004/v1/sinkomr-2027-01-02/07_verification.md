# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had an error or could not be opened.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources). All 8 records match (DOI or arXiv lookup). Each recorded quotation was found in the arXiv text. For C-002, on which F-08 rests, the passages on Curie-Weiss temperature and fractional fillings were read again; no collinear order is reported. Published versions were not opened.

## 2. Numbers

Recomputed from the embedded figure images with separate scripts.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03 coercive field, v = -1 | 70 mT | -71.6, +70.1 mT | zero crossings of the two Fig. 1c branches; text 100 mT | yes |
| B-03 coercive field, v = -2/3 | 13 mT | -13.7, +12.3 mT | same; text 20 mT | yes |
| E-03 Tc axis floor, Fig. 3e | 1.7 K | 1.67 K | 2 K - (115 px / 349.5 px per K) in a crop of Fig. 3e | yes |
| E-03 values at v = -1.1 | Tc 0.77, sat. RMCD 0.6 | Tc 3.0 K (0.77 of 3.9 K), sat. 0.59, ΔRMCD 0.43, Hc 0.38, offset Tc 0.60 | (3.01 - 1.67)/(3.9 - 1.67) | yes; block extended |
| E-03 values at v = -1.04 | Tc 0.5, sat. 0.15 | Tc about 0.45, sat. 0.14 | marker positions; near the 1.6 K floor, so replaced by v = -1.1 | yes |
| C-04 no minimum at -3/5 | smooth fall | no minimum, but a shoulder at -0.608 to -0.632 (0.6-7.5 T), drawn line -0.603 to -0.634 | curvature of cuts using only rows between guide-line dashes | no: corrected |
| C-06 states at -2/3, -1/2 | small dip; none | clear minimum at -0.67; weak minimum at -0.505 to -0.514 (3-7 T) | same method on Fig. 2e | no: corrected |
| C-03 shift of -2/3 feature | 0.02 ± 0.01 | about 0.02 (-0.66 to -0.68) | minima of Fig. 2c cuts | yes |
| F-06 Curie-Weiss fit | -4.7 ± 1.3 K, 17 points | -4.65 ± 1.11 K, 18 points; χ fit -4.4 K (-5.0 to -3.8); drawn line slope 0.150, θ -2.3 K, 14 points above | least squares on recovered dots; two dots near 2 K had merged | sign and conclusion yes; error and counts corrected |
| F-03 plateau against formula | up to 0.08, 2-9 error bars for the points listed | largest 0.077 at v = -0.88 (5.5 bars); -0.87 0.044 (9 bars); several other points within 1-2 bars | (1-3δ)/(1-δ) against Fig. 4c markers | yes |
| E-05 θ at v = -1 | 0.1 ± 0.2 K | 0.03 ± 0.22 K (14 dots; the rest hidden by the line) | least squares | yes |

## 3. Quotations

All 37 claim texts were matched against the paper: 36 exact; D-03 differs only by a line-break hyphen ("spin- polarized") and was checked by hand. Quoted phrases in the synthesis and scrutiny blocks were matched mechanically; the only elided one ("Signatures of ... co-linear antiferromagnetism", Fig. 4 title) is correct.

## 4. Consistency

claims.json was rebuilt from the registry and blocks after the corrections; verdicts, severities and confidences agree with the synthesis table.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 | The -3/5 feature is only called faint, and it follows the Streda line. | no | verdict raised from Unsupported to Partially Supported; severity lowered from Major to Minor | p. 3-4, Fig. 2b,c: "a faint feature at −3/5"; the shoulder follows the line, and the integer and fractional Chern insulator conclusion (abstract) stands on -1 and -2/3, so only a caveat on -3/5 is needed |
| E-03 | 1.6 K is the floor for any Tc, and the axis is labelled; all four domes peak together. | now yes (E-03 block) | kept Major | — |
| E-04 | Common onset, peak and fall indicate one scale. | yes (I-1) | kept Major | — |
| E-08 | "Double-exchange-like" is hedged and covers carrier-mediated coupling; Nagaoka is excluded by ED Fig. 6. | now yes (E-08 block) | kept Major: Fig. 3 title and section heading are unhedged | — |
| F-08 | Collinear order is only "naturally expected"; a field-induced charge feature exists at -2/3. | now yes (F-08 block) | kept Major: introduction and Fig. 4 title present it as found | — |
| B-03 (Contradicted) | "~" marks approximate values. | yes | none: 70 against 100 mT and 13 against 20 mT from the paper's own loops; Minor | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-04 said the signal falls smoothly along the -3/5 line; a shoulder follows it | block rewritten; issue removed from Major; other issues renumbered | group_C, 05_methods, 06_synthesis | C-04 | yes: Unsupported/Major to Partially Supported/Minor |
| 2 | C-06 said no feature at -1/2; a weak non-dispersing minimum exists, and the -2/3 one is clear | block rewritten | group_C, 05_methods, 06_synthesis | C-06 | yes: Partially Supported/Minor to Supported |
| 3 | E-03 illustration used a point near the temperature floor | numbers at v = -1.1 for all four curves; reply added | group_E, 06_synthesis | E-03 | no |
| 4 | F-06 point count and standard error | 18 points, ±1.1 K, χ fit -4.4 K, 14 above the line | group_F, 05_methods, 06_synthesis | F-06 | no |
| 5 | E-08 and F-08 did not address the authors' hedges | replies added | group_E, group_F | E-08, F-08 | no |

Final sweep: no source was marked as an error. The phase files were searched for the superseded C-04, C-06 and F-06 statements; none remains in the scrutiny blocks, methods or synthesis.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The figure readings rest on colour images without source data; the weak features in C-04 and C-06 are the least secure.
