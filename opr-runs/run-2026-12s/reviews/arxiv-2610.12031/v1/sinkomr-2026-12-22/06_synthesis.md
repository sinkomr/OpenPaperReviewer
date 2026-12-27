# Review of "Symmetry-Dependent Polarity Reversal of Bulk Spin-Orbit Torque in Single-Layer MnCoGa"

| | |
|---|---|
| Paper | arXiv:2610.12031v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports current-induced switching in single Mn1.6Co1.4Ga layers from 3 to 20 nm on GaAs, with opposite polarity at 3 nm, and attributes the reversal to a strain-controlled lattice-distortion gradient. The switching and the reversal are shown, and the harmonic Hall signs agree. The explanation is not: by the paper's own depth profile the film-scale gradient does not reverse with thickness, the reversed film is the one with the smallest measured distortion, and thickness is the only variable changed. Interface torques are not excluded.

**In plain language.** Passing a current through a thin magnetic film can flip its magnetisation, and here the direction of the effect differs between the thinnest film and thicker ones. That observation holds up. The paper's account of why, stretching of the crystal that changes through the film, is not demonstrated, and its own formula does not behave as described.

## 2. What the paper establishes

- Oriented epitaxial films with elongated c (A-01, A-02, A-04) and out-of-plane magnetisation (A-07, A-09).
- Field-assisted partial switching at 3-20 nm, reversing with field sign (B-01), with no polar switching at 40 nm up to the current applied (B-02).
- Opposite switching polarity and opposite damping-like field sign at 3 nm compared with thicker films (B-03); J_c falling with thickness (B-04, B-05); efficiency per thickness as recomputed (C-05).

The field-reversal and zero-field loops and the agreement in sign between two methods are sound practice.

## 3. Main problems

### 3.1 Critical

#### I-1: The depth-gradient mechanism does not follow from its own equations (E-02, E-03)

Eq. (3) has c(z) above its substrate value everywhere, so the film-scale difference c(t) - c(0) is positive at every thickness. With the fitted t_s = 1.61 nm and t_r = 41.4 nm the local slope is zero at 5.3 nm: it is positive over 88 % of a 6 nm film, and the upper half is more distorted than the lower half at 3, 6 and 10 nm (by 0.23, 0.20, 0.12 A in units of c). Only the slope at the free surface changes sign between 3 and 6 nm. The paper does not say why that point should set the torque, and computes no torque from the profile. The finding that one calculated SHC component keeps its sign does not by itself select this explanation over interface torques, composition gradients or other tensor components. **To resolve:** a stated depth weighting that predicts xi(t), and films with engineered c profiles at fixed thickness.

#### I-2: Strain control of the polarity is not shown (E-04, E-05, E-06, A-05, A-06)

Only thickness is varied. The reversed film (3 nm) has the smallest c in the series (6.06 A against 6.13-6.21 A), which runs against calling it the strongly strained regime (E-05, rated Major because the polarity reversal itself stands). The in-plane lattice constant is never measured, so strain build-up and relaxation are inferred from c alone, which composition, order, interdiffusion or oxidation could also change. The broader claim of a new control variable depends on this. **To resolve:** a and c for every film, and a sign change induced at fixed thickness by changing strain (buffer or applied strain).

### 3.2 Major

#### I-3: Bulk origin and exclusion of other sources are not established (C-06, C-07, C-11, C-12)

A current-induced torque in a nominally single MCG layer is shown. xi/t changes sign and is not constant (-0.013, 0.011, 0.009, 0.017 per nm), unlike the constant value used to identify bulk torque in thick FeTb [C-010]. The films sit on GaAs, where an interfacial torque has been reported for Fe [C-011], and under an Al cap; no buffer or cap control is given. The DMI and reversed-gradient tests are only in the unsupplied S3 and S5, and the argument that a thickness-dependent sign excludes composition gradients does not hold. **To resolve:** buffer and cap series, S3 and S5, composition depth profiles.

#### I-4: Harmonic Hall magnitudes are apparent values (C-01, C-03)

Eq. (1) drops the planar Hall mixing that the cited method treats [C-009], and no thermoelectric term is separated, although a perpendicular Nernst signal has the same M_z-independent slope as the damping-like term [C-010]. The size of either effect is not known from the paper. The sign reversal is also seen in switching and does not depend on this. **To resolve:** R_PHE/R_AHE and a Nernst separation for each thickness.

#### I-5: Suppression of bulk torque at 40 nm is not measured (C-14)

No harmonic data exist at 40 nm, c there is larger than at 3 nm where the torque is large, and the sweep stopped near the current at which the 20 nm film switches, with a coercivity of about 2 kOe. **To resolve:** harmonic measurement at 40 nm.

#### I-6: The calculation is carried further than it reaches (D-04)

