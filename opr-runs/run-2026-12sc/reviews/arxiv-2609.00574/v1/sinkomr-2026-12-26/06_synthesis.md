# Review of "Expanding the trilayer Ruddlesden-Popper nickelate family: Synthesis and characterization of Sm4Ni3O10-δ single crystals"

| | |
|---|---|
| Paper | arXiv:2609.00574v1 (published as Mater. Today Phys. 60, 102005; that version was not opened) [C-022] |
| Notices on the paper | none found (arXiv page and Crossref record) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports the high-pressure synthesis of Sm4Ni3O10-δ, a trilayer nickelate with a smaller rare earth than any reported before, with its crystal structure, ambient and high-pressure transport, magnetization and a DFT band structure. The new phase, its strongly bent Ni–O–Ni bonds, the absence of superconductivity in the measured crystals up to 80 GPa and the pressure suppression of the resistance anomaly stand. Weaker than stated are the identification of the 180 K anomaly as a density wave and the proposed design rule linking distortion to superconductivity. Octahedral distortion is a reasonable but untested explanation for the missing superconductivity. No measurement probes the ordering itself or the structure under pressure, and oxygen content and specimen purity are not established.

**In plain language.** The authors made a new nickel oxide related to materials that become superconducting when squeezed. This one did not, up to 800,000 times atmospheric pressure. The paper suggests this is because its atomic framework is more crumpled, which is reasonable but not tested.

## 2. What the paper establishes

- A trilayer Sm nickelate phase exists and was made at 3.25 GPa and 1400 °C (A-01, F-01, F-02). No earlier report was found, and a 2025 theory paper says nothing smaller than Nd had been made [C-012] (A-02).
- Its average structure is described in Pbca with a stated twin approximation (A-03). The interlayer Ni–O–Ni angle of 152.4° recomputes from the tabulated coordinates (A-06), and the in-plane angles (151–159°) confirm large tilts (A-07). The La–Sm angle trend holds (A-13).
- EDS is consistent with a 4:3 cation ratio within its usual accuracy (A-09).
- The reported anomaly temperature is above that of the La, Pr and Nd compounds (B-02) and fits the published angle correlation: a linear extrapolation made for this review gives about 177 K (B-03). M(H) at 2 K is as described (B-09), and oxygen deficiency is a known route to weak insulation (B-07).
- From 4.6 to 18.2 GPa the resistance anomaly moves from about 200 to 137 K, below the ambient 180 K, and fades (C-03).
- The distortion may account for the missing superconductivity, as the paper words it: a possibility, not a tested cause (D-01).
- No superconductivity appears in any of 13 pressures from 1.7 to 80 GPa down to 2 K (C-01), and the resistance ratio R(2 K)/R(300 K) falls from about 15.6 to 2.2 (C-02).
- Within the DFT setup, Ni eg states dominate near the Fermi level (E-01) and the β sheet surrounds Γ (E-03). The cited Tc values and chemical-pressure results are correct (D-06, D-07).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The 180 K anomaly is not shown to be a density wave (B-01)

Transport on two specimens and susceptibility show an anomaly near 180 K (Fig. 2a–c). No superlattice reflection, gap or internal field is measured; the density-wave label comes from analogy with the La, Pr and Nd compounds, where diffraction identified it for La [C-009]. Sm4Ni3O10-δ differs from them in being weakly insulating, so the analogy is not automatic. The narrower statement, a transition near 180 K that resembles theirs, stands. Diffraction below 180 K would settle it.

#### I-2: The design rule for superconductivity goes beyond the data (F-03)

One new compound fits the trend of rising anomaly temperature with smaller angle (B-03). This work observes no superconductivity, so it adds no Tc value. The dependence of Tc on ion size comes from earlier work [18, 45], and oxygen content and purity are not controlled here. The reading that stands: distortion tracks the ambient-pressure electronic state, and its role for superconductivity in this compound is a hypothesis. A substitution series with measured oxygen content and high-pressure transport would test the rule.

## 4. Minor and cosmetic points

- **Pressure dependence of the anomaly (C-03, Supported; caveat).** The tangent crossings in Fig. 3a are near 200, 183, 173, 154 and 137 K (±5 K, read from the figure) at 4.6 to 18.2 GPa, and the 1.7 GPa curve bends near 200 K, above the ambient 180 K. The paper does not discuss this; criterion or specimen may differ. One criterion on the same crystal, with a TDW(P) table, would resolve it.

