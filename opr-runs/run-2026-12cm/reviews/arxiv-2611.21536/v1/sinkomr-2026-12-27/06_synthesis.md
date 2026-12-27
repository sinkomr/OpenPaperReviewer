# Review of "Failure of Mean-Field Critical Scaling and Two Distinct Dissipation Regimes in La2SmNi2O7−δ"

| | |
|---|---|
| Paper | arXiv:2611.21536v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper re-analyses magnetoresistance of one La2SmNi2O7−δ crystal at 21.2 GPa. Two observations hold: Ullah–Dorsey fluctuation scaling does not collapse the data, while adding two small field exponents does; and at 1–7 T the resistivity has two temperature ranges with different activation slopes, the lower one close to an Arrhenius law. The explanations built on them are not established. Nothing measured or calculated selects a composite multiorbital order parameter or an orbital-dependent vortex-core crossover over ordinary causes, and weak field exponents below 0.5 do not show that the upper regime is not vortex motion. The single most important reason is that the alternatives (low fields far below Hc2, inhomogeneity, analysis choices) are not tested.

**In plain language.** The authors measured how this material loses its electrical resistance as it is cooled in a magnetic field. The data do behave differently from a standard textbook formula, and there are two visible stages in the way resistance falls. The paper then says this is because two kinds of electrons play different roles. That may be true, but these measurements do not show it.

## 2. What the paper establishes

- The transition onset near 92.5 K and the mean-field temperature criterion (A-02, A-04).
- Two dissipation ranges at 1–7 T (A-06), with a flat upper activation plateau of about 1030 to 670 K.
- Arrhenius lines describe the lower-temperature range over about two decades in resistivity (D-02).
- Ullah–Dorsey 2D and 3D scaling do not collapse these data (B-02, B-03). This review checked that with Tc(H) refitted: the spread stays at 0.11–0.19 in rms ln Y, against 0.01–0.04 for the modified form.
- The modified scaling collapses the data, reproduced here from the plotted points (B-04), which amounts to Δσ depending mainly on T − Tc(H) (B-05).
- The excess conductivity trends and local exponents (B-01, D-07); the curvature of U0(H) on log–log axes (D-05).
- The cited theory says what it is cited for (C-01, D-09); two-regime precedents exist (D-03).
- Showing Uapp(T) and log-scale raw resistivity is good practice and made the checks here possible.

## 3. Main problems

### 3.1 Critical

#### I-1: The composite-order-parameter explanation is not tested (C-02, C-03)

The argument is: Ullah–Dorsey theory has one order parameter, the scaling fails, theory suggests two components. No two-component scaling prediction is made. The paper sketches a qualitative orbital mechanism and says "may", but derives nothing from it. A similar failure could follow from fields far below Hc2 (Ref. [15] extrapolates 82–292 T, read as arXiv v3), where the lowest-Landau-level variable need not apply, and from a field-independent spread of Tc. After the transition temperature is subtracted the curves nearly coincide (right panel below), which is what a field-independent broadening would give. What would resolve it: a calculated two-component scaling compared with these data and with an inhomogeneity model.

![Three panels of excess conductivity](figures/scaling.png)

*Left: 2D scaling with the Tc(H) recovered from the paper's plots; middle: with the best non-increasing Tc(H) found here; right: unscaled excess conductivity against T − Tc(H). Redrawn by this review from data points digitized from the vector graphics of Fig. 2 of Ye et al., arXiv:2611.21536v1, 1–7 T.*

#### I-2: "Not vortex dynamics" does not follow from the exponents (D-08)

α = 0.15–0.35 in the upper range is compared with 0.5 and 1. The lower range, accepted as flux flow, has α down to 0.05. The upper U0 values follow U0 = 1047 − 180 ln H K to within 2.3 %, a form the paper itself lists for layered vortex systems. A small α at low field is reported in an iron arsenide and attributed to collective, or mixed collective and plastic, pinning (Choi et al., read as arXiv). What would resolve it: a vortex model shown to fail, or a positive signature of another mechanism.

![U0 against ln H](figures/u0_lnH.png)

*U0 against H on a logarithmic field axis; a ln H law is a straight line. Redrawn by this review from values read off Fig. 4d of Ye et al., arXiv:2611.21536v1; 3 % bars are the reading uncertainty.*

#### I-3: The vortex-core scenario is qualitative (D-10)

It calculates no crossover line and predicts no observable. Vortex spacing is 49 nm at 1 T and 18 nm at 7 T; coherence lengths from Hc2 in Ref. [15] (1.1–2.0 nm, giving roughly 3–6 nm near 75 K) are much smaller, so overlap would need a dx2−y2 length several times longer at 1 T and about 1.5–3 times longer at 7 T. That estimate does not exclude the idea. Pinning crossovers, a second phase or weak links are not addressed.

### 3.2 Major

