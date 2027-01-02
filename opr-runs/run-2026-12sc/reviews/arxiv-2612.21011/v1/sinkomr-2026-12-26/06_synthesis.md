# Review of "Two-band superconductivity in NbSe1.8 Te0.2"

| | |
|---|---|
| Paper | arXiv:2612.21011, v1 |
| Notices on the paper | none found on https://arxiv.org/abs/2612.21011 |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports 2H-NbSe1.8Te0.2 crystals and concludes that Te disorder removes the charge density wave, lifts the upper critical field past the Pauli limit through spin-orbit coupling, scatters the two bands unequally and leaves a nodeless two-gap state. The crystals are 2H, superconduct below about 4.8 K (onset) and show a resistive Hc2 that curves upward between about 0.6 Tc and Tc. The headline interpretations are not established. The most important reason is that the quantitative fits behind them do not survive recomputation: the printed superfluid-density weights do not give the plotted two-gap curve (exchanging them does), and the printed Hc2 parameters give fields up to about four times below the plotted curve. Independently, no measured field comes near the Pauli limit, the penetration depth stops at 0.40 Tc, and the only CDW evidence is the absence of a visible kink, while an earlier study of this composition series reports the CDW persisting.

**In plain language.** The authors replaced some selenium with tellurium in a layered superconductor and measured how it behaves in magnetic fields and at low temperature. The crystals and their superconductivity look real. The bigger conclusions rest on extending measured curves far beyond the data and on fitted numbers that do not reproduce the paper's own graphs. More measurements and corrected fits are needed.

## 2. What the paper establishes

