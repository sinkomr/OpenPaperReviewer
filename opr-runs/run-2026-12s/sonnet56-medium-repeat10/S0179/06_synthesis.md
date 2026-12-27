# Review of "Symmetry-Dependent Polarity Reversal of Bulk Spin-Orbit Torque in Single-Layer MnCoGa"

| | |
|---|---|
| Paper | arXiv:2610.12031v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.356 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports current-induced switching in single MnCoGa films (3-20 nm), with the switching polarity and damping-like torque sign opposite at 3 nm and at 6-20 nm, a calculated spin Hall conductivity (SHC) that rises with tetragonal distortion without changing sign, and a strain-gradient mechanism for the reversal. The switching and the sign reversal hold. The mechanism does not: the paper's own fitted profile c(z) is more distorted at the top surface than at the bottom interface for every thickness, so the film-integrated asymmetry does not reverse between 3 and 6 nm. Only the local slope at the top surface changes sign. This is the most important finding. Strain control is also not shown, since only thickness was varied and the 3 nm film has the smallest c. The supplement (S1-S7) was not available.

**In plain language.** The films can be switched by electric current, and the thinnest one switches the opposite way from the thicker ones. The paper explains this by uneven stretching of the crystal through the film. Its own formula for that stretching does not flip in the way the explanation needs, so the cause of the reversal is still open.

## 2. What the paper establishes

