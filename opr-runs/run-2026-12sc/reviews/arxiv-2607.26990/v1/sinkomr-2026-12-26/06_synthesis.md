# Review of "Density-wave phases, anisotropic transport, and Planckian dissipation in single crystals of the superconductor La3Ni2O7"

| | |
|---|---|
| Paper | arXiv:2607.26990, v1 |
| Notices on the paper | none found (arXiv abstract page, checked 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports in-plane and out-of-plane resistivity of La3Ni2O7 single crystals up to 20 GPa and claims a high-precision phase diagram, two density-wave anomalies, a density-wave origin of the anisotropy changes, and a T-linear, Planckian normal state above superconductivity. The measured resistive features are substantial: superconducting drops with onsets near 65-68 K, zero resistance in crystal 2#-a, a low-temperature upturn and a jump in anisotropy appearing between 8 and 10 GPa in both Montgomery crystals, and broadly similar characteristic temperatures across samples. The main problem is that the three crystals do not agree in the quantities the conclusions rest on. At 20 GPa their in-plane resistivities differ by factors of about 6 to over 100 and only 2#-a is T-linear, while the paper states that the values are highly consistent. The Planckian conclusion is therefore established for one crystal at most, and the density-wave interpretation rests on transport alone.

**In plain language.** The authors squeeze crystals of a nickel oxide and measure how well they conduct. The crystals become superconducting, as earlier work found. One crystal then shows a simple straight-line resistance that the authors read as a sign of unusual physics, but the other two crystals do not, and ordinary vibrations of the atoms could also produce such a line.

## 2. What the paper establishes

- Pressure produces resistive superconducting transitions, with onsets near 68 K at 20 GPa (B-02, B-03), and Tc onset against pressure agrees between 2#-a, 2#-d and the polycrystal, with 2#-e shifted (D-06).
- Crystal 2#-a is linear in temperature from about 80 to 300 K at 18 and 20 GPa, with intercepts of about ±8 µΩ cm (E-03).
- The structure of a 50 µm crystal refines in Am2m with two Ni sites (A-01, A-06); EDS gives a uniform La:Ni ratio of 1.48(3) (A-04), and the plate's c parameter agrees with the refinement (A-05).
- The Fermi-surface sums in the supplement recompute (E-11), and α = 1.63 follows from the stated inputs.
- The anisotropy of both Montgomery crystals is in the tens (C-10).
- Methods done well: every dρ/dT curve used to pick temperatures is shown, three single crystals were measured, and the α calculation is written out with its inputs.

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The crystals disagree in magnitude, normal state and anisotropy (D-01, D-02, D-03, D-04, D-05, C-06, C-08, F-03)

Page 9 states that resistivity values at corresponding pressures are highly consistent among the three crystals. At 20 GPa, read from Figs. 2c, 3b and ED 6b, ρab at 290 K is about 0.078, 0.48 and 1.7 mΩ cm for 2#-a, 2#-e and 2#-d; at 100 K about 0.022, 0.70 and 2.75 mΩ cm. The differences are far larger than any reading uncertainty. 2#-e at 18-20 GPa rises with temperature over ranges where 2#-a at 12-14 GPa is flat or falling, so the offered pressure-offset mapping does not hold (Fig. 4d,e). Above 10 GPa the 70 K anisotropy falls in 2#-e and rises in 2#-d up to 18 GPa (Fig. 4a, ED Fig. 9e). The characteristic temperatures and Tc onsets do broadly agree. A common overlay, raw resistances, contact geometry and further crystals would decide whether the spread is intrinsic (oxygen, disorder) or a matter of current paths.

![In-plane resistivity of the three crystals at high pressure](figures/rho_ab_three_crystals.png)

*Left to right: crystal 2#-a (16-20 GPa), 2#-e (8-20 GPa), 2#-d (8-20 GPa). Compare the 20 GPa curves and note the different vertical scales: about 0-0.2, 0-3 and 0-6 mΩ cm. From Figs. 2c, 3b and Extended Data Fig. 6b of Liu et al., arXiv:2607.26990v1; cropped and placed side by side.*

#### I-2: T-linear and Planckian behaviour rest on one single crystal and on inputs from another pressure (E-01, E-04, E-05, E-09, B-12, F-05)

Only 2#-a shows a T-linear normal state. α = 1.6 ± 0.4 reproduces arithmetically (1.63), but uses the slope of that crystal, whose contact geometry is not described and whose resistivity is the lowest by a wide margin, with Fermi-surface parameters measured at ambient pressure in the orthorhombic density-wave state [C-002] and a 20 % velocity increase taken from calculations, one of which gives about 22 % at 29.5 GPa [C-011]. A calculation at 29.5 GPa places a further band across the Fermi level [C-008]. α is proportional to the slope, so any geometry error carries through one to one; without the 20 % factor it is 1.36. The polycrystal gives limited support: its 20 GPa curve in the cited preprint is roughly linear, though not discussed as such, with a slope near 12 µΩ cm/K, about 40 times larger, so it cannot check α [C-001]. The paper's own Fig. 2d also plots 290 K values about 2.4 times below Figs. 2c and 4f; if that scale were the right one, α would be about 0.7. Zero resistance in 2#-a first appears at 16 GPa from a state with negative dρ/dT, and 2#-d and 2#-e superconduct from upturned states, so superconductivity is not shown to emerge generally from a Planckian state. A second T-linear single crystal with a matching slope, stated geometry and high-pressure band parameters would resolve this.

#### I-3: Linearity and α ≈ 1 do not single out a strange metal or quantum criticality (E-06)

Fig. 4c itself places ordinary metals near the α = 1 line. A Bloch-Grüneisen calculation made for this review, with an assumed Debye temperature of 200-400 K, is linear to within 2 % of its mean between 80 and 300 K and extrapolates to zero at 23-59 K; the 20 GPa fit does so near 25 K. Above the Debye scale α = 2πλ, so α = 1.6 corresponds to λ ≈ 0.26. The Debye temperature of the high-pressure phase was not taken from a source, so this shows that phonons are not excluded, not that they are the cause. Phonons cannot give linearity down to zero temperature [C-010]; ρ(T) below Tc in high field would therefore discriminate.

#### I-4: The density-wave assignment and its effects are inferred from transport alone (B-06, B-07, B-08, B-10, B-11, C-03, F-04)

At ambient pressure the two anomalies are visible, and their assignment has independent µSR support up to about 2.3 GPa [C-004]. Above 10 GPa the feature called T1 is the minimum of dρ/dT inside a new upturn, so its coincidence with the upturn is built into the definition; T2 is often a very weak kink, and ultrafast spectroscopy reports the higher-temperature gap weakening with pressure [C-005]. Full suppression of the anomalies is seen only in 2#-a at 18-20 GPa; 2#-d still has both marked at 20 GPa. NMR, µSR or X-ray data at 10-20 GPa would settle the assignment.

#### I-5: The structural boundary rests on unpublished data (B-13, B-14)

The orthorhombic-tetragonal line at 8-10 GPa is Ref. 34, "Unpublished". Published diffraction on other samples reports a change to orthorhombic Fmmm near 10 GPa at room temperature [C-008] and tetragonal I4/mmm near 19 GPa at 40 K [C-007]. Superconductivity "exclusively in the tetragonal phase" cannot be evaluated. Diffraction under pressure on this batch would decide it.

#### I-6: The Montgomery geometry is not described (C-01, C-02)

All ρc and anisotropy results depend on an electrode configuration shown only as a top-view photograph. The step in ρab, ρc and their ratio between 8 and 10 GPa appears in two crystals and is probably real; its size differs (about 4 times and 1.6 times in the ratio), and its link to the structural transition depends on I-5. A contact drawing, raw resistances and one independent ρc measurement would resolve it.

## 4. Minor and cosmetic points

- A-02 (Partially Supported): One 50 µm crystal refines to full oxygen occupancy; the transport crystals' oxygen content was not measured.
- A-03 (Partially Supported): The images shown span a few to 13 nm; the large fields and multiple areas are not shown.
- B-01 (Partially Supported): At 14 and 16 GPa the plotted values are about 1.7×10^-4 and 1.0×10^-4 Ω cm, not of order 10^-3.
- B-04 (Partially Supported): Roughly true of 2#-a; in 2#-e the low-temperature value falls about fourfold.
- B-05 (Partially Supported): The sharp drop is a feature of 2#-a, not of the other crystals at 12-14 GPa. Fig. 2d's 290 K values are about 2.4 times below the curves of Figs. 2a-c for the same crystal.
- B-09 (Contradicted): Neither cited work shows a rise at about 10 GPa.
- B-15 (Cannot Evaluate): The evidence is in an unpublished work.
- C-04 (Partially Supported): Holds roughly in 2#-e, not in 2#-d.
- C-05 (Partially Supported): The value more than doubles in the last step, from a sudden fall of ρab, and 2#-d reaches about 65.
- C-07 (Partially Supported): Consistent with 2#-e, whose T1 falls; not with 2#-d, whose anisotropy rises as its T1 stays high.
- C-09 (Contradicted): The out-of-plane resistivity drops at the same onset and the anisotropy falls below it, unlike a decoupled state.
- E-02 (Partially Supported): The value is that of 2#-a; it is about 55 to 230 times below the other crystals just above Tc.
- E-07 (Unsupported): The bound is a conjecture with known exceptions, not an established limit.
- E-08 (Partially Supported): There is finite T-linear scattering in 2#-a; strong is not established.
- E-10 (Partially Supported): The polycrystal curve is roughly linear at 20 GPa, but its slope is about 40 times larger.
- F-02 (Cannot Evaluate): No systematic search of prior anisotropy data under pressure was made.
- Cosmetic: the text cites Fig. 1e for ρab(T) (it is Fig. 1g) and Fig. 1d for TEM of bilayers; several Extended Data figure numbers are off by one (for example "4a-f" for Extended Data Fig. 5, "5-8" for 6-9, and "2,3 (2#-e)" in the Fig. 4 caption).
- Note: the supplement's ne²(dρ/dT)/(kB kF) = 7.0×10^-6 uses the rounded n = 1.1×10^28 m^-3 (6.7×10^-6 with 1.05); no conclusion changes.

## 5. Concerns raised at intake

None; standard review.

## 6. References

Supports: Refs. 1, 2, 4, 25, 37, 39 and supplement Ref. 2 for the statements they are used for. Supports in part: Ref. 24 (assignment only up to about 2.3 GPa), Ref. 27 (temperatures yes; roughly linear shape at 20 GPa, not the slope), Ref. 31 as benchmark, Ref. 46 (ambient-pressure Fermi surfaces), supplement Refs. 8 and 9 (enhanced hopping, not 20 % at 20 GPa), Refs. 40 and 41 (values, not the superconducting analogy). Does not support, as read in preprint form: Refs. 12 and 13 for a T1 rise near 10 GPa (B-09). Could not be read: Ref. 28 (no open copy found) and Ref. 34 (unpublished).

## 7. Methods

Sound: structural refinement, multi-anvil pressure with liquid medium, display of derivative curves, written-out α calculation. Gaps: oxygen content of the transport crystals; contact geometry, pressure calibration and uncertainties; Montgomery arrangement; picking rule for characteristic temperatures; no order probe under pressure; no data availability statement.

## 8. What would settle the open questions

The smallest set for the most consequential Major findings (I-1, I-2) is the first two; there are no Critical findings.

1. Overlay of ρab for all crystals with raw resistances, geometry factors, contact photographs, a reconciliation of Fig. 2d with Figs. 2a-c, and additional crystals measured in one four-probe geometry (I-1, I-2).
2. A second T-linear crystal, with ρ(T) below Tc in high field (I-2, I-3).
3. Publication of the pressure-dependent diffraction on this batch (I-5).
4. NMR, µSR or X-ray probe of charge and spin order at 10-20 GPa (I-4).
5. Montgomery drawing, raw R1 and R2, and an independent ρc measurement (I-6).
6. Oxygen analysis of the transport crystals.
7. Fermi-surface parameters in the high-pressure phase.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-06: Two density-wave anomalies | established in part |
| B-11: Zero resistance near DW suppression | established in part |
| B-12: SC from a Planckian state once DW gone | established in part |
| C-02: Jump in resistivity and anisotropy | established in part |
| C-03: Demonstrates a density-wave effect | established in part |
| D-01: Phase diagrams highly reproducible | established in part |
| D-05: Common across single and polycrystals | established in part |
| E-01: T-linear resistivity above Tc | established in part |
| E-04: alpha = 1.6 ± 0.4 | established in part |
| E-05: Scattering rate in the Planckian regime | established in part |
| F-03: High-precision phase diagram | established in part |
| F-04: Pressure acts via density waves, then strange metal | established in part |
| F-05: DW correlations and Planckian dissipation as features | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Am2m space group | 1 | Supported | - | Medium |
| A-02 | Oxygen stoichiometry | 2 | Partially Supported | Minor | Medium |
| A-03 | No stacking faults or intergrowths | 2 | Partially Supported | Minor | Medium |
| A-04 | Compositional homogeneity | 1 | Supported | - | High |
| A-05 | c-axis parameter of the plate | 1 | Supported | - | Medium |
| A-06 | Checkerboard charge order at ambient | 2 | Supported | - | Medium |
| B-01 | Orders of magnitude of rho_ab at 300 K | 1 | Partially Supported | Minor | High |
| B-02 | Superconducting onset 68 K at 20 GPa | 2 | Supported | - | High |
| B-03 | Tc onset and zero-resistance temperatures | 2 | Supported | - | High |
| B-04 | Residual resistivity below 8 GPa | 1 | Partially Supported | Minor | High |
| B-05 | Pressure dependence at 290, 70 and 10 K | 1 | Partially Supported | Minor | High |
| B-06 | Two density-wave anomalies | 2 | Partially Supported | Major | Medium |
| B-07 | T1 tracked across the transition | 2 | Partially Supported | Major | Medium |
| B-08 | T2 and SDW deep in the tetragonal phase | 3 | Partially Supported | Major | Medium |
| B-09 | Agreement with refs 12 and 13 | 2 | Contradicted | Minor | Medium |
| B-10 | Anomalies vanish with T-linearity | 2 | Partially Supported | Major | High |
| B-11 | Zero resistance near DW suppression | 2 | Partially Supported | Major | High |
| B-12 | SC from a Planckian state once DW gone | 3 | Partially Supported | Major | High |
| B-13 | SC only in the tetragonal phase | 2 | Cannot Evaluate | Major | Medium |
| B-14 | Change coincides with structural transition | 2 | Cannot Evaluate | Major | Medium |
| B-15 | Collapse of charge order | 2 | Cannot Evaluate | Minor | Medium |
| C-01 | Montgomery measurement | 2 | Cannot Evaluate | Major | Medium |
| C-02 | Jump in resistivity and anisotropy | 2 | Partially Supported | Major | Medium |
| C-03 | Demonstrates a density-wave effect | 3 | Partially Supported | Major | Medium |
| C-04 | rho_c at 200 K | 1 | Partially Supported | Minor | Medium |
| C-05 | Anisotropy at 290 K | 1 | Partially Supported | Minor | High |
| C-06 | Low-T anisotropy reaches 100 | 2 | Partially Supported | Major | High |
| C-07 | Suppression of T1 lowers anisotropy | 2 | Partially Supported | Minor | Medium |
| C-08 | 2#-d behaves very similarly | 2 | Partially Supported | Major | Medium |
| C-09 | Confined two-dimensional superconductivity | 3 | Contradicted | Minor | Medium |
| C-10 | Anisotropy compared with cuprates | 1 | Supported | - | Medium |
| D-01 | Phase diagrams highly reproducible | 2 | Partially Supported | Major | High |
| D-02 | Resistivity values highly consistent | 2 | Contradicted | Major | High |
| D-03 | 2#-e resembles 2#-a shifted in pressure | 2 | Contradicted | Major | High |
| D-04 | Reproducibility establishes intrinsic origin | 2 | Partially Supported | Major | Medium |
| D-05 | Common across single and polycrystals | 2 | Partially Supported | Major | High |
| D-06 | Tc onset versus pressure across samples | 1 | Supported | - | High |
| E-01 | T-linear resistivity above Tc | 2 | Partially Supported | Major | High |
| E-02 | 13 µΩ cm and minimal disorder | 2 | Partially Supported | Minor | Medium |
| E-03 | Linear 80-300 K, small intercept | 1 | Supported | - | High |
| E-04 | alpha = 1.6 ± 0.4 | 2 | Partially Supported | Major | Medium |
| E-05 | Scattering rate in the Planckian regime | 2 | Partially Supported | Major | Medium |
| E-06 | Strange metal near quantum criticality | 3 | Unsupported | Major | Medium |
| E-07 | Planckian as the largest rate | 2 | Unsupported | Minor | Medium |
| E-08 | Strong scattering where DW suppressed | 2 | Partially Supported | Minor | Medium |
| E-09 | SC emerges from the T-linear state | 2 | Partially Supported | Major | High |
| E-10 | Polycrystal T-linear as support | 2 | Partially Supported | Minor | Medium |
| E-11 | Derived n, kF, vF | 1 | Supported | - | High |
| F-01 | Field context | 1 | Supported | - | High |
| F-02 | Quantitative information lacking | 1 | Cannot Evaluate | Minor | Low |
| F-03 | High-precision phase diagram | 2 | Partially Supported | Major | High |
| F-04 | Pressure acts via density waves, then strange metal | 3 | Partially Supported | Major | Medium |
| F-05 | DW correlations and Planckian dissipation as features | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kriener et al., Controlling the Band Filling and the Band Width in Nickelate Superconductors, arXiv (2026) | full_text | confirmed |
| C-002 | Yang et al., Orbital-dependent electron correlation in double-layer nickelate La3Ni2O7, Nat. Commun. 15, 4373 (2024) | full_text | confirmed |
| C-003 | Bruin et al., Similarity of scattering rates in metals showing T-linear resistivity, Science 339, 804 (2013) | metadata | unverified |
| C-004 | Khasanov et al., Pressure-enhanced splitting of density wave transitions in La3Ni2O7-δ, Nat. Phys. 21, 430 (2025) | full_text | confirmed |
| C-005 | Meng et al., Density-wave-like gap evolution in La3Ni2O7 under high pressure revealed by ultrafast optical spectroscopy, Nat. Commun. 15, 10408 (2024) | full_text | confirmed |
| C-006 | Yi et al., Nature of charge density waves and metal-insulator transition in pressurized La3Ni2O7, Phys. Rev. B 110, L140508 (2024) | full_text | confirmed |
| C-007 | Wang et al., Structure Responsible for the Superconducting State in La3Ni2O7 at High-Pressure and Low-Temperature Conditions, J. Am. Chem. Soc. 146, 7506 (2024) | full_text | confirmed |
| C-008 | Sun et al., Signatures of superconductivity near 80 K in a nickelate under high pressure, Nature 621, 493 (2023) | full_text | confirmed |
| C-009 | Zhang et al., High-temperature superconductivity with zero resistance and strange-metal behaviour in La3Ni2O7-δ, Nat. Phys. 20, 1269 (2024) | full_text | confirmed |
| C-010 | Hartnoll and Mackenzie, Colloquium: Planckian dissipation in metals, Rev. Mod. Phys. 94, 041002 (2022) | full_text | confirmed |
| C-011 | Zhang et al., Electronic structure, dimer physics, orbital-selective behavior, and magnetic tendencies in the bilayer nickelate superconductor La3Ni2O7 under pressure, Phys. Rev. B 108, L180510 (2023) | full_text | confirmed |
| C-012 | Li et al., Two-Dimensional Superconducting Fluctuations in Stripe-Ordered La1.875Ba0.125CuO4, Phys. Rev. Lett. 99, 067001 (2007) | full_text | confirmed |
| C-013 | Plokhikh et al., Unraveling Spin Density Wave Order in Layered Nickelates La3Ni2O7 and La2PrNi2O7 via Neutron Diffraction, arXiv (2025) | full_text | confirmed |
| C-014 | Chen et al., Electronic and magnetic excitations in La3Ni2O7, Nat. Commun. 15, 9597 (2024) | full_text | confirmed |
| C-015 | Misawa et al., Polar, checkerboard charge order in bilayer nickelate La3Ni2O7, arXiv (2026) | full_text | confirmed |
| C-016 | Zhao et al., Pressure-enhanced spin-density-wave transition in double-layer nickelate La3Ni2O7-δ, Sci. Bull. 70, 1239 (2025) | full_text | confirmed |
| C-017 | Wang et al., Pressure-induced superconductivity in polycrystalline La3Ni2O7-δ, Phys. Rev. X 14, 011040 (2024) | full_text | confirmed |
| C-018 | Jiang et al., Theory of Pressure Dependence of Superconductivity in Bilayer Nickelate La3Ni2O7, Phys. Rev. Lett. 134, 076001 (2025) | full_text | confirmed |
| C-019 | Montgomery, Method for Measuring Electrical Resistivity of Anisotropic Materials, J. Appl. Phys. 42, 2971 (1971) | metadata | unverified |
| C-020 | dos Santos et al., Procedure for measuring electrical resistivity of anisotropic materials: A revision of the Montgomery method, J. Appl. Phys. 110, 083703 (2011) | metadata | unverified |
| C-022 | Chen et al., Author Correction: Electronic and magnetic excitations in La3Ni2O7, Nat. Commun. (2024) | full_text | confirmed |

## Appendix C: Limits of this review

- Ref. 34 is unpublished; Ref. 28 and the two Montgomery method papers were not opened.
- Most sources were read as arXiv versions, and only the passages relevant to the claims, not whole papers; "full_text" in Appendix B means the full text was opened. The findings on Refs. 12, 13 and 27 rest on preprint versions.
- Values were read from figures; no raw data are available.
- No systematic literature search was made for earlier anisotropy measurements (F-02).
- The Bloch-Grüneisen comparison uses assumed Debye temperatures.
