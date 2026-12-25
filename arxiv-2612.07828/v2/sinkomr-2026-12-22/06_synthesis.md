# Review of "Observation of the In-plane Anomalous Nernst Effect"

| | |
|---|---|
| Paper | arXiv:2612.07828v2 |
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

The paper claims that an anomalous Nernst effect with magnetization, temperature gradient and voltage all in one plane is symmetry-allowed on suitable planes, and reports it in an LCMO trilayer and in an hcp cobalt crystal. The symmetry analysis holds (A-01, A-02). The LCMO observation holds (B-09). The cobalt observation is not established (C-05): the crystal's c axis is tilted 62° from the surface normal, so magnetocrystalline anisotropy lifts the magnetization a few degrees out of the plane when the field is along x, and the ordinary out-of-plane Nernst effect of that component gives a term comparable to the reported signal, which the paper's controls do not remove. This is the single most important finding. It rests on this review's model calculation with published bulk anisotropy constants, not on a measurement of this sample, and a measurement of the out-of-plane magnetization would decide it. The closing claim of broad accessibility is therefore supported by one platform only (D-01).

**In plain language.** A magnet heated along its surface is normally expected to give a sideways voltage from this effect only if it is magnetized out of the surface. The authors show from symmetry that some surfaces should allow it with the magnetization lying flat, and the data for a thin oxide film agree. In the cobalt crystal the magnetization is very likely not quite flat during the measurement, so much or all of that result could be the ordinary effect. The general symmetry argument is unaffected.

## 2. What the paper establishes

- The symmetry conditions for the rank-two (dipolar) in-plane Nernst response in noncubic ferromagnets, and the existence of antisymmetric and octupole channels (A-01, A-02, A-05, A-06).
- In the LCMO trilayer, a hysteretic transverse signal that is odd in an in-plane field, follows the magnetization, is linear in the temperature gradient and is dominated by a first angular harmonic (B-02, B-06, B-07, B-09). Removing field-even pickup by the remanent-state difference, and separating harmonics in a rotating field, are done well. A planar Nernst origin is excluded, and heat leakage cannot be the main source (B-05).
- In cobalt, a clear field-linear odd term for in-plane field, interpreted as an in-plane ordinary Nernst effect (C-08), and a null for field along y (C-07).
- The flip and tilt experiments do exclude, respectively, mounting heat leakage and small accidental misalignment as the main source in cobalt.

## 3. Main problems

### 3.1 Critical

#### I-1: The cobalt signal is not separated from the ordinary effect of a canted magnetization (C-05, C-06, C-11)

The reported value is the zero-field intercept of the high-field part of the odd signal, assuming the magnetization lies in the plane (SI II). In sample S2 the c axis lies in the x-z plane, 62° from z, leaning toward +x in Fig. 4d. For field along x, uniaxial anisotropy tilts M toward c, producing M_z that is odd in field and falls roughly as 1/H. A single-domain calculation for a thin plate with bulk anisotropy constants (0.41 and 0.14 MJ/m³ [C-013]) and the paper's own out-of-plane ANE (0.266 µV/K) gives an intercept of 0.016 µV/K, with the measured sign, when fitted above 3 T; the measured value is 0.016 to 0.017. It is 0.016 to 0.024 across plate shapes and 0.009 to 0.013 with halved constants. The same term vanishes for S1 and for field along y, varies as cos θ and reverses on flipping the crystal.

The paper's evidence limits how much can be claimed against it, and was weighed:

- The inset of Fig. 4f shows M along x saturated. It measures M_x, which a 3° tilt changes by 0.1%.
- The ±2° tilts (Fig. S4a) move the intercept by −25% and +9%, in the direction the model predicts. Taking their average size as a calibration of how strongly the intercept responds to M_z, canting accounts for about two thirds of it rather than all; either tilt alone gives from one third to all.
- Above 3 T a straight line plus a constant fits the data at least as well as line plus canting. Between 1 and 3 T canting reproduces the curvature that the paper's model does not.
- The intercept changes sign below 250 K and reaches −0.045 µV/K (Fig. S6b). Canting alone would need a large negative out-of-plane ANE there, which the paper does not report either way. This is the best argument for a further contribution.

