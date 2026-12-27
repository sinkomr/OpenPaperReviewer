# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Raïâ et al., Solid State Commun. 355, 114932 (2022) | metadata | could not open | — | kept as unverified: publisher host refused by the network settings, no open copy listed in OpenAlex or Europe PMC; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004 (4 sources). The record lookup matched all five. The statements attached to C-001, C-002 and C-003 (densities, fixed-field dispersion measurement, hybridization, free and pinned fits, A, weak superlattice lines) were found in the full texts. C-004 was read as an abstract, and the review attributes the formula to Vovk et al.'s citation of it, not to the abstract.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02, I-1 | vg(S1) 1367-884 m/s; S2/S1 0.94-0.95; S3/S1 1.04-1.05 (exchange neglected) | without exchange the same; with exchange 1477-993; 0.93-0.95; 1.02-1.03 | DE formula, γ/2π 2.86 MHz/Oe, Meff and Aex of Table 2, q 13.1 µm⁻¹, d 47 nm; exchange field 2Aq²/M is 39 Oe for S1 and adds about 110 m/s | no: replaced |
| E-02 | Table 3 ratios 1.34, 1.35 | 1.340, 1.351 | 2055/1534; 2073/1534 | yes |
| D-03, I-2 | S3 reduction 9-14%, mean near 12% | 7-13%, mean about 10% | marker centres from Fig. 8a,c; S1 interpolated to S3 q: 9.0, 7.7, 7.0, 11.7, 11.7, 13.0, 11.3% | no: replaced |
| D-03 | FEM 11, 12, 13% at q 10, 16.6, 23 | 10.5, 11.9, 12.8% | lowest curves: 6.56/7.33, 9.95/11.29, 12.87/14.76 | yes |
| D-03 | Fig. 7a against 7c 22% | 21.9% | (9.15−7.15)/9.15 | yes |
| D-02 | Fig. 7c matches q≈11.7, no Fig. 8c point at 13.1 | S3 markers at 11.65 (7.2, 10.19) and 12.89 (7.81, 9.54, 11.29) | marker centres, Fig. 8c; Fig. 7c peaks ≈7.2, 10.2 GHz | yes |
| D-04 | data 2-3% near 13, up to about 9%; FEM 3-5% | 1-4% at 10.7-14.4; range 0.5-11%; median 5%; FEM 3-4% | marker centres and curves, Fig. 8a,b | no: replaced |
| D-06 | residuals about 5-8% at high q for S2 | S2 median 5%, up to 8% (1.25 GHz); S1, S3 median 2%, max 5% | nearest curve to each marker | yes, narrowed to S2 |
| D-09 | 7749 kg/m³; 8.78 g/cm³; 12% and 6-7% below | 7.749; 8.78; 11.7%; 6.2-6.6% | 0.5×8.90+0.25×7.874+0.25×5.323; 4×246.34/(N_A×(5.712 Å)³) | yes |
| C-02 | Fig. 5 pairs match Fig. 6a one field step lower | confirmed; Eq. (1) gives 9.13 GHz at 890 Oe against a 6.5 GHz peak | Fig. 5 rendered at 300 dpi, Fig. 6a image | yes |
| C-09 | 4.6, 4.5, 4.1 nm | 4.64, 4.54, 4.14 | sqrt(A/2πM²) with Table 2 | yes |
| C-08 | about 12% lower with 47 nm | 11.6% | 1−(47/50)² | yes |
| D-11 | limit 23.6 µm⁻¹ | 23.62 | 4π/0.532 µm | yes |

## 3. Quotations

All 35 claim texts were matched mechanically against the text without layout: 33 exact. D-01 and E-01 were not matched because of words broken across lines ("R-SAW", "Cr-"); both were checked by hand and are verbatim. The E-03 text began with a capital that the paper does not have at that place; corrected. The quoted phrases used in the Major and Critical findings are verbatim.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. The synthesis table was updated to the changed blocks (D-06, D-07, D-09). No other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 | Table 3 has uncertainties and is called "estimated"; fields or q may differ from the review's | yes: no method, field or q is given | answered with evidence (exchange added; buffered values exceed the estimate at any field at q 13.1) | — |
| E-03 | Table 2 barely changes while the acoustics do, so the mechanisms differ | yes: no magnetic interfacial mechanism is tested, and the paper's argument uses Table 3 | none | — |
| E-01 | velocities agree within errors for Cr and W | yes: it rests on Table 3 | none | — |
| E-05 | W changes SAW by over 10% with static parameters nearly fixed | yes: one side only | none | — |
| D-03 | S1 exceeds S3 by about 15-16% near 13 µm⁻¹, so 16% comes from the data | no | answered with evidence: that is relative to S3, the reduction from S1 is about 13%; severity kept, the headline number must be narrowed | — |
| D-06 | a model with no fitted parameters agreeing to a few percent is excellent | partly | kept Major (headline claim narrowed); confidence High to Medium, since "excellent" is a judgement; wording limited to S2 for the large residuals | — |
| D-07 | loading and impedance are exactly what the layer model contains, and it reproduces the shift; the paper does not claim a ranking of density against stiffness | no | finding withdrawn: verdict Partially Supported changed to Supported, severity Major to none | Sec. 2.3, Table 1 and Fig. 8c: a model with only each layer's density, stiffness and thickness reproduces the W downshift; Sec. 3.4 names the combined influence of loading, constants and impedance. The claim therefore stands as written |
| D-09 | the paper says no measured density was available and that 7749 kg/m³ is an estimate | no | severity lowered Major to Minor | Sec. 2.3, sentence before Eq. (7): a stated limitation. The W downshift is measured, and Fig. 8a,c agree to about 2% in the median with that density |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | vg estimate neglected exchange, which is not negligible at q 13.1 | recomputed with exchange; finding stands | group_E, synthesis | E-02 | no |
| 2 | Matched-q W reduction overstated in range and position | 7-13%, mean about 10%; percentage-base reading added | group_D, group_E, synthesis | D-03, E-05 | no |
| 3 | Cr data range stated as up to about 9% | 0.5-11%, FEM 3-4% | group_D, synthesis | D-04 | no |
| 4 | D-07 asked for a separation the claim does not make | Supported; finding I-4 removed from main problems, later finding renumbered | group_D, synthesis, methods | D-07 | yes |
| 5 | Stated limitation rated Major | Minor; moved to minor points | group_D, synthesis | D-09 | severity only |
| 6 | D-06 confidence and residual detail | Medium; residuals by sample | group_D, synthesis | D-06 | no |
| 7 | E-03 quotation capitalisation | verbatim | registry, group_E | E-03 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005, on which rests only the statement that the Co2FeGe elastic constants are calculated values for ordered phases (D-09, minor points), taken from its title.
