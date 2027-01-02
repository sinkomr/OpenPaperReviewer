# Review of "Chiral anomaly related planar Hall transport beyond the negative magnetoresistance paradigm in Dirac semimetal PdTe"

| | |
|---|---|
| Paper | arXiv:2609.08675v2 |
| Notices on the paper | none found on the arXiv abstract page (2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetoresistance (MR), planar Hall effect (PHE) and anisotropic MR in single-crystal PdTe, and argues that the chiral anomaly dominates the PHE although the longitudinal MR is positive. The raw phenomena are shown clearly: MR that turns from quadratic to nearly linear, positive for field along and across the current, and an even-in-field transverse signal with a sin-cos angle dependence. The central attribution is not established. The paper's own AMR data show the resistivity across the field rising strongly with field, as ordinary orbital MR does, and that anisotropy by itself produces a PHE. Two quantitative inconsistencies also need resolving: the PHE and AMR amplitudes differ by a factor of three, and the Hall-fit densities and mobilities imply a resistivity about 80 times below the measured one.

**In plain language.** The authors measured how a metal's electrical resistance changes in a magnetic field. They say part of what they see comes from an exotic quantum effect. The measurements do not distinguish that effect from the ordinary bending of electron paths by a magnet, and some of the numbers do not agree with each other.

## 2. What the paper establishes

- A superconducting transition near 4.6 K and RRR about 34 (A-02, A-03), and nonlinear Hall resistivity showing more than one carrier type (A-04).
- A quadratic-to-near-linear MR crossover for both field directions (B-03), with transverse MR of 112% at 5 K and 14 T (B-01) and a quadratic low-field part (C-02).
- Positive longitudinal MR at all temperatures shown (C-01), and a high-field slope that tracks the fitted mobility with temperature (B-11).
- That 14 T is below the quantum limit of the reported Fermi pockets, so Abrikosov's mechanism does not apply (B-07).
- A pronounced field-even PHE with 180 degree period (F-02, D-01), falling on warming (D-06), and an AMR in which both resistivities rise with field (D-08).
- In the two-node model, a sign change of longitudinal MR with intervalley scattering and a change of the parametric plot with orbital moment (C-03, E-07).

The field-reversal averaging used to remove the ordinary Hall signal, and the derivative analysis of the transverse MR, are sound.

## 3. Main problems

### 3.1 Critical

#### I-1: Chiral-anomaly origin of the PHE is not separated from orbital MR (E-04, E-03, E-05)

The headline statement that the anomaly dominates the PHE rests on the angular shape, the field dependence, a shock-wave parametric plot and a model. Any conductor whose resistivity differs for field along and across the current gives the same angular shape. Fig. 5b shows that difference arising mainly from the perpendicular resistivity rising with field, which the text itself reads as orbital MR. Anomaly theory as cited expects the perpendicular value to stay constant, the parallel one to fall and the amplitude to saturate at high enough field [C-010]. A lop-sided parametric plot is reported for an orbital-MR PHE [C-011, C-012]. The model's behaviour under changed intervalley scattering (E-03) and changed orbital moment (E-05) shows what the model can do, not what produces the data; it leaves out the Lorentz force, the usual source of orbital MR. A paper on PdTe2 does argue for an anomaly reading of a similar pattern [C-013]. The authors could answer that an anomaly part rides on an orbital background, that the model allows positive longitudinal MR, and that the amplitude follows an anomaly crossover form (I-4); these show compatibility, not that the anomaly is present or dominant. No narrower form of "dominant" is supported; an anomaly contribution is neither shown nor excluded. Resolution: a measurement in which the two mechanisms respond differently, with an orbital-only multiband calculation for PdTe.

### 3.2 Major

#### I-2: PHE and AMR amplitudes disagree by a factor of three (D-04)

At 2 K, rho_perp minus rho_par from Fig. 5b is 0.08, 0.52 and 1.14 µΩcm at 2, 8 and 14 T; the PHE amplitude in Fig. 4b is 0.027, 0.17 and 0.38 µΩcm. For a plane in which the crystal is isotropic these are the same quantity [C-009]. Fig. 5 also has 2.4 to 2.5 µΩcm at 2 T, below the zero-field residual value of about 3.9 µΩcm in Fig. 1a, despite positive MR. Different devices, geometric factors or an anisotropic rotation plane could explain this; the paper states none of them. Resolution: PHE, AMR and zero-field resistivity from one described device.

#### I-3: Hall-fit parameters are incompatible with the measured resistivity (A-05)

The quoted n and mobilities give rho = 0.059 µΩcm at 5 K against about 4.6 µΩcm in Fig. 1a, and 0.64 against about 40 µΩcm at 75 K. They reproduce the Hall curve, but also predict only 5% MR at 8.5 T. Of the cited reports, one gives a comparable hole density for a Pd-rich crystal; neither gives the electron density or mobilities [C-002, C-003] (A-06, minor). Resolution: a joint fit of both conductivity components.

#### I-4: The linear high-field PHE does not identify the chiral anomaly (E-02)

Burkov's amplitude is quadratic at weak field, nearly linear over an intermediate range and saturates at strong field [C-010]. The Fig. 4b points from 4 to 14 T can be fitted with it, and a related work reads a linear amplitude this way [C-013]. So the data are compatible with an anomaly crossover, but the paper does not make this fit, saturation is not observed, and orbital anisotropy is not excluded. Resolution: higher fields or an independent length scale, with the orbital part separated.

#### I-5: The mobility-fluctuation origin of the linear MR is suggested, not shown (B-08, B-09, B-10)

Fig. 2e is linear with an intercept of about 1.0 ± 0.4 T in Bc, not proportional: Bc times mobility changes by a factor of about two. The data remain compatible with a mobility-controlled classical mechanism [C-005], but multiband and orbital explanations are not tested, and the weak-disorder assignment does not follow (B-10, minor). Resolution: crystals with different disorder and independently constrained mobilities.

#### I-6: The model is not compared with the data quantitatively (C-05, E-06)

The model curves span 0 to 1 T in small or normalised units with unstated parameters; the data span 2 to 14 T. At 1 T the measured longitudinal MR is about 1.6%, the model's at most a few tenths of a percent and of the positive sign only about 0.06%. The generic shapes are reproduced. Resolution: curves in physical units with PdTe parameters.

#### I-7: No evidence for the required intervalley scattering (C-04)

Positive MR in the model needs intervalley scattering comparable to or stronger than intravalley. No estimate is made for the crystal. Resolution: an estimate of the ratio, or a disorder series.

#### I-8: "Not obligatory" signature is a theoretical point, not demonstrated here (F-01)

Earlier theory already finds that the anomaly contribution's longitudinal sign can change [C-007]. Using PdTe as an example requires an independently identified anomaly contribution, which I-1 shows is missing. Resolution: as I-1.

## 4. Minor and cosmetic points

- B-02: text gives 75% longitudinal MR; Fig. 3 reads about 81%.
- B-05: the quantum-limit formula with the stated density gives 2.94 kT, not 2.49 kT.
- B-06: no oscillations in MR does not show absent Landau quantization; magnetization studies see them [C-001, C-004].
- B-04: the Kohler plot is in unavailable supporting information.
- A-07: density trends of 2 to 7% lack uncertainties.
- C-07, C-08: "validating the model" and "best describes" are not tested.
- D-02: offsets up to 0.70 µΩcm in Fig. 4c are unexplained. D-07: the 200 K trace peaks near 153 degrees, which Eq. (1) cannot give.
- D-05: the quadratic fit misses the lowest points, a nonzero amplitude is plotted at 0 T, and "≤ 8T" is printed for both regimes.
- E-08: Fig. 7b's normalisation does not match its axis label.
- C-09 (cosmetic): the angle factor below Eq. (7) should contain sin phi in its second term.
- D-03 (cosmetic): Delta rho_xy should be rho_perp minus rho_par.
- Reference list: [14]=[60], [32]=[98], [37]=[69], [80]=[91]; the record for [64] lists the authors in a different order from the one cited [C-014].

## 6. References

Supporting their use: [69] for the Dirac-point energy, [42] for growth, [25], [32], [35], [77] and [49] for the points they are cited for, [40] for a multiband Fermi surface. [57] supports in part. [31] supports in part: a near-linear intermediate range, not a lasting linear law. [46] contradicts the stated agreement of carrier parameters and [45] supports only the hole density.

## 7. Methods

Sound: field-reversal averaging, derivative analysis, clean angle sweeps at 2 K, a fully written-out formalism. Gaps: samples and geometry unidentified; Hall fit unconstrained by rho; offsets and fit terms unstated; no test separating anomaly from orbital effects; no model parameters, data or code.

## 8. What would settle the open questions

1. PHE, AMR and zero-field rho from one device with stated orientation and geometry (smallest set, with item 2, for the Critical finding).
2. A test separating anomaly from orbital MR (Fermi level or disorder series), and an orbital-only multiband calculation.
3. A joint two-band or multiband fit of rho_xx and rho_xy.
4. Bc against constrained mobility over several crystals.
5. Model curves in µΩcm over 0 to 14 T with parameters and code.
6. Deposited data and the supporting information.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: Quadratic-to-linear crossover | established |
| B-08: Crossover field versus inverse mobility | established in part |
| B-09: Parish-Littlewood origin | established in part |
| C-01: Positive longitudinal MR | established |
| C-05: Framework accounts for positive LMR | established in part |
| E-04: Chiral anomaly dominates the PHE | not established |
| E-06: Formalism captures the PHE | established in part |
| F-01: Negative LMR not obligatory | established in part |
| F-02: Pronounced planar Hall effect | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Composition and phase purity | 1 | Supported | none | Medium |
| A-02 | RRR | 1 | Supported | none | High |
| A-03 | Superconducting onset | 1 | Supported | none | High |
| A-04 | Multiple carriers | 1 | Supported | none | Medium |
| A-05 | Two-band densities and mobilities | 2 | Contradicted | Major | High |
| A-06 | Agreement with previous reports | 1 | Partially Supported | Minor | Medium |
| A-07 | Temperature trends of n and mu | 1 | Partially Supported | Minor | Medium |
| B-01 | Transverse MR value | 1 | Supported | none | High |
| B-02 | Longitudinal MR value | 1 | Contradicted | Minor | High |
| B-03 | Quadratic-to-linear crossover | 1 | Supported | none | High |
| B-04 | Kohler violation | 1 | Cannot Evaluate | Minor | High |
| B-05 | Quantum-limit field | 1 | Contradicted | Minor | High |
| B-06 | Absence of Landau quantization | 1 | Partially Supported | Minor | High |
| B-07 | Abrikosov mechanism excluded | 1 | Supported | none | Medium |
| B-08 | Crossover field versus inverse mobility | 2 | Partially Supported | Major | High |
| B-09 | Parish-Littlewood origin | 2 | Partially Supported | Major | Medium |
| B-10 | Weak-disorder regime | 2 | Unsupported | Minor | Medium |
| B-11 | Slope tracks mobility | 1 | Supported | none | High |
| C-01 | Positive longitudinal MR | 2 | Supported | none | Medium |
| C-02 | Quadratic at low field | 1 | Supported | none | High |
| C-03 | Sign change in the model | 2 | Supported | none | Medium |
| C-04 | Disorder gives enough intervalley scattering | 2 | Unsupported | Major | High |
| C-05 | Framework accounts for positive LMR | 3 | Partially Supported | Major | High |
| C-06 | Dirac point energy | 1 | Supported | none | High |
| C-07 | Large Berry curvature validates model | 2 | Unsupported | Minor | Medium |
| C-08 | Model best describes PdTe | 2 | Unsupported | Minor | High |
| C-09 | Angle factor in the model | 1 | Contradicted | Cosmetic | High |
| D-01 | PHE angular period | 1 | Supported | none | High |
| D-02 | Spurious contributions handled | 1 | Partially Supported | Minor | High |
| D-03 | Definition of the PHE amplitude | 1 | Contradicted | Cosmetic | High |
| D-04 | PHE amplitude equals anisotropy | 2 | Contradicted | Major | High |
| D-05 | Two field regimes of the amplitude | 1 | Partially Supported | Minor | High |
| D-06 | Amplitude falls with temperature | 1 | Supported | none | High |
| D-07 | Temperature data fitted by Eq. (1) | 1 | Contradicted | Minor | High |
| D-08 | rho_perp and rho_par both rise | 1 | Supported | none | High |
| E-01 | Magnetic scattering unlikely | 1 | Supported | none | Medium |
| E-02 | High-field linear PHE from chiral anomaly | 2 | Unsupported | Major | Medium |
| E-03 | Decrease with intervalley scattering implies anomaly | 3 | Unsupported | Major | High |
| E-04 | Chiral anomaly dominates the PHE | 3 | Unsupported | Critical | High |
| E-05 | Shock wave can be associated with anomaly | 3 | Unsupported | Major | High |
| E-06 | Formalism captures the PHE | 3 | Partially Supported | Major | High |
| E-07 | Concentric circles without OMM | 2 | Supported | none | Medium |
| E-08 | Model reproduces cos-squared AMR | 2 | Partially Supported | Minor | Medium |
| F-01 | Negative LMR not obligatory | 2 | Partially Supported | Major | Medium |
| F-02 | Pronounced planar Hall effect | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. Vashist et al., Multigap superconductivity with non-trivial topology in a Dirac semimetal PdTe, arXiv (2024) | full_text | confirmed |
| C-002 | X. Kong et al., Pressure-tuned superconductivity in the Dirac semimetal PdTe, Physical Review B 109, 104506 (2024) | full_text | confirmed |
| C-003 | D. Duong et al., Effect of non-stoichiometry and pressure on superconductivity in topological semimetal PdTe, Superconductor Science and Technology 39, 015007 (2026) | full_text | corrected |
| C-004 | R. Chapai et al., Evidence for unconventional superconductivity and nontrivial topology in PdTe, Scientific Reports 13, 6824 (2023) | full_text | confirmed |
| C-005 | M. M. Parish and P. B. Littlewood, Classical magnetotransport of inhomogeneous conductors, Physical Review B 72, 094417 (2005) | full_text | confirmed |
| C-007 | G. Sharma, S. Nandy, S. Tewari, Sign of longitudinal magnetoconductivity and the planar Hall effect in Weyl semimetals, Physical Review B 102, 205107 (2020) | full_text | confirmed |
| C-008 | X. P. Yang et al., Coexistence of Bulk-Nodal and Surface-Nodeless Cooper Pairings in a Superconducting Dirac Semimetal, Physical Review Letters 130, 046402 (2023) | full_text | confirmed |
| C-009 | S. Nandy et al., Chiral Anomaly as the Origin of the Planar Hall Effect in Weyl Semimetals, Physical Review Letters 119, 176804 (2017) | full_text | confirmed |
| C-010 | A. Burkov, Giant planar Hall effect in topological metals, Physical Review B 96, 041110 (2017) | full_text | confirmed |
| C-011 | Q. Liu et al., Nontopological origin of the planar Hall effect in the type-II Dirac semimetal NiTe2, Physical Review B 99, 155119 (2019) | full_text | confirmed |
| C-012 | S. Liang et al., Experimental Tests of the Chiral Anomaly Magnetoresistance in the Dirac-Weyl Semimetals Na3Bi and GdPtBi, Physical Review X 8, 031002 (2018) | full_text | confirmed |
| C-013 | Sonika et al., Chiral anomaly and positive longitudinal magnetoresistance in the type-II Dirac semimetals, Physical Review B 108, 245141 (2023) | full_text | confirmed |
| C-014 | G. Varma K, A. Ahmad, G. Sharma, Strain-induced Ettingshausen effect in spin-orbit coupled noncentrosymmetric metals, arXiv (2025) | abstract | confirmed |

## Appendix C: Limits of this review

- The supporting information was not available (Fig. S1).
- Raw data and model code are not available; the model was not recomputed.
- Sources other than [40] and [45] were read as arXiv preprints or abstract pages, not as published versions.
- The paper's references outside the reading list had at most their records checked, and several without identifiers were not checked. Citation verification ("all") refers to the sources this review relies on.
- Values read from plots carry the uncertainties given in the extraction file.