A second term is also untreated: in a tilted uniaxial crystal, heat flowing along x produces a temperature gradient along z if the thermal conductivity is anisotropic, and the ordinary ANE of M_x then appears along y. A ratio ∇T_z/∇T_x of about 0.06 would equal the signal. Unlike the mounting heat leakage considered in SI IV, this reverses on flipping. Its size and sign were not established here, so it may add to or offset the canting term.

The finding is therefore not that the cobalt signal is shown to be ordinary, but that its in-plane part is not determined. What would resolve it: M_z(H) measured for S2 with field along x (torque or vector magnetometry), the out-of-plane temperature gradient measured or bounded, and the ordinary ANE of both subtracted.

### 3.2 Major

#### I-2: The cobalt null sample does not reach the sensitivity of the claim (C-04)

The S1 in-plane traces are shown raw, with field-even parts up to 0.1 µV/K, while the S2 trace is antisymmetrized. Antisymmetrizing the S1 points from the figure gives high-field intercepts of about −0.017 µV/K (field along x) and −0.010 µV/K (along y), as large as the S2 result. S1 lacks the low-field cusp of S2 (at 1 T the odd part is −0.004 µV/K against +0.016) and its intercept has the other sign, so the two do differ; but the statement that no odd signal is seen holds only above about 0.02 µV/K.

#### I-3: The LCMO angular data do not single out a symmetric dipole (B-11)

A 360° period is also given by the antisymmetric (toroidal) tensor part; the cited study of this trilayer family reports a monoclinic layer [C-002], which by the paper's own criterion allows that part in this geometry. The caption says only that the period is consistent with a dipolar-anisotropy origin, and p. 5 that the experiments concern the symmetric part, but nothing measured separates the two. The observation of the in-plane effect is not affected.

#### I-4: Breadth of the closing claim (D-01)

"Broadly accessible" and control by sample geometry alone go beyond the evidence: one platform is secure, cubic ferromagnets are excluded from the dipolar effect for every plane (p. 5), and the signals are small. What is established is a symmetry-allowed configuration, observed in one material here and reported independently in SrRuO3 [C-001].

## 4. Minor and cosmetic points

- A-03: the conditions depend on point group and plane together, as the conclusion itself says.
- B-08: Fig. 2d is called well described by a sinusoid, but a third harmonic of 1.4 nV/K, about 20% of the first, cuts the rms residual from 1.0 to 0.36 nV/K against error bars of about 0.7. Magnetization lagging the field would produce this; the period stands.
- A-04: the sources read for the mechanisms behind the anisotropy report no anisotropy; [31] was not read.
- B-01: the sample is a CaRuO3/LCMO/CaRuO3 trilayer; its symmetry, thicknesses and twinning are not given; [34] does not speak to symmetry breaking or crystal cuts [C-006].
- B-03: no uncertainty on 4.5 nV/K; S_xy = −V_y/ΔT_x as printed lacks the width/length factor.
- B-04, B-10: no numerical bound on canted M_z in LCMO; matching coercive fields show magnetic origin only.
- B-14: consistency with the Mott relation is asserted without analysis.
- C-01: one θ-2θ scan shows orientation, not crystal quality.
- C-09: the estimate uses computed coefficients [C-003], is three times the measurement and compares no sign.
- C-10: 0° and 360° differ by more than the error bars; 90° is nonzero where symmetry forbids.
- C-12: the flip test excludes heat leakage set by the mounting, not other terms that reverse.
- D-02: the introduction's "has not been observed" is overtaken by the paper's own note [C-001].
- D-04: the SrRuO3 report does not test the dipolar analysis.
- The direction in which the c axis leans relative to x is shown only in the schematic of Fig. 4d; it should be stated.

## 6. References

[49] (Yoneda) and [S5] (Weischenberg) support their use; [48] supports the symmetry statements. [40] (Dai) supports a negligible out-of-plane moment at 10 K, and also attributes the film's symmetry breaking to the CaRuO3 layers. [18], [29], [30] and [32] support in part. [34] does not support the sentence on symmetry breaking and cutting planes. [31] and [47] could not be read.

