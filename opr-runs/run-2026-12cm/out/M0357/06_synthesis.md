# Review of "Extreme Longitudinal Thermal Conductivity and Non-Diffusive Heat Transport in Isotopic hBN"

| | |
|---|---|
| Paper | arXiv:2612.01446v1 |
| Notices on the paper | none found on arXiv or in the Crossref record of the listed journal DOI (10.1038/s41467-026-69907-x); the journal version was not opened |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper maps temperature by Raman spectroscopy across suspended WSe2/hBN and graphite flakes between two Si microheaters and fits the maps with finite-element models. It reports an in-plane conductivity of 1650 +550/-350 W/m/K, "exceeding 1650 at room temperature", and non-Fourier profiles. The platform and the multi-point maps are a real asset. The headline values and the transport interpretation are not established. The most important reason is that the thermometry fails its own null test: with no heating, the maps show position-dependent offsets of 20-45 K, larger than the 12 K drop that gives the 1650 value. In addition, the stated heating power cannot carry the heat flow the fitted conductivities imply, and the 1650 value was obtained near 225 K, not at room temperature.

**In plain language.** The authors built a tiny heater-and-thermometer setup to see how well a very thin crystal conducts heat. Their thermometer reads different temperatures in different places even when nothing is heated. Their power numbers and conductivity numbers also do not add up. So the record-high value and the unusual heat-flow behaviour cannot yet be trusted.

## 2. What the paper establishes

- A two-cantilever platform with multi-point Raman mapping works as an arrangement (A-01).
- At 8 V the HS2 profile is close to linear (C-01).
- Fitted silicon conductivities are near the usual values (B-09), and switching the temperature dependence of k on and off changes the HS2 fit within its range (B-10).
- Heating without a flake shows only about 5 K rise on the cold cantilever against 86 K on the hot one (S6-18), a useful control on parasitic paths.
- In narrower form: WSe2 and hBN readings agree within a few kelvin at the HS1 points tested (A-02); HS3 strain is about 0.1 % or less (A-04); HS2 profiles are non-uniform at some biases (C-03); a single fixed defect is unlikely to explain them (C-09); the stated temperature scatter holds as local repeatability (A-03).

## 3. Main problems

### 3.1 Critical

#### I-1: The HS1 conductivity, "room temperature" and "higher than previous reports" (B-05, B-06, B-07)

The flake sits at 219-235 K (Fig. 3c; S12 says "around -50 °C"), so the abstract's "at room temperature" is contradicted. No sample "exceeds" 1650: it is a central value with lower limit 1300, and HS2 gives 1180. Heat balance: the model line of Fig. 3c falls about 8 K over the 9.6 µm suspended span. With W about 31-35 µm (read from Figs. 1b and 2-3a), 1650 W/m/K × 126 nm then carries about 5.4-6.0 mW (about 9 mW using ΔT2D = 12 K over 9 µm), above the whole stated power of 4.6 mW; two identical cantilevers would allow at most about 2.2 mW, or k below about 700. p.3 also quotes 26 mW for 6 V, the bias used for HS1. The COMSOL match (Fig. 3b) does not settle this without the input files. Bulk monoisotopic hBN is 585 ± 80 at 300 K, with first-principles values near 900 at 225 K [C-001], so 1650 is about twice the intrinsic expectation. The paper argues that the temperature effect is negligible (S12), but its own temperature-dependent model gives about 2100 at 190 K against 1300 at 300 K (S9-22a). If 1650 held, it would exceed nearly all the cited values [C-002]; "significantly higher" fails because the value is not established.

*What would resolve it:* the measured heat current through the flake, tabulated W and L, the model files, zero-power subtraction, and a determination at 300 K.

#### I-2: Non-Fourier transport (C-05)

The evidence is step-shaped WSe2 profiles of one device. The step is absent at 0 and 8 V, sits inside the suspended span and roughly mirrors on reversal, so neither a static offset nor fixed geometry alone explains it. Effects that change with bias or temperature (WSe2 strain or buckling, contacts, k(T, x)) are not excluded. The zero-bias map is not flat (I-3), offsets of up to 15 K were added (p.7), and one profile dips below the cold contact, which the supplement itself places near noise (I-4). No size, width or time-resolved test is made.

![Zero-bias maps](figures/zero_bias.png)

*With no heating, the "temperature" of the flake steps by tens of kelvin between supported (grey) and suspended (white) parts. Left: WSe2 (red) and Si (black); right: graphite. From Fig. S6-16a,b of Brochard-Richard et al., arXiv:2612.01446v1; cropped.*

