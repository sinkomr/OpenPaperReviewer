# Review of "Giant piezomagnetic response driven by spin reorientation in the topological Kagome magnet TbMn6Sn6"

| | |
|---|---|
| Paper | arXiv:2610.38528, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetization, magnetoresistance, strain-gauge magnetostriction, thermal strain and Raman data on TbMn6Sn6 crystals around the spin reorientation near 310 K. The central observation holds: below that temperature an in-plane field produces a sharp in-plane strain step of about 60 to 130 ppm, at fields that move with temperature together with the magnetization step. The headline coefficient does not hold. The derivative in Fig. 3d is about ten times the slope of the strain curves it was taken from (Fig. 3a): the data give about 500 ppm/T, not 5000. With that value the response is below the 1700 ppm/T for an Fe-Ga alloy that the paper quotes, so the comparative and device-oriented claims built on it fall. The Raman anomalies are also not resolved within the plotted error bars.

**In plain language.** The crystal really does change length suddenly when a magnetic field flips the direction of its magnetism. The paper says this change is extremely sensitive to the field. Its own graphs show it is about ten times less sensitive than stated. A second result, about how the atoms vibrate, is too noisy to show anything special.

## 2. What the paper establishes

- Crystals with the expected layered structure and (00l) surfaces (A-01, A-03).
- A spin-reorientation anomaly near 310 K and field-induced magnetization steps on both sides of it, consistent with published work (B-01, B-02, B-03, B-05).
- An abrupt in-plane magnetostriction step below 310 K, exceeding 120 ppm at 240 K and 40 kOe (C-03, C-04).
- The step follows the magnetization step across temperature, tying it to the reorientation (C-08), and is consistent with the published anisotropy-competition mechanism (G-01).
- Field-dependent steps in thermal strain at the transition (E-02, E-03) and an overall softening of one Raman mode on warming (F-01).
- The Fe-Ga and Mn3Sn reference numbers match their sources (D-06, D-07).

## 3. Main problems

### 3.1 Critical

#### I-1: The differential coefficient is ten times too large, and the rankings depend on it (D-01, D-02, D-03, D-04, G-02)

Slopes read from Fig. 3a are 350 to 500 ppm/T between 240 and 300 K (about ±15 % reading error); Fig. 3d shows 3600 to 4900 ppm/T at the same fields. At 290 K: (55 - 5) ppm / 0.1 T = 500 ppm/T, against 4900 plotted. Independently, the area under each peak in Fig. 3d should equal the strain step; it is 9.0 to 9.7 times the step from 250 to 300 K. A conversion of ppm/kOe to ppm/T by 100 instead of 10 would give exactly the plotted numbers. The text also says the maximum exceeds 5000, while the highest plotted point is about 4900.

At about 500 ppm/T the response is about three times below the 1700 ppm/T of the Fe-Ga-Pt alloy cited from [29] [C-004] (D-02), so ranking it among the most field-sensitive materials is not shown (D-04). It still exceeds the 11 to 15 ppm/T linear coefficient reported for Mn3Sn [C-003], by about 20 to 50 (D-03). "Giant" and the basis for sensing and switching (G-02) need the corrected value and strain loops, which are not shown. Resolution: recompute Fig. 3d and restate the abstract, title and comparisons.

![Strain curves and the plotted derivative](figures/fig3a_3d.png)

*Compare the slope of the 290 K curve on the left (about 50 ppm per kOe, or 500 ppm/T) with its peak on the right (about 4900 ppm/T). From Fig. 3a and 3d of H. Qian et al., arXiv:2610.38528v1; cropped and placed side by side, reproduced for comment.*

#### I-2: The Raman anomalies are within the error bars (F-02, F-03, F-04, F-05)

One straight line describes the nine phonon energies (χ² = 0.8, 7 degrees of freedom) and the nine linewidths (χ² = 1.65). The energy points scatter much less than their bars, and judged from scatter alone a break is a marginal hint, short of the 5 % level once its position is counted as fitted. The text says the two features coincide; the panels put them at 306 K and 310 to 314 K, but neither is defined well enough to show or exclude that. The abstract's statement that the reorientation modifies the lattice dynamics is therefore not established by these data; it may still be true. Errors near 0.1 cm^-1 or a much wider temperature or field range would test it.

### 3.2 Major

#### I-3: The critical fields agree only approximately (C-07)

At 240 K the dλ/dH peak is at 38.5 kOe, the magnetization step at 34.5 and the resistance step at 32.5 kOe (±0.5); the gap narrows to about 1 kOe at 300 K. Fig. 3c plots 34.1 kOe for the magnetostriction field at 240 K, not the main peak of Fig. 3d, with no stated definition. Fig. 3c's own three values agree within about 3 kOe, but do not give the peak position. The common temperature trend stands; agreement of the peak position does not, at low temperature.

## 4. Minor and cosmetic points