![Fig. 3a with the ambient transition temperature marked](figures/fig3a_180K.png)

*The guideline crossing at 4.6 GPa lies to the right of the 180 K line. From Fig. 3a of Zhang et al., arXiv:2609.00574v1; CC BY-NC-SA 4.0; cropped, with a dashed line at 180 K and its label added; this modified image is shared under the same licence.*

- **Distortion and superconductivity (D-02, Minor).** Pages 5–6 say the distortions create "intrinsic barriers to superconductivity"; the conclusions say only that they "may account", and pp. 9–10 expect superconductivity may appear at higher pressure. A two-point extrapolation from La (165.6°, about 14 GPa [C-004]) and Pr (161.4°, about 35 GPa [C-005]) puts the structural transition for 152.4° near 80 GPa, or near 50 GPa with an independent Pr angle of 158.1° [C-006] (rough, linear). Oxygen deficiency, the Sm2NiO4 impurity, the insulating parent state, the KBr medium and Sm magnetic pair breaking are not excluded (D-01).
- Orthorhombic Bmab La4Ni3O10 exists, so monoclinic symmetry is not universal among the analogues (A-04).
- Fourier truncation as the cause of residual density is untested (A-05).
- The Sm2NiO4 fraction is quoted to four figures without uncertainty (A-08). Smooth facets do not show crystal quality (A-10). Necessity of high pressure is not tested (A-11). The oxidant optimisation could not be evaluated (A-12).
- "Weak insulating" is shown for the specimens, not for the intrinsic compound: the pellet resistivity at 300 K, about 0.4 Ω cm, is about 260 times the in-plane value of Pr4Ni3O10 [C-006] and is not discussed (B-04). There is no metallic side to a "metal-to-insulator" transition (B-05). Tilt as the cause of insulation is untested (B-06).
- The linear 1/χ above 180 K implies C ≈ 13 emu K/mol, θ ≈ −950 K and μeff ≈ 10 μB per formula unit, against about 4 μB expected from free-ion moments; it is not Curie-Weiss behaviour in the local-moment sense (B-08). The spin-glass data were not available (B-10), and impurity origins of the low-field curvature are not excluded (B-11).
- The mechanism given for the resistance drop under pressure is not tested (C-04). The trend of transition pressure with angle rests on two compounds (D-03).
- The La5Ni3O11 reference used helium but does not report that only helium works (D-04). The tetragonal La4Ni3O10 work concludes that the density-wave state is crucial, which the paper words as its suppression being a prerequisite (D-05).
- DFT: bonding character of bands near EF is not shown (E-02); the DFT+U text places the β band at the zone corner, against Fig. 4c (E-04, figure S7 unavailable); the cause of differences from La and the forecast of superconductivity are untested (E-05, E-06).
- Cosmetic, outside the claims: the abstract's "other t2g orbitals"; Pr transition given as 157 K and 156 K.

## 6. References

Deep-dives support the use of [42], [45], [55] and [40]. [46], [31], [38], [17] and [56] support narrower statements than, or a different emphasis from, the text. The open version of [10] has no transport statement. [47] and [54] could not be read beyond their records. All 68 references with identifiers (of 69) matched their records, two after split DOIs were rejoined; [22] and [24], background citations, carry published corrections [C-025, C-026].

## 7. Methods

The single-crystal refinement is reasonable and its twin approximation stated; validation details are not in the main text. The high-pressure series is broad and smooth, adequate for a null result, with the number of runs unstated and a solid pressure medium. Magnetization units are consistent between panels. Gaps: oxygen content, purity of each specimen, single-crystal resistivity, DFT treatment of Sm 4f and magnetism, and data only on request.

## 8. What would settle the open questions

1. Synchrotron XRD under pressure to 80 GPa or beyond (D-01).
2. Diffraction or another order-parameter probe below 180 K (I-1).
3. One transition criterion on the same crystal at ambient and low pressure, with a TDW(P) table (C-03).
4. Oxygen content of the crystals used, and resistivity of a single crystal.
5. High-pressure run with a gas medium; a La–Sm substitution series (D-01, I-2).
6. Susceptibility refit with χ0 and Van Vleck terms; AC susceptibility.

