# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Hu et al., Phys. Rev. Mater. 5, 124206 | full_text | error | unsupported | Flux values had been given as CVT values, and the paper was said to have its own 50 T data. B-01, C-04, methods Topic 2, checklist P-20 and the Phase 4 note corrected; status corrected. No verdict changed. |

Valid: C-001, C-003 to C-012 (11 sources), and C-013, added in this phase for the correction notice on ref. 67, which Phase 1 cited without an entry.

Records: the automated lookup matched all 12 original entries and C-013 (first author, year; titles that the reference strings did not carry, or that the registry returns with markup, compared by eye). Quotations: C-007's recorded quotation did not match the source text and was replaced with one that does; C-010's was restored to the source's wording; C-002 matches except for symbol spacing.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-06, I-1 | 2519 at x 0.213, n 1.63×10^18; minima 6.0 and 7.0×10^17 | same | Source Data Fig. 6d | yes |
| D-07, I-1 | 2220 and about 950 cm²/Vs (x = 0.21) | same | slope 0.395 mΩ·cm/T ÷ 1.78 mΩ·cm = 0.222 m²/Vs; ρ(10 T) = 1.78 × 2.347 = 4.18; 0.395 ÷ 4.18 = 0.095 | yes; second number includes ordinary MR, now said |
| E-03, I-3 | kc 0.41, 0.33, 0.31 Å^-1; boundary 0.23 | same | kc = (3π²n/γ²)^(1/3), γ = 0.107; halved n for two pockets; 3π/40.93 | yes |
| E-06, I-2 | ρAHE −0.09, −0.67, +0.73; σ 7, 61, 25 | −0.086, −0.674, +0.731; 7.3, 61.5, 24.7 | Source Data Fig. 7e, f at 10 T | yes |
| C-06 | Fig. 6e comparison | OCVT 3.63-3.69 μB, 24.70-25.03 K; others at most 3.51 μB, 24.48 K | Source Data Fig. 6e | yes (new in block) |
| C-04 | b = 2.2, 4.95, 5.4 %; a = 88.1 % | same | (0.98/4)(1 − 3.67/M0); (0.98/2)(1 + 3.67/4.6) | yes |
| C-04 | ±0.02 in Mn moves a by about ±1 point | ±1.8 points | 0.02 × (1 + 3.67/4.6)/2 | no; corrected |
| C-04 | M rises 1 % from 8.5 to 9 T: incomplete saturation | 1.2 %, but 0.5 % from 8.6 T and 0.1 % from 8.8 T | Fig. 3b data; Hc2 = 8.56 T lies in the interval | no; statement removed |
| A-01 | gap about 20 meV | 20.5 meV | Source Data Fig. 1f | yes |
| A-02 | 16.9, 6.6, 3.0 meV | same | Supplementary Table 5 | yes |
| E-02 | r = 0.88 (electrons), 0.28 (holes) | 0.88, 0.28 | Source Data Fig. 7c | yes |
| E-04 | 0.067-0.07 m0 | 0.067-0.070 | LK refit at 9.5-10 T | yes |

## 3. Quotations