- The strain measurement is not validated (C-01): no gauge compensation, calibration, reference run or repeat is reported. Differences between the temperature sweeps in Fig. 4a should match λ(H) in Fig. 3a, but above the transition they are -110 ppm at 320 K (λ = -32) and about -370 ppm at 350 K. The isothermal steps and transition temperatures that carry the conclusions do not depend on these differences; absolute strain values are less secure.
- EDS composition is 10 to 14 % rich in Mn and Sn with no uncertainty (A-02).
- The "inset of Fig. 2(b)" does not exist (B-04).
- The linear negative response above the transition is clear only at 320 K (C-02).
- The 240 K curve does not saturate (C-05).
- The Fe-based comparison cites a calculation and a volume-strain alloy (C-06).
- The Terfenol-D value could not be checked; ref. [28] is from 1999, not 1994, and concerns polymer-bonded composites (D-05).
- The Maxwell relation needs μ0 for H and reversibility (D-08).
- Fig. 4a shows strain, not a coefficient, and dips slightly near 125 K (E-01).
- General statements about magnetic topological materials go beyond one compound (G-03, G-04).
- Fig. 3 caption does not match its panels; "Fig. 3(a)" is cited for Fig. 4a; ref. [24] lacks a journal; ref. [2] year and ref. [14] first author differ from the records; "Galfernol", "curved", "convention".

## 6. References

Read in full (preprint versions for three): [17], [20], [29], [30]; they support their use. Abstract only: [7], [18], [22], [23], [25], [27]; [7] and [25] are not like-for-like benchmarks. [28] could not be read. Reference [20] lists earlier studies of field-induced reorientation in this compound that the paper does not cite [C-013, C-014]; only their records were checked. A separate preprint on magnetostriction in TbMn6Sn6 (Research Square rs-10926472) could not be opened [C-012], so no novelty judgement is made against it.

## 7. Methods

Phase identification and magnetometry are sound. The strain gauge lacks reported compensation and closure tests. The derivative is wrong by about a factor of ten. Critical fields have no stated extraction rule. Raman precision is too low for the claimed features. No data statement is given.

## 8. What would settle the open questions