**Smallest set for the Major findings: items 2 (I-1) and 5 (I-2).**

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: first synthesis of Sm4Ni3O10-δ | established |
| A-06: interlayer angle 152.4° | established |
| B-01: density-wave transition at ~180 K | established in part |
| C-01: no superconductivity to 80 GPa | established |
| C-02: partial suppression of insulating behaviour | established |
| C-03: suppression of the density-wave anomaly | established |
| D-01: distortion may account for no superconductivity | established (as a possibility) |
| E-01: eg states dominate the Fermi surface | established |
| F-03: distortion as design parameter | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | First synthesis of Sm4Ni3O10-δ | 2 | Supported | none | Medium |
| A-02 | Known single-rare-earth trilayer phases | 1 | Supported | none | Medium |
| A-03 | Space group Pbca | 2 | Supported | none | Medium |
| A-04 | Symmetry compared with other trilayer nickelates | 1 | Partially Supported | Minor | High |
| A-05 | Cause of the residual density | 1 | Unsupported | Minor | Medium |
| A-06 | Interlayer bond angle 152.4(10)° | 2 | Supported | none | High |
| A-07 | Octahedral tilting | 1 | Supported | none | High |
| A-08 | Impurity phase fraction | 1 | Partially Supported | Minor | Medium |
| A-09 | EDS cation ratio | 1 | Supported | none | Medium |
| A-10 | Crystal quality from morphology | 1 | Partially Supported | Minor | Medium |
| A-11 | HPHT and oxygen control as essential | 2 | Unsupported | Minor | Medium |
| A-12 | Optimum oxidant ratio | 1 | Cannot Evaluate | Minor | High |
| A-13 | Angle trend from La to Sm | 1 | Supported | none | Medium |
| B-01 | DW transition at about 180 K | 2 | Partially Supported | Major | High |
| B-02 | Transition temperature ordering | 1 | Supported | none | High |
| B-03 | Agreement with the angle correlation | 2 | Supported | none | Medium |
| B-04 | Weak insulating behaviour | 2 | Partially Supported | Minor | Medium |
| B-05 | Type of transition | 2 | Partially Supported | Minor | Medium |
| B-06 | Tilt as cause of insulating state | 2 | Unsupported | Minor | Medium |
| B-07 | Oxygen deficiency and insulating behaviour | 1 | Supported | none | Medium |
| B-08 | Curie-Weiss description above 180 K | 1 | Partially Supported | Minor | High |
| B-09 | M(H) at 2 K | 1 | Supported | none | High |
| B-10 | Spin-glass-like low-field behaviour | 2 | Cannot Evaluate | Minor | High |
| B-11 | Origin of the low-field nonlinearity | 2 | Unsupported | Minor | Medium |
| C-01 | No superconductivity up to 80 GPa | 2 | Supported | none | High |
| C-02 | Partial suppression of insulating behaviour | 1 | Supported | none | High |
| C-03 | Pressure suppression of the DW order | 2 | Supported | none | Medium |
| C-04 | Mechanism of the resistance drop | 2 | Unsupported | Minor | Medium |
| D-01 | Distortion as explanation for no superconductivity | 2 | Supported | none | Medium |
| D-02 | Intrinsic barrier to superconductivity | 2 | Unsupported | Minor | Medium |
| D-03 | Higher pressure needed for smaller angle | 2 | Partially Supported | Minor | Medium |
| D-04 | La5Ni3O11 and helium | 1 | Partially Supported | Minor | Medium |
| D-05 | Lesson drawn from tetragonal La4Ni3O10 | 1 | Partially Supported | Minor | High |
| D-06 | Published Tc values | 1 | Supported | none | High |
| D-07 | Chemical pressure and Tc | 1 | Supported | none | Medium |
| E-01 | eg states at the Fermi level | 1 | Supported | none | Medium |
| E-02 | Bonding and antibonding band edges | 1 | Cannot Evaluate | Minor | Medium |
| E-03 | β sheet | 1 | Supported | none | Medium |
| E-04 | DFT+U broadening | 1 | Cannot Evaluate | Minor | Medium |
| E-05 | Cause of difference from La4Ni3O10 | 2 | Unsupported | Minor | Medium |
| E-06 | Forecast of superconductivity | 2 | Unsupported | Minor | Medium |
| F-01 | Smallest rare earth to date | 2 | Supported | none | Medium |
| F-02 | HPHT flux route | 1 | Supported | none | Medium |
| F-03 | Distortion as design parameter | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. L. Spek (doi:10.1107/S090744490804362X) | abstract | confirmed |
| C-002 | S. Klotz et al. (doi:10.1088/0022-3727/42/7/075413) | abstract | confirmed |
| C-003 | Q. Li et al. (doi:10.1007/s11433-020-1613-3) | full_text | confirmed |
| C-004 | Y. Zhu et al. (doi:10.1038/s41586-024-07553-3) | full_text | confirmed |
| C-005 | E. Zhang et al. (doi:10.1103/PhysRevX.15.021008) | full_text | confirmed |
| C-006 | J. Zhang et al. (doi:10.1103/PhysRevMaterials.4.083402) | full_text | confirmed |
| C-007 | D. Rout et al. (doi:10.1103/PhysRevB.102.195144) | full_text | confirmed |
| C-008 | N. Wang et al. (doi:10.1038/s41586-024-07996-8) | full_text | confirmed |
| C-009 | J. Zhang et al. (doi:10.1038/s41467-020-19836-0) | full_text | confirmed |
| C-010 | B.-Z. Li et al. (doi:10.1103/PhysRevB.101.195142) | full_text | confirmed |
| C-011 | Y. Zhou et al. (doi:10.1063/5.0247684) | full_text | confirmed |
| C-012 | M. R. Norman (doi:10.1103/43qs-x65n) | full_text | confirmed |
| C-013 | Z. Zhang and M. Greenblatt (doi:10.1006/jssc.1995.1269) | metadata | unverified |
| C-014 | P. D. Battle et al. (doi:10.1021/cm970647r) | abstract | confirmed |
| C-015 | A. Olafsen et al. (doi:10.1006/jssc.2000.8620) | metadata | unverified |
| C-016 | Z. Dong et al. (doi:10.1038/s41586-024-07482-1) | full_text | confirmed |
| C-017 | S. Mugiraneza and A. M. Hallas (doi:10.1038/s42005-022-00853-y) | full_text | confirmed |
| C-018 | M. Shi et al. (doi:10.1038/s41567-025-03023-3) | full_text | confirmed |
| C-019 | M. Shi et al. (doi:10.1038/s41467-025-57264-0) | full_text | confirmed |
| C-020 | F. Li et al. (arXiv:2501.14584) | full_text | confirmed |
| C-021 | H. Sakakibara et al. (doi:10.1103/PhysRevB.109.144511) | full_text | confirmed |
| C-022 | Y. Zhang et al. (doi:10.1016/j.mtphys.2025.102005) | metadata | unverified |
| C-023 | M. Wang et al. (doi:10.1088/0256-307X/41/7/077402) | metadata | unverified |
| C-024 | Z. Zhang et al. (doi:10.1006/jssc.1994.1059) | metadata | unverified |
| C-025 | E. K. Ko et al. (doi:10.1038/s41586-026-10335-8) | metadata | unverified |
| C-026 | Y. Liu et al. (doi:10.1038/s41563-025-02394-5) | metadata | unverified |
| C-027 | Y. Zhang et al. (doi:10.2139/ssrn.5531069) | metadata | unverified |

## Appendix C: Limits of this review

- The supplementary material (Figs. S1–S12, Tables S1, S2) was not available: no arXiv ancillary files, the publisher page returned HTTP 403, and the publisher file host is blocked in this session. An SSRN preprint of the paper [C-027] was not opened.
- The published journal version was not opened; it may differ from arXiv v1.
- CSD 2479415 was not retrieved; the structure was checked only against Table 1.
- Most sources were read as preprints. [13], [14], [47], [54] were not read (C-023, C-024, C-013, C-015); reading C-013 and C-015 failed after OpenAlex and arXiv searches.
- Values read from figures carry the stated reading uncertainties; no raw data were available.
- The expected magnetic moment in B-08 uses textbook free-ion values from recollection.
