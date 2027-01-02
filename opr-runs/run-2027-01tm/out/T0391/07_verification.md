# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result error. One was not opened beyond its record:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Hu et al. 2025 (the DOI printed for Ref. 62) | metadata | could not open | none | kept as unverified; only the record match is used |

Valid: C-001 to C-011 (11 sources). All 12 records matched (`verify_citations.py`). Quotations were matched mechanically against the downloaded copies; those of C-003, C-005 and C-006 fall in two-column layouts and were confirmed by hand. Passages re-read for the Critical and Major findings: C-001 (Eq. 3), C-002 (tensor elements, geometry, oxidation), C-003 (constants, Table II), C-004 (Dirac-to-Dirac discussion), C-005 (linear injection current), C-006 (circular pumping).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, I-1 comparative prefactor | 2.86×10^-21 m²/V | 2.86×10^-21 | 0.8×10^-12 × π×0.95²×0.056 / (4×1.45×2π/820 nm) | yes |
| B-03 ratio to Eq. B1 | about 1000 | 979 | 2.8×10^-18 / 2.86×10^-21 | yes |
| B-03 ratio to [C-002] | about 120 | 121 | 4.5 / \|−1.3+3.5i\|×10^-2 = 4.5/0.0373 | yes |
| B-03 R with printed prefactor | about 1 | 1.0 to 1.2 | Fresnel factor with n = 2.2, 1.7 gives 4.5×10^-18 √R m²/V | yes (1.3 reworded to "about 1") |
| B-03, I-1 monolayers by the same method | 0.002–0.05 nm²/V | same | [C-003] Table II, 0.2–5×10^-20 m²/V | new |
| B-05 | χ² = 18.4, 15% spread | 18.42; 15.6% | weighted mean 4.56 of the 12 values read from Fig. 2d | yes |
| D-03, I-4 | reflection 0.99 | 0.990 | σ = 1/(290×0.1 µΩcm) = 3.45×10^6 S/m; 1−√(8ε0ω/σ) at 0.7 THz | yes |
| D-05, I-3 share of excess that is linear | "most" | about 2/3 (0.54–0.74) | ratio 2.5 (1.67–3.75); superlinear 0.19 of output (Fig. 5a); 1 − 0.19×ratio/(ratio−1) | yes, now stated as a share |
| C-03 | 2×10^-21 m²/V² | 2.0×10^-21 | Eq. B2 | yes |
| C-04 | 5 to 100 times | 8 to 77 | 10^-29…10^-28 / 0.65 nm / 2×10^-21 | yes |
| B-04 WS2, MoS2 | 5.9, 3.3 nm²/V | 5.8, 3.25 | 2×0.65×4.46; 0.65×5 | yes |

Values read again from figure crops: Fig. 4b (ratio near 2 THz), Fig. 5a,b, Fig. 6a, Fig. 7l.

## 3. Quotations

All 30 claim texts were matched against the paper's text: 27 exactly; A-02 (runs over pages 3–4), C-02 (Fig. 3 caption) and E-05 (split between columns) were checked by hand and are verbatim. The registry had labelled the quote field "Claim (verbatim)", which `build_claims.py` does not read; it was renamed to "Text (verbatim)".

## 4. Consistency

Before repair, blocks and synthesis table agreed; no `claims.json` existed. It was built from the repaired registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | Eq. B1 has a misprint; the values agree with the 4.32 nm²/V of Ref. 46; a 0.95 NA objective has a longitudinal field | in part | answered: the 4.32 element is χ_zzz and does not give the six-lobed pattern; kept | — |
| B-04 | Table values are correctly quoted | yes | none | — |
| B-05 | Fig. 1f marks a "possible" resonance and the values rise slightly | yes | none | — |
| B-06 | [13] does say such transitions should exist | yes | none | — |
| C-05 | Appendix B states the response is comparable or lower | yes: the abstract ignores it | none | — |
| D-02 | Fig. 4c shows the excess | yes | none | — |
| D-03 | The power series on the sample shows superlinear output, which a collection mismatch cannot produce | no | verdict and severity lowered (Unsupported/Critical to Partially Supported/Major) | Sec. IV, Fig. 5a (0.1 and 2.0 THz): some nonlinear output stands, the mirror excess does not show it |
| D-04 | The reference below 0.2 THz is about 10^-4 of its peak; the second-order reading has separate support | no | verdict lowered (Contradicted to Unsupported), severity Major to Minor | Sec. IV, Fig. 5a (0.1 THz): the second-order conclusion does not depend on the sentence |
| D-05 | The mirror is not a one-to-one input measure | no | answered with evidence; kept | — |
| D-06 | The 0.7 THz bin is linear in the same series, so the 0.1 THz quadratic rise is not a linear or noise artefact; the axis label is only wrong | no: the review's "linear plus noise" reading was mistaken | verdict and severity lowered (Unsupported/Critical to Partially Supported/Major) | Fig. 5a: the 0.7 THz panel fixes the abscissa as power; the 0.1 THz points follow the quadratic |
| D-07 | Second order is seen where the linear term vanishes, whatever the collinearity elsewhere | no | verdict and severity lowered (Unsupported/Critical to Partially Supported/Major) | Fig. 5a,b at 0.1 THz: second order stands; third order does not |
| D-08 | The cubic coefficient peaks at 0.65–0.7 THz | no | verdict lowered (Contradicted to Unsupported); Major kept, since the focusing statements rest on it | Fig. 5b: a peak exists, but at 4% with no sign it is not shown to be a strong enhancement |
| E-02 | Both have third-order weight near 2.2–2.6 THz | no | answered in the block; kept | — |
| E-04 | Other mechanisms share the kernel form; the nature of the response is left open | no | severity lowered (Major to Minor) | Sec. IV after Eqs. 7–8, and Sec. V on helicity: no conclusion rests on the name "injection" |
| E-05 | "Phenomenologically" claims only qualitative likeness | yes | none | — |
| F-01 | FWM and SHG are frequency mixing, and the claim says only "promising candidate" | no | verdict and severity lowered (Unsupported/Critical to Partially Supported/Major) | Sec. III (Figs. 2, 3) and Fig. 5a (0.1 THz): the mixing part stands in narrow form |
| F-02 | SHG and FWM are clear | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-06 said the axis of Fig. 5a could not be decided and the 0.1 THz curve could be linear response plus noise; the linear 0.7 THz panel excludes that | rewritten | group_D, synthesis, methods | D-06, D-07, D-03, F-01 | yes |
| 2 | Excess-over-mirror and power-series evidence were run together | separated | group_D, synthesis | D-03 | yes |
| 3 | D-08 did not say the 0.7 THz cubic coefficient is the largest in Fig. 5b | added | group_D, synthesis | D-08 | yes |
| 4 | D-04 called Contradicted on values that may be noise | Unsupported; "same size" became "about half" | group_D, synthesis | D-04 | yes |
| 5 | D-05 compared a share of output with a share of mirror intensity | stated as a share of the excess; reply added | group_D, synthesis | D-05 | no |
| 6 | B-03 called R ≈ 1.3 "plausible" without a basis | removed; comparison with [C-003] monolayer values added | group_B, synthesis | B-03 | no |
| 7 | E-04 severity | Minor, confidence Medium | group_E, synthesis | E-04 | no |
| 8 | F-03 listed as blocked by D-06 | block removed | group_F | F-03 | no |
| 9 | Registry quote label not machine-readable | renamed | registry | all | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012, the note that the DOI printed for Ref. 62 belongs to Ref. 14 (confirmed at record level only). No verdict rests on it.
