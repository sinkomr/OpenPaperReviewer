# Review of "Rare-earth tuning of magnetic entropy and interaction scales in K3Ln(PO4)2 (Ln = Yb, Gd) for adiabatic demagnetization refrigeration"

| | |
|---|---|
| Paper | arXiv:2610.28038v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports synthesis, structure, magnetization, specific heat and quasi-adiabatic demagnetization of K3Yb(PO4)2 and K3Gd(PO4)2. The structure, the isolated Yb ground doublet and the recorded cooling curves (about 30 mK for Yb, about 136 mK for Gd, from 2 K and 6 T) are supported, subject to thermometer calibration that is not described. The thermodynamic analysis does not hold: entropy was set to zero at the lowest measured temperature, so the quoted entropy changes (1.46 and 11.2 J/(mol K)) conflict with the paper's own data, which imply about 5.7 and 16, and the calculated minimum temperatures are not valid estimates. The Gd Weiss temperature of +1.8 K also conflicts with the plotted susceptibility.

**In plain language.** The authors made two materials that cool when a magnetic field is removed, and the cooling was recorded. The calculation used to explain how cold they should get starts counting from the wrong zero. Some other statements, such as long-term chemical robustness, were not tested.

## 2. What the paper establishes

- Structure and phase content (A-01, A-02, A-04), with NPD for the Yb compound, and agreement with the earlier structure report (A-03).
- An isolated Jeff = 1/2 doublet in the Yb compound (B-05): Kramers symmetry, M(H) and the point-charge eigenvectors, whose saturation moment (1.83 µB, computed here) matches the measured 1.825 µB.
- Gd magnetization close to a free J = 7/2 ion (B-06).
- Integrated entropy above the lowest temperature (C-03), consistent with other Yb magnets (C-04).
- Demagnetization records from three fields for both compounds, with minima ordering by field (D-02, D-03, D-05); heat leak of a plausible size (D-06).
- Volumetric entropy comparison (E-05) and an anhydrous composition (E-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Entropy referenced to the lowest data point (C-09, C-11, E-03, E-04)

Figs. 3(b,d) set S = 0 at about 0.08 K (Yb) and 0.17 K (Gd). The high-temperature entropy cannot depend on field, yet the zero-field curves end at 1.47 and 11.75 J/(mol K) against R ln 2 = 5.76 and R ln 8 = 17.29. With the paper's own 6 T fit and g values, -ΔS_M(2 K, 6 T) is about 5.7 (Yb) and 16 (Gd; 16.5 for an ideal paramagnet) J/(mol K), not 1.46 and 11.2. A diphosphate study the paper cites shifts its low-field curves to R ln 2 [C-004]. The "calculated" minima (81 and 193 mK) fall where the zero-field curve was set near zero, and lie above the measured 29.8 and 135.5 mK, which a valid ideal isentrope would not. The physical explanations given for the shortfall do not apply. What remains is the qualitative contrast: a higher zero-field scale and more entropy in Gd. A two-compound comparison also cannot establish a general correlation. Resolution: reference S to R ln(2J+1) from above and check against the Maxwell relation.

#### I-2: Gd Weiss temperature and the exchange argument (B-07, B-08)

θ = +1.8 K would make χ diverge at 1.8 K, while Fig. 2(d) shows about 3.9 emu/mol there, matching |θ| of about 0.1 K, and M(H) follows the free-ion curve. The inference of extra exchange from θ exceeding the dipolar scale therefore fails; the specific-heat peak near 0.4 K may still indicate a scale above the paper's dipolar number, though the prescription of its Ref. [40] would itself give about 0.7 K [C-007].

#### I-3: Range of the "no order" statement (C-01)

The abstract says both compounds show no order down to 0.1 K. Gd specific heat stops near 0.17 K, with an upturn at the lowest point, and magnetization stops at 1.8 K. The supported statement is: no sharp anomaly down to about 0.08 K (Yb) and 0.17 K (Gd).

#### I-4: Thermometry behind 29.8 mK (D-01)

A "field-calibrated RuO2" sensor is named, with no calibration range, method near 30 mK, uncertainty or repeat. Comparable work states its calibration limit [C-003]. The value is plausible but its accuracy cannot be judged.

#### I-5: Hold-time comparison (D-04)

The Yb 6 T record stays far below 150 mK (about 37 mK) when it stops at 88 min, so the data do not show that Gd holds below 150 mK longer than Yb does. Gd's own hold of more than 1.5 h is shown.

#### I-6: Chemical robustness untested (E-07)

No exposure, cycling or post-run diffraction is reported, and the structure report the paper cites notes that many of these double phosphates are hygroscopic, without saying so of Yb or Gd [C-010]. "Anhydrous" stands; "chemically robust" does not yet.

## 4. Minor and cosmetic points

- A-05: Table I angles sum to 181.06°, and d1' differs from b.
- A-06: two-dimensional magnetism is inferred from geometry only.
- B-01: the Fig. 2(a) fit line meets H = 0 near 1.79 µB, not 1.825.
- B-02: Yb Brillouin fits deviate visibly at 5 K.
- B-03: the sign of the Yb θ is not robust to the Van Vleck background.
- B-04: "qualitatively consistent" gaps differ 2.7 times (81 and 222 K).
- C-02, C-06: Schottky fits carry unstated prefactors (about 0.44 and 2).
- C-05, C-07: entropy above the measured range is the integral of fits; Gd saturates at 91% of R ln 8.
- C-08: the earlier 0.58 K report could not be read.
- C-10: the physical explanation of the smaller entropy change falls with C-09; no conclusion uses it.
- C-12: entropy below the data range is named as a possible cause, but not acted on.
- E-01: the dipolar formula differs from that of Ref. [40].
- E-02: the dipolar number is not the test of an interaction limit.
- E-08: "below 30 mK" rests on 29.8 mK without uncertainty; no stage test.

## 6. References

Table V values that were checked agree with Tokiwa, Arjun, Klinger and Jesche (C-003 to C-006). Entropy statements agree with Bag and Ma (C-007, C-008); the K2CsYb abstract (C-009) does not address entropy. The structure report (C-010) agrees with the cell parameters. The K3Gd anomaly study (C-001) was not opened, so C-08 cannot be judged; the K2CsYb paper (C-009) was read only as an abstract and stays unverified. The dipolar prescription of Bag (C-007) differs from the one used.

## 7. Methods

Sound: multi-technique characterization, NPD for oxygen positions, a three-field demagnetization series on both compounds, agreement of the CEF moment with magnetization. Gaps: entropy reference, unstated fit weights, fits shown as entropy curves beyond the data, thermometer calibration, no control for the GGG surround, unequal hold records, data deposit without identifier.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Recompute S(T, H) from R ln(2J+1) downward, recompute ΔS_M and isentropes, and cross-check with M(H, T). Needs no new data.
2. Refit the Gd Curie-Weiss law and report the window and corrections.
3. Publish the RuO2 calibration and uncertainty down to 30 mK.
4. Measure Gd C below 0.17 K.
5. Warm both pills to a common end temperature under matched heat leak.
6. Test stability by XRD after air exposure and thermal cycling.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: P21/m distorted triangular lattices | established |
| B-05: Jeff = 1/2 Yb doublet | established |
| C-01: no order down to 0.1 K | established in part |
| D-01: 29.8 mK | established in part |
| D-04: Gd extended hold from entropy | established in part |
| E-03: thermodynamic analysis accounts for ADR | established in part |
| E-04: correlation of temperature, entropy, scale | established in part |
| E-07: chemically robust platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Phase purity | 1 | Supported | none | Medium |
| A-02 | P21/m triangular lattices | 1 | Supported | none | High |
| A-03 | Agreement with earlier structure | 1 | Supported | none | High |
| A-04 | Yb lattice less distorted | 1 | Supported | none | Medium |
| A-05 | Table I angles and in-plane distance | 1 | Contradicted | Minor | High |
| A-06 | Quasi-two-dimensionality | 2 | Partially Supported | Minor | Medium |
| B-01 | Yb saturation moment | 1 | Partially Supported | Minor | Medium |
| B-02 | Yb Brillouin description | 1 | Partially Supported | Minor | Medium |
| B-03 | Yb low-T Weiss temperature sign | 2 | Unsupported | Minor | Medium |
| B-04 | Two-level gap versus CEF | 1 | Partially Supported | Minor | Medium |
| B-05 | CEF Jeff = 1/2 doublet | 1 | Supported | none | High |
| B-06 | Gd Brillouin description | 1 | Supported | none | Medium |
| B-07 | Gd Weiss temperature | 2 | Contradicted | Major | High |
| B-08 | Gd exchange inferred from theta | 2 | Unsupported | Major | High |
| C-01 | No order down to 0.1 K | 2 | Partially Supported | Major | High |
| C-02 | Yb zero-field Schottky fit | 2 | Partially Supported | Minor | High |
| C-03 | Yb recovered entropy | 1 | Supported | none | High |
| C-04 | Entropy reported in other Yb systems | 1 | Supported | none | Medium |
| C-05 | Yb full entropy at 6 T | 1 | Partially Supported | Minor | High |
| C-06 | Gd zero-field Schottky fit | 2 | Partially Supported | Minor | High |
| C-07 | Gd 6 T entropy | 1 | Partially Supported | Minor | High |
| C-08 | Difference from reported 0.58 K anomaly | 2 | Cannot Evaluate | Minor | Low |
| C-09 | Isothermal entropy changes | 2 | Contradicted | Major | High |
| C-10 | Explanation of reduced entropy change | 2 | Unsupported | Minor | High |
| C-11 | Measured Tmin agrees with estimates | 2 | Contradicted | Major | High |
| C-12 | Cause of overestimated Tmin | 2 | Partially Supported | Minor | Medium |
| D-01 | Yb minimum temperature | 2 | Partially Supported | Major | Medium |
| D-02 | Yb hold below 40 mK | 2 | Supported | none | Medium |
| D-03 | Gd minimum and hold | 2 | Supported | none | Medium |
| D-04 | Gd extended hold from entropy | 2 | Partially Supported | Major | High |
| D-05 | Field dependence of Tmin | 1 | Supported | none | High |
| D-06 | Heat leak | 1 | Supported | none | Low |
| E-01 | Dipolar scales | 1 | Partially Supported | Minor | High |
| E-02 | Yb near interaction limit | 2 | Partially Supported | Minor | Medium |
| E-03 | Thermodynamic analysis explains ADR | 2 | Partially Supported | Major | High |
| E-04 | Correlation of temperature, entropy, scale | 2 | Partially Supported | Major | High |
| E-05 | Volumetric entropy comparison | 1 | Supported | none | High |
| E-06 | Anhydrous framework | 1 | Supported | none | High |
| E-07 | Chemically robust platform | 2 | Partially Supported | Major | High |
| E-08 | Applications in ADR stages | 2 | Partially Supported | Minor | Medium |
| E-09 | Rb3Yb precedent | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | H. Wang (doi:10.1016/j.jre.2023.04.013) | metadata | unverified |
| C-002 | S. Guo (doi:10.1021/acs.chemmater.0c03850) | abstract | confirmed |
| C-003 | Y. Tokiwa et al. (arXiv:2103.00765) | full_text | confirmed |
| C-004 | U. Arjun et al. (arXiv:2303.09991) | full_text | confirmed |
| C-005 | M. Klinger et al. (arXiv:2512.05550) | full_text | confirmed |
| C-006 | A. Jesche et al. (arXiv:2212.12483) | full_text | confirmed |
| C-007 | R. Bag et al. (arXiv:2111.00031) | full_text | corrected |
| C-008 | Z. Ma et al. (arXiv:2504.17470) | full_text | confirmed |
| C-009 | X.-A. Tong et al. (doi:10.1103/jzd6-5354) | abstract | unverified |
| C-010 | J. M. Farmer (doi:10.1016/j.jallcom.2015.09.124) | full_text | confirmed |
| C-011 | A. Scheie (doi:10.1107/S160057672001554X) | abstract | confirmed |

## Appendix C: Limits of this review

- No raw data; the Zenodo deposit was not opened (host blocked).
- Ref. [34] was not opened, and Ref. [41] only as an abstract; most background references were not checked.
- A Physical Review B record (doi:10.1103/gnh9-srtk) with the same title exists in OpenAlex; its text was not compared with arXiv v1.
- Plot readings were made from rendered figures; uncertainties are reading estimates.
- The entropy and paramagnet estimates neglect interactions, which at 2 K and 6 T are small on the measured scales.