#### I-4: ln H is rejected on the wrong axes (D-06)

Downward curvature on log–log axes is what ln H dependence looks like there. The upper set is linear in ln H to within 2.3 %; the lower set is not (up to 6 % at 1–7 T), so the statement holds for the lower regime only.

#### I-5: Vortex-glass exponents are not constrained (E-01, E-02, E-04)

Between Tg and T* the resistivity is at most about 1–3×10⁻⁸ Ω·m, near the noise floor, and the plotted derivative scatters by 0.3–0.7 K on values of 1–2 K. Free refits give s from 1.7 to above 10. The dimensional crossover rests on these values and on reading 2.7, a lower limit for a 3D glass in the cited source, as a 2D–3D boundary.

## 4. Minor and cosmetic points

- The lower Uapp "plateau" is a broad maximum at 1 T (about 3100 K falling to 1600 K), as at the excepted 0.2 T; at 2–7 T it is roughly level in noisy data. TAFF fit windows are not stated (D-01, D-02).
- Tc(zero) = 82 K: ρ there is still about a fifth of ρn; the noise floor is reached near 70–72 K (A-03).
- Tc(H) used for scaling is not stated; the recovered values resemble a 90 % ρn criterion, which by itself enlarges the mismatch in Fig. 2 (B-02, Topic 2).
- Tc(H) moves only about 3 K from 0.2 to 7 T, not "considerably" (B-07); the "weaker suppression" holds relative to that Tc(H) (B-06).
- Broadening is attributed to fluctuations and flux motion without excluding inhomogeneity (A-07).
- The 3D/2D U0(H) forms are not general; Ref. [38] studies a layered cuprate (D-04).
- s = 2.7 is a 3D lower limit, not a boundary (E-03); Tg and T* lines are uncertain (E-05).
- Data publication in Ref. [15] (A-05), the 96 K value (A-01) and sample 2 (B-08) could not be checked.

## 6. References

[11], [30] and [42] support their use as theory. [26] supports the scaling method. [46] supports the s value only as a 3D lower limit; [38] is a layered material. [35] and [37] were read as abstracts. The open version of [15] does not contain the 21.2 GPa sweeps or 96 K. [45] does not mention 2.7 in its abstract.

## 7. Methods

Helium pressure medium and raw log-scale data are strengths. Gaps: an untested U(T) form; no contact, current or noise-floor details; unstated Tc(H), background, fit windows and optimisation; no uncertainties; one crystal shown.

## 8. What would settle the open questions