All 32 claim texts were matched mechanically: 31 exactly, C-02 on words only (checked by hand: verbatim across a page break). Short quotations from the paper in the phase files were matched mechanically; those not found were claim texts with ellipses or quotations from sources and the prompt. Locations were checked page by page: F-01 was on p. 5, not p. 6; D-06 on p. 3, not p. 4; C-03's quoted sentence is in the Fig. 4 caption only, not the introduction. C-06's quotation omitted the opening qualifier "at the optimal doping contents close to the CNP", which changes its meaning; restored.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` before this phase (`build_claims.py`). `claims.json` was rebuilt from the registry and blocks after the changes; the synthesis table was updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 (Major) | Two densities show a gap that widens; the text says a transition "may occur" at some level (Fig. 1h caption) | yes: the abstract states it without that caution | none | — |
| B-01 (Major) | Supplementary Table 1 and Note 1 show OCVT among the lowest; STM agrees | partly; source values were wrong | comparison corrected; verdict and severity kept (comparable values remain) | — |
| C-03 (Major) | Values exceed most of the literature in Fig. 4 | yes | none | — |
| C-04 (Major) | STM on an x = 0.20 crystal agrees with Table 1 (4.6, 6.5, mean about 5.2 %) | no: the block still allowed a factor of two | severity lowered to Minor, confidence Medium | Supplementary Note 5 and Fig. 11; p. 7 states the assumed M0. The measured level at neutrality supports the calculated one; what is missing is an uncertainty |
| C-06 (Contradicted, Major) | "Concurrent maxima" compares near-neutrality crystals across growth methods, not doping levels | no | verdict Contradicted → Partially Supported, severity Minor, confidence Medium; quotation completed | p. 9 "at the optimal doping contents close to the CNP" and the Fig. 6e caption; the plotted data bear out that comparison, and the shift to lower Sb is the paper's own point |
| D-04 (Major) | Table 1 has fewer Bi on Mn sites; Note 13 crystals with off-stoichiometry stay n-type | partly | Note 13 answered in the block; none | — |
| D-06 (Major, headline) | The doping level is meant as a region around x = 0.20 | no | answered in the block; none | — |
| D-07 (Major, headline) | Same formula as ref. 8; Table 2 is bulk only; a one-state fit gives 1833 | no | block rewritten and I-1 revised: bulk comparison accepted, narrower statement given; verdict and severity kept | — |
| E-03 (Contradicted, Major) | A failed ellipsoid fit does not show the anisotropies are equal or the cone untilted | no | verdict Contradicted → Unsupported; severity kept | p. 10, Eqs. 3-5: the claim rests on the fitted γ values, which are unphysical for holes. That leaves the claim unshown, not disproved |
| E-06 (Major, headline) | "Within a moderate doping range"; the AHE must weaken where it changes sign | no | answered in the block and I-2; confidence High → Medium; kept | — |
| E-07 (Major) | An untilted type-I cone gives no doping dependence, so a sign change excludes it | partly | ref. 7's criterion stated more fully; none | — |
| E-08 (Major, headline) | Two-carrier Hall signal at x = 0.20 indicates coexisting pockets | no | answered: analysed only above TN; none | — |
| F-01 (Major, headline) | Transport shows Weyl signatures in the low-defect crystals | yes | none | — |
| F-02 (Major, headline) | Magnetism and calculation together | yes | none | — |

No finding was Critical.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Hu et al. flux values (3.2 %, occupancy 0.835) given as CVT values | CVT 3.8 % (3.5 % STM), 0.874 | group_B, ref_39, citations | B-01 | no |
| 2 | Ref. 39 said to have its own 50 T data | It takes 4.6 μB from ref. 26 | group_C, 05_methods, 01_checklist | C-04 | no |
| 3 | Sensitivity of a to Mn error; "incomplete saturation" | ±2 points; removed | group_C | C-04 | severity Major → Minor |
| 4 | C-06 quotation cut before its qualifier | Completed and re-judged | registry, group_C, synthesis | C-06 | yes |
| 5 | E-03 judged Contradicted | Unsupported | group_E, synthesis | E-03 | yes |
| 6 | D-07/I-1 omitted the one-state 1833 value and ref. 8's formula; 950 presented as an alternative mobility | Rewritten | group_D, synthesis, 05_methods, ref_8 | D-07 | no |
| 7 | E-06, E-07, E-08, D-04, D-05, D-06 lacked the authors' reply | Added | group_D, group_E, synthesis, ref_7 | those | confidence of E-06 only |
| 8 | Note 11 critique too broad | Limited to positive MR | synthesis | D-07 | no |
| 9 | Three locations | Corrected | registry, group_D, group_F | D-06, F-01, C-03 | no |
| 10 | Two source quotations; ref. 67 notice lacked an entry | Fixed; C-013 added | citations, ref_26, ref_others | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its wrong form.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Sources were read as arXiv versions, mostly by searching the relevant passages. The paper's other references were checked for their records only and no finding rests on them; refs. 10 and 18 were not read. Checklist benchmarks marked "unverified judgement" are the reviewer's judgement, not cited sources.