## 7. Methods

Symmetry analysis: sound. LCMO parity and harmonic separation: sound, without a quantitative canting bound. Thermopower geometry and uncertainty: not documented. Cobalt high-field extraction: has no term for anisotropy-driven canting or for a temperature gradient along z from anisotropic thermal conductivity. Signal and null are processed differently. No data or code statement.

## 8. What would settle the open questions

1. **(Resolves the Critical finding.)** M_z(H) of S2 for field along x and the out-of-plane temperature gradient (or the thermal-conductivity anisotropy), and the intercept after subtracting their ordinary ANE.
2. A cobalt crystal or field direction for which IPANE is allowed but anisotropy canting vanishes, or data to much higher field fitted with an explicit 1/H term.
3. S1 antisymmetrized on an expanded scale with repeats.
4. Fig. 2d with residuals, M(θ) at the same field and temperature, and scans with the gradient along the other axis.
5. The LCMO film's out-of-plane ANE coefficient and a bound on remanent M_z.
6. Dimensions, formula, uncertainties and data deposit.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: symmetry breaking lifts the orthogonality constraint | established |
| B-09: in-plane ANE observed in LCMO | established |
| C-05: in-plane ANE present in cobalt | not established |
| D-01: broadly accessible new configuration | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Symmetry breaking lifts the orthogonality constraint | 2 | Supported | none | High |
| A-02 | Two geometric conditions | 1 | Supported | none | High |
| A-03 | Geometry rather than point group | 2 | Partially Supported | Minor | High |
| A-04 | Mechanisms behind the dipolar anisotropy | 1 | Partially Supported | Minor | Medium |
| A-05 | Toroidal channel | 1 | Supported | none | High |
| A-06 | Octupole in cubic crystals | 1 | Supported | none | High |
| B-01 | Where the symmetry breaking comes from | 2 | Partially Supported | Minor | Medium |
| B-02 | H-odd loop tracking M | 1 | Supported | none | High |
| B-03 | 4.5 nV/K at 95 K | 2 | Partially Supported | Minor | High |
| B-04 | No remanent Mz | 2 | Partially Supported | Minor | Medium |
| B-05 | Out-of-plane gradient negligible | 2 | Supported | none | Medium |
| B-06 | Ey against gradient | 1 | Supported | none | High |
| B-07 | 360° periodicity | 2 | Supported | none | High |
| B-08 | "Well described by a sinusoid" | 2 | Partially Supported | Minor | High |
| B-09 | IPANE observed in LCMO | 2 | Supported | none | Medium |
| B-10 | Coercive fields | 2 | Partially Supported | Minor | High |
| B-11 | Dipolar-anisotropy origin | 2 | Partially Supported | Major | Medium |
| B-12 | Second harmonic twice the first | 1 | Supported | none | High |
| B-13 | Maximum and low-temperature decrease | 1 | Supported | none | High |
| B-14 | Consistency with Mott relation | 2 | Unsupported | Minor | Medium |
| C-01 | Crystal quality from XRD | 1 | Partially Supported | Minor | High |
| C-02 | S2 orientation by XRD | 1 | Supported | none | Medium |
| C-03 | Order of magnitude below the out-of-plane ANE | 1 | Supported | none | High |
| C-04 | S1 shows no in-plane odd signal | 2 | Partially Supported | Major | High |
| C-05 | IPANE present in cobalt | 2 | Unsupported | Critical | Medium |
| C-06 | Value 0.017 µV/K | 2 | Partially Supported | Major | High |
| C-07 | Null for H along y in S2 | 1 | Supported | none | Medium |
| C-08 | In-plane ordinary Nernst effect | 2 | Supported | none | High |
| C-09 | Agreement with the anisotropy estimate | 2 | Partially Supported | Minor | High |
| C-10 | Angular dependence in S2 | 2 | Partially Supported | Minor | High |
| C-11 | Tilt control | 2 | Unsupported | Major | Medium |
| C-12 | Flip control | 2 | Partially Supported | Minor | High |
| C-13 | Temperature dependence in S2 | 2 | Supported | none | Medium |
| D-01 | Broadly accessible phenomenon | 2 | Partially Supported | Major | Medium |
| D-02 | Not observed before | 2 | Partially Supported | Minor | High |
| D-03 | Geometry for devices | 1 | Supported | none | Medium |
| D-04 | SrRuO3 corroborates the analysis | 2 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | T. Yoneda, S. Nishihaya, M. Kriener, H. Kaminakamura, M.-C. Jiang, N. Tezuka, Y. Murakami, R. Arita, H. Ishizuka, M. Uchida, Observation of in-plane anomalous Nernst effect, arXiv:2608.14060 (2026) | full_text | confirmed |
| C-002 | K. Dai et al., Symmetry-engineered and electrically tunable in-plane anomalous Hall effect in oxide heterostructures, arXiv:2601.05462 (2026) | full_text | confirmed |
| C-003 | J. Weischenberg, F. Freimuth, S. Blügel, Y. Mokrousov, Scattering-independent anomalous Nernst effect in ferromagnets, Phys. Rev. B 87, 060406(R) (2013) | full_text | confirmed |
| C-004 | Z. Liu, M. Wei, W. Peng, D. Hou, Y. Gao, Q. Niu, Multipolar anisotropy in anomalous Hall effect from spin-group symmetry breaking, Phys. Rev. X 15, 031006 (2025) | full_text | confirmed |
| C-005 | T. Kurumaji, Symmetry-based requirement for the measurement of electrical and thermal Hall conductivity under an in-plane magnetic field, Phys. Rev. Research 5, 023138 (2023) | abstract | confirmed |
| C-006 | P. F. Chen et al., High-TC ferromagnetic order in CaRuO3/La2/3Ca1/3MnO3 superlattices, Appl. Phys. Lett. 103, 262402 (2013) | abstract | confirmed |
| C-007 | A. Ghosh, R. Das, R. Mahendiran, Skew scattering dominated anomalous Nernst effect in La1-xNaxMnO3, J. Appl. Phys. 125, 153902 (2019) | abstract | confirmed |
| C-008 | A. Chanda et al., Emergence of asymmetric skew-scattering dominated anomalous Nernst effect in the spin gapless semiconductors Co1+xFe1−xCrGa, Phys. Rev. B 106, 134416 (2022) | abstract | confirmed |
| C-009 | A. Ray et al., Influence of extrinsic skew scattering on the enhancement of the anomalous Nernst coefficient in CoFe thin films by Cu-Ir addition, Phys. Rev. B 113, 184444 (2026) | metadata | unverified |
| C-010 | R. Wang, Y. Liu, R. Xiong, X. Chen, Q. Liu, Spin-orbit magnetism in altermagnets, arXiv:2607.06730 (2026) | full_text | confirmed |
| C-011 | T. Kikkawa et al., Separation of longitudinal spin Seebeck effect from anomalous Nernst effect: Determination of origin of transverse thermoelectric voltage in metal/insulator junctions, Phys. Rev. B 88, 214403 (2013) | abstract | confirmed |
| C-012 | W. Szmaja, Studies of the surface domain structure of cobalt monocrystals by the SEM type-I magnetic contrast and Bitter colloid method, J. Magn. Magn. Mater. 219, 281 (2000) | metadata | unverified |
| C-013 | K. Ait Atmane et al., High temperature structural and magnetic properties of cobalt nanorods, J. Solid State Chem. 197, 297 (2013), arXiv:1208.4403 | full_text | confirmed |

## Appendix C: Limits of this review

- No raw data: values were read from the figures' vector graphics, with calibration from axis ticks.
- The canting calculation assumes a single domain and a plate shape. The anisotropy constants are bulk values as quoted by a secondary source [C-013], not the original measurement or this crystal.
- The thermal-conductivity anisotropy of cobalt was not checked, so the ∇T_z term is raised as a possibility of unknown size.
- [31] and [47] were not read; [34], [18], [29], [30] were read as abstracts; supplements of [40] and [49] were not read.
- Several other background references were not opened and nothing here rests on them.
- The published journal version was not read.
