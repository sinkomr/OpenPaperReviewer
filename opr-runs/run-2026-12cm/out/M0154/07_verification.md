# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was in error and none that the review relies on could not be opened. Records were looked up with `verify_citations.py`: eight matched; two differed in year only and are not errors (C-001: online 2025-12-31, volume issue 2026; C-003: the arXiv posting is 2013, the journal article 2012).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | ref. 39 | none | not opened | — | added as unverified; the review takes nothing from it |
| C-012 | ref. 40 | none | not opened | — | added as unverified; A-07 stays Cannot Evaluate |
| C-013 | ref. 49 | none | not opened | — | added as unverified; A-06 rests on Table I and C-003 |

Valid: C-001 to C-010 (10 sources). Full-text quotations of C-001, C-002, C-003 and C-010 were matched mechanically against the copies read in Phase 4; the abstracts of C-004 to C-009 were fetched again. Phase 4 had not searched for open copies of C-005 and C-009; preprints were found (arXiv:1606.09542, arXiv:1201.5113) and read for the passages used. Refs. 62–65 are mentioned by topic only, from their titles.

## 2. Numbers

Digitisation and fits were redone with new scripts from the embedded bitmaps.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, B-03, o-TaS3 last four points | 4.3–4.6e-9 Hz⁻¹ | 4.5–4.8e-9 | marker positions, log axes | yes, within reading error |
| B-03, slope of those points | 0.02 ± 0.14; scatter ±20 % | −0.02 ± 0.15 from the four alone; 0.0 ± 0.5 with the 0.10 rms (ln) scatter of all 12 | least squares in ln–ln; power law plus floor 3.5e-9 lowers the squared residual from 0.123 to 0.088 (F ≈ 3.6 for 1 and 9 d.f., p ≈ 0.09) | no: significance was overstated; corrected |
| D table, fitted a | 0.91, 0.67, 0.60, 0.89 | 0.92, 0.67, 0.60, 0.88 | Eq. (2), log residual, two parameters | yes |
| D table, threshold-term slopes | −0.92, −1.64, −1.78, −1.08 | −0.90, −1.63, −1.78, −1.09 | Eq. (3) bracket checked on the rendered p. 17 | yes |
| o-TaS3 slope range for VT ±15 % | −1.5 to −1.8 | −1.4 to −1.9 | refit with VT scaled (poorer fit at the lower VT) | no; corrected |
| D-05, floor from normal carriers in NbSe3 | 0.70 sN; data 0.3 sN | 0.69; 0.30 | (1/1.20)²; 6.4e-12 / 2.11e-11 | yes, given IN = GNV (condition now stated) |
| D-02, sC/sN | 0.07, 0.24, 0.26 | 0.067, 0.241, 0.262 | (1/ℱ − ρ²)/(1 − ρ)², ρ = 1/2.46, 1/7.82, 1/5.35 | yes |
| D-02, largest equal-noise factor, NbS3 | 1.7 | 1.93 | 1/(0.407² + 0.593²) | no; corrected to 1.9 |
| B-08, heating of K0.3MoO3 | R(120 K) ≲ 1.9 kΩ, P ≳ 1.3 mW, ΔT ≈ 70 K | R ≲ 3.3 kΩ, P ≳ 0.8 mW, ΔT ≈ 40 K | Fig. 5a ends near 132 K, not 120 K: 38 mV / 20 µA = 1.9 kΩ there, ×1.7 by extrapolation; 5.35 × 0.692² / 3300 = 0.78 mW; × Rth 5.4e4 K/W = 42 K | no; corrected |
| D-08 | 1.44; IN/I ≤ 0.55 against 0.83 | 1.44; 0.550; 0.833 | 1.20²; 1/√3.3; 1/1.20 | yes |
| C-04 | ℱ = 5.4, 4.9, 4.8, 3.3 | same | ratios as given | yes |
| A-04 | ET four values | 860, 9.6, 35.5, 253 V/cm | VT/L | yes |
| B-01 | falls of 1.2, 2.9, 2.6, 5.0 decades | 1.2, 2.9, 2.6, 5.1 | log of peak over last point | yes |
| E-02 | collective fractions 0.17, 0.59, 0.81, 0.87 | same | 1 − IN/I | yes |

## 3. Quotations

All 36 claim texts were matched against the paper's text: 35 exactly; A-05 differs only by a line-break hyphen ("cross-sectional") and was confirmed by hand. Other quoted strings of 20 characters or more in the phase files were matched against the paper and the opened sources; one paraphrase in the synthesis (the K0.3MoO3 commensurate phase) was corrected. The quotation for C-005 was changed to the preprint's wording.

## 4. Consistency