*What would resolve it:* both Raman peaks at every position, zero-bias subtraction, and reproduction on a second uniform-width flake.

### 3.2 Major

#### I-3: Thermometry accuracy and the null control (A-02, A-03, A-04, C-08)

The quoted standard deviation (3.5-8 K) holds only as local scatter: zero-power maps have 20-45 K structure, and 0 V flake readings differ from Si by up to 38 K (S4-12). The statement that the 0 V temperature is constant is contradicted by Fig. 4b. Strain is separated for HS3 only, and agreement between hBN and WSe2 does not show accuracy.

#### I-4: Specific profile features (C-04, C-09, C-10, C-03)

The dip below the contact is within what offsets can produce. Reversal disfavours a fixed defect but not effects that follow the heat direction. Fig. 5b's three runs do not share one ΔT: the Si ends differ by about 95, 135 and 157 K, and the WSe2 by about 125, 125 and 150-170 K. The 8 V profile is linear down to about 185 K, so "linear above 300 K, nonlinear below" does not hold as written.

#### I-5: HS2 value, graphite validation and the framework (B-01, B-02, B-08, D-01)

HS2: 1180 × 22 nm × 10 µm × 216 K / 9 µm = 6.2 mW, equal to the whole stated input, while the cold side rose only about 23 K above the bath (identical cantilevers allow ≲0.9 mW). Graphite (97 nm): two points for two free parameters, zero-bias structure larger than the signal, and agreement with a literature spread of roughly eightfold validates nothing. The workflow is described, but not shown to be reliable.

#### I-6: Explanations of the high value (B-12, B-14)

A 91 nm supported flake gives 470, matching bulk values [C-005], [C-001]; a ratio of 3 to the suspended value is not what thick films are expected to show, and the paper's own hBN ratio is 1.7. Isotope purification raises bulk hBN by about 43 % [C-001]. The "twofold" isotope citation refers, in the preprint read, to a 50:50 mixture; against natural graphene it is 36 % [C-008].

#### I-7: Transverse profiles (C-11)

The HS3 transverse cuts are noisy, one is flat, and no diffusive simulation is compared.

## 4. Minor and cosmetic points

- A-05: the laser power used for maps is not stated.
- A-06: the zero-bias test cannot exclude parallel conduction; S6-18 is the relevant one.
- B-03: six-point sufficiency shown for one device with the interface fixed.
- B-04: the interface value is not independent; it comes from the same data.
- B-11: S10-23 gives a lower bound on the out-of-plane value, not a best value.
- B-13: thickness trend unconfirmed, as the paper says.
- C-02: a linear profile means α = 0, not -1 (α = -1 midpoint about 270 K against 290 K).
- C-06: ΔT2D at 6.5 V reads about 90 K from Fig. 4e, not 140 K.
- C-07: low-bias data cannot show the step vanishing.
- C-12: no hydrodynamic signature (size or width scaling, wave-like response [C-007]) is tested; the paper presents the link as unquantified.
- C-13: S15 says "optical heating"; the drive is electrical.
- D-02: uniqueness not shown (cosmetic). D-03: thermal-logic outlook has no measurement.
- Tbath 109 K (p.5) against -109 °C (p.18); HS3 h11BN against h10BN; mixed HS/LMM labels; Fig. 1e mode label.
- Supplementary note 15 is worded as a reply to a second-law concern and should be rewritten as ordinary text; it contains no instruction to a reviewer.

## 6. References

The comparison values from [54], [9] and [55] are reported as cited [C-001], [C-002], [C-003]. Jo et al. [C-004] give 360 W/m/K for suspended 11-layer hBN. The isotope citation [47] supports "twofold" only against a 50:50 mixture (preprint read) [C-008]. Hydrodynamic background [15] is theory on graphite [C-007].

## 7. Methods

Calibration of each material, a parasitic-path control and direction reversal are sound steps. Gaps: the null map is not flat; heat flow is neither measured nor closed; uncertainties come from the fit's acceptance region alone; one device per result; data only on request and model files absent.

## 8. What would settle the open questions

