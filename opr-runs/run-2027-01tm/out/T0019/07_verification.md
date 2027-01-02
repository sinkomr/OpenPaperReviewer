# Verification log

Done in a fresh context: yes
Web access: yes (through the run's proxy; the publisher of reference 50 refused the request)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Lesko et al., optical control in a Floquet topological insulator | full_text (arXiv v2) | error | other: journal venue and year given against an arXiv identifier | patched to cite the preprint; statement unchanged |
| C-014 | Yang et al., EELS of irradiated 4H-SiC | metadata | could not open (HTTP 403 at the publisher; repository refused in Phase 4) | none | stays unverified; B-06 remains Cannot Evaluate |

Valid: C-001 to C-012 (12 sources). The record lookup returned 14 matches after the C-013 fix. The recorded quotation of each of C-001 to C-013 was matched mechanically in the downloaded arXiv text. C-002, C-003, C-004, C-005, C-007, C-001 and C-011 were also searched for the other statements the review attaches to them. Published versions were not opened.

## 2. Numbers

Figure values were recomputed with new code from the embedded images (nearest colour on the colour bar, ±1 scale; maximum colour residual 1.7 RGB units).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03 table, −0.42 to −0.35 eV | 2c−2b +0.89; 3a +0.67 | +0.89; +0.66 | mean over \|k_y\| < 0.03 | yes |
| D-03 table, −0.58 to −0.50 eV | +0.48; −0.31 | +0.48; −0.32 | same | yes |
| D-03 table, −0.73 to −0.66 eV | +0.42; −1.00 | +0.41; −1.00 | same; 41-58 % of pixels saturated | yes, but not a test; now marked |
| D-03 unsaturated share | 81 %, all positive | 76 %, all positive | pixel pairs with both \|value\| < 0.98 | no (edge rounding); wording changed |
| D-03 scale ratio to flip the sign | above 3 | 3.3 (all pixels), 7 (unsaturated) | mean σ+ / mean σ− | yes |
| D-03, new test | none | +0.48 re-centred; +0.35 to +0.61 with ±0.1 eV shifts | each map re-centred on its lower-lobe crossing; σ− shifted in energy | sign unchanged |
| C-06, calculated 2f−2e | +0.28, −0.19 | +0.29, −0.20 | same windows | yes |
| C-01 | s-pump within 0.06 of zero; σ+ −0.55 | −0.10; −0.61 | −0.50 to −0.35 eV | no; corrected |
| D-01 | crossings 0.01 Å⁻¹ apart | 0.011 | σ+ −0.0174, σ− −0.0065 | yes |
| Methods Topic 2 | mirror difference 0.003 | 0.0030 | Fig. 3a against its mirror image | yes |
| E-03 incident field | 4300 kV/cm | 4283 | (2·0.94F/τ / cε0)^½ | yes |
| E-03 in-plane field | 1180, 900 kV/cm | 1181, 899 | 3028 × 0.390, 0.297 | yes |
| E-03 gap | 5 meV; 13 meV | 5.4; 12.7 | 2(ħv_F E/ħω)²/ħω form; ÷cos 65° | yes; blocks saying 5-15 set to 5-13 |
| F-01 bare width | about 0.002 Å⁻¹ | 0.0014-0.0033 | 2√3 m/ħv_F | yes |
| Fig. 3e calculated width | not stated | about 0.07-0.08 Å⁻¹ | half maximum read from the panel | new |

## 3. Quotations

All 39 claim texts were matched against `paper_raw.txt`: 37 exact; C-05 matches in words only (symbols); A-04 not found because a line break removes a hyphen. Both were checked by eye and are verbatim.

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json` after the rebuild. The in-plane gap was given as 5-15 meV in some blocks and 5-13 meV elsewhere; now 5-13.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 | Fig. 2 is a saturated display, or the maps were aligned before subtraction | partly | answered with evidence (unsaturated window; re-centring and energy shifts) | — |
| D-04 | The EDC is a standard cut | yes | none | — |
| C-02 | Helicity reversal with an s-pump control is the predicted signature; drift cannot make it | partly | answered with evidence (rigid k shift does not remove it); other causes remain | — |
| C-05 | The sentence is about the light-induced part; the total map includes a static background | no | severity lowered, Major to Minor | p. 10 ("light-induced dichroic contributions"); Fig. 2a, whose background is negative at k_y ≈ 0 near −0.55 eV. The helicity difference keeps one sign, so the sentence and the conclusions drawn from it stand with a caveat on σ− |
| C-06 | Main lobes are reproduced | yes | evidence added (calculated σ+ changes sign relative to s-pump) | — |
| D-01 | The subtraction removes equilibrium terms by construction | partly | confidence High to Medium; severity kept | — |
| D-05 | Signs and localisation agree | yes | none | — |
| D-06 | The wording is only "suggesting", and Fig. S5f predicts a vanishing region | yes | none | — |
| E-03 | 4000 kV/cm is the incident field by convention, and Fig. 4 is a model | yes | none; scaling law in the block corrected | — |
| E-05 | The paper states that the signal is suppressed beyond the Floquet gap (p. 38) | no | answered; confidence High to Medium; severity kept because the condition is not checked for the sample | — |
| B-04 | The paper itself allows a small gap | no | answered; severity kept because the conclusions ignore it | — |
| E-09 | Geometry and model checks exclude artefacts | yes | none | — |
| F-01 | The paper's broadened calculation gives a feature as wide as the measured one | no; the review's width argument was wrong in emphasis | argument rewritten; verdict and severity kept, since the calculated reversal is absent and no experimental control separates other causes | — |
| F-05 | Same reply | no | argument rewritten; verdict kept, as the width comes from broadening and not from the texture | — |
| F-02 | "Link" means a theoretical connection | partly | answered; confidence High to Medium | — |
| F-03 | Dichroism is meant to work where no gap is visible (p. 4, ref. 34) | yes (A-04, F-03) | none; rests on D-03 and F-01 | — |
| F-04 | Follows from the headline | yes | none | — |
| F-06 | Robustness is established theory | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-05 judged the total σ− map against a sentence about the light-induced part | block rewritten; severity Minor; removed from the I-1 heading; listed under minor points | group_C, synthesis | C-05 | no (severity yes) |
| 2 | Width comparison (0.002 against 0.09 Å⁻¹) ignored the broadened calculation in Fig. 3e | rewritten | group_F, synthesis | F-01, F-05 | no |
| 3 | Floquet mass scaling written as E²/ω | E²/ω³ (A²/ω); numbers unaffected | group_E | E-03 | no |
| 4 | s-pump and σ+ values in C-01 | corrected | group_C | C-01 | no |
| 5 | In-plane gap range inconsistent | 5-13 meV | group_E, group_F | E-03, E-05, F-03 | no |
| 6 | Table row from mostly saturated pixels shown as a value | marked as not a test | synthesis | D-03 | no |
| 7 | Alignment and energy-shift robustness not tested | added | group_C, group_D, synthesis, methods | C-02, D-01, D-03 | no |
| 8 | Confidence too high for judgements experts could weigh differently | Medium | group_D, group_E, group_F, synthesis | D-01, E-05, F-02 | no |
| 9 | C-013 record | preprint cited | citations, synthesis | A-02 | no |
| 10 | Reference 35, opened and relied on, missing from the references section | added | synthesis | none | no |

Final sweep: no source is marked as unusable; C-013 is used only as corrected.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 (reference 50); only B-06 (Cannot Evaluate, Minor) and the note in the references section that it could not be read.
