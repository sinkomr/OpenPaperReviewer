# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Ramya et al., arXiv:2611.34194v1 | full_text | error | other | The review said the preprint gives a range of rheological lengths starting near the USANS value; Sec. 5.2 and Fig. 11 also show them larger by about 1.5–8 times. Text corrected in E-08, synthesis and reference note; status corrected |

Valid: C-001, C-003, C-004, C-005, C-006, C-007, C-008 (7 sources). The record lookup (`verify_citations.py`) matched all 8. Quotations of C-001 to C-004 were found in the downloaded copies; the abstracts of C-005 to C-007 were reopened through OpenAlex. C-008, unverified before this phase, was opened in full at Europe PMC (PMC4886983) and states the exponent rule.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-3, C-02, D-05 | Fig. 1H slope −2.5 ± 0.1 | −2.52 (frame 0), −2.50 (frame 23) | pixel digitization at 300 dpi, fit over 6×10⁻⁴–5×10⁻³ Å⁻¹ | yes |
| C-02 | Fig. 7C about −2.4 (0.05 g/mL) | −2.36 (Fig. 1F, same series, 6×10⁻⁴–2×10⁻³) | same method | yes |
| E-01 narrower statement | slopes near −1.8 at 0.10–0.15 g/mL | −1.82 to −2.02 (A–D); 0.05 and 0.025 chymosin −1.75, −1.73 | same method | partly; now −1.8 to −2.0 |
| A-01, I-2 | about 6 % rms (0.024) | 0.028, about 7 % (max 0.09) | sasmodels `fractal`, 0.15 g/mL, Df 2.15 vs 2.85; 10^0.028 = 1.067 | no; corrected |
| Topic 3, D-05, I-3 | model slope −1.74 / −2.92; −1.7 at low Q | −1.77 / −2.88; about −1.8 | same kernel, lognormal median R, volume-squared weight | close; corrected |
| A-04, I-4 (old), Topic 4 | intensities 6 to 11 times Fig. 1 | 8, 9, 10, 12 times at 3×10⁻³ Å⁻¹ | `sphere@hardsphere`, L = 0.02 Å⁻¹: 4197/537, 3232/372, 2018/202, 1162/100 | no; corrected |
| A-04 | contrast factor about 30 | (3.0/0.55)² = 30 | 0.18×3.08 + 0.82×6.1 = 5.56 | yes |
| Topic 4 | solvent SLD 6.10–6.31 | 6.10, 6.31 | Table 2 fractions × Table 1 SLDs | yes |
| I-2, E-01 | (ξ/R)^(Df−3) ≈ 0.7 | 0.74 | 7.2^(−0.15) | yes |
| I-2 | seven of eight late Df 2.85, one 2.70 | same | Fig. 6 rendered at 300 dpi: chymosin 2.85, 2.85, 2.85, 2.70; GDL 2.85 four times | yes |
| I-5 (old), C-06 | frame 0 1.2–2 times below ungelled | 1.2–2.4 times | Fig. 1 at 3×10⁻³ Å⁻¹: B 1.2, D 1.3, E 1.3, C 1.5, F 1.5, H 2.4; A and G (hidden by later frames) about 2 and 1.5 by eye | no; corrected |
| C-07 | E/F are 0.05, G/H 0.025 g/mL | confirmed | ungelled levels; frame sets of F and H match Fig. 7C and 7D; H frame 0 × Q^1.8 at 10⁻³ equals Fig. 7D | yes |

The smearing and lognormal conventions were checked in the sasmodels source: the lognormal is centred on the median radius with σ = PD in ln R, and the slit integral is an average, so halving the slit length doubles the intensity.

## 3. Quotations

The claim check matched 28 of 31 claim texts exactly and A-05 as words only. A-01 (elided with "…", line-broken "cross-sections") and F-01 (line-broken "Bonse-Hart") were compared by hand with the paper and are verbatim and correctly located. A-05's formula was checked against the abstract: it prints 2π/λ and sin(θ/2).