Smallest set that resolves the Critical findings (first three):
1. Power into each cantilever, with and without flake, with W, L, t and COMSOL files.
2. Zero-power maps subtracted point by point, with hBN and WSe2 peaks read together, on HS1 and HS2.
3. A determination at 300 K with a full error budget.
4. A reference sample of known conductance.
5. Repeated 6.5 V profiles, reversal, and fixed-ΔT bath series on a second flake.
6. Width-dependent or time-resolved tests of hydrodynamics.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: HS1 k = 1650 +550/-350 | not established |
| B-06: exceeds 1650 at room temperature | contradicted |
| B-07: significantly higher than previous reports | not established |
| C-03: linear above, nonlinear below 300 K | established in part |
| C-05: deviation from Fourier transport | not established |
| D-01: framework to determine k reliably | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | the platform | 1 | Supported | none | High |
| A-02 | WSe2 tracks hBN temperature | 2 | Partially Supported | Major | Medium |
| A-03 | stated temperature noise | 2 | Partially Supported | Major | Medium |
| A-04 | strain negligible | 2 | Partially Supported | Major | Medium |
| A-05 | no laser heating | 1 | Partially Supported | Minor | Medium |
| A-06 | zero-bias test excludes parallel conduction | 1 | Unsupported | Minor | High |
| B-01 | graphite test value 2800 ± 700 | 2 | Unsupported | Major | Medium |
| B-02 | agreement confirms the method | 2 | Unsupported | Major | High |
| B-03 | six points suffice | 2 | Partially Supported | Minor | Medium |
| B-04 | interface value fixed independently | 1 | Contradicted | Minor | High |
| B-05 | HS1 conductivity 1650 +550/-350 | 3 | Unsupported | Critical | Medium |
| B-06 | exceeds 1650 at room temperature | 3 | Contradicted | Critical | High |
| B-07 | significantly higher than previous reports | 3 | Unsupported | Critical | Medium |
| B-08 | HS2 conductivity 1180 ± 150 | 3 | Unsupported | Major | Medium |
| B-09 | Si conductivity agrees with literature | 1 | Supported | none | Medium |
| B-10 | α does not affect k | 1 | Supported | none | Medium |
| B-11 | best fit with out-of-plane 5 | 1 | Contradicted | Minor | High |
| B-12 | factor 3 over supported value is expected | 2 | Unsupported | Major | Medium |
| B-13 | thicker hBN conducts more | 2 | Unsupported | Minor | High |
| B-14 | due to suspended geometry and isotopic purity | 2 | Unsupported | Major | Medium |
| C-01 | quasi-linear gradient at 8 V | 1 | Supported | none | High |
| C-02 | linear profile means α close to -1 | 1 | Contradicted | Minor | High |
| C-03 | linear above 300 K, nonlinear below | 3 | Partially Supported | Major | High |
| C-04 | flake colder than the contact | 3 | Unsupported | Major | High |
| C-05 | deviation from Fourier transport | 3 | Unsupported | Critical | Medium |
| C-06 | ΔT2D of 140 K and 120 K | 1 | Contradicted | Minor | Medium |
| C-07 | disappears below 4 V | 2 | Unsupported | Minor | High |
| C-08 | zero-bias profile is constant | 2 | Contradicted | Major | High |
| C-09 | symmetry on reversing heat flow | 2 | Partially Supported | Major | Medium |
| C-10 | same ΔT, different bath temperatures | 2 | Contradicted | Major | High |
| C-11 | transverse profile confirms non-Fourier transport | 3 | Unsupported | Major | Medium |
| C-12 | fits the hydrodynamic framework | 3 | Unsupported | Minor | Medium |
| C-13 | optical heating at a contact | 1 | Contradicted | Minor | High |
| D-01 | a practical framework to reliably determine k | 2 | Partially Supported | Major | Medium |
| D-02 | gradients unique in a 2D electrical insulator | 2 | Unsupported | Cosmetic | Low |
| D-03 | supports thermal logic components | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yuan et al. 2019 | full_text | confirmed |
| C-002 | Cai et al. 2020 | full_text | confirmed |
| C-003 | Cai et al. 2019 | full_text | confirmed |
| C-004 | Jo et al. 2013 | full_text | confirmed |
| C-005 | Jiang et al. 2018 | full_text | confirmed |
| C-006 | Beechem et al. 2007 | full_text | confirmed |
| C-007 | Ding et al. 2018 | full_text | confirmed |
| C-008 | Chen et al. 2012 | full_text | confirmed |

## Appendix C: Limits of this review

- The journal version of the paper was not opened; findings are on arXiv v1.
- Several sources were read as preprints or repository copies (C-003, C-004, C-005, C-007, C-008).
- Flake widths, temperatures, errors and the model line's slope were read from figures; the heat-balance bound assumes identical cantilevers and that P is the total Joule power.
- Raw spectra, maps and COMSOL files are not available.
- Only the reading-list references were opened; other references got a record check or none. Mercado et al. [53] was not read.
