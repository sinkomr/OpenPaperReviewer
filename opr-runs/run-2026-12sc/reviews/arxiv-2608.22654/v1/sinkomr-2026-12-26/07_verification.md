# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the finished review, not the reasoning behind it)
Web access: yes

## 1. Sources

Records of C-001 to C-010 were looked up with `verify_citations.py`: 9 match; C-010 differs in year only (the SSRN record is 2024, the paper cites the 2025 journal version), already noted in the citations table and it stays unverified.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Koppinen et al. | abstract | could not open (full text) | — | stays unverified; D-03 is Cannot Evaluate |
| C-007 | Chow et al. | abstract | could not open (full text) | — | stays unverified; F-06 is Cannot Evaluate |
| C-008 | Haviland et al. 2001 | metadata | could not open | — | stays unverified |
| C-009 | Kanda et al. | metadata | could not open | — | stays unverified |
| C-010 | Oh et al. | metadata | could not open | — | stays unverified |

Valid: C-001, C-002, C-003, C-005 (quotation matched against the arXiv text), C-004 (quotation re-read in the Europe PMC full text) (5 sources). C-006 to C-010 were not searched for again; no Critical or Major finding and no Contradicted verdict rests on them.

For C-001 the text was also read for: the gate-periodicity values 7.7 and 3.2, the fitted 13.1 and 4.0, numerical diagonalisation for W, the SQUID-chain remark, and its Eq. (2), which has π under the root.

## 2. Numbers

Recomputed with a separate script: charge-basis diagonalisation (81 states), ħωp = sqrt(2 EJ ECP).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-07, 05 Topic 2 | Tables give K0(ln w) with Λ = 5.50 | 5.499 to 5.511 on all agreeing rows | g from tabulated ln w, then Λ = π sqrt(g/2)/K0 | yes |
| 05 Topic 2, D-08 | BII rows need 6.13, 6.16; five post-oxidised rows 5.19 to 5.42 | 6.13, 6.16; 5.19 to 5.42 | as above | yes |
| 05 Topic 2, A-04 | Eq. 2 needs Λ = 4.84 to 4.98 | 4.80 to 4.98 (printed 4π); 5.67 to 6.67 with π | as above with Eq. 2 | yes, to rounding of the lower end |
| A-04 (added) | — | numerical W over the π form: 0.88, 0.92, 0.93 at g = 2, 4, 6; over the 4π form: 1.76 to 1.87 | ratio at large g | printed 4π is wrong by a factor of 2 |
| C-06 table | Λ = 4.16, ln w = -2.45: K 0.38, α 1.78, slope 2.25, Keff 0.61 | 0.377, 1.782, 2.248, 0.610 | numerical derivative of α(w) ln w | yes |
| C-06 (added) | — | Λ = 5.5: slope 1.95 over -2.82 to -2.09, Keff 0.47, K 0.25 to 0.32 | linear fit to the model curve | — |
| C-08, 05 Topic 3 | Λ 4.16, 2.86, 9.42; rms 0.21, 0.13, 0.09 (5.5: 0.51, 0.52, 0.35) | same | one-parameter ln a fit on a Λ grid | yes |
| C-08 | plotted AI curve is not Λ = 5.5 | at ln w = -5.2 the curve in Fig. 5d is near -13.9; Λ = 4.16 gives -14.2, Λ = 5.5 gives -12.6 | read from the figure | yes |
| D-06 | residuals -0.62 to +0.61; offset 1.4 to 0.3 | same; 1.40 to 0.29 | fit at Λ = 4.16; quadratic through AI points | yes |
| C-04, E-08, E-11 | 2.10 ± 0.35; 0.54; 1.74; AI 2.7 and 2.3 | 2.10 ± 0.35; 0.54 ± 0.11; 1.74 ± 0.07; 2.72, 2.27 | least squares | yes |
| E-11 (added) | paper: Keff = 0.33 from αeff = 1.75 | 0.357 | (3 - 4/1.75)/2 | no (error in the paper) |
| D-01 | ratios 1.3 to 1.8 | 1.27 to 1.85 | Fig. 3a,b | yes |
| B-04 | 8 to 28 | 8 to 28 | Fig. 2d,e | yes |
| E-02, E-03 | 1.5 to 1.85; 0.65 to 0.75 | 1.55 to 1.89; 0.66 to 0.73 | Fig. 5a | yes |
| E-06 | 17 %, 6 % | 17 %, 6 % | (5.4-4.6)/4.6; (0.72-0.68)/0.68 | yes |

