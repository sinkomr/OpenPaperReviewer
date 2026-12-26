# Review of "Thermodynamic Phase Diagrams in λ-(BETS)₂GaBrxCl4-x under Physical and Chemical Pressure"

| | |
|---|---|
| Paper | arXiv:2611.09320v1 |
| Notices on the paper | none found (https://arxiv.org/abs/2611.09320v1) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports SQUID, EPMA and magnetoresistance data on four Br-substituted λ-(BETS)₂GaCl₄ crystals and assembles field-composition and pressure-temperature diagrams. All four crystals do show diamagnetic superconducting transitions, with onsets rising from 5.6 to 6.5 K, and the raw M(H) data show that the 0.24 crystal stays linear to higher field than the others. One headline result does not stand. The fall of Hc2 with Br content rests on Fig. 8b, whose x = 0.42 points do not follow from the resistance curves in Fig. 7b: those curves show superconductivity of the 0.42 crystal at 7 T and, marginally, at 11 T, against a quoted Hc2 of 5.59 T. The "double dome with a minimum at x = 0" is seen in the resistive Tc only, on single points without uncertainties. The EPMA halogen totals do not close, several values differ from the group's own earlier paper, and the demagnetizing factors do not match the flat crystal shapes.

**In plain language.** The crystals do superconduct. One of the main trends the paper reports, that a strong magnetic field destroys superconductivity more easily with more bromine, appears to come from data points that disagree with the paper's own measured curves. Other trends rest on one crystal each and need repeat measurements.

## 2. What the paper establishes

- B-01, B-02, B-07: diamagnetic transitions in all four crystals, onsets 5.6-6.5 K, and bulk superconductivity in 0.22-0.42. Field zeroing, remanent-field records, ZFC and FC curves and M(H) at many temperatures are shown.
- B-08, C-01 and C-03 in narrowed form: a lower shielding fraction in the 0.63 crystal, and a higher flux-entry field in the 0.24 crystal.
- D-06: the Pauli-limit comparison, with its caveats stated.
- E-05 in narrowed form: resistive Tc is higher near x = 0.4 than at x = 0, and on one point higher at 0.13 GPa.
- E-01: Br substitution expands the lattice and acts as negative pressure.
- Fig. 8a (x = 0.22) agrees with the resistance curves of Fig. 7a.

## 3. Main problems

### 3.1 Critical

#### I-1: The Hc2 decrease with Br is not in the resistance data (D-02, D-05)

Fig. 8b gives midpoint temperatures for x = 0.42 of about 7.1, 6.6, 5.2 and 2.0 K at 0, 1, 3 and 5 T, and nothing at 7 or 11 T. Curves digitized from Fig. 7b give about 7.7, 6.9, 5.5, 4.65, 3.5 and 2 K at 0, 1, 3, 5, 7 and 11 T (±0.3 K). The 7 T midpoint alone puts Hc2(0) above the quoted 5.59(30) T. The 11 T curve reaches half resistance only at its lowest points; taken at face value, Hc2(0) is at least 11 T, against 11.42(43) T for x = 0.22. It also passes below 90% near 2.7 K, which the quoted 90% value of 10.84(29) T does not allow. The coherence-length maximum (7.67 nm) follows from the 5.59 T and goes with it. Rebuilding Fig. 8b from the data, with the normal-state line shown, would settle this.

![Half-resistance points from Fig. 7b against Fig. 8b](figures/fig7b_midpoints.png)

*What to look at: the 5 T midpoint in Fig. 8b (red, 2.0 K) against the 5 T curve (green), which is at half height near 4.65 K. From Fig. 7b of Firdaus et al., arXiv:2611.09320v1; cropped, with axis labels and markers added.*

### 3.2 Major

#### I-2: The double dome is thinly supported and criterion dependent (E-05)

Read from Fig. 10: zero-resistance temperatures are 4.8, 4.9, 6.5 K at x = 0, 0.22, 0.42 and 5.6 K at 0.13 GPa, and resistive onsets 5.7, 7.5, 9 K and about 5.8-6.5 K. So resistive Tc is low near x = 0, with a broad minimum out to 0.22 in zero resistance. The magnetic onset is instead highest at x = 0 (6.3 K, against 5.6 K at 0.22 and 5.3 K at 0.13 GPa). The pressure-side rise is one point, and no uncertainties are given. Tc for one criterion, with error bars, on several crystals on both sides of x = 0 would settle it.

#### I-3: Compositions are not traceable (A-01, A-03, A-04, E-02)

EPMA finds 0.36-1.94 halogen atoms per Ga in the mixed crystals where the formula needs 4, so the numerical agreement of Br/(Br+Cl) with xc(rf) is weak support. xc(rf) comes from an unavailable submitted paper and has no uncertainty. Table 6 gives XRD values 0.197, 0.193, 0.349, 0.531; the group's published paper gives 0.14(7), 0.43(9), 0.44(9), 0.80(9) [C-001], and the manuscript does not say which re-analysis replaced them. Figs. 9 and 10 draw the crystals at x ≈ 0.15, 0.27, 0.47, 0.58, and the bulk modulus behind the pressure axis is not given.

#### I-4: Hc1 extraction, fits and the dome at x = 0.24 (C-01, C-03)

Fit windows are not stated. At 2 K the 0.24 crystal stands out in the raw data by factors of about 1.7-3 (common √ΔM = 1 criterion), less than the 6-11 of the quoted Hc1(0). It is one crystal, nominally the same composition as the 0.22 crystal, and a surface or edge barrier is not excluded. The x = 0 point in Fig. 9 carries no citation. One extraction rule, M(H) loops and more crystals near 0.2-0.3 would settle it.

#### I-5: Two crystals and unshown data used to place a phase boundary (E-03, E-04)

No resistivity of the 0.24 crystal is shown or published in [18], and Fig. 7 gives a 0.22/0.42 resistivity ratio near 40 at 10 K, not the stated 10. Two nominally similar crystals cannot locate a boundary.

#### I-6: Mechanism, novelty and unification are stated beyond the evidence (E-06, E-07, E-08, E-09, D-01)

- The upturn under Br substitution was already reported in [18] [C-001]; that paper suggested disorder (weak localization) for it, which this manuscript does not discuss.
- SDW correlations are supported at x = 0 under pressure and at x = 0.75 [C-004, C-007], not in between.
- A quantum-critical scenario has been proposed [C-003]; coexistence with magnetism and two distinct metallic states are not shown here. Fig. 10 shows the shielding fraction rising from 0.13 to 0.32 GPa, where the abstract of [14] reports a fall.
- The λ-STF pressure axis is fixed by resemblance of resistivity curves that are not shown.
- The Hc2 value at 0.63 comes from an earlier study of the series [C-002], so "first direct measurement" needs to be limited to x = 0.22 and 0.42.

## 4. Minor and cosmetic points

- B-04, B-06: the demagnetizing formula assumes b = c, but b/c is 1.8-3.6. For rectangular prisms of the printed sizes N along b is 0.24, 0.32, 0.34, 0.28, not about 0.49 [C-011], and the 2 K volume fractions become about 0.90, 0.85, 1.12, 0.33 instead of 0.73, 0.74, 0.96, 0.31. The Fig. 6 caption says Nc was used, although the text says the field was along b; along c (hypothesis) the fractions would be 0.62, 0.66, 0.89, 0.29. The conclusions on bulk superconductivity survive either way, and the paper names this correction as uncertain (Sec. 3.2). The volume-fraction uncertainties in the text differ from the Fig. 4 labels.
- C-02: the two-fluid curves reach zero at 4.1-5.2 K while Tc is 5.6-6.5 K, so they do not describe the data over the whole range; with Tc fixed, Hc1(0) changes by up to about 40%, and the maximum at 0.24 remains.
- C-04: "intrinsically" is not shown; a surface or edge barrier is not excluded.
- E-10: no λ-STF curve is shown for the 1.27 GPa comparison.
- A-02: "S, Se, and Cl are approximately twice that of Ga" should read about 8, 8 and 4 times.
- B-03: magnetic onsets do not agree with the zero-resistance temperatures of [18] for the 0.63 crystal (6.5 K against 2.2 K) [C-001].
- B-05: a demagnetization error cannot explain two runs on one crystal differing by 50%.
- B-08: the lower fraction at 0.63 is one crystal; cracks or disorder are not excluded.
- D-03: the "Ginzburg-Landau" expression is the slope relation of the parabola drawn, not an independent initial-slope estimate.
- D-04: the 15 T value uses another criterion; its source could not be read in full.
- Cosmetic: Fig. 8a labels the composition Cl2.78 (should be 3.78); reference [1] prints "H. More"; several references print DOI suffixes as page numbers; the title orders the anion differently from the arXiv listing.

## 6. References

[18] supports the existence of the upturn but not the compositions or the temperature agreement. [14] offers a possible quantum-critical scenario, weaker than the paper's use. [26] supports the pressure dependence of spin fluctuations. [27] supports superconductivity near 5 K above 1.22 GPa; the 1.27 GPa upturn is not in its abstract. [15] supports superconductivity for x < 0.75. [30] could be read only as an abstract, [13] not at all.

## 7. Methods

Sound: standards-based WDS on the measured crystals, a stoichiometric x = 0 check, degaussing and remanent-field records, ZFC/FC and multi-temperature M(H), three resistive criteria. Gaps: composition closure, demagnetizing factor and field direction, undisclosed Hc1 windows and fit Tc, Fig. 8b against Fig. 7b, one crystal per composition, no description of the resistance measurement, no data statement.

## 8. What would settle the open questions

The first would resolve the Critical finding.

1. Rebuild Fig. 8b (and ξ, Fig. 9) from the ρ(T,H) data with the normal-state reference shown.
2. Tc(x, P) for one criterion with uncertainties on several crystals, including x = 0.
3. Prism demagnetizing factors, verified field direction, sample volumes.
4. EPMA totals and scatter; refined occupancies with uncertainties; reconciliation with [18].
5. Hc1 with one rule on repeat crystals near 0.2-0.3.
6. 13C NMR or magnetoresistance diagnostics at intermediate x.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: EPMA agrees with XRD | established in part |
| B-01: all four crystals diamagnetic | established |
| D-01: first direct Hc2 | established in part |
| C-03: Hc1 dome at 0.24 | established in part |
| D-02: Hc2 falls up to 0.42 | contradicted |
| E-05: double dome, minimum at x = 0 | established in part |
| E-06: regimes separated at a QCP | established in part |
| E-07: upturn under chemical pressure | established in part |
| E-08: SDW fluctuations continuous | established in part |
| E-09: unified diagram with λ-STF | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | EPMA agrees with XRD refinement | 1 | Partially Supported | Major | High |
| A-02 | Stoichiometry check on x=0 | 1 | Contradicted | Minor | High |
| A-03 | xc(rf) from full occupancy refinement | 2 | Cannot Evaluate | Major | High |
| A-04 | XRD compositions carried from the earlier study | 1 | Partially Supported | Major | Medium |
| B-01 | All four crystals show a diamagnetic transition | 1 | Supported | none | High |
| B-02 | Tc rises with Br | 1 | Supported | none | Medium |
| B-03 | Onset agrees with zero-resistance temperature | 1 | Contradicted | Minor | High |
| B-04 | Demagnetizing factors | 1 | Contradicted | Minor | High |
| B-05 | Explanation of shielding above 100% | 1 | Partially Supported | Minor | Medium |
| B-06 | Volume fractions from M(H) | 1 | Partially Supported | Minor | High |
| B-07 | Bulk superconductivity for 0.22-0.42 | 1 | Supported | none | Medium |
| B-08 | Suppressed fraction at 0.63 | 2 | Partially Supported | Minor | Medium |
| C-01 | Hc1 from the Bean √ΔM construction | 1 | Partially Supported | Major | High |
| C-02 | Two-fluid fit describes the data | 1 | Contradicted | Minor | High |
| C-03 | Dome-like maximum of Hc1 at 0.24 | 2 | Partially Supported | Major | Medium |
| C-04 | 0.24 intrinsically more robust | 2 | Unsupported | Minor | Medium |
| D-01 | First direct Hc2 measurement in the series | 2 | Partially Supported | Major | Medium |
| D-02 | Hc2 falls with Br up to 0.42 | 2 | Contradicted | Critical | High |
| D-03 | Midpoint Hc2(0) from the parabolic formula | 1 | Partially Supported | Minor | Medium |
| D-04 | Hc2 of about 15 T at 0.63 | 2 | Cannot Evaluate | Minor | Low |
| D-05 | Effective coherence lengths are nonmonotonic | 2 | Contradicted | Major | High |
| D-06 | Comparison with the Pauli limit | 1 | Supported | none | Medium |
| E-01 | Br acts as negative chemical pressure | 1 | Supported | none | Medium |
| E-02 | Composition and pressure axes | 1 | Contradicted | Major | High |
| E-03 | Resistivity ordering below 40 K | 2 | Unsupported | Major | Medium |
| E-04 | Sensitivity to Br content and a boundary near 0.2 | 2 | Unsupported | Major | Medium |
| E-05 | Double dome with a local minimum at x=0 | 2 | Partially Supported | Major | Medium |
| E-06 | Regimes separated at the proposed QCP | 3 | Partially Supported | Major | Medium |
| E-07 | Upturn newly found under chemical pressure | 2 | Partially Supported | Major | High |
| E-08 | SDW fluctuations extend continuously | 2 | Partially Supported | Major | Medium |
| E-09 | Unified phase diagram with λ-STF | 3 | Partially Supported | Major | Medium |
| E-10 | Upturn reproduced in λ-STF at 1.27 GPa | 2 | Cannot Evaluate | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Aulia Anisa Firdaus et al., Chemical Control of Electronic Properties of Organic Superconductors λ-(BETS)2GaBrxCl4-x, 0 ≤ x ≤ 0.8, J. Phys.: Conf. Ser. 3054, 012002 (2025) | full_text | confirmed |
| C-002 | Shuhei Fukuoka et al., Magnetic field induced insulator-to-metal Mott transition in λ-type organic conductors, Phys. Rev. B 109, 195142 (2024) | abstract | confirmed |
| C-003 | Firdaus et al., Low-Pressure Magnetic Susceptibility Study in λ-(BETS)2GaCl4, Mater. Sci. Forum 1152, 75 (2025) | abstract | confirmed |
| C-004 | Sawada et al., Enhancement of electron correlations and spin density wave fluctuations of λ-(BETS)2GaCl4 under pressure, Phys. Rev. B 103, 045112 (2021) | abstract | confirmed |
| C-005 | Minamidate et al., Superconducting Phase in λ-(BEDT-STF)2GaCl4 at High Pressures, J. Phys. Soc. Jpn. 84, 063704 (2015) | abstract | confirmed |
| C-006 | Tanaka et al., Chemical Control of Electrical Properties and Phase Diagram of a Series of λ-Type BETS Superconductors, J. Am. Chem. Soc. 121, 760 (1999) | abstract | confirmed |
| C-007 | H. Aizawa, Kink in Stoner Factor as a Signature of Changing Magnetic Fluctuations, J. Phys. Soc. Jpn. 95, 023701 (2026) | full_text | confirmed |
| C-008 | T. Kobayashi and A. Kawamoto, Evidence of antiferromagnetic fluctuation in the unconventional superconductor λ-(BETS)2GaCl4, Phys. Rev. B 96, 125115 (2017) | abstract | confirmed |
| C-009 | Sari et al., Anisotropy of Lower Critical Field in λ-(BETS)2GaCl4, Key Eng. Mater. 860, 137 (2020) | abstract | confirmed |
| C-010 | Nam et al., Superconducting fluctuations in organic molecular metals enhanced by Mott criticality, Sci. Rep. 3, 3390 (2013) | full_text | confirmed |
| C-011 | A. Aharoni, Demagnetizing factors for rectangular ferromagnetic prisms, J. Appl. Phys. 83, 3432 (1998) | abstract | confirmed |
| C-013 | Naito et al., Temperature dependence of anisotropic lower critical fields in (La1-xSrx)2CuO4, Phys. Rev. B 41, 4823 (1990) | abstract | confirmed |
| C-015 | Ueno et al., Pressure effect in the metallic state of λ-(BETS)2GaCl4, Interactions 245, 71 (2024) | metadata | unverified |
| C-016 | Imajo et al., Thermodynamic evidence for the formation of a Fulde-Ferrell-Larkin-Ovchinnikov phase in λ-(BETS)2GaCl4, Phys. Rev. B 103, L220501 (2021) | abstract | confirmed |

## Appendix C: Limits of this review

- [19] (accepted) and [20] (submitted) were not available; [20] is the source of xc(rf).
- [30], [14], [26], [27], [15] were read as abstracts only; [28] (x = 0 Hc2), [16], [17] mapping pressure and [29] were not checked; [13] was not reached. The Hokkaido repository and some publisher hosts were refused by the network settings.
- Values "read from figures" and the Fig. 7b digitization are the reviewer's, from images embedded in the PDF; no numerical data were available.
- Demagnetization effects were recomputed from reported fractions, not from raw moments.
- The 11 T half-resistance point of the 0.42 crystal rests on the lowest few points of Fig. 7b.
