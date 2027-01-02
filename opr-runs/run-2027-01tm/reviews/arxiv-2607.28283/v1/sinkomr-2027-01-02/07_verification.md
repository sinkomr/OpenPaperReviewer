# Verification log

Done in a fresh context: yes
Web access: yes (record lookups by DOI; the six opened sources were re-read from the copies downloaded in this run, and no new full text was fetched)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Gu, Nan and Tan, Nat. Mater. (2026), reference [55] of the paper | metadata | could not open (record and title only; text not tried beyond the record) | — | added to the table as unverified; the review states only what the title says; no verdict rests on it |

Valid: C-001 to C-006 (6 sources). All seven records match their DOI lookups (titles of C-003 and C-006 compared by hand). Supporting passages were found in the downloaded texts for C-001 to C-006. C-007 had been cited in B-05 and the synthesis without a table entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, I-1: ρ0 from fit | 3.2×10⁻⁶ Ω cm | 3.19×10⁻⁶ | 1/Σneµ, two-carrier tensor | yes |
| D-02, I-1: MR(14 T) from fit | 2 % | 2.1 % | ρxx(14)/ρxx(0) − 1 | yes |
| D-02, I-1: ρxy at 4 and 14 T | −0.40, −1.48 µΩ cm | 0.40, 1.48 (magnitudes) | inverted conductivity tensor | yes |
| D-02: measured ρ0 and ratio | 1.1–1.8×10⁻⁷; "18–30", summary "30 times" | 1.07×10⁻⁷ (MR), 2.4×10⁻⁷ (H∥b, 150 %); ratio 13–30 | 1.85×10⁻⁵/173.6; 0.06×10⁻⁵/2.5 | corrected to 13–30 |
| D-05: hole share | 1.9 % of fit σ0 | 1.9 %; 0.06–0.15 % of measured σ0 | 6.0×10³ / (4×10⁶ to 9.4×10⁶) | yes; second figure added |
| D-04 | µ 6000–10⁴; µ_avg 9×10³ | 5.9×10³–1.0×10⁴; 9.4×10³ | 1/(neρ0); √172.6/14 T | yes |
| E-01, I-5: background gap | ≈0.9 µΩ cm | 0.9 | 2.4 − 1.48 | yes |
| E-02: σA at 14 T | 1.46×10³; 3.2×10³ | 1.46×10³; 3.20×10³ | ρA/(ρxx² + ρA²) | yes |
| E-03, I-3: exponent at fixed 2 K | 2.0 | 2.0 | σA = ρA/ρxx² with ρA constant | yes |
| E-06, I-2: demagnetization shift | 0.2–0.5 T for both peaks | 0.1–0.2 T (first step), 0.25–0.5 T (second) | ΔN 0.2–0.4 × µ0M ≈ 0.4 and 1.25 T (the review had used the full µ0Ms ≈ 1.65 T) | corrected |
| A-03: N and broadening | 0.93; 0.7 T | 0.93; 0.65 T | rectangular prism 2×2×0.05; N × 0.7 T | yes |

Figure readings behind Critical findings were checked on 500 dpi crops of Fig. 4a,b and Fig. 6a–d.

## 3. Quotations

All 36 claim texts were matched against the paper's text: 32 exactly; A-04, A-05, C-06 and C-07 only after removing line breaks and punctuation, where all four match. The short quotations inside the blocks of Critical and Major findings were not found to differ.

## 4. Consistency

claims.json was rebuilt from the registry and the blocks; build_claims.py reports no problem. The synthesis table was updated to the same values.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 (Critical) | The fit is to ρxy and reproduces it; the other quantities may come from elsewhere | partly | answered with evidence: any Drude reading must give ρ0; ρxx at 1 T already below the fit's ρ0; MR is independent of geometry | — |
| D-05 (Critical) | Hedged wording; linear bands can give large MR without Drude behaviour | partly | answered: the paper's argument is the Drude expression, and the hole pocket is under 0.2 % of measured σ0 | — |
| C-05 (Critical) | The abstract says only "chiral-anomaly-like"; negative MR only for H∥I; Weyl points computed for H∥c | no | answered: the orientation keeps the reading possible but does not establish it, and §7 relies on the attribution; severity kept (a headline claim judged Unsupported), confidence High → Medium | — |
| E-04 (Critical) | "Likely" in §6–§7; computed intrinsic term exists | partly | answered: the abstract states the attribution flatly and neither part is isolated; confidence High → Medium; blocked-by E-03 removed, since it fails on its own | — |
| E-07 (Critical) | A residual of about 0.1 µΩ cm stays in the plateau, where chirality is said to be nonzero | partly | answered: chirality values unavailable, single Rs assumed, Rs rests on the background; confidence High → Medium | — |
| E-01 (was Critical) | The saturated state may be fitted with its own parameters plus a constant; the step is visible in raw ρxy | no | severity lowered to Major, confidence Medium | p. 10 (constant term for the CFM state) and Fig. 6a (raw step): the anomalous signal, and so E-02 in narrowed form, survives |
| E-03 (was Contradicted, Critical) | The low-temperature stars do follow the line, and the caption calls the regime unconventional | no | verdict Partially Supported, severity Major, confidence Medium | Fig. 6d dashed line and caption: the scaling holds for the low-temperature subset |
| C-04 (was Major) | The Fig. 4f caption states how below-TN "NMR" is defined; the claim speaks of features | no | severity lowered to Minor | Fig. 4f caption: the limitation is stated; the conclusions drawn from it are judged under C-05 |
| E-02, E-05 | 14 T values follow from plotted data | yes | none | — |
| E-06 | Plateau residual is not a field offset | yes | estimate corrected | — |
| A-03 | Refinements in Supplementary Note 2 support the phase | yes | none (not available) | — |
| B-01 | §8 states that the electron count was adjusted | yes | none: the size is not given and the abstract drops the caveat | — |
| C-08 | Spine/edge test reported (S15, S17) | yes | none (not available) | — |
| D-04 | Three orders of magnitude between fitted densities | yes | none | — |
| F-02 | 4f and d–p states are separate (Fig. 3a) | yes | none | — |
| F-03 | All four signals are shown | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | ρ0 ratio given as "30 times", "18–30", "20–30"; measured range too narrow | 13–30; ρ0 1.1–2.5×10⁻⁷; 1 T comparison added | group_D, methods, synthesis | D-02, D-05 | no |
| 2 | Demagnetization shift used full saturation moment for the first step | 0.1–0.2 and 0.25–0.5 T | group_E, synthesis | E-06, E-07 | no |
| 3 | Background described as fitted at ≤4 T and extrapolated to 14 T, which the paper does not say and the drawn curve does not match | restated: high-field parameters not given | group_E, synthesis | E-01 | no (severity Major) |
| 4 | E-03 judged Contradicted although the low-temperature points follow the line | Partially Supported | group_E, synthesis | E-03, E-04 | yes |
| 5 | C-04 rated above Minor for a limitation the caption states | Minor | group_C, synthesis | C-04 | no |
| 6 | C-05 did not deal with the H∥I orientation or the computed H∥c Weyl points; H∥b contradiction in §4 against §2–§3 not noted | added | group_C, synthesis | C-05 | no |
| 7 | Reference [55] cited without a table entry | C-007 added, unverified | citations.json, synthesis | B-05 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (that reference [55] is, by its title, about 5d materials; a remark in B-05). The Dy electron configuration in B-05 is used as established knowledge without a source.

Final counts: 9 Supported, 14 Partially Supported, 9 Unsupported, 2 Contradicted, 2 Cannot Evaluate; 5 Critical, 11 Major, 11 Minor.