The digitised points were compared with the embedded images of Figs. 2h, 3c and 5d by eye and by spot reading; they were not re-digitised point by point.

## 3. Quotations

`build_claims.py` matched 41 of 49 claim texts exactly and one (F-01) as words only. F-01, C-02, C-08, D-05, E-04, E-08, E-10 and F-04 were compared by hand with the layout text: all verbatim and correctly located; the misses come from line-break hyphenation and interleaved maths.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks; the synthesis table was edited to match the two changed claims (E-04, F-02). No other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-02 | Post-oxidised and Type-B data differ at matched w, where K0 agree, so bare EJ, ECP cannot explain it; Λ should not change much | partly | reply added; headline removed; severity lowered Critical to Major | Abstract: none of its statements uses K0, Keff or renormalisation; Sec. 3.2 offers the sentence as "further" support. Figs. 3c and 5d show the differences directly, so D-05, E-07 and F-03 stand in their narrowed forms. Verdict stays Unsupported: Λ is not measured. The closing sentence of Sec. 3.2 (distinguishing disorder mechanisms) is not a separate registry claim; it survives only as distinguishing process variants. |
| C-06 | Keff is a defined, model-free rescaling; Ref. [15] calls 4/(3-2K) the slope | partly | answered with evidence | — (the paper compares Keff with K0 as a Luttinger parameter; at Λ = 5.5 the model returns 0.47 where K is 0.25 to 0.32) |
| C-07, D-08, E-12 | Same masks give the same Λ, so equal K0 at matched w is a fair statement | yes | none | — (Λ is not measured, and Type-B island geometry differs) |
| A-05 | Authors may have their own gate data | yes | none | — |
| C-08 | The curves fit; theory is from Ref. [15] | yes | none | — (parameters differ from the stated Λ) |
| C-02 | 0.5 Å/s films are strongly modified (44 % oxide, five times Rj) and collapse | no | answered with evidence | — (verdict and severity kept: 0.3 Å/s is absent) |
| C-05 | The paper states the sets are too small to determine Keff separately | yes | none | — (Sec. 3.2 goes on to claim insensitivity) |
| D-04, D-05, D-06 | "Prefactor" is loose wording; the form of Eq. 4 is preserved | yes | none | — |
| D-07 | The cause is offered only as "more naturally interpreted" | yes | none | — |
| E-04 | A parallel pair should have half the resistance, so BII junctions are raised too; run-to-run variation is "modest" | no: the review had used BII as counter-evidence | verdict raised to Partially Supported; severity lowered Major to Minor | p. 14 (BII argument) and p. 6 (run-to-run variability); the statement is already hedged and stands with a caveat about run and geometry, and the gap question is carried by E-07 |
| E-07 | Differences in Fig. 5d are large | yes | none | — |
| E-11 | Same as C-06 | yes | arithmetic note added | — |
| F-01 | Data exist but are not shown | yes | none | — |
| F-03 | Process-level statement only is intended | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-02 marked headline and Critical although no abstract statement rests on it | headline no, Major; authors' reply added; I-1 moved to Major; headline table and Sec. 8 wording updated | 02, group_F, 06, claims.json | F-02 | severity only |
| 2 | E-04 used Type-BII's resistance against the authors, overlooking the paper's parallel-pair argument; overstated the run-to-run point | Partially Supported, Minor, Medium; I-6 reworded; Sec. 4 bullet added | group_E, 06, claims.json | E-04, E-07 (text only) | yes |
| 3 | The inversion argument relied on a refitted Λ | added the result at the paper's own Λ = 5.5 | group_C, group_F, 05, 06 | C-06, F-02 | no |
| 4 | C-02 did not answer the 0.5 Å/s defence and said its Rj differs "by a factor of a few at most" | reply added, phrase removed, I-3 amended | group_C, 06 | C-02 | no |
| 5 | Factor-of-two error in the printed Eq. 2 not noted | added | group_A, 05, 06 | A-04 | no |
| 6 | Keff = 0.33 in the paper does not follow from αeff = 1.75 | added | group_E, 05, 06 | E-11 | no |
| 7 | "Oh et al. et al." | fixed | 06 | — | no |

Final sweep: no source is marked as an error, and every phase file was searched for the F-02 rating and the Type-BII argument after the corrections.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (D-03), C-007 and C-008 (F-06), C-009 (background on gap fabrication), C-010 (part of B-03). No Contradicted verdict and no Major finding rests on them.