The SHC is computed for Mn1.5Co1.5Ga with in-plane a fixed at the cubic 5.77 A at four c values; the tensor component is not named, and S6 and S7 were not supplied. A response that depends on crystal direction has been reported in strained Co2MnGa [C-001]. **To resolve:** all components at the measured geometry.

## 4. Minor and cosmetic points

- **A-03** (Partially Supported): A (111) reflection shows some chemical order; no order parameter or thickness is given.
- **A-08** (Partially Supported): Distortion plausibly contributes to PMA, but interface anisotropy is not separated.
- **A-10** (Cannot Evaluate): K_U values match Fig. 1f, but their derivation is in S1, which was not supplied.
- **A-11** (Partially Supported): K_U halves at 40 nm while c stays near the 6 nm value, so c alone does not track K_U.
- **B-06** (Partially Supported): The 6 nm switching ratio in Fig. 2f (27 %) does not follow from Fig. 2b,c (about 17 %), and SR is not defined.
- **C-02** (Unsupported): No chi_FL value is reported in the supplied paper.
- **C-04** (Contradicted): The paper's own xi/t and Fig. 3d give 0.33 at 20 nm, not 0.303.
- **C-08** (Cannot Evaluate): The cited full text was not reached; its abstract reports Pt/Mn-Co-Al bilayers and no thickness law.
- **C-09** (Cannot Evaluate): The DMI test is only in S3; the sign of the damping-like field does not rest on it.
- **C-10** (Cannot Evaluate): The out-of-plane-field data are only in S4.
- **C-13** (Unsupported): No measure of disorder against thickness is given.
- **D-01** (Partially Supported): Only some calculated M_S values fall in range, and agreement by thickness is uneven.
- **D-02** (Partially Supported): Same order of magnitude, but up to a factor of two apart and a different behaviour at 40 nm.
- **D-03** (Cannot Evaluate): The numbers are reported; component, convergence and disorder treatment needed to judge them are not in the main text.
- **D-05** (Cannot Evaluate): Weyl-point evidence is only in S7.
- **D-06** (Unsupported): One colour scale does not separate t2g from eg or spin, and the circled bands barely move from 6.05 to 6.21 A.
- **D-07** (Unsupported): Ref. [38] treats 5d transition-metal oxides and antiperovskites, not Heusler compounds.
- **E-01** (Partially Supported): Five points and four parameters leave the lengths weakly fixed; c0 and c_inf are not reported.
- **F-01** (Partially Supported): The statement holds elsewhere, but refs. [26-28] concern Mn2CoAl and Mn2CoGa spin-gapless materials, not the SHE of Co2MnGa.
- **F-02** (Partially Supported): The references concern Co2MnAl, Mn2CoGa and Mn-Co-Al films, so support for this composition is indirect.

## 5. Concerns raised at intake

None: standard review (the run was automated).

## 6. References

Refs. [26], [27] and [28], cited for a large spin Hall effect in Co2MnGa, concern Mn2CoAl and Mn2CoGa spin-gapless materials [C-002, C-003, C-004]; abstracts only were read. Ref. [38], cited for Heusler compounds, treats 5d oxides and antiperovskites [C-005]. Refs. [31] and [32] support related-alloy behaviour only [C-006, C-007]. The thickness law attributed to [33] could not be checked [C-008]. Ref. [33] is printed with Mn1+xCo1-xAl in its title; the record reads Mn1+xCo2-xAl [C-008] (cosmetic). Ref. [23] reports a strain-distortion source of self-induced torque in Co2MnGa [C-001]; the paper cites it for intrinsic SHE but does not present it as prior work on the mechanism.

## 7. Methods

Structure: orientation well shown, no in-plane lattice data. Switching: sound for existence and polarity; no device statistics or definitions. Harmonic Hall: planar Hall and thermal terms untreated. Controls: in unsupplied material or absent. Calculation: model composition and geometry, details unsupplied. Depth model: conclusion does not follow from the equations. No data statement.

## 8. What would settle the open questions

The smallest set for the Critical findings is the first two.

