# Review of "Unusual increase in electrical and thermal conductivity of severely deformed CrMnFeCoNi high-entropy alloy: Roles of disordering and nanostructuring in electron and phonon transport"

| | |
|---|---|
| Paper | arXiv:2611.26213v1 (also J. Alloys Compd. 1087, 192440) |
| Notices on the paper | none found (arXiv listing and Crossref record; publisher page not opened) |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper processes CrMnFeCoNi by high-pressure torsion (HPT) and reports that electrical conductivity rises about 5% and thermal conductivity rises from 10.3 to 14.4 W m-1 K-1 while the alloy becomes nanocrystalline. The microstructural sequence, the hardening and the small rise in electrical conductivity are reasonably established, and the measured thermal diffusivity does rise by 22%. The size of the thermal-conductivity increase, and the claimed doubling of the phonon part, are not established: they also need a 14.5% rise in room-temperature heat capacity that is not checked against a standard, and they start from one homogenized disc whose conductivity is well below a published value. The most important single error is that the minimum-thermal-conductivity estimate omits a factor of 1/2, and the statement that transport in the processed alloy is near that minimum is contradicted by the paper's own discussion.

**In plain language.** The researchers twisted a metal alloy under very high pressure and measured how well it then carried electricity and heat. It carried electricity slightly better, and very probably heat somewhat better too. How much better for heat is uncertain, and the explanation offered has not been tested. One comparison with a theoretical lower limit is wrong.

## 2. What the paper establishes

- The alloy stays single-phase FCC (A-01); twins appear first (A-06), then dislocation structures (A-07), then nanograins with high-angle boundaries (A-10). All six conditions are imaged.
- Hardness rises severalfold and saturates (A-03).
- Electrical conductivity rises from 0.953 to about 1.0 MS m-1 (B-01), in the direction reported for cold rolling of this alloy (B-05) and unlike ordinary metals (B-04). The paper rightly declines to interpret the slight drop after N = 1 (B-02).
- With a constant Lorenz number the electronic thermal conductivity rises about 5% (C-05), and the kinetic mean free path is of order 1 nm (C-09).
- The apparent first-heating expansion coefficient dips at intermediate strain (E-01).
- Thermal diffusivity of the measured discs rises monotonically from 2.94 to 3.60 mm2 s-1 (within C-03).

## 3. Main problems

### 3.1 Critical

#### I-1: The minimum-conductivity comparison (C-11, C-10)

Eq. 6 omits the factor 1/2 of the high-temperature Cahill–Pohl limit. The full text of Xia et al. [C-005] gives that limit as about 1.1 kB n^(2/3)(Y/ρ)^(1/2), which corresponds to about 0.40 kB n^(2/3)(vL + 2vT). With the paper's velocities κmin is 1.06, not 2.11 W m-1 K-1; with velocities from measured elastic moduli (G = 80, B = 143 GPa [C-004]) it is 1.29. The inferred phonon conductivity is then 2.5–3.0 times κmin before HPT and 5.1–6.2 times after. The abstract and conclusions say transport is near the minimum, while Sec. 4.1 says HPT moves it away, even with the doubled κmin. Holding the heat capacity constant still leaves 3.7–4.5 times. Only the unprocessed state is within a small factor (2.5–3) of the bound, and about 3 is what Sec. 4.1 itself calls moved away from the minimum.

*Resolution:* correct Eq. 6, use measured velocities, and withdraw "near the minimum" for the processed alloy.

### 3.2 Major

#### I-2: Heat capacity and the size of the thermal-conductivity rise (C-01, C-03)

Heat capacity at 318 K goes from 442 to 506 J kg-1 K-1. The 3R value is 445 J kg-1 K-1, and the stated permissible error of the calorimeter is ±5%, against a 14.5% difference. No standard or re-anneal check is reported. Since κ = αρCP, this enters directly: with CP held at 442, κ at N = 4 is 12.6, not 14.4 W m-1 K-1, a rise of 22% rather than 40%. In addition, the homogenized value of 10.2 W m-1 K-1 at 300 K is below the 13.7 reported by Jin et al. for coarse-grained NiCoFeCrMn [C-001], and the N = 4 value of 13.9 is about equal to it. The reference cited for agreement, [46], is a review of Cu and Al alloys [C-003]. One disc per condition and one density value are used; 7904 kg m-3 is about 1.2% below the X-ray density.