- c varies non-monotonically with thickness (A-01), with a clear epitaxial relationship (A-03) and remanent perpendicular magnetization at all thicknesses (A-05, A-06).
- Current-induced, field-sign-dependent partial switching from 3 to 20 nm (B-01), with the sign at 3 nm opposite to thicker films, confirmed independently by second-harmonic data (B-04, C-03). Using two independent probes of the sign is done well.
- In the modelled cell, SHC is positive and rises with c (E-04).
- The standard symmetry condition for bulk torque (D-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The strain-gradient mechanism does not reverse sign where the torque does (F-02, F-03, F-05, F-07)

Eq. (3) is c(z) = c0(1 - e^(-z/ts)) e^(-z/tr) + c_inf. The derivative vanishes at z* = ts ln(1 + tr/ts) = 5.3 nm for ts = 1.61 nm, tr = 41.4 nm, so dc/dz evaluated at z = t is positive at 3 nm and negative at 6 nm. That is the only sign change at the right thickness. But c(t) - c(0) = c0(1 - e^(-t/ts)) e^(-t/tr) is positive for every t. Refitting c0 = 0.64 Å, c_inf = 5.73 Å to Fig. 1(f) (residuals at most 0.016 Å) gives:

| t (nm) | c(t) - c(0) (Å) | top half minus bottom half: c (Å) | same for SHC from Fig. 4(b) (Ω-1 cm-1) | measured torque sign |
|---|---|---|---|---|
| 3 | +0.50 | +0.23 | +200 | negative |
| 6 | +0.54 | +0.20 | +290 | positive |
| 10 | +0.50 | +0.11 | +160 | positive |
| 20 | +0.40 | -0.02 | -110 | positive |
| 40 | +0.24 | -0.15 | -160 | not measured |

So the dominant region does not move from top to bottom between 3 and 6 nm. It moves between 10 and 20 nm, where the torque sign does not change. The SHC column interpolates the four calculated points linearly and extrapolates above 6.21 Å; holding SHC constant outside the calculated range gives the same signs. A strain-gradient self-torque that depends on the two boundaries was proposed for Co2MnGa [C-002].

The authors could reply that 'gradient' means the slope at the top surface; that slope does change sign, but it is not the asymmetry of the film. They could also reply that unequal spin absorption at the two interfaces reweights the boundary values. With thickness-independent absorption and a SHC that rises with c, this cannot give a 3 nm sign opposite to all of 6, 10 and 20 nm, because Eq. (3) puts c(t) at 20 nm below c(t) at 3 nm and at 6 nm above it. A thickness-dependent absorption is not ruled out, but the paper does not state or model one. This is a calculation from the paper's own equations, not a claim about what the real films do.

**Would resolve:** a drift-diffusion calculation of net torque using SHC(c(z)) with boundary conditions, shown for each thickness, plus depth-resolved strain.

### 3.2 Major

#### I-2: Strain control is not demonstrated (A-02, B-02, D-08, D-09, F-06)

Only thickness was varied. No in-plane lattice constant is reported. The abstract calls the ultrathin regime "strongly strained", but the 3 nm film has the smallest c (6.06 Å, against 6.16-6.21 Å). c rising from 3 to 10 nm is opposite to ordinary epitaxial relaxation. c does not order the torque values, and a uniform elongation alone does not give a net torque. At 40 nm c is still 6.13 Å and no torque is measured, so suppression of the torque there is not shown; the coercivity (about 2 kOe) could by itself prevent switching. What stands: the polarity reverses with thickness. **Would resolve:** reciprocal-space maps; fixed-thickness films on buffers with different lattice constants; harmonic data at 40 nm.

#### I-3: Interface and composition explanations are not excluded (D-02, D-05, D-06)

The plotted xi_DL (about -0.040, 0.066, 0.091, 0.33 at 3, 6, 10, 20 nm) is compatible with a constant negative interface term plus a part growing with thickness (unweighted fit xi ≈ -0.09 + 0.021 t/nm; a hypothesis on four points, not a demonstration). GaAs below and Al above are never varied. The composition argument relies on thickness dependence, which an evolving profile could also produce; the reversed-gradient control is in missing S5. **Would resolve:** cap and buffer variation at 3 and 10 nm; composition depth profiles. **Falsifier for the interface hypothesis:** an unchanged negative 3 nm torque when cap and buffer are changed.

#### I-4: The SHC argument covers an idealized cell only (F-04)

The calculation shows no sign change with c at fixed composition and a fixed at 5.77 Å (volume grows with c). It does not include the disorder the paper invokes for the 3 nm film, interfaces, or composition change, and SHC is not measured. What stands: distortion alone, in this model, does not flip the sign. **Would resolve:** disorder- and composition-resolved SHC.

## 4. Minor and cosmetic points

- C-05: the text gives xi_DL = 0.303 at 20 nm and -0.042 at 3 nm; Fig. 3(d), Eq. (2) and the text's own xi/t give about 0.33 and -0.040.
- B-03: 6 nm switching ratio plotted as about 27%, loop height suggests about 17%; SR and Jc undefined.
- C-01, C-04: no planar Hall or thermal correction, no uncertainties; C-02: no field-like values shown.
- A-07: the V1ω curvature in Fig. 3(a) implies KU near 1.9e6 erg/cm3 against 3.9e6 quoted (reading estimate; method in missing S1).
- A-04, A-08, E-01, E-02, E-03, E-06: narrower than written (see Appendix A).
- D-07: no order or disorder measurement versus thickness supports the structural-disorder account.
- E-05, D-03, D-04: evidence only in the missing supplement.
- E-07: ref. [38] is about oxides, not Heusler compounds [C-003]. E-08: refs [26]-[28] study Mn2CoAl and Mn2CoGa, not Co2MnGa [C-004], [C-005], [C-006].
- Intro ref. [11], cited for single-layer bulk torque, studies a CoFeB/Ti/CoFeB trilayer [C-007].
- Eq. (5) prints t in the second exponent where z is meant.

## 6. References

[38] supports in part (oxides only). [26]-[28] do not support the Co2MnGa statement; [22] does support a large spin Hall effect there [C-010]. [11] does not support the single-layer statement. [37] supports Eq. (1) only in the zero-planar-Hall limit [C-001]. [23] already proposed strain-gradient self-torque in Co2MnGa with a thickness and capping dependence [C-002], which narrows the novelty. [33] was read as abstract only, so the 1/t comparison it is cited for is unchecked. [30] and other background references were not read beyond their records.

## 7. Methods

Sound: XRD epitaxy, field-reversal switching checks, agreement of switching and harmonic signs. Gaps: no in-plane strain; no planar Hall or thermal treatment; no interface controls; gradient model evaluated at one point of the profile; calculation details and seven supplementary items missing; no data statement.

## 8. What would settle the open questions

1. A net-torque calculation from SHC(c(z)) for each thickness (resolves I-1 as a model question; with item 2, the smallest set for the Critical findings).
2. Depth-resolved and in-plane strain measurement.
3. Cap and buffer variation at fixed thickness.
4. Planar-Hall-corrected harmonic data with uncertainties.
5. Release of S1-S7.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: switching from 3 to 20 nm | established |
| B-02: polarity reversal, strained ultrathin versus thick | established in part |
| C-03: damping-like torque sign reversal | established |
| D-02: bulk origin | established in part |
| E-04: SHC enhanced without sign change | established |
| F-02: gradient changes sign with thickness | contradicted |
| F-03: spin-current source moves top to bottom | contradicted |
| F-04: reversal not from SHC sign | established in part |
| F-05: distortion-induced symmetry breaking sets polarity | not established |
| F-06: strain-controlled reversal | established in part |
| F-07: new strain-symmetry degree of freedom | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | c-axis versus thickness | 1 | Supported | none | High |
| A-02 | Strain accumulation | 2 | Unsupported | Major | Medium |
| A-03 | Epitaxial relationship | 1 | Supported | none | High |
| A-04 | Chemical order | 2 | Partially Supported | Minor | Medium |
| A-05 | Perpendicular anisotropy | 1 | Supported | none | High |
| A-06 | PMA origin | 1 | Supported | none | Medium |
| A-07 | KU values | 1 | Cannot Evaluate | Minor | Medium |
| A-08 | KU and relaxation | 2 | Partially Supported | Minor | Medium |
| B-01 | Switching 3-20 nm | 2 | Supported | none | High |
| B-02 | Polarity reversal and strained regime | 2 | Partially Supported | Major | High |
| B-03 | SR and Jc | 1 | Partially Supported | Minor | Medium |
| B-04 | Sign depends on thickness | 2 | Supported | none | High |
| C-01 | Harmonic formula | 1 | Partially Supported | Minor | High |
| C-02 | DL dominance | 1 | Unsupported | Minor | Medium |
| C-03 | χDL sign reversal | 2 | Supported | none | High |
| C-04 | χDL values | 2 | Partially Supported | Minor | Medium |
| C-05 | ξDL values | 2 | Contradicted | Minor | High |
| D-01 | Mirror symmetry condition | 1 | Supported | none | High |
| D-02 | Bulk origin | 2 | Partially Supported | Major | Medium |
| D-03 | DMI excluded | 2 | Cannot Evaluate | Minor | High |
| D-04 | Out-of-plane spin excluded | 2 | Cannot Evaluate | Minor | High |
| D-05 | Composition gradient by thickness behaviour | 2 | Unsupported | Major | Medium |
| D-06 | Reversed Mn gradient | 2 | Cannot Evaluate | Major | High |
| D-07 | Disorder versus order | 2 | Unsupported | Minor | Medium |
| D-08 | 40 nm relaxation | 2 | Unsupported | Major | Medium |
| D-09 | Correlation with distortion | 3 | Unsupported | Major | Medium |
| E-01 | Ms agreement | 1 | Partially Supported | Minor | High |
| E-02 | Ms discrepancy cause | 1 | Unsupported | Minor | Medium |
| E-03 | KU agreement | 1 | Partially Supported | Minor | High |
| E-04 | SHC enhancement, constant sign | 2 | Supported | none | Medium |
| E-05 | Topological origin | 2 | Cannot Evaluate | Minor | High |
| E-06 | Band shifts | 1 | Partially Supported | Minor | Medium |
| E-07 | Cited design rule | 1 | Partially Supported | Minor | High |
| E-08 | Co2MnGa citations | 1 | Unsupported | Minor | Medium |
| F-01 | Fit lengths | 2 | Partially Supported | Minor | Medium |
| F-02 | Gradient reversal | 3 | Contradicted | Critical | High |
| F-03 | Top-to-bottom shift | 3 | Contradicted | Critical | High |
| F-04 | Not from SHC sign | 3 | Partially Supported | Major | Medium |
| F-05 | Distortion-induced symmetry breaking | 3 | Unsupported | Critical | High |
| F-06 | Strain-controlled reversal | 3 | Partially Supported | Major | High |
| F-07 | New degree of freedom | 3 | Unsupported | Critical | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hayashi et al. 2014 | full text | confirmed |
| C-002 | Aoki et al. 2023 | full text | confirmed |
| C-003 | Jadaun et al. 2020 | full text | confirmed |
| C-004 | Ouardi et al. 2013 | abstract | confirmed |
| C-005 | Xu et al. 2024 | abstract | confirmed |
| C-006 | Shahi et al. 2022 | abstract | confirmed |
| C-007 | Yang et al. 2024 | abstract | confirmed |
| C-008 | Yu et al. 2019 | abstract | confirmed |
| C-010 | Leiva et al. 2021 | abstract | confirmed |
| C-011 | Qin et al. 2024 | abstract | corrected |
| C-012 | Kubota et al. 2022 | full text | confirmed |
| C-013 | Liu et al. 2020 | abstract | corrected |
| C-014 | Erratum to Ouardi et al. 2019 | metadata | unverified |
| C-015 | Correction to ref. [24] 2025 | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary items S1-S7 were not supplied and not found on arXiv; no published version was found.
- [33], [26]-[28], [11], [31], [22] were read as abstracts only, as was FePt ref. [7] [C-013]; the other background references were checked for their records only.
- Citation verification is partial only because two publisher notices (an erratum to [26], a correction to [24]) were seen as records and not opened [C-014], [C-015]; no finding rests on them.
- [23], [37], [38] and [32] were read as arXiv versions, not the published ones.
- Plot values were read by eye from the embedded figures; uncertainties are as stated in the extraction.
- The fit of Eq. (4) and the SHC interpolation are this review's own calculations.
- No raw data are available.
