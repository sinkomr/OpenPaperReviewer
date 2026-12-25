# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001 to C-013 (13 sources). The record lookup matched all 13 (first author and year; the titles of C-010 and C-011 carry MathML and were compared by hand). C-002, C-003, C-004, C-005 and C-007 were checked against full-text copies; the others at abstract level. C-012 and C-013 were added in this phase, because E-04 relied on [6] and [7] without opening them. The full text of [17] is closed; the sign change attributed to it stays unchecked (C-04, Cannot Evaluate).

## 2. Numbers

The embedded images of Figs. 1 and 3 were extracted and digitized again, independently of the values in the phase files.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, Topic 2: Drude DC vs 0.3–2.5 THz window, lower mobility, 2 / 3 / 5 T | 3.23/2.85, 2.22/2.08, 1.35/1.21 | 3.227/2.852, 2.218/2.082, 1.352/1.210 | numerical (2/π)∫Im σ/f df, n = 1.65e11 cm⁻², half-width 0.2 THz, m* = 0.067 | yes |
| Topic 2: higher-mobility Drude deficits | ≤ 0.09 | 0.089 at 2 T, less above | as above, n = 1.4e11, half-width 0.05 THz | yes |
| C-01: weight above 2.5 THz | 0.12 at 5 T, 0.03 at 3 T | 0.119, 0.027 | as above | yes |
| C-02: window integral of data, lower mobility, 3 T | 2.13 | 2.09 | 0.31–2.29 THz, cyan pixels of Fig. 1c, legend masked | yes |
| C-02: window integral of data, higher mobility, 3 T | 2.10 | 1.77 signed; 2.08 without the part above 1.5 THz | same on Fig. 1f | only with the positive tail left out; text now gives 1.8–2.1 |
| C-02: linear continuation below 0.31 THz, 3 T | 0.36 and 0.1 | 0.32 and 0.09 | (2/π)·abs(Im σ(0.31 THz)) = (2/π)·0.50 and (2/π)·0.14 | yes, within reading error |
| C-02: 2 T window and omitted part | about 3.5 and 0.8 | 3.47 and 0.75 | Fig. 1b, (2/π)·1.18 | yes |
| C-02: green points and DC, Fig. 3 | as stated | (a) 2.2 at 3.0 T, 1.85 at 4.0 T; (b) 2.03 at 3.0–3.2 T, 1.96 at 3.5 T, 2.4 at 2.6–2.8 T | read from the figure | yes; (b) coincides with DC up to 3.5 T |
| D-03, E-02: Fig. 4b differences | 0.30 at µ = 0.565 | 0.92 − 0.61 = 0.31 | read from the figure | yes |
| A-04, A-03: ν = 2 fields; lower-mobility half-width | 3.4 T, 2.9 T; 0.21 THz | 3.41, 2.90; 0.209 | nh/2e; e/(2πm*µ) | yes |
| B-08: nh/eB, higher mobility | 2.8 at 2.1 T, 1.65 at 3.5 T | 2.76, 1.65 | nh/eB | yes |
| A-05: sign of Eq. (5) | opposite to Eq. (4) | σxy ≈ −(n+1)/Z0 e^{i∆φ} θ̂/Txx | algebra from Eq. (4) and the definitions | yes |

## 3. Quotations

All 30 claim texts were matched against `paper.txt` by `build_claims.py`: 16 exact, 11 as words only, 3 not found (B-08, B-10, C-02). The three were checked by hand and are verbatim apart from hyphenation, column breaks and the σ superscript.

## 4. Consistency

`claims.json` was built from the registry and the blocks; the synthesis table was updated to match. No other difference remained.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 (Major) | The window is stated; the sentence is about that integral; the paper itself concludes that 0–0.3 THz must matter. Completing the integral smoothly does not create a plateau. | no | severity lowered to Minor; verdict kept (the higher-mobility upper plateau is matched) | Fig. 3 caption; p. 3, "the missing low frequency 0–0.3 THz range must be crucial". The conclusion survives because the green points are presented only as a windowed integral, and a smooth continuation moves the 3 T value from 2.2 to about 2.5, away from DC. |
| E-02 (Major) | The dashed line is a resonance without quantization and has no plateau; the green points with a restored tail have none; the model shows it directly; the paper allows "rounded step features". | no | verdict raised to Supported, severity none | p. 1, "only subtle rounded step features, but no quantized plateaus"; p. 3 and Fig. 3, dashed line from fitted Drude parameters; Fig. 4b, green circles; p. 4. The conclusion survives because neither truncation nor a smooth tail changes it. |
| E-01 | The abstract calls the route "complementary" and states Eq. (1) openly as the KK relation. | partly | none: the wording "demonstrate … understanding quantization" still needs narrowing to one model and a sum-rule accounting | — |
| E-03 | The statement is made with numerics, and Fig. 4b shows it. | yes | confidence lowered to Medium (a matter of judgement); noted that the model itself has an exception at µ ≈ 1.15 ℏωc | — |
| E-04 | "Enforced" means required by KK given a topologically quantized DC value. | yes, in the strongest reading | none | — |
| E-05 | The measured 0.3 THz values differ from DC, so something lies below. | yes (C-03) | none: that does not show impurity origin or "exactly the correction" | — |
| E-06 | KK is a quantitative link and the model closes it. | yes | confidence lowered to Medium; severity kept, since measured data do not close | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The truncation objection did not say that completing the integral moves away from DC, and was rated Major | C-02 rewritten and re-rated | group_C, 06_synthesis | C-02 | severity Major to Minor |
| 2 | E-02 narrowed although the paper's own passages and the reviewer's tail estimate leave it standing | E-02 rewritten | group_E, 06_synthesis | E-02 | Partially Supported / Major to Supported |
| 3 | Higher-mobility window integral stated as 2.10 without saying how the positive high-frequency values were treated; continuation 0.36 | 1.8–2.1 and 0.32 | group_C, 05_methods | C-02, C-03 | no |
| 4 | Confidence High on judgements experts may weigh differently | Medium | group_E, 06_synthesis | E-03, E-06 | no |
| 5 | [6], [7] relied on without being opened | abstracts opened, C-012 and C-013 added | citations.json, group_E, 06_synthesis | E-04 | no |
| 6 | [26] recorded as not checked | matched on repeat lookup | 01_checklist_and_references | none | no |
| 7 | Citation verification recorded as partial | all | 06_synthesis, run.json | none | no |
| 8 | Issue I-1 (truncated KK test) no longer Major | moved to section 4; issues renumbered | 06_synthesis | C-02, E-02 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several sources were read at abstract level only (see `citations.json`).
