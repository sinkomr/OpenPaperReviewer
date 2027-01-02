# Verification log

Done in a fresh context: yes
Web access: yes (publisher records looked up; source texts read from the copies opened earlier in this run)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Abberley et al. 2018 (reference [12]) | metadata | could not open (not opened; record only) | none | added to the table as unverified; the review states only the addendum notice |

Valid: C-001, C-002, C-003, C-004 (4 sources). Records of all four match by DOI lookup (the C-004 title carries markup in the record and was compared by eye). Quotations for C-001 to C-004 were found in the opened copies.

## 2. Numbers

The model results were recomputed with a separately written structure factor (explicit arm vectors, finite sum, unpolarised light, azimuthal average), not with the reviewer's script.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-08, homochiral Imm, Imp, Ipm over Ipp | 3.96, 0.36, 0.13 | 3.96, 0.36, 0.13 | α = 0.08, θ = 10°, ε = 0.62, γ = 1.14, C = (0, π, 0) | yes |
| D-07, adjacent alternation | 3.96, 0.20, 0.35 | 3.96, 0.20, 0.35 | tips + − + − | yes |
| D-07, ratio near 1.5 needs layers 1, 3 opposite | about 1.5 | 1.52; 0.09 at C3 = 0.57 | tips + + − −; matches the red curves of Fig. S7 | yes |
| D-08, reflection at q4(2 − a + b) | 29.4 deg; 1.0–3.7 × Ipp | 29.37 deg; 0.99, 1.80, 3.72 | arm separation 0, d0/4, d0/2 | yes |
| D-08, same, other constants | — | 0.72 (alternating), 0.32 (C4 = C2 + π); 1.5–6 for α 0.05–0.12, θ 0.15–0.2 rad, separation 0.25–0.5 d0 | homochiral unless stated | added |
| D-08, position from plotted peaks | about 29.4 deg | 29.3 deg | q = q4 + q(1 − a + b) = 0.0405 + 0.0321 = 0.0726 Å⁻¹, λ = 43.8 Å | yes |
| D-08 (iii), C4 = C2 + π inner peak | Imp/Ipp ≈ 4.2 | 4.16 | — | yes |
| C-05, D-05, positions | a = 0.40, b = 0.20; ε ≈ 0.63, γ ≈ 1.26 | same | from 0.016, 0.032, 0.048, 0.065 Å⁻¹ with q4 = 0.0405 | yes |
| D-09 | 131° per unit, period 11 layers | same | 2γ = 2.28 rad; 2π/2γ = 2.76 units | yes |
| A-05 | d/L ≈ 1.55 | 1.56 | 73/(35.6 + 9 × 1.25) | yes |
| B-02 | about 2.4 molecular lengths | 2.3–2.4 | 2π/0.076 = 83 Å; 83/35.6 | yes |
| A-06 | ranges 4, 5, 4, 5, 3 K | same | Table S12 | yes |
| C-04 | centre 0.0404 Å⁻¹ | 0.0405 | (0.054 + 0.027)/2 | yes |

Figures re-read: Fig. 3a,b (no maximum near 13 deg or 29.4 deg; the window ends at 30 deg; grey symbols at two temperatures), Fig. S5 (three new reflections), Figs. 6a, S6, S7, S8.

## 3. Quotations

`build_claims.py` compared all 40 claim texts with the paper's text: 38 exact, B-06 matched as words only, C-07 not found. Both are non-Major; both agree with the text on reading (a formula in B-06, a hyphenated line break near C-07). The SI quotations in D-07 and D-08 were read against the text.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` after the rebuild.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | The paper says other series deviate, and marks what could not be established | no | verdict raised to Supported; severity removed (was Major) | p. 4, same sentence ("similarities and deviations"); p. 8 (exact path not determined); Fig. 1 caption (SmCTB-mod only where proven). The coarse trend, which the claim states, stands |
| C-05 | The fourth peak is weak; the SI compares Ipm with Imp as observed quantities | yes, in part (a weak peak could be hidden) | none | — |
| D-01 | It is offered as a proposal | yes; the Fig. 1 caption and Conclusions state it as fact | none | — |
| D-03 | The ratio a matches the neighbouring DH, in two compounds | yes, D-03 | none | — |
| D-07 | Opposite tips means a fixed laboratory direction | partly | answered with evidence (Fig. 6a and S6 captions; Fig. S7 curves reproduced by layers 1, 3 opposite); added that the alternating case also has an unseen 29.4 deg peak | — |
| D-08 | The SI states the inner-order limitation and calls the set the simplest of several | partly | answered with evidence: Fig. 6 caption and Conclusions ignore the limitation; 29.4 deg reflection is not stated anywhere | — |
| E-01 | Fig. 6d shows units between all-in-one-plane and clock-like | no | answered with evidence: that family does not fit the fitted ε, γ | — |
| E-02 | The abstract describes where the phase appears | yes, E-02 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-01 judged Partially Supported, Major, for differences the paper itself states; the claim speaks only of fundamental trends | Supported, confidence Medium; I-6 removed and its content moved to section 2 | group_A, 05_methods, 06_synthesis, claims.json | A-01 | yes: Partially Supported to Supported |
| 2 | A-02 said Table S12 lists SmCTB-C for m = 3–7, and summary said 3–5 | m = 3–6 | group_A, claims.json | A-02 | no |
| 3 | D-07 did not say which assignment gives the SI's heterochiral result, or that the alternating case also has a 29.4 deg peak | added both, and the authors' likely reply | group_D, 05_methods, 06_synthesis | D-07 | no |
| 4 | Arm order described as z and z + d0/2; the script uses the opposite order, which is what reproduces Fig. S8 | description corrected | 05_methods, group_D | D-07, D-08 | no |
| 5 | D-08 did not give the reason for, or limits of, the 29.4 deg prediction | added | group_D, 05_methods, 06_synthesis | D-08 | no |
| 6 | E-01 did not answer Fig. 6d | added | group_E | E-01 | no |
| 7 | E-02 carried an unsourced literature statement | replaced by what [13] says [C-001] | group_E, citations.json | E-02 | no |
| 8 | Reference [12] notice had no citations entry | C-005 added | citations.json, 06_synthesis | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (reference [12]; only the addendum notice). The paper's other references were checked for record only and no finding rests on them.
