# Verification log

Done in a fresh context: yes
Web access: yes (record lookup run here; source texts were the arXiv copies downloaded in this run)

## 1. Sources

No source had a result of error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010 (10 sources). `verify_citations.py` matched all 10 records. Each recorded quotation was found mechanically in the arXiv copy. C-006 was also read against the sentence it is cited under, which led to the E-01 change below.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, B-03 (Fig. 2a) | 3–6 combined standard errors | 3.1–5.6 | re-read of vector points and bands; ejection smoothing also at 0.131 EF (3.8–4.9 on the blue line at −0.3 to −0.1) | yes |
| B-03 (Fig. S2) | above 3 standard errors at each coupling analysed | same | binned residuals, 8 couplings | yes |
| 05 Topic 2, I-1 | data β 0.1–4 EF⁻¹, below simulation in 16 of 16 | 0–4.2; 16 of 16 | four choices of smoothing and weighting | yes; range widened |
| 05 Topic 3, I-1 | simulated β 2.5–5.7 | 1.9–5.9 | same four choices; without pulse broadening 2.1–7.3, not 5.26 | restated |
| 05 Topic 3, B-05 | simulated ΔF̃ − ΔF about 0.01 EF | 0.03–0.07 EF | β fixed, matched smoothing on both sides; the 0.01 came from smoothing one side only | no, corrected |
| B-04, I-1 | mean difference 0.126 EF; 1.3–3.7 error bars at 1/kFa ≤ 0 | same | from the Fig. 2b marker coordinates | yes |
| C-01, I-2 | offsets 0.15–0.22 EF, 3.8–8.4 error bars | 0.149–0.220, 3.8–8.4 | ΔF̃fit minus theory | yes |
| E-04 | about 20–35% near unitarity for one estimator | 36–48% (ΔF̃fit), 9–17% (ΔFfit) | at 1/kFa = −0.30, −0.02 | no, corrected |
| B-02 | mean 0.03 EF, within 0.09 EF | 0.029, 0.087 | refit of 8 couplings | yes |
| D-04, D-06 | χ² 113 (13), 67 (9) | 113.3, 66.7 | sum of squared offsets over plotted errors | yes |
| B-01 | correction about 2.3 at α = 0.58 | 2.26 | Eq. S1, C0 = 0.615, C1 = 2.46 | yes |
| E-05 | EF/h = 33 kHz, R* kF = 0.022 | 33.3 kHz, 0.0217 | ħ²kF²/2mLi, 65.2/3000 | yes |
| D-03 | C/(2NkF) = 5.8 | 5.79 | 0.30 × 2π²/√(mLi/mr) | yes |

## 3. Quotations

All 25 claim texts were matched against the paper's text: 24 exact and 1 (D-01, an equation) as words only, checked by hand. Short quotations in the synthesis and blocks that bear on the Major findings were matched.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. No disagreement was found before the changes below; the synthesis appendix was updated to match them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | The theorem is exact, small deviations are acknowledged, and both legs agree over a broad range | yes, A-01 and I-1 | none | — |
| B-03 | "Uncertainties" include single-shot scatter, which is larger than the offsets; curves agree near the peak | partly | answered with evidence: offsets are coherent over many points and survive the paper's ejection smoothing | — |
| B-04 | The difference between directions is stated and partly explained by resolution | yes; the abstract states satisfaction without that limit | none | — |
| C-01 | The text says "small quantitative deviations"; SM says truth lies between the two estimates | partly | answered with evidence: offsets exceed error bars and at four couplings both estimates lie above theory | — |
| E-04 | A first demonstration needs only to open the route; accuracy can improve | yes, E-04 (accuracy of 0.1–0.2 EF) | none | — |

Severities re-rated on the rubric's tests: the five Major findings stay Major, since each headline claim survives only in a narrower form.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The review's repeat simulation was said to give 0.01 EF; this came from smoothing one side only | 0.03–0.07 EF, consistent with the paper's 0.05; B-05 wording "considerable extent" accepted | 03 group_B, 05, 06 | B-05 | yes: Partially Supported (Minor) to Supported, Medium. Passage: SM II C, p.7 gives 0.13 and 0.05 EF and names a likely cause of the rest |
| 2 | Fitted exponents were given without their dependence on processing, or the bias on ideal spectra | Ranges and caveat added | 03 group_B, 05, 06 | B-03, B-04 | no |
| 3 | E-01 was Supported although [26] tests a heat-exchange theorem, not the TCFT | Partially Supported, Cosmetic, High | 03 group_E, 04 ref_26, 06 | E-01 | yes |
| 4 | E-04 percentage wrong | 35–50% and 10–20% | 03 group_E | E-04 | no |
| 5 | Triage said [31] supports a power law without having opened it | Reworded as the paper's citation | 01 | none | no |
| 6 | C-01 did not address the theory band or the text's caveat | Sentences added (band seen, not measured) | 03 group_C | C-01 | no |
| 7 | Citation line said partial although every source relied on is confirmed | all | 06, run.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none that the review relies on. Background references of the paper were not record-checked.
