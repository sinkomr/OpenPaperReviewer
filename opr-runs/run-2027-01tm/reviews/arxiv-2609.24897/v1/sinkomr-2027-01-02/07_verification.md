# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001 to C-010 (10 sources). `verify_citations.py` matched all ten records (C-010 carries a known addendum, C-002 a known correction). Supporting passages were found again in the local full texts of C-001 to C-004 and C-008, and in the OpenAlex abstracts of C-005, C-006, C-007, C-009 and C-010. Two adjustments that are not source errors: the quotation recorded for C-001 did not show the scaling forms it is cited for and was replaced by one that does; C-007's abstract supports temperature evolution in UAs2 but says nothing on how strong it is inside the ordered phase, now noted in the reference report, the citations table and the synthesis (G-05 keeps Supported, Medium, mainly on the USb2 full text).

## 2. Numbers

Marker and line positions were read again from the PDF's vector drawing (Figs. 2a,b and 3a-d), independently of the review's reading. Resistivity above 140 K was read from Fig. 1c by eye (about ±5 µΩ cm).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-06, I-1: σA/Ms at 20-100 K | 427, 448, 455, 452, 443, 420 | the same | Fig. 3b value / Fig. 3a Ms | yes |
| B-06: Ms in Fig. 3a | "M at high field" | M at 8 T | Fig. 2b at 8 T: 1.023, 0.980, 0.861, 0.706, 0.494 | yes, now stated |
| New, B-06: σA/M0, M0 = 6-8 T intercept of M(H) | — | 434, 465, 462, 435, 452 at 20, 70, 100, 120, 140 K | same fit gives ρxy intercepts 59.4, 70.5, 69.4, 49.8, 17.5, equal to Fig. 3a | added |
| B-06: ρxx from Eq. 2 | 362 to 432 | 362, 432 at 20, 100 K | ρxx² = ρA/σA − ρA² | yes |
| C-01: refit R0, rms (T ≥ 150 K) | −1.5×10⁻⁹, 1.4×10⁻¹⁰ | −1.16×10⁻⁹, 1.15×10⁻¹⁰ | least squares on the six Fig. 3c points | no; corrected |
| C-02, I-2: rms of ρ²M | 2.6×10⁻¹⁰ | 2.7×10⁻¹⁰; M alone 0.8×10⁻¹⁰ | same points | yes; M-alone added |
| C-04: ρmag²M predicted/measured | 8.11/7.75 … 8.70/7.79 | 8.14/7.78 … 8.72/7.81 | same | yes |
| C-04: within 5% to 80 K, 12% overall | as stated | 4.7%, 11.6% | fit T ≥ 150 K | yes |
| C-04: windows 130-175 K | ≤10% (ρ²M), 8-28% (ρM) below 80 K | ≤10%, 8-27% | same | yes |
| C-04: total ρxx instead of ρmag | not tested | ≤3.7% to 80 K, ≤10.5% overall | R0 + Bρxx²M | added |
| C-04: a ρM + bρ²M, constant a, b | not tested | within 4% except 225 K (13%) | three-parameter fit, 16 points | added |
| C-03: linear form misses | 11-25% | 10.5-25% | as above | yes |
| B-04: M and ρA at 160, 225 K | 31%/5%, 12%/0.5% | the same | Fig. 3a | yes |
| B-04: Eq. 3 magnetic term at 225 K, 8 T | about 9 µΩ cm | 8.9 µΩ cm | (1.00 + 0.119)×10⁻⁸ × 8 T | yes |
| E-04: W(20)/W(160) from bare division | 1.3, 2.4, 5.6, 7.7 | 1.3, 2.4, 5.7, 7.8 | own simulation, flat DOS | yes; 20 K to 30 K step compared with Fig. 9 |
| E-04: W rises 60% from 91 to 20 K | 60% | 59% | 1.00/0.63 (Fig. 9) | yes |
| F-03: 960/450 | 2.1 | 2.13 | | yes |
| A-05: Debye temperature | 266 K | 266 K | (12π⁴·3R/5β)^(1/3) | yes |

## 3. Quotations