*Resolution:* replicate discs, per-specimen density, sapphire-referenced heat capacity, and a control compressed without torsion.

#### I-3: The doubling of the phonon part and what it is said to show (C-06, C-08, D-01)

κp is the difference of two larger numbers. The arithmetic reproduces (3.23 to 6.56 W m-1 K-1), but the stated 5.5% uncertainty in κ alone gives a ratio of 2.0 ± 0.4; holding CP constant gives +49%; a Lorenz number 10% below L0 gives +86%. Lowering L therefore does not strengthen the percentage, as Sec. 4.1 suggests. Added boundaries and dislocations cannot by themselves raise κ, which is a fair point, but a low-starting reference disc (for example porosity closed under 6 GPa), heat-capacity error and diffusivity error have not been excluded. "Reduced phonon scattering" is inferred from the residual, not observed.

*Resolution:* the measurements of I-2 and low-temperature κ(T).

#### I-4: The thermal-expansion mechanism (E-02)

The abstract states that the dip comes from internal stress and relaxation and the recovery from grain-boundary anharmonicity. Neither is separated or estimated. Specimens were heated to 500 K, where recovery can occur, and no second cycle is shown. At fixed Grüneisen parameter and bulk modulus, Eq. 8 would predict a larger coefficient for the larger heat capacity reported, which is not discussed. Sec. 3.5 calls these a "possible explanation", but the abstract states them as causes.

*Resolution:* repeated heating–cooling cycles on the same specimens.

## 4. Minor and cosmetic points

- A-02: the text gives FWHM 0.15° to 0.52°; Fig. 2b shows about 0.41° to 0.54°, with N = 1/16 narrower than N = 0.
- A-04: "~520 Hv, uniform" against about 480 Hv in Fig. 2c,d and about 373 Hv at the N = 4 disc centre. Centre and edge values quoted for N = 1/16 also differ from the figure.
- A-05: the stated 20 Hv per unit strain for 5 < γ < 20 is about 4 in Fig. 2d.
- D-04: ρ0 = 1e-7 Ω m should be about 1.05e-6 Ω m. D-05: a large ρ0 cannot make added scattering lower the resistivity.
- C-04: the rise of κ with temperature is mostly the electronic term by the paper's own Eq. 4.
- C-07, C-12: see I-1 and I-3.
- A-08 (Lomer–Cottrell identification), A-09 (grain-size statistics), A-11 (no control for the dislocation explanation).
- B-03: the σ value fits published data but [46] does not supply them.
- C-02: stored enthalpy does not itself raise heat capacity; [49] is a 1.5–4.2 K study.
- D-02: short-range order is offered as a hypothesis and no order measurement is made.
- D-03: [60] and [61] are cited for order lowering the resistivity; their abstracts concern Cr ordering and magnetism [C-009] and vacancy thermodynamics [C-012], and neither mentions resistivity. The full texts were not reached (Cannot Evaluate). Sec. 4.2 itself leaves ordering and domain destruction [C-002] both open.
- E-03: the paper's own ref. [32] is an HPT study of transport and heat capacity in another HEA. E-04: application claims are not supported by any comparison.
- Wording: Fig. 1 caption says "thermal conductivity" for the expansion measurement; Fig. 9 caption "photon"; "MK-1" on p. 17; "3,12" in the Fig. 7 caption; vickers positions in Sec. 2 differ from Fig. 2c.

## 6. References

[31] supports its use; [58] supports in part; [32] supports the sentence it is attached to but contradicts the nearby priority claim; [46] does not support (abstract scope); [49] supports in part (liquid-helium temperatures); [55], [60] and [61] could not be judged.

## 7. Methods

Six conditions with XRD, TEM, hardness, conductivity, diffusivity and synchrotron expansion (LaB6 calibration) form a broad and coherent data set. Weak points: no replicate discs, no density per condition, no heat-capacity standard, no uncertainty on the derived phonon values, an error in Eq. 6, assumed sound velocities, expansion measured without a repeat cycle, and several text values that do not match the figures.

## 8. What would settle the open questions