- The crystals are predominantly 2H with an expanded c axis, and Te is most plausibly on Se sites (A-01, A-02, A-04). HR-TEM shows some sites of differing contrast, as the paper cautiously says (A-03).
- A sharp resistive transition (onset 4.77 K, zero 4.4 K) and a large shielding fraction show bulk superconductivity (B-01, B-05).
- The plotted two-band curves pass through the measured Hc2 points (C-03).
- Narrower forms hold for: no visible CDW kink (B-02); upward curvature of Hc2 near Tc, which single-band orbital curves miss (C-01, C-02); an uncorrected Hc1 of 24.5 Oe and type-II behaviour with moderate anisotropy (B-07, C-10, C-11); an exponent of 2.60 that does not require nodes (D-04); and a superconducting state changed by substitution (E-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The reported gap weights do not give the plotted fit (D-06)

Equations (10) and (11) with 3.01, 1.45 and x = 0.72 give a curve above the data by up to about 0.1, and above the paper's own single-gap curve. Putting 0.72 on the smaller gap reproduces the plotted red curve. As printed, the numbers are wrong for the figure; if the weights are exchanged, the statement that the large gap carries the dominant weight reverses (D-08, I-7). A corrected fit with uncertainties would resolve it.

![Fig. 5(c) with two computed curves](figures/fig5c_overlay.png)

*The blue curve (printed values) misses the data; the green dashed curve (weights exchanged) lies on the red fit. From Fig. 5(c) of Yadav et al., arXiv:2612.21011; cropped, with two computed curves and a key added.*

#### I-2: The two-band Hc2 parameters and what is drawn from them (C-04, C-05, E-02, E-03)

With the printed couplings and diffusivities, Eq. (5) gives 1.0 T at 0.69 Tc for H perp c against 3.5 T measured, and 6.4 T at zero temperature against the quoted 11.49 T [C-005]. No single rescaling of the diffusivities restores both the points and that value. Six parameters fitted to points near Tc, without uncertainties, do not fix the diffusivity ratio or the interband coupling, and with no x = 0 fit they cannot be attributed to Te. The plotted curve may come from a correct fit that was mistranscribed; the fit code or corrected values would show that. Confidence is Medium where it rests on the reading of the equation's conventions.

#### I-3: No Pauli-limit violation is measured, so the spin-orbit explanation has nothing to explain (C-07, C-08)

The highest measured field is 3.5 T against Hp = 8.87 T. The value 11.49 T is an extrapolation from above 0.69 Tc (C-06, I-8). Pristine bulk NbSe2 already comes just below its own Pauli limit in-plane [C-003], and no x = 0 Hc2 is measured here. No spin-orbit term is fitted. High-field, low-temperature data on both compositions would settle it.

#### I-4: Complete CDW suppression is not shown (B-03)

The evidence is one resistivity curve without a visible kink. A 2007 study of 2H-NbSe2-xTex with x up to 0.2 reports the CDW jump near 30 K persisting [C-001, abstract only]; the paper does not cite it. In irradiated NbSe2 short-range CDW survives the loss of the resistive feature [C-011]. A diffraction, Raman or STM measurement would decide.

#### I-5: The penetration depth does not select two nodeless gaps (D-10, D-11)

The data stop at 0.40 Tc; exponential behaviour is normally tested below about Tc/3 [C-006]. A single dirty-limit s-wave gap of about 1.6-1.7 kTc, which was not tried, follows the plotted superfluid density closely (rms 0.006 below 0.65 Tc; 0.017 over the whole range), against 0.008 for two gaps with free weight. Two gaps remain compatible with the data but are not required.

#### I-6: The condensate is not shown to be enhanced (E-04)

No condensate quantity is compared with pristine NbSe2; Tc is about 4.8 K against about 7.2 K for the parent, and the reported lambda(0) of 525 nm against 125 nm for pristine crystals [C-006] points to a weaker condensate. The abstract's last clause should be removed or supported by a measurement.

### 3.2 Major

#### I-7: Band labels and the dominant gap (D-08)

A two-gap fit does not say which sheet carries which gap, and the plotted curve needs most weight on the smaller one. Penetration-depth work on NbSe2 places a reduced gap on Nb sheets [C-006].

#### I-8: The zero-temperature Hc2 is unconstrained (C-06)

Refits of the digitised H perp c points give rms 0.08 T with H(0) = 10 T and about 0.10 T with 30 T. An 8 T magnet is stated, so lower-temperature points appear accessible.

#### I-9: Arguments from Fig. 5(a) and 5(b) are stronger than the figures allow (D-02, D-03)

The 1.76 curve rises more slowly than the data but lies above them below about 2.3 K, its amplitude does not follow from Eq. (9) with 525 nm, and a single exponential with a free gap fits about as well as any form tried. A quadratic law fits almost as well as the best power law (rms 20 against 18 Angstrom), so nodal forms are not ruled out decisively.

#### I-10: The penetration-depth scale is not traceable (D-01, D-05)

G = 2.27 A/Hz is the number quoted for other crystals [C-013, C-007], although it depends on sample geometry [C-004]. The plotted superfluid density and Delta lambda together imply lambda(0) near 850 nm, while 525 nm is reported.

#### I-11: Curvature is near Tc, not at low temperature (C-01)

The curvature is seen between about 0.6 Tc and Tc with one criterion; an independent study of the same composition finds nearly linear Bc2(T) [C-002].

#### I-12: One composition cannot show evolution or tuning (E-01, E-06)

All superconducting data are for x = 0.2. The paper itself says chemical pressure and disorder are not separated.

#### I-13: CDW observation is narrower than stated (B-02)

No kink is visible by eye; no derivative or control is shown.

## 4. Minor and cosmetic points

- No composition is reported (A-05); no pristine resistivity supports the comparison of rho0 (B-04).
- The magnetic onset (4.4 K) equals Tc,zero, not Tc,onset (B-06).
- Hc1 has no demagnetization correction (B-07).
- The single-band misfit is largest near Tc (C-02); the Maki parameter from a WHH slope shows no pair breaking by itself (C-09).
- kappa = 50.2 uses 3.2 T while the coherence lengths use the two-band values (C-10); anisotropy of 2.6 does not make the system quasi-two-dimensional (C-11).
- The exponent 2.60 is compatible with, but does not select, nodeless behaviour (D-04).
- Reference [56] treats clean superconductors with self-consistent gaps, not the dirty-limit alpha-model used (D-07).
- Strong coupling on the Nb sheet and disruption of nesting are asserted without evidence (D-09, E-05).
- The text says lambda(0) is fixed from Hc2; the reported 525 nm comes from Hc1, with xi from Hc2 (D-05).

## 6. References

Records of 57 of 58 references match; [37] is a book and was not otherwise checked. [3], [13], [30], [47] and [11] support their use; [54], [53], [46] and [14] support part of it; [56] does not support the dirty-limit framework it is cited for. Two uncited sources matter: the 2007 NbSe2-xTex transport study [C-001] and the pristine NbSe2 in-plane Hc2 study [C-003].

## 7. Methods

Growth, XRD and the basic transport and magnetization measurements are adequate for showing 2H superconducting crystals, and the raw TDO transition is shown. Gaps: no measured composition; resistivity as the only CDW probe; Hc2 data confined near Tc; TDO calibration and lambda(0) not traceable; fits without uncertainties or residuals, with printed values that do not regenerate the curves; no control composition; no data or code statement.

## 8. What would settle the open questions

The first four are the smallest set that would resolve the Critical findings.

1. Fit code and corrected parameters, with uncertainties, for Fig. 4 and Fig. 5(c).
2. Hc2 to low temperature and higher field, on x = 0 and 0.2.
3. A CDW-sensitive probe, or at least d rho/dT against a pristine crystal.
4. Penetration depth below Tc/3 with geometry-specific G.
5. Heat capacity to test one gap against two.
6. Measured composition; demagnetization-corrected Hc1; several Hc2 criteria.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: CDW order completely suppressed | not established |
| C-01: Upward curvature | established in part |
| C-04: Printed two-band parameters | contradicted |
| C-05: Strongly unequal diffusivities | not established |
| C-07: Pauli limit exceeded | not established |
| C-08: Spin-orbit origin of the enhancement | not established |
| D-06: Gap values and weights | contradicted |
| D-10: Single-band s, p, d excluded | not established |
| D-11: Nodeless two-band s-wave established | not established |
| E-01: Disorder-driven evolution | established in part |
| E-02: Band-selective scattering | not established |
| E-03: Finite interband coupling preserves multiband state | not established |
| E-04: Enhanced multiband condensate | contradicted |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 2H structure retained | 1 | Supported | none | Medium |
| A-02 | c axis expands | 1 | Supported | none | High |
| A-03 | Local distortions seen in HR-TEM | 1 | Supported | none | Medium |
| A-04 | Te on Se sites, no impurity phase | 1 | Supported | none | Medium |
| A-05 | Composition by EDX | 1 | Cannot Evaluate | Minor | High |
| B-01 | Sharp transition | 1 | Supported | none | High |
| B-02 | No CDW anomaly in resistivity | 2 | Partially Supported | Major | Medium |
| B-03 | CDW order completely suppressed | 2 | Unsupported | Critical | High |
| B-04 | Disorder raised relative to pristine | 1 | Cannot Evaluate | Minor | Medium |
| B-05 | Bulk superconductivity | 1 | Supported | none | Medium |
| B-06 | Magnetic onset matches Tc | 1 | Contradicted | Minor | High |
| B-07 | Lower critical field | 1 | Partially Supported | Minor | Medium |
| C-01 | Upward curvature | 2 | Partially Supported | Major | High |
| C-02 | Single band cannot describe the data | 2 | Partially Supported | Minor | High |
| C-03 | Two-band curve reproduces data | 2 | Supported | none | High |
| C-04 | Printed two-band parameters | 2 | Contradicted | Critical | Medium |
| C-05 | Strongly unequal diffusivities | 2 | Unsupported | Critical | Medium |
| C-06 | Zero-temperature Hc2 | 2 | Unsupported | Major | High |
| C-07 | Pauli limit exceeded | 2 | Unsupported | Critical | High |
| C-08 | Spin-orbit origin of the enhancement | 2 | Unsupported | Critical | High |
| C-09 | Orbital limits and Maki parameters | 2 | Unsupported | Minor | Medium |
| C-10 | Lengths, kappa and type II | 1 | Partially Supported | Minor | High |
| C-11 | Anisotropy and quasi-2D | 1 | Partially Supported | Minor | Medium |
| D-01 | Conversion to penetration depth | 1 | Cannot Evaluate | Major | Medium |
| D-02 | BCS-gap exponential fails at intermediate T | 2 | Partially Supported | Major | High |
| D-03 | Nodal forms ruled out by power laws | 2 | Unsupported | Major | High |
| D-04 | Exponent n = 2.60 implies nodeless | 2 | Partially Supported | Minor | Medium |
| D-05 | Superfluid density construction | 2 | Contradicted | Major | Medium |
| D-06 | Gap values and weights | 2 | Contradicted | Critical | High |
| D-07 | Dirty-limit two-band framework | 1 | Contradicted | Minor | High |
| D-08 | Band assignment and dominant weight | 2 | Unsupported | Major | High |
| D-09 | Strong coupling on the Nb sheet | 2 | Unsupported | Minor | High |
| D-10 | Single-band s, p, d excluded | 2 | Unsupported | Critical | High |
| D-11 | Nodeless two-band s-wave established | 2 | Unsupported | Critical | High |
| E-01 | Disorder-driven evolution | 2 | Partially Supported | Major | Medium |
| E-02 | Band-selective scattering | 2 | Unsupported | Critical | High |
| E-03 | Finite interband coupling preserves multiband state | 2 | Unsupported | Critical | Medium |
| E-04 | Enhanced multiband condensate | 3 | Contradicted | Critical | Medium |
| E-05 | Band-selective scattering disrupts nesting | 2 | Unsupported | Minor | High |
| E-06 | Tuning handle | 2 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wang et al., Chinese Phys. 16, 2471 (2007), doi:10.1088/1009-1963/16/8/052 | abstract | confirmed |
| C-002 | Liu et al., J. Am. Chem. Soc. (2026), arXiv:2611.27220 | full_text | corrected |
| C-003 | C.-w. Cho et al., arXiv:2201.09428 | full_text | confirmed |
| C-004 | Prozorov and Giannetta, arXiv:cond-mat/0605612 | full_text | confirmed |
| C-005 | Gurevich, arXiv:cond-mat/0212129 | full_text | confirmed |
| C-006 | Fletcher et al., arXiv:cond-mat/0605059 | full_text | confirmed |
| C-007 | Yadav et al., arXiv:2606.19107 | full_text | confirmed |
| C-008 | Yokoya et al., doi:10.1126/science.1065068 | abstract | confirmed |
| C-009 | Kogan et al., arXiv:0905.0029 | full_text | confirmed |
| C-010 | Lu et al., arXiv:1308.3766 | full_text | confirmed |
| C-011 | K. Cho et al., arXiv:1710.04297 | full_text | confirmed |
| C-012 | Zehetmayer and Weber, arXiv:1007.0857 | abstract | confirmed |
| C-013 | Yadav et al., arXiv:2308.05377 | full_text | confirmed |

## Appendix C: Limits of this review

- Values from Figs. 4 and 5 were digitised from the embedded images; refits and recomputed curves carry that reading uncertainty. The underlying data were not available.
- The Hc2 recomputation assumes the Usadel convention s = hbar H D/(2 Phi0 kB T) and Tc = 4.77 K. The refits use a simple optimiser and show that good fits exist, not the full range of them.
- The 2007 NbSe2-xTex study was read only as an abstract.
- The 2007 study and the lack of a CDW probe leave open whether these crystals have CDW order.
- Long preprints were read in the relevant parts only.
- Reference [37] was not checked. No supplementary material is referred to.