The 38 claim texts were matched against the reading-order text by `build_claims.py`: 34 exact. A-05, A-06, B-03 and B-07 were not found because equations and symbols break the text; each was checked by hand and is verbatim. The abstract in `00_extraction.md` matches the PDF (the fourth sentence checked by eye). One quoted phrase in the synthesis, "reflects the evolving correlated electronic structure", was not the paper's wording and was replaced by it ("reflects the progressive evolution of the underlying correlated electronic structure", p.9).

## 4. Consistency

No disagreement between blocks, synthesis table and `claims.json` was found before the corrections. `claims.json` was rebuilt from the blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | The sentence's first half is true (progressive development across TC), and ρA is broader in T than the M intercept (0.84 against 0.53 of the 20 K value at 120 K) | no | verdict lowered to Partially Supported; severity Critical to Major | Figs. 2a and 3a show the progressive development; the headline sentence survives in that narrower form, with ρA's extra breadth explained by ρxx |
| B-06 | σA/M(8 T) falls fourfold from 100 to 150 K, so σA does not follow the moment across the transition | in part (only by doubting the intercept above 110 K) | answered with evidence (σA/M0 flat from 20 to 140 K) | — |
| C-02 | Fert-Levy skew scattering is the established description of paramagnetic f-electron metals, and ρM fits better than ρ²M | in part | answered with evidence (M alone fits better than both) | — |
| C-04 | ρ²M still misses by 12% at 120 K, and ρmag is not the total resistivity | in part | answered with evidence (total ρxx; two-term fit) | — |
| G-02 | ρxx itself changes with temperature, reflecting the electronic structure; ARPES changes in the same range | no for ρxx | answered: the paper assigns that resistivity to spin-dependent scattering (p.4); σA/M shows no change. Critical kept | — |
| E-04 | The paper says weight "increases more rapidly below approximately 90 K" (p.8), which the data show; the flat window 3 rules out a processing artefact | no (window 3 and the shape of the artefact were not weighed against it) | answered in part: both points now in the block and synthesis; verdict and severity kept, since no 90 K onset is shown and "develops only below" (p.9) overstates. The closest call in the review | — |
| F-04 | Fig. 5e,f computes Berry curvature and σint from the same band structure | yes, Topic 5 and F-04 | none; the crossing's share of σint(EF) is not given | — |
| G-01 | The four curves in Fig. 9 do differ in temperature dependence | yes | none; one supporting remark that misread "neither quantity" (p.9, which refers to W and ρA, not ρmag) removed | — |
| G-03 | A calculated magnetic Weyl crossing plus a large anomalous Hall effect is a usual basis for the label | yes | none; the narrower form stands | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Departure of σA/M above 100 K left as unexplained or unreliable; Ms not identified as M(8 T) | like-for-like M0 analysis added; figure redrawn | group_B, group_G, 00_extraction, 05_methods, 06_synthesis, figure | B-04, B-06, G-01, G-02 | no |
| 2 | B-04 judged as a whole although its first half holds | Partially Supported, Major | group_B, 06_synthesis | B-04 | yes |
| 3 | B-02 "Contradicted" for a broad maximum whose curve differs by 1% between 80 and 90 K | Partially Supported | group_B, 06_synthesis | B-02 | yes |
| 4 | C-01 refit offset and residual wrong | −1.16×10⁻⁹, 1.2×10⁻¹⁰ | group_C | C-01, C-02 | no |
| 5 | C-02 "fits about equally well" understated the non-discrimination | all three forms reported | group_C, 06_synthesis | C-02 | no |
| 6 | Intrinsic-form fit used only ρmag | total ρxx and two-term fits added | group_C, 06_synthesis | C-04, G-02 | no |
| 7 | Bare-division alternative stated without the evidence against it | window 3 and curve shape added | group_E, 05_methods, 06_synthesis | E-04 | no |
| 8 | G-01 said ρmag's peak conflicts with the paper's wording | removed | group_G | G-01 | no |
| 9 | Non-verbatim quoted phrase | replaced | 06_synthesis | G-02 | no |
| 10 | C-001 quotation off point; Ref. 38 support overstated | quotation replaced; "supports in part" | citations.json, ref_1, ref_38, 06_synthesis | G-05 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-005, C-006, C-007, C-009 and C-010 were read as abstracts only.