1. A sign change produced at fixed thickness by changing strain, with a and c measured.
2. An explicit torque calculation from a depth profile predicting xi(t), tested with engineered profiles.
3. Buffer and cap controls for interface torques.
4. Planar Hall and Nernst separation; resistivity; 40 nm harmonic data.
5. Supplementary items S1-S7; the full SHC tensor.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Deterministic magnetization switching occurs for thicknesses from 3 … | established |
| B-03: the 3-nm-thick MCG film exhibits an opposite switching polarity … | established |
| C-03: The 3 nm film exhibits a negative χDL of -22.71×10-7 Oe·cm2/A, while … | established in part |
| C-06: Here, we realize bulk spin-orbit torque (SOT) in a single-layer … | established in part |
| D-04: a sizable intrinsic spin Hall conductivity (SHC) in MCG originating … | established in part |
| E-02: The calculated gradient is positive for the 3 nm film but becomes … | contradicted |
| E-03: the reversal of SOT polarity does not originate from a sign change of … | not established |
| E-04: achieve lattice strain-controlled reversal of SOT polarity. | not established |
| E-05: with the switching polarity reversed between the strongly strained … | established in part |
| E-06: These results establish strain-controlled structural symmetry as an … | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | XRD θ-2θ patterns display clear MCG (002) and (004) diffraction … | 1 | Supported |  | High |
| A-02 | The epitaxial relationship MCG(001)[110]ǁGaAs(001)[110] is confirmed … | 1 | Supported |  | High |
| A-03 | the presence of both (002) and (111) reflections indicates a high … | 1 | Partially Supported | Minor | Medium |
| A-04 | For films between 3 and 10 nm, the c-axis increases from 6.05 to 6.21 … | 1 | Supported |  | High |
| A-05 | Increasing the Mn concentration can expand the lattice and introduce … | 2 | Partially Supported | Major | Medium |
| A-06 | the c-axis increases from 6.05 to 6.21 Å, indicating progressive … | 2 | Unsupported | Major | Medium |
| A-07 | Out-of-plane hysteresis loops at 300 K reveal robust PMA in MCG films … | 1 | Supported |  | Medium |
| A-08 | the emergence of PMA is attributed to tetragonal lattice distortion … | 2 | Partially Supported | Minor | Medium |
| A-09 | The saturation magnetization (Ms) of MCG films ranges from 194 to 367 … | 1 | Supported |  | Medium |
| A-10 | The KU reaches 3.8 ×106 erg/cm3 for films with thicknesses between 6 … | 1 | Cannot Evaluate | Minor | Medium |
| A-11 | This reduction correlates with strain relaxation, where the gradual … | 2 | Partially Supported | Minor | Medium |
| B-01 | Deterministic magnetization switching occurs for thicknesses from 3 … | 2 | Supported |  | High |
| B-02 | no switching is observed in the 40 nm film. | 1 | Supported |  | Medium |
| B-03 | the 3-nm-thick MCG film exhibits an opposite switching polarity … | 2 | Supported |  | High |
| B-04 | The 3-nm MCG film exhibits the highest switching ratio of 62% and the … | 1 | Supported |  | High |
| B-05 | As the film thickness increases, the Jc decreases monotonically and … | 1 | Supported |  | Medium |
| B-06 | Figure 2(f) summarizes the switching ratio (SR) and the critical … | 1 | Partially Supported | Minor | Medium |
| C-01 | The damping-like and field-like effective field HDL and HFL can be extracted … | 1 | Partially Supported | Major | Medium |
| C-02 | The calculated χDL in MCG single layers is larger than the χFL, … | 1 | Unsupported | Minor | High |
| C-03 | The 3 nm film exhibits a negative χDL of -22.71×10-7 Oe·cm2/A, while … | 2 | Partially Supported | Major | Medium |
| C-04 | ξDL increases with film thickness, rising from -0.042 at tMCG=3 nm to … | 2 | Contradicted | Minor | High |
| C-05 | The thickness normalized ξDL/tMCG shows a similar trend, increasing … | 1 | Supported |  | High |
| C-06 | Here, we realize bulk spin-orbit torque (SOT) in a single-layer … | 2 | Partially Supported | Major | Medium |
| C-07 | This behavior, together with the thickness dependence of χDL, … | 2 | Partially Supported | Major | Medium |
| C-08 | This behavior contrasts with the typical 1/t of SOT efficiency … | 1 | Cannot Evaluate | Minor | Low |
| C-09 | No threshold-like variation characteristic of DMI is observed, … | 2 | Cannot Evaluate | Minor | High |
| C-10 | the out-of-plane effective field Hoop showed no systematic dependence … | 2 | Cannot Evaluate | Minor | High |
| C-11 | The SOT in MCG exhibits thickness dependence, including a sign … | 2 | Unsupported | Major | Medium |
| C-12 | reversing the Mn concentration gradient does not change the switching … | 2 | Cannot Evaluate | Major | High |
| C-13 | For ultrathin films (3 nm), the structural disorder is stronger, and … | 2 | Unsupported | Minor | Medium |
| C-14 | When the thickness further increases to 40 nm, lattice relaxation … | 2 | Unsupported | Major | High |
| D-01 | the calculated MS falls within the experimental range | 1 | Partially Supported | Minor | High |
| D-02 | Both the magnitude and the evolution of the calculated KU agree well … | 1 | Partially Supported | Minor | High |
| D-03 | The calculated SHC increases from 238.48 Ω-1cm-1 in the cubic … | 2 | Cannot Evaluate | Minor | Medium |
| D-04 | a sizable intrinsic spin Hall conductivity (SHC) in MCG originating … | 2 | Partially Supported | Major | Medium |
| D-05 | tetragonal distortion introduces several Weyl points near the Fermi … | 2 | Cannot Evaluate | Minor | High |
| D-06 | the Fermi level progressively intersects the t2g and eg manifolds at … | 2 | Unsupported | Minor | Medium |
| D-07 | Previous studies have shown that positioning the Fermi level within … | 1 | Unsupported | Minor | High |
| E-01 | the fitting yields ts≈1.61 nm and tr≈41.4 nm, indicating that lattice … | 2 | Partially Supported | Minor | High |
| E-02 | The calculated gradient is positive for the 3 nm film but becomes … | 3 | Contradicted | Critical | High |
| E-03 | the reversal of SOT polarity does not originate from a sign change of … | 3 | Unsupported | Critical | High |
| E-04 | achieve lattice strain-controlled reversal of SOT polarity. | 3 | Unsupported | Critical | High |
| E-05 | with the switching polarity reversed between the strongly strained … | 2 | Partially Supported | Major | Medium |
| E-06 | These results establish strain-controlled structural symmetry as an … | 3 | Unsupported | Critical | Medium |
| F-01 | the Weyl semimetal Co2MnGa exhibits a large SHE associated with Berry … | 1 | Partially Supported | Minor | High |
| F-02 | Increasing the Mn concentration transforms cubic Co2MnGa into … | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Aoki et al., Gigantic anisotropy of self-induced spin-orbit torque in Weyl ferromagnet Co2MnGa, Nano Lett. 23, 6951 (2023) | full_text | confirmed |
| C-002 | S. Ouardi et al., Realization of spin gapless semiconductors: the Heusler compound Mn2CoAl, Phys. Rev. Lett. 110, 100401 (2013) | abstract | confirmed |
| C-003 | G. Xu et al., Magnetic- and spin-gapless-related transport properties in sputtered Mn2CoGa thin films, Phys. Status Solidi RRL 18, 2300499 (2024) | abstract | confirmed |
| C-004 | N. Shahi et al., Antisite disorder and Berry curvature driven anomalous Hall effect in the spin gapless semiconducting Mn2CoAl Heusler compound, Phys. Rev. B 106, 245137 (2022) | abstract | confirmed |
| C-005 | P. Jadaun, L. F. Register, S. K. Banerjee, Rational design principles for giant spin Hall effect in 5d-transition metal oxides, PNAS 117, 11878 (2020) | full_text | confirmed |
| C-006 | T. Kubota et al., Magnetoelastic anisotropy in Heusler-type Mn2-dCoGa1+d films, Phys. Rev. Mater. 6, 044405 (2022) | full_text | confirmed |
| C-007 | Z.-F. Yu et al., Tunable perpendicular magnetic anisotropy in off-stoichiometric full-Heusler alloy Co2MnAl, Chin. Phys. Lett. 36, 067502 (2019) | abstract | confirmed |
| C-008 | H. Qin et al., Efficient magnetization switching induced by spin-orbit torque in perpendicularly magnetized Mn1+xCo2-xAl Heusler alloys, Appl. Phys. Lett. 124, 202406 (2024) | abstract | confirmed |
| C-009 | M. Hayashi, J. Kim, M. Yamanouchi, H. Ohno, Quantitative characterization of the spin-orbit torque using harmonic Hall voltage measurements, Phys. Rev. B 89, 144425 (2014) | full_text | confirmed |
| C-010 | Q. Liu, L. Zhu, X. S. Zhang, D. A. Muller, D. C. Ralph, Giant bulk spin-orbit torque and efficient electrical switching in single ferrimagnetic FeTb layers, Appl. Phys. Rev. 9, 021402 (2022) | full_text | confirmed |
| C-011 | L. Chen et al., Robust spin-orbit torque and spin-galvanic effect at the Fe/GaAs (001) interface at room temperature, Nat. Commun. 7, 13802 (2016) | abstract | confirmed |
| C-012 | L. Leiva et al., Giant spin Hall angle in the Heusler alloy Weyl ferromagnet Co2MnGa, Phys. Rev. B 103, L041114 (2021) | abstract | confirmed |

## Appendix C: Limits of this review

Supplementary items S1-S7 were not supplied. Several sources were read as abstracts only. References not listed above were checked for their bibliographic record only, or not at all ([36]). The erratum on [26] was not read. Values read from figures carry the reading uncertainties given. No raw data were available. The GaAs lattice constant and the usual direction of epitaxial strain relaxation are recalled, not checked.
