# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Zhang et al. 2005 (Ref. [5]) | metadata | could not open | — | stays unverified; no finding rests on it |
| C-007 | Dalba and Fornasini 1997 (Ref. [8]) | abstract | error | unsupported | patched: ratio-method, negative-intercept and split-shell attributions removed; status corrected |
| C-010 | Erratum to Ref. [4], 2026 | metadata | could not open | — | stays unverified; F-09 (Minor) says only that an erratum exists |

Valid: C-001, C-003, C-004, C-005, C-006, C-008, C-009, C-011 (8 sources).

All 11 records matched in `verify_citations.py`. The abstracts of C-001, C-003, C-004, C-007, C-008 and C-009 were fetched again from OpenAlex. Quotations for C-005, C-006 and C-011 were checked against the preprint texts downloaded in this run. The IUCr copy of C-007 returned HTTP 403.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, I-1 | γ −1.89 ± 0.37; −1.3 ± 0.5 without 13.8 GPa | −1.91 ± 0.37; −1.30 ± 0.52 | weighted fit of ln θE on ln V, θE and errors read from Fig. 4b | yes |
| D-04 | γ −0.59 ± 0.66 | −0.59 ± 0.67 | same, ω points | yes |
| D-05 | γ 1.85 ± 0.69 | 1.85 ± 0.72 | same, β points | yes |
| D-06, I-3 | γ 3.4 ± 1.7 | two points 3.4 ± 1.7; four points 3.3 ± 1.6 | σ² from Fig. 4a converted with σ² = (0.532/θ) coth(θ/590); weighted fit | yes; four-point value added |
| D-02, I-1 | σ² 0.0063 at 13.8 GPa on γ = 1.3 | θ = 228 K, σ² = 0.00634 | 201 × (22.81/20.71)^1.3 | yes |
| D-04, I-1 | σ² 0.0062 at 31.6 GPa on γ = 2.1; static 0.0025 | θ = 230 K, σ² = 0.00623; 0.0087 − 0.0062 = 0.0025 | 202 × (19.47/18.30)^2.1 | yes |
| C-05 | 9.2% volume, 3.2% length | 9.2%, 3.17% | 1 − (20.71/22.81)^(1/3) | yes |
| C-04 | ω mean first-shell distance 0.6% above α at equal volume | 0.4–0.6% | geometry at c/a 0.623 and 1.593 | yes |
| E-05 | scaled MD 16–35% low; unscaled "of the right order only" | scaled 16–35% low; unscaled −8% to +18% away from 2.1 GPa, +41% at 2.1 | star / data; (star / 0.71) / data | first yes; second understated, corrected |
| E-06 | +7% MD against +40% data | +6 to 7%; +40% | Fig. 4a, 2.1 and 13.8 GPa | yes |
| C-03 | −0.16% from the third cumulant | −0.16% | −(2/3) × 1.2e-4 × 8² / 3.2 | yes |
| B-01 | σ² 0.00855 (195 K), 0.0144 (149 K) | 0.00855, 0.01444 | Einstein relation | yes |

Figure values behind the Major findings were re-read from 300 dpi renders of Figs. 3 and 4.

## 3. Quotations

All 44 claim texts were matched mechanically against the plain-text extraction: 38 exact. The other six (A-02, B-04, C-06, E-01, F-04, F-07) were compared by hand with the layout text; the differences are line breaks, hyphenation and symbols. None of them carries a Critical or Major finding. Quotations from the paper in the synthesis behind I-1 to I-5 are present in the paper.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` was found before correction. `claims.json` was rebuilt from the blocks after correction.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | Only non-detection is reported, and Sec. IV allows ω-like regions too small to see | no | answered in the block: the abstract and Sec. V use it as "before ω is detectable", with no sensitivity given | — |
| C-04 | EOS-fixed fit also fails and the ratio method shows the anomaly | yes, amplitude only | none; model-bias caveat on the mixing estimate added | — |
| D-02 | The paper offers disorder itself; the Raman mode softens | yes | none | — |
| D-03 | The range is stated and θE is said to be constant to 6 GPa | yes | none | — |
| D-04 | θE is defined in Sec. II as an effective value | partly | answered in the block: Sec. III D and V go on to speak of stiffness | — |
| D-06 | σ² of the second shell falls three times as far, and "≈" marks an approximation | no | answered with a calculation; confidence High to Medium | — |
| E-03 | The supplement holds the phonons and Monte Carlo runs | yes | none | — |
| E-04 | Sec. III E states the 2-ps scope | yes | none; the α shear instability reported in Sec. III E added | — |
| E-10 | "Phase stability" means the structures stay stable | no | answered in the block; confidence High to Medium | — |
| E-05 | "Magnitude" claims no more than the size, which Fig. 4a shows with or without the factor | no | finding withdrawn: Partially Supported, Major → Supported, no severity | Sec. III E and the Fig. 4a caption give the single factor λMD = 0.71; dividing it out leaves σ² within −8% to +18% of the data away from 2.1 GPa (+41% there), so the claim does not rest on the calibration |
| E-06 | The paper states that only one fifth of the size is captured | yes | none | — |
| F-01 | Sec. IV calls it an interpretation, and diffraction puts α→ω at 17 GPa | partly | answered in the block and in I-2 | — |

Severities of the other Major findings were re-rated on the rubric's tests and are unchanged. No headline claim is Critical: a narrower form of each partly supported one stands.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-05 judged on the scaled values alone; unscaled agreement understated | block rewritten; synthesis §2, I-4, tables; methods Topic 5 | group_E, 06, 05 | E-05 | yes: Supported (was Partially Supported, Major); confidence Medium |
| 2 | Ratio method, negative intercept and split-shell fitting attributed to C-007 | attributions removed; status corrected | group_B, group_C, 05, ref_8, citations.json, 06 | B-02, C-06 | no |
| 3 | I-2 said the mixing estimate favours a disordered state, without allowing for fit-model bias | caveat added | 06, group_C | C-04 | no |
| 4 | The 17 GPa diffraction onset, which favours the authors, was missing from A-04, F-01 and I-2 | added | group_A, group_F, 06, citations.json | A-04, F-01 | no |
| 5 | D-06 rested on two end points and High confidence | four-point fit and reply added; Medium | group_D, 06 | D-06 | no (confidence) |
| 6 | E-10 did not answer the dynamical-stability reading; I-4 wrote "only above about 10 GPa" | reply added; wording fixed; Medium | group_E, 06 | E-10 | no (confidence) |
| 7 | Raman mode labelled E2g, not in the abstract read | "transverse optical" | group_D | D-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statements removed.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-002 (Ref. [5]), the equilibrium α–ω boundary near 2–3 GPa, which the review quotes only as the paper's statement (F-08, I-4); C-010, that an erratum to the equation of state exists, content not seen (F-09).