No differences between the scrutiny blocks and the synthesis table before the changes below. `claims.json` was rebuilt from the registry and blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | Four-probe structures were made and contact resistance was separated (pp. 6, 23). | yes: no values, and the noise configuration is not stated | none | — |
| B-03 | One power law with m = −1.00 ± 0.09 fits all high-bias o-TaS3 points; four level points among 10 % scatter are not evidence of saturation. | partly | answered with evidence; wording weakened. Kept at Major, the rating the rubric requires for a headline claim that holds only in narrower form; this one is borderline | — |
| B-08 | The claim concerns NbSe3, where ℱ is taken below V/VT = 10 and I–V shows no downturn there. | yes: the downturn does not show where heating starts | heating estimate for K0.3MoO3 corrected; rating kept | — |
| D-03 | The sentence says a ≲ 1 and that 1/I is the slowest term; p. 17 says the trend may change. | yes: the fitted a of 0.6–0.7 is inside "≲ 1" and does not give 1/I, and D-04 relies on it | none | — |
| D-04 | p. 17 says the measurements do not uniquely identify the mechanisms. | yes: "One can conclude" assigns the o-TaS3 slope to a term that predicts −1.6 | none | — |
| D-05 | The sentence says "may"; p. 17 says the mechanisms are not uniquely identified; the normal current in NbSe3 may be overstated (p. 19). | no | severity lowered Major → Minor; reply added | p. 17 ("may be related", "do not uniquely identify"); p. 21 claims only constraints for theory, which stand |
| D-06 | Only a "possible" signature is offered. | no | severity lowered Major → Minor | p. 17 ("possible experimental signature", after "do not uniquely identify"); p. 21 as above |
| D-08 | The paper reports the violation, says "likely" and asks for further study. | yes: the conclusions apply the two-channel reading to all four materials without the exception | rating kept; C-009 full text read | — |
| D-09 | Dilution is within the bound in three materials. | yes: NbSe3 is not, and no curve is fitted | none | — |
| D-10 | pp. 20–21 call the mechanism plausible and say "may". | partly; the review wrongly said the abstract states it as fact | wording corrected; rating kept (headline claim in narrower form) | — |
| E-01 | Four materials with different band structures all show it. | yes: one device each, and an earlier NbSe3 device did not | none | — |
| E-02 | NbSe3's collective fraction is underestimated by IN = GNV (p. 19). | no | answered: no trend of ℱ with fraction either way; rating kept | — |
| E-05 | The abstract says "suggest" and pp. 20–21 list power, temperature, current capability and circuit noise as open. | yes: no benchmark against a conductor, and the abstract drops the conditions | confidence lowered High → Medium; Major kept, as the rubric requires for a headline claim in narrower form | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-02 judged "noise reduction" in general; the paper says "the experimentally observed noise reduction", and ℱ of 3.3–5.3 exceeds the maximum of 2 for equal channel noises (p. 15). Also 1.7 should be 1.9 | verdict raised to Supported; severity removed | group_D, synthesis | D-02 | yes: Partially Supported → Supported |
| 2 | D-05 and D-06 rated Major although hedged in the paper and unused by its conclusions | severity Minor | group_D, synthesis | D-05, D-06 | no |
| 3 | Heating estimate treated Fig. 5a as reaching 120 K | recomputed with an explicit extrapolation | group_B, methods, synthesis | B-08 | no |
| 4 | o-TaS3 flattening presented as ruling out "no evidence of saturation" | stated as a roughly 2σ hint | group_B, group_C, synthesis | B-03, C-05 | no |
| 5 | Abstract described as stating the stiffness mechanism as fact | "gives it as the interpretation without that hedge" | group_D, synthesis | D-10 | no |
| 6 | NbSe3 collective fraction used without its condition IN = GNV | condition and the paper's alternative stated | group_D, group_E, synthesis | D-05, E-02 | no |
| 7 | o-TaS3 slope range under VT changes | −1.4 to −1.9 | group_D, synthesis | D-04 | no |
| 8 | Refs. 38 and 58 read only as abstracts | preprints read; reference files and table updated | ref_38, ref_58, group_A, group_D, synthesis, citations.json | A-07, D-08 | no |
| 9 | Refs. 39, 40, 49 missing from the citations table | added as unverified | citations.json, synthesis | A-06, A-07 | no |
| 10 | E-05 confidence High for a judgement experts might weigh differently | Medium | group_E, synthesis | E-05 | no |
| 11 | Top axis label clipped in the figure crop | recropped | figures/fig3d_crop.png | B-03 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: refs. 39 and 40 (C-011, C-012), which might give the TP0 ≈ 470 K of Table I (A-07, Cannot Evaluate); ref. 49 (C-013), cited by the paper for the commensurate phase (A-06 does not rest on it). The checklist items P-25 and P-27 are the reviewer's own judgement of standard practice.