1. Correct Eq. 6 (resolves I-1; no new experiment).
2. Sapphire-referenced heat capacity on the existing pieces, then after re-annealing (smallest set for I-2 and I-3, together with 3).
3. Replicate diffusivity and density on N = 0 and N = 4, including a disc compressed at 6 GPa without rotation.
4. κ(T) to low temperature, to fix the Lorenz number and the lattice part.
5. A direct probe of short-range order.
6. Repeat expansion cycles.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: hardness rises and saturates | established |
| A-06, A-07, A-10: defect sequence | established |
| B-01: electrical conductivity up 5% | established |
| C-01: heat capacity rises | established in part |
| C-03: thermal conductivity 10.3 to 14.4 | established in part |
| C-05: electronic part up 5% | established |
| C-06: phonon part up 100% | established in part |
| C-08: rise primarily from reduced phonon scattering | established in part |
| C-09: mean free path 0.6–1.1 nm | established |
| C-11: transport near the minimum limit | contradicted |
| D-01: not governed by conventional defect scattering | established in part |
| E-01: expansion non-monotonic | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Single FCC phase, unchanged lattice parameter | 1 | Supported | none | High |
| A-02 | Peak width 0.15° to 0.52° | 1 | Contradicted | Minor | High |
| A-03 | Hardness rises and saturates | 1 | Supported | none | High |
| A-04 | Plateau at 520 Hv, uniform disc | 1 | Contradicted | Minor | High |
| A-05 | Three hardening regimes with stated slopes | 1 | Contradicted | Minor | High |
| A-06 | Twins at low strain | 1 | Supported | none | High |
| A-07 | Dislocation structures at intermediate strain | 1 | Supported | none | Medium |
| A-08 | Lomer–Cottrell locks | 2 | Partially Supported | Minor | Medium |
| A-09 | Grain size stabilises near 25 nm | 1 | Partially Supported | Minor | Medium |
| A-10 | Many high-angle boundaries at large strain | 1 | Supported | none | Medium |
| A-11 | Dislocations inside nanograins attributed to chemical complexity | 2 | Unsupported | Minor | Medium |
| B-01 | Electrical conductivity rises about 5% | 2 | Supported | none | Medium |
| B-02 | Decrease after N = 1 not interpreted | 1 | Supported | none | High |
| B-03 | Homogenized values agree with literature [46] | 1 | Partially Supported | Minor | Medium |
| B-04 | Rise is unusual against conventional metals | 1 | Supported | none | Medium |
| B-05 | Consistent with cold-rolling study [31] | 1 | Supported | none | High |
| C-01 | Heat capacity rises with HPT | 2 | Partially Supported | Major | Medium |
| C-02 | Heat-capacity rise ascribed to stored energy | 2 | Partially Supported | Minor | Medium |
| C-03 | Thermal conductivity rises from 10.3 to 14.4 | 3 | Partially Supported | Major | Medium |
| C-04 | κ rises with temperature through vibrational activation | 1 | Unsupported | Minor | Medium |
| C-05 | Electronic contribution up about 5% | 2 | Supported | none | Medium |
| C-06 | Phonon contribution up about 100% | 3 | Partially Supported | Major | High |
| C-07 | A lower Lorenz number would reinforce the conclusion | 1 | Partially Supported | Minor | High |
| C-08 | Rise primarily from reduced phonon scattering | 3 | Partially Supported | Major | Medium |
| C-09 | Mean free path 0.6 to 1.1 nm | 2 | Supported | none | Medium |
| C-10 | Cahill–Pohl minimum of 2.11 W/m K | 1 | Contradicted | Major | High |
| C-11 | Transport is near the minimum limit | 2 | Contradicted | Critical | High |
| C-12 | After HPT κp is about three times the minimum | 1 | Partially Supported | Minor | High |
| D-01 | Enhancement not governed by conventional defect scattering | 3 | Partially Supported | Major | Medium |
| D-02 | Short-range order proposed as the cause | 3 | Unsupported | Minor | High |
| D-03 | Short-range order lowers residual resistivity [60,61] | 2 | Cannot Evaluate | Minor | Medium |
| D-04 | Inherent resistivity of 1e-7 Ω m | 1 | Contradicted | Minor | High |
| D-05 | High inherent resistivity explains the anomaly | 2 | Unsupported | Minor | High |
| D-06 | SPD allows diffusion and hence order at room temperature | 1 | Supported | none | Low |
| E-01 | Expansion coefficient is non-monotonic | 2 | Supported | none | Medium |
| E-02 | Mechanism of the expansion trend | 2 | Unsupported | Major | High |
| E-03 | No earlier transport or thermal studies of SPD HEAs | 2 | Contradicted | Minor | High |
| E-04 | Findings usable for applications | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Jin et al., Tailoring the physical properties of Ni-based single-phase equiatomic alloys by modifying the chemical complexity, Scientific Reports 6, 20159 (2016) | full_text | confirmed |
| C-002 | Miyajima et al., Destruction of mesoscopic chemically modulated domains in single phase high entropy alloy via plastic deformation, Scientific Reports 12, 16776 (2022) | full_text | confirmed |
| C-003 | González-Hernández and Cubero-Sesin, Electrical Conductivity of Ultrafine-Grained Cu and Al Alloys, Materials Transactions 64, 1754 (2023) | abstract | confirmed |
| C-004 | Haglund et al., Polycrystalline elastic moduli of a high-entropy alloy at cryogenic temperatures, Intermetallics 58, 62 (2015) | full_text | confirmed |
| C-005 | Xia et al., A unified understanding of minimum lattice thermal conductivity (arXiv 2023; PNAS 2023) | full_text | confirmed |
| C-006 | Hidalgo-Jiménez et al., Thermal and electrical conductivity of a refractory high-entropy alloy after high-pressure torsion, J. Phys. Chem. Solids 219, 114013 (2026) | full_text | confirmed |
| C-007 | Chulist et al., Phase Transformation Induced by High Pressure Torsion in the High-Entropy Alloy CrMnFeCoNi, Materials 15, 8407 (2022) | full_text | confirmed |
| C-008 | Seol et al., Mechanically derived short-range order and its impact on the multi-principal-element alloys, Nature Communications 13, 6766 (2022) | full_text | confirmed |
| C-009 | Niu et al., Spin-driven ordering of Cr in the equiatomic high entropy alloy NiFeCrCo, Applied Physics Letters 106, 161906 (2015) | abstract | confirmed |
| C-010 | Bevk, The effect of lattice defects on the low-temperature heat capacity of copper, Philosophical Magazine 28, 1379 (1973) | abstract | confirmed |
| C-011 | Nikbakht et al., Cold spray deposition characteristic and bonding of CrMnCoFeNi high entropy alloy, Surface and Coatings Technology 425, 127748 (2021) | metadata | unverified |
| C-012 | Wang, Liu and Dou, Thermodynamics of vacancies and clusters in high-entropy alloys, Physical Review Materials 1, 043601 (2017) | abstract | confirmed |
| C-013 | Smekhova et al., Anomalies in the short-range local environment and atomic diffusion in single crystalline equiatomic CrMnFeCoNi high-entropy alloy, Nano Research 17, 5336 (2024) | abstract | confirmed |
| C-014 | Ma et al., Chemical short-range orders and the induced structural transition in high-entropy alloys, Scripta Materialia 144, 64 (2018) | metadata | unverified |
| C-015 | Berger et al., Thermophysical properties of equiatomic CrMnFeCoNi, CrFeCoNi, CrCoNi, and CrFeNi high- and medium-entropy alloys, Materials Today Communications 39, 109341 (2024) | abstract | confirmed |
| C-016 | Zhang et al., Local chemical order in CrFeCoNiPd high entropy alloys, Journal of Applied Physics 138, 045101 (2025) | abstract | confirmed |
| C-017 | Zhang et al., Influence of grain boundary scattering on the electrical and thermal conductivities of polycrystalline gold nanofilms, Physical Review B 74, 134109 (2006) | abstract | confirmed |
| C-018 | Edalati et al., Erratum to 'Severe plastic deformation for producing superfunctional ultrafine-grained and heterostructured materials', Journal of Alloys and Compounds (2025); notice on the paper's ref. [6] | metadata | unverified |

## Appendix C: Limits of this review

- Network restrictions blocked several publisher and repository hosts. [46], [49], [60], [61] were read only as abstracts; [55] and [57] only as records; Berger et al. [48] only as an abstract, so its heat-capacity values for this alloy were not compared.
- The published version of the paper and of [32] were not opened.
- Ziman [54] and Ioffe–Regel [56] were not checked. Several background references were checked as records only.
- The 3R comparison (I-2) is textbook physics, not a measurement on this alloy; electronic, magnetic and anharmonic terms can add to it, and no opened source fixes their size here.
- Figure values were read from the embedded images with the stated reading errors. No raw data are available.