1. (Smallest set for the Critical issues) State Tc(H) and σn; compute the two-component prediction for Δσ(T,H) and compare with an inhomogeneity model.
2. (Smallest set) I–V curves at several currents and angles in the upper regime, to test for vortex motion and weak links.
3. (Smallest set) A quantitative core-overlap line T(H) with the length scales needed.
4. Fits with U = U0(1 − T/Tc)^q, stated windows, residuals.
5. I–V vortex-glass scaling.
6. The Supplemental Material, sample 2, and data files.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: two dissipative regimes | established |
| B-02: Ullah–Dorsey scaling fails | established |
| D-02: low-temperature regime is TAFF | established |
| C-02: failure due to composite order parameter | not established |
| D-08: upper regime not vortex dynamics | not established |
| D-10: orbital-dependent vortex cores | not established |
| C-03: significant role of composite order parameter | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 96 K in the Sm series | 1 | Cannot Evaluate | Cosmetic | Low |
| A-02 | Onset 92.5 K | 1 | Supported | none | Medium |
| A-03 | Zero resistance at 82 K | 1 | Contradicted | Minor | High |
| A-04 | Mean-field Tc 87.6 K | 1 | Supported | none | Medium |
| A-05 | Raw data published earlier | 1 | Cannot Evaluate | Minor | Low |
| A-06 | Two dissipative regimes | 2 | Supported | none | Medium |
| A-07 | Origin of broadening | 1 | Partially Supported | Minor | Medium |
| B-01 | Excess conductivity trends | 1 | Supported | none | High |
| B-02 | Ullah–Dorsey fails | 2 | Supported | none | Medium |
| B-03 | Where the deviation is largest | 1 | Supported | none | High |
| B-04 | Modified scaling collapses | 2 | Supported | none | High |
| B-05 | Field mainly shifts Tc | 2 | Supported | none | Medium |
| B-06 | Weaker suppression than theory | 2 | Partially Supported | Minor | Medium |
| B-07 | Field reduces Tc(H) considerably | 2 | Partially Supported | Minor | Medium |
| B-08 | Sample 2 agrees | 2 | Cannot Evaluate | Minor | High |
| C-01 | Two-orbital theory | 2 | Supported | none | High |
| C-02 | Composite order parameter explains failure | 3 | Unsupported | Critical | Medium |
| C-03 | Composite order parameter matters | 3 | Unsupported | Critical | Medium |
| D-01 | Two Uapp plateaus | 2 | Partially Supported | Minor | Medium |
| D-02 | Low-T regime is TAFF | 1 | Supported | none | Medium |
| D-03 | Two TAFF regimes elsewhere | 1 | Supported | none | Medium |
| D-04 | Expected U0(H) forms | 1 | Partially Supported | Minor | Medium |
| D-05 | U0 is not a single power law | 2 | Supported | none | Medium |
| D-06 | U0 is not ln H | 2 | Partially Supported | Major | Medium |
| D-07 | Local exponents | 1 | Supported | none | Medium |
| D-08 | High-T regime not vortex dynamics | 3 | Unsupported | Critical | Medium |
| D-09 | Theory: core sizes | 2 | Supported | none | High |
| D-10 | Core-size scenario for crossover | 3 | Unsupported | Critical | Medium |
| E-01 | Linear vortex-glass window | 1 | Unsupported | Major | Medium |
| E-02 | Exponent s values | 2 | Unsupported | Major | Medium |
| E-03 | s = 2.7 as 2D–3D boundary | 1 | Partially Supported | Minor | Medium |
| E-04 | Dimensional crossover with field | 2 | Unsupported | Major | Medium |
| E-05 | Vortex phase diagram | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | U. Welp et al., High-field scaling behavior of thermodynamic and transport quantities of YBa2Cu3O7−δ near the superconducting transition, Phys. Rev. Lett. 67, 3180 (1991) | abstract | confirmed |
| C-002 | W. J. Choi, Y. I. Seo, D. Ahmad, Y. S. Kwon, Thermal activation energy of 3D vortex matter in NaFe1−xCoxAs single crystals, Sci. Rep. 7, 10900 (2017) | full_text | confirmed |
| C-003 | Y.-F. Yang, G.-M. Zhang, F.-C. Zhang, Interlayer valence bonds and two-component theory for high-Tc superconductivity of La3Ni2O7 under pressure, Phys. Rev. B 108, L201108 (2023) | full_text | confirmed |
| C-004 | Y.-Y. Zheng, W. Wú, s±-wave superconductivity in the bilayer two-orbital Hubbard model, Phys. Rev. B 111, 035108 (2025) | full_text | confirmed |
| C-005 | J. Huang, Z. D. Wang, T. Zhou, Impurity and vortex states in the bilayer high-temperature superconductor La3Ni2O7, Phys. Rev. B 108, 174501 (2023) | full_text | confirmed |
| C-006 | X. G. Qiu et al., Two different thermally activated flux-flow regimes in oxygen-deficient YBa2Cu3O7−x thin films, Phys. Rev. B 52, 559 (1995) | abstract | confirmed |
| C-007 | X. Xing et al., Vortex phase diagram in 12442-type RbCa2Fe4As4F2 single crystal revealed by magneto-transport and magnetization measurements, Supercond. Sci. Technol. 33, 114005 (2020) | abstract | confirmed |
| C-008 | J. T. Kucera et al., Magnetic-field and temperature dependence of the thermally activated dissipation in thin films of Bi2Sr2CaCu2O8+δ, Phys. Rev. B 46, 11004 (1992) | abstract | confirmed |
| C-009 | F. Li et al., Bulk superconductivity up to 96 K in pressurized nickelate single crystals, Nature 649, 871 (2026) | full_text | confirmed |
| C-010 | F. Li et al., Bulk superconductivity up to 96 K in pressurized nickelate single crystals, Nature 649, 871 (2026), publisher record only | metadata | unverified |
| C-012 | D. S. Fisher, M. P. A. Fisher, D. A. Huse, Thermal fluctuations, quenched disorder, phase transitions, and transport in type-II superconductors, Phys. Rev. B 43, 130 (1991) | abstract | confirmed |
| C-013 | R. H. Koch et al., Experimental evidence for vortex-glass superconductivity in Y-Ba-Cu-O, Phys. Rev. Lett. 63, 1511 (1989) | abstract | confirmed |
| C-014 | D. Venkateshwarlu et al., TAFF and vortex glass state in a niobium oxy-nitride Nb(N0.98O0.02), Supercond. Sci. Technol. 28, 055009 (2015) | abstract | confirmed |

## Appendix C: Limits of this review

- Supplemental Material (sample 2) not supplied.
- The published Nature version of Ref. [15] could not be opened (HTTP 503); its open arXiv v3 differs.
- Refs. [26], [35], [37], [38], [45], [19], [43] read as abstracts. One open copy of Ref. [34] was on a host the network policy blocks; it is not used.
- The paper gives no data files. Numbers from the figures were digitized from the PDF's vector graphics or read from rendered panels, with the uncertainties quoted in the claim blocks; the refits are this review's and depend on the fit range and the Δσ threshold.
- Scope: by the paper's statement, the measurements were published earlier; this review treats it as an experimental re-analysis.