## 4. Consistency

No disagreement was found before the changes below. `claims.json` was rebuilt from the registry and the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 | "Cluster growth" means the early stage, or rearrangement raised Df later | partly | answered with evidence; stays Critical | — |
| A-01 | The paper says interpretation is model-dependent and ξ not fully constrained (end of Sec. 3.2; Sec. 4) | no | answered: the caveat covers ξ, while the abstract and Sec. 4 still report Df and suitability without it; stays Major | — |
| A-04 | Scale is a prefactor; radii follow from curve shape and Fig. 3 fits well | no | severity lowered to Minor | Sec. 3.1 (only size parameters refined), Eq. 1, Fig. 3: no conclusion uses the absolute intensity; a stated scale and corrected SLD leave the conclusions standing |
| B-03 | The claim is about fitted values, and the paper says their variation may not be micelle size | no | verdict raised to Supported, no severity (a headline claim judged Partially Supported would have to be Major) | Sec. 3.1, Table 3, Fig. 3, Sec. 4 ("can reflect the combined influence of serum conditions and intermicellar correlations"): the claim speaks of fitted values and stands as written; the caveat on systematics is kept in the block and the synthesis |
| C-02 | The −1.8 was read on equilibrated gels, and six of eight series are near it | partly | answered with evidence (both dilute GDL series −2.4 to −2.5); stays Major | — |
| C-06 | Sec. 3.2 says frame 0 is not the unperturbed dispersion | no | verdict lowered from Unsupported to Partially Supported (a narrower form holds); severity stays Major because the cause is untested and every gel fit fixes R and PD | Sec. 2.3–2.4 (t = 0 is coagulant addition), Sec. 3.2 |
| D-01, D-02, D-04, D-05 | Values are stated with errors and the paper calls interpretation model-dependent | yes, in I-2 | none; the caveat names ξ, not Df, and no fits are shown | — |
| E-01 | Low-Q slopes of the concentrated gels agree with Df ≈ 2.8 | yes, in I-2 | answered with evidence | — |
| E-03 | The conclusions note model and Q-range limits (Sec. 4) | partly | none; the same paragraph still draws the Df/ξ distinction | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-04 severity too high for its effect | Major → Minor; moved from main problems to minor points; later findings renumbered | group_A, 06 | A-04 | severity only |
| 2 | B-03 verdict rested on a scale mismatch that does not move radii with a free scale, and on a limitation the paper states | Partially Supported / Major → Supported | group_B, 06 | B-03 | yes |
| 3 | C-06 verdict did not follow the rubric, its block stated a narrower form that holds; the paper's Sec. 3.2 reply was not recorded | Unsupported → Partially Supported | group_C, 06 | C-06 | yes |
| 4 | C-07 is a labelling error affecting no conclusion | Minor → Cosmetic | group_C, 06 | C-07 | severity only |
| 5 | Intensity ratio "6 to 11" used misread ungelled values | 8 to 12 | 05, group_A, 06 | A-04 | no |
| 6 | Model sensitivity and slopes from an unchecked reimplementation | replaced by sasmodels values | 05, group_A, 06 | A-01, D-05 | no |
| 7 | Frame-0 ratio range too narrow | 1.2–2.4 | group_C, 06 | C-06 | no |
| 8 | Preprint length scales under-described | factors of about 1.5–8 added | group_E, ref_Ramya2026, 06, citations | E-08 | no |
| 9 | "Same powder" not shown; concentrated-gel slopes and density estimate overstated | wording narrowed | group_E, 06 | E-01 | no |
| 10 | E-02 did not address early-stage or rearrangement replies | added | group_E | E-02 | no |
| 11 | C-008 unverified | opened in full; confirmed | ref_Gu2016, citations, 06 | C-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. C-002 is still used, only for statements its text supports.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The casein specific volume of 0.73 mL/g used in A-04 is recalled, not a cited source, and is marked as an assumption.
