# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

All 13 records matched on identifier lookup (`verify_citations.py`). Sources behind Major findings and the Contradicted verdict were rechecked in the copies Phase 4 read.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Thomsen et al. 1986 | abstract | error | unsupported | cited for the displacement term and uncertainty propagation, which the abstract does not state; those attributions dropped, quote replaced; D-03 rests on the paper's algebra |
| C-008 | Song et al. 2018 | metadata | could not open | | stays unverified; C-04 rests on C-002 |
| C-013 | Saito et al. erratum 2004 | metadata | could not open | | stays unverified; noted with D-07 |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-010, C-011, C-012 (10 sources). C-005 and C-010 to C-012 are abstract only.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02 v/2d | 147, 110, 88, 73, 55 GHz | 146.9, 110.2, 88.2, 73.5, 55.1 | 4408/(2d) | yes |
| C-02 v/[2(d+3)] | 122, 96, 79, 67, 51 GHz | 122.4, 95.8, 78.7, 66.8, 51.3 | 4408/(2(d+3)) | yes; interface near 28 nm in Fig. 3c,d |
| C-09 damping | 4, 21, 15, 11, 15% low | same | e.g. (0.118−0.093)/0.118 | yes; "about 25%" in synthesis corrected to 21% |
| C-01 | 4.41 nm/ps | 4.407 | sqrt(139e9×0.871/(7440×0.8377)) | yes |
| C-04 α from C-002 Fig. 1c | α_L 1.5–1.6e-5, α_V 4.7e-5 | α_L 1.3–1.6e-5, α_V 4.2–4.7e-5 | Song replot (3180−1690) ppm/100 K; crystal in plane ≈1.30, c ≈1.61 | no; corrected, factor now 1.1–1.25 |
| D-03 geometric term | 4–25% | 4–24% | 1/25.3, 6/25.3 | yes (ñ1 assumed) |
| D-07 ratios | 1.35, 3.6, 6.3, 13 | same | 25.3 over 18.7, 7.0, 4.0, 1.9 | yes |
| D-04 | ratio 1.86 | 1.85 | 1.33/0.72 | yes |
| C-08 | 0.066 THz | 0.066 | ln(1/0.43)/12.7 ps | yes |
| D-02 | 0.13–0.22% | 0.13–0.22% | 2×6.1e6×(3–5)×0.036 nm | yes |

D-06: Eq. (S13) was checked against the page image; it is linear in the real and imaginary parts of the coefficient, so the argument holds for a squared or absolute residual.

## 3. Quotations

All 39 claim texts were matched against the plain-text extraction: 36 exact, 1 as words only (C-02, symbols), 2 not found (A-03 and C-03). Both of the latter were found by hand; line-break hyphenation defeated the match. The quotations used in Major findings are among these.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks; no verdict, severity or confidence differed from the synthesis table. E-02 and F-02 were then changed in block, table and `claims.json` together.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | The 3 nm AlOx cap of S1 is part of the vibrating stack | no | answered with evidence | — |
| C-04 | 3.8e-5 is a volumetric value mislabelled; effect small | yes, reading (a) | numbers corrected | — |
| C-09 | Both trends are reproduced; damping is called only 'reasonable' | partly | answered with evidence | — |
| D-03 | Formula re-derived by Green-function route (S5); third term is the thickness change (p. 10) | no | answered with evidence | — |
| D-04 | The 25 nm films differ in composition; four traces fit | partly | answered with evidence | — |
| D-06 | The error bar is a fit spread, value given with "~" | yes | none | — |
| D-07 | p. 10 compares with conventional metals | no | answered with evidence | — |
| D-08 | A large coefficient itself shows sensitivity | yes, strongest reading | none | — |
| E-02 | Step seen in Fig. 4c; nothing else rests on the attribution | no | severity lowered (Major to Minor) | Abstract and summary paragraph (pp. 11–12) do not use the transition; E-03 (p. 10) rests on data at 300 K and above, so all conclusions survive a hedged attribution |
| F-02 | Hedged; p. 8 states T_N is exceeded and leaves control to future work; random grains give in-plane components | partly | severity lowered (Major to Minor), confidence High to Medium; verdict unchanged | p. 8, the two sentences after the claim; abstract and summary (pp. 11–12) claim no magnetic effect, so they stand without it |
| F-04 | The model chain reproduces the data | yes, strongest reading | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Expansion coefficients from C-002 overstated at the low end | ranges and factor revised | group_C, 05_methods, 06_synthesis, ref_45, citations | C-04 | no |
| 2 | C-009 cited beyond its abstract | attribution dropped, quote and status changed | 01_checklist, 05_methods, ref_50, citations, 06_synthesis | D-03 | no |
| 3 | Damping and frequency differences loosely stated | 21% and 16% | 06_synthesis, group_C | C-09 | no |
| 4 | Replies from the paper not addressed | added to blocks | group_C, group_D, group_E, group_F, 06_synthesis | C-02, C-09, D-03, D-04, D-07, E-02, F-02 | no |
| 5 | E-02 and F-02 rated above the rubric test | Minor; moved to section 4 of the synthesis | group_E, group_F, 06_synthesis, claims.json | E-02, F-02 | severity only |

Final sweep: the only source with an error is C-009; its remaining uses are for what the abstract states (generation and optical detection of stress pulses).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (the source of β; whether it gives a linear or volumetric value) and C-013 (whether the erratum changes the Ni or Cr values used in D-07). No Contradicted verdict rests on either. Also not checked: recalled fused-silica constants (C-03), and comparison values of Fig. 4b against their sources.