1. Recompute dλ/dH with the conversion shown, and check that it integrates to the steps (I-1). This and item 2 resolve the Critical findings.
2. Raman with errors well below the claimed shifts, over a wider range or versus field (I-2).
3. M, R and strain on one crystal, one orientation, both sweep directions (I-3).
4. Reference-gauge or dilatometer data and strain hysteresis loops (C-01, G-02).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-03: abrupt magnetostriction increase under in-plane field | established |
| C-04: exceeds 120 ppm at 240 K | established |
| C-07: peak field agrees with M and MR anomalies | established in part |
| C-08: response tied to spin reorientation | established |
| D-01: about 5000 ppm/T | contradicted |
| D-02: far exceeds FeGa alloys | contradicted |
| D-03: far exceeds other topological materials | established in part |
| D-04: among the most field-sensitive | not established |
| E-03: thermal expansion changes at the boundary | established |
| F-04: Raman anomalies show modified lattice dynamics | not established |
| G-01: anisotropy-competition mechanism | established |
| G-02: route to giant responses and devices | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | c-axis surface orientation | 1 | Supported | none | High |
| A-02 | EDS composition | 1 | Partially Supported | Minor | Medium |
| A-03 | Crystal structure | 1 | Supported | none | Medium |
| B-01 | Anomaly near 310 K | 1 | Supported | none | High |
| B-02 | Easy axis switches | 1 | Supported | none | High |
| B-03 | Field-induced reorientation below TSR | 2 | Supported | none | High |
| B-04 | In-plane field lowers TSR | 1 | Partially Supported | Minor | High |
| B-05 | Tunable on both sides | 2 | Supported | none | High |
| C-01 | Strain gauge probes in-plane deformation directly | 1 | Partially Supported | Minor | Medium |
| C-02 | Linear negative response above TSR | 2 | Partially Supported | Minor | Medium |
| C-03 | Abrupt increase below TSR | 2 | Supported | none | High |
| C-04 | Exceeds 120 ppm at 240 K | 2 | Supported | none | Medium |
| C-05 | Critical field and saturated value increase on cooling | 2 | Partially Supported | Minor | High |
| C-06 | Comparable to Fe-based alloys | 2 | Partially Supported | Minor | Medium |
| C-07 | Peak field agrees with magnetization and transport anomalies | 2 | Partially Supported | Major | Medium |
| C-08 | Response tied to spin reorientation | 2 | Supported | none | High |
| D-01 | Differential coefficient of about 5000 ppm/T | 3 | Contradicted | Critical | High |
| D-02 | Exceeds commercial FeGa alloys | 3 | Contradicted | Critical | High |
| D-03 | Exceeds other topological materials | 2 | Partially Supported | Major | Medium |
| D-04 | Among the most field-sensitive materials | 3 | Unsupported | Critical | High |
| D-05 | Terfenol-D 13000 ppm/T | 1 | Cannot Evaluate | Minor | Low |
| D-06 | Galfenol 1700 ppm/T | 1 | Supported | none | High |
| D-07 | Mn3Sn 10 and 15 ppm/T | 1 | Supported | none | High |
| D-08 | Maxwell relation | 1 | Partially Supported | Minor | Medium |
| E-01 | Expansion coefficient positive everywhere | 1 | Contradicted | Minor | Medium |
| E-02 | Kinks match field-induced reorientation | 1 | Supported | none | Medium |
| E-03 | Thermal expansion changes across the boundary | 1 | Supported | none | Medium |
| F-01 | E_g softens on warming | 1 | Supported | none | Medium |
| F-02 | Change of slope in E_g energy near TSR | 2 | Unsupported | Major | Medium |
| F-03 | Linewidth narrowing near TSR | 2 | Unsupported | Major | High |
| F-04 | Raman anomalies show modified lattice dynamics | 2 | Unsupported | Critical | Medium |
| F-05 | Linewidth and energy anomalies coincide | 2 | Unsupported | Minor | Medium |
| G-01 | Anisotropy-competition mechanism | 2 | Supported | none | Medium |
| G-02 | Route to giant responses and basis for devices | 3 | Partially Supported | Major | High |
| G-03 | Coupling may generally exist in topological materials | 2 | Unsupported | Minor | High |
| G-04 | Configuration change matters more than intrinsic coupling | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Riberolles et al., Orbital character of the spin-reorientation transition in TbMn6Sn6, Nature Communications 14, 2658 (2023) | full_text | confirmed |
| C-002 | Jones et al., Origin of spin reorientation and intrinsic anomalous Hall effect in the kagome ferrimagnet TbMn6Sn6, Physical Review B 110, 115134 (2024) | full_text | confirmed |
| C-003 | Meng et al., Magnetostriction, piezomagnetism and domain nucleation in a Kagome antiferromagnet, Nature Communications 15, 6921 (2024) | full_text | confirmed |
| C-004 | Zhou et al., Improved magnetostriction in Galfenol alloys by aligning crystal growth direction along easy magnetization axis, Scientific Reports 10, 20055 (2020) | full_text | confirmed |
| C-005 | Lim et al., Magnetostrictive properties of polymer-bonded Terfenol-D composites, Journal of Magnetism and Magnetic Materials 191, 113 (1999) | metadata | unverified |
| C-006 | Li et al., Discovery of Topological Magnetic Textures near Room Temperature in Quantum Magnet TbMn6Sn6, Advanced Materials 35, 2211164 (2023) | abstract | confirmed |
| C-007 | Huang et al., Microscopic origin of the spin-reorientation transition in the kagome topological magnet TbMn6Sn6, Physical Review B 109, 014434 (2024) | abstract | confirmed |
| C-008 | Niu et al., Understanding the intrinsic mechanism of the giant magnetostriction in binary and alloyed FeGa solid solutions, Physical Review B 109, 014417 (2024) | abstract | confirmed |
| C-009 | Gou et al., Large Nonhysteretic Volume Magnetostriction in a Strong and Ductile High-Entropy Alloy, Advanced Materials 36, 2404192 (2024) | abstract | confirmed |
| C-010 | Wang et al., Giant Non-Saturating Exchange Striction in a Noncollinear Antiferromagnet, Advanced Materials 37, 2500829 (2025) | abstract | confirmed |
| C-011 | Borovik-Romanov, Piezomagnetism, linear magnetostriction and magnetooptic effect, Ferroelectrics 162, 153 (1994) | abstract | confirmed |
| C-012 | Collective spin reorientation-triggered large hysteresis-free magnetostriction with high strain sensitivity in TbMn6Sn6, Research Square preprint rs-10926472 (title as returned by a web search) | none | unverified |
| C-013 | Zaikov et al., Magnetic-field-induced spin-reorientational transition in TbMn6Sn6, JETP Letters 72, 436 (2000) | metadata | unverified |
| C-014 | Guo and Zhang, The spin reorientation transition and first-order magnetization process of TbMn6Sn6 compound, Journal of Alloys and Compounds 448, 17 (2008) | metadata | unverified |

## Appendix C: Limits of this review

- Values were read from 220 ppi embedded figures; no raw data are available.
- [28] was not reached beyond its record; [7], [18], [22], [23], [25], [27] only as abstracts.
- [17], [20], [30] were read as arXiv versions.
- Two earlier studies [C-013, C-014] were not opened.
- The Research Square preprint was blocked by the network policy.
- Checklist items specific to strain gauges and Raman rest on unverified judgement.
- Abstracts were partly fetched by a helper agent whose model was not reported; quotations were re-fetched from the OpenAlex records.
