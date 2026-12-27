# Review of "Observation of room-temperature intrinsic antiferroelectricity in van der Waals NbOCl2"

| | |
|---|---|
| Paper | arXiv:2611.24092, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial (only the correction notice to ref 37, on which no finding relies) |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports intrinsic antiferroelectricity (AFE) in NbOCl2 at room temperature and its conversion to a ferroelectric (FE) state by strain from a silver nanowire or by an electric field. The stripe-like second-harmonic (SHG) contrast and its match to two Raman P1 components are well shown. The AFE identification is not: no measurement detects antipolar order, and no double polarization loop is shown. The field-induced signal appears for one polarity and is still present at zero bias, and the strain result is a weak signal on one flake with an inconsistent geometry. The single most important reason is that the phase is inferred from dark SHG and a shifted Raman band, which other states can also produce.

**In plain language.** The crystals have stripes that do and do not convert laser light to twice its frequency. That is clearly shown. The paper says the dark stripes are a special arrangement of opposing electric dipoles that can be switched by force or voltage. The experiments shown do not yet prove that.

## 2. What the paper establishes

- Stripe-like SHG on flakes of uniform appearance (B-01), which a single homogeneous ferroelectric domain cannot explain (B-04).
- A close spatial match between SHG brightness and the relative strength of two Raman components near 155.5 and 161.2 cm-1 (D-06). This is the strongest result.
- An argument from two excitation wavelengths against laser heating as the source of the low band (D-08).
- Angle dependence measured as described (C-01), with the fair statement that it does not support an out-of-plane model (C-03).
- Under negative bias above about 10 V, one device shows a hysteretic, reversible SHG signal (F-02, F-05).
- Routine characterization: structures drawn (A-01), Raman modes, axes and thickness (A-03 to A-05), prior strain tuning (E-01), and recovery and novelty statements (G-01, G-03).

## 3. Main problems

### 3.1 Critical

#### I-1: Antiferroelectric order is not demonstrated (D-09, D-10)

Weak SHG means centrosymmetric or cancelling, not AFE: antiparallel FE domains, a paraelectric or disordered region, or degraded material would also be dark. The 155.5 cm-1 band in dark regions argues against simple antiparallel FE domains, which should keep the 161 cm-1 mode, but does not select AFE over the other states. The step to AFE rests on a P1 band assignment taken from a heating study [C-004]. A current definition asks for antipolar structure and a field-induced double loop [C-001]; neither is shown. Ambient bulk NbOCl2 was found ferroelectric by X-ray diffraction, with AFE at 5.7 GPa [C-005], and the simulation the paper cites finds unstrained AFE monolayers unstable at room temperature [C-003]. These do not exclude a minority phase in exfoliated flakes. What would resolve it: diffraction or STEM of a dark stripe.

#### I-2: The strain-induced transition is not demonstrated (E-05, E-02, E-04)

The signal over the wire is about 25 counts on one line, in one flake (Fig. 4), while uncovered edges and stripes are saturated on the same map. The AFM rise over the wire (about 92 nm) exceeds the wire diameter (about 56 nm), which simple draping cannot produce; the strain value (0.26 percent) therefore carries about a factor 2.6 uncertainty. The starting state is inferred from dark SHG, the pre-transfer data are in an unavailable figure, and strain-gradient SHG or near-field enhancement of residual ferroelectric material are not excluded (the paper mentions the latter, but the abstract does not carry the caveat). The cited strain study reports FE to AFE at 0.65 percent [C-002]; its abstract does not state the sign. What would resolve it: before and after SHG and Raman on the same spot, with a dielectric wire control.

#### I-3: The field experiment does not show antiferroelectric switching (F-06, F-01, F-03)

On the return sweep the SHG is still above background at 0 V (near its maximum in the 15 V loop, lower in the others; Fig. 5e), and the response appears for negative bias only. An antiferroelectric normally returns to its dark state on field removal. The zero-bias map (Fig. 5c) already holds strongly active bands bridging the electrodes (F-01). The 20 kV/cm is bias over gap at signal onset; the paper itself suspects field concentration at a contact, and simulation gives 600-1000 kV/cm for a strained monolayer [C-003] (F-03). Charge-induced SHG and ionic motion are not tested; one study sees no memristive hysteresis along b [C-008], which weighs somewhat against ions. What would resolve it: Raman under bias, electrode swap, current measurement and several gap lengths.

### 3.2 Major

#### I-4: The ferroelectric explanations are not excluded, and the Raman marker is not calibrated (C-04, D-02, D-05)

The angle test has little power, as the paper says. Out-of-plane domains are unlikely on structural grounds [C-005], but antiparallel in-plane domains are not tested. The P1L component is assigned to AFE by temperature dependence [C-004], and the quoted 87 and 93 percent are intensity fractions from an unseen fit.

#### I-5: The thickness range rests on an unavailable figure (B-03)

The statement of stripes from few-layer to bulk-like flakes cites only Fig. S3.

## 4. Minor and cosmetic points

- A-02: ref 43 finds AFE NbOCl2 only at high pressure; state the condition [C-005].
- A-06: uniform P2 intensity does not show compositional homogeneity.
- B-02: stripe spacing is 1.1-2.1 um, not periodic; the b-axis profile is not monotonic.
- C-02: the hundredfold angular drop is instrumental and cannot confirm in-plane polarization.
- D-01: ref 45 is a MoS2/TiO2 study and cannot support the NbOCl2 air-exposure remark [C-006]. Correct it, since it bears on degradation as a source of the 156 cm-1 band.
- D-03: the P1 change is a gradual exchange of weight, not abrupt.
- D-04: the laser-power series is in an unavailable figure.
- D-07: the linear SHG-Raman law does not fit the quoted two-phase fractions. Reading the ratio as f/(1-f), coherent SHG should rise about 1.34 times between ratios 4.6 and 19.1; Fig. 3g shows 5.2 times (a cross-section ratio near 13 would reconcile them but contradicts the percentages). About 20 points are plotted. The rising correlation stands.
- E-03: the signal over the wire is weak, and the uncovered flake is not silent everywhere.
- F-04: the contact-asymmetry explanation is untested.
- G-02: ref 33 is a birefringence screening study [C-007].
- G-04: no power, speed or endurance is measured.
- Fig. 3a arrows are undefined; polarization geometry should be stated. Fig. 4 labels two lines L1 in panel (d).

## 6. References

Refs 17 and 28 support their use [C-009, C-008]. Refs 39, 41 and 43 support part of what they are cited for [C-002, C-004, C-005]. Ref 40 supports the statements attributed to it and also cuts against an unstrained room-temperature AFE phase [C-003]. Ref 30 gives a definition the paper does not meet [C-001]. Ref 45 (air-exposure use) and ref 33 do not support their use [C-006, C-007]. Refs 17, 28, 33, 39, 41 and 45 were read as abstracts only.

## 7. Methods

SHG mapping with substrate and bare-wire controls and matched Raman mapping are sound. Gaps: polarization geometry and acquisition settings unstated; no structural probe; Raman fit and degradation controls absent from the main text; strain not measured; one device without current data or electrode swap; no sample counts; no data statement.

## 8. What would settle the open questions

Smallest set for the Critical findings (first three):

1. STEM or nanobeam diffraction of a dark and a bright stripe in an as-exfoliated flake.
2. Electrical displacement current or P-E measurement, with Raman P1 under bias and after return to zero, both polarities, electrodes swapped.
3. SHG and Raman at the same spot before and after transfer onto a silver and onto a dielectric wire, with AFM of the wire.
4. Raman and SHG calibrated against the pressure-induced C2/c phase; aging series.
5. Onset voltage against channel length; stated polarization geometry; flake and device counts; Figs. S1-S6 and raw data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Stripe-like SHG in as-grown flakes | established |
| B-03: Stripes persist from few-layer to bulk-like | not established |
| C-04: Stripes not due to in-plane or out-of-plane FE | established in part |
| D-09: Stripes arise from AFE and AFE/FE coexistence | not established |
| D-10: Intrinsic room-temperature antiferroelectricity | not established |
| E-05: Strain-mediated AFE to FE transition | not established |
| F-03: Critical switching field about 20 kV/cm | established in part |
| F-06: Field response is AFE to FE switching | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Antipolar order cancels polarization | 1 | Supported | none | High |
| A-02 | Which phases NbOCl2 adopts | 2 | Partially Supported | Minor | High |
| A-03 | Five Raman modes | 1 | Supported | none | High |
| A-04 | Axes from polarized Raman | 1 | Supported | none | Medium |
| A-05 | Flake thickness | 1 | Supported | none | High |
| A-06 | Uniform Raman map as composition test | 2 | Partially Supported | Minor | Medium |
| B-01 | Stripe-like SHG | 2 | Supported | none | High |
| B-02 | Stripe period and variation along b | 1 | Partially Supported | Minor | High |
| B-03 | Stripes from few-layer to bulk | 2 | Cannot Evaluate | Major | High |
| B-04 | Homogeneous ferroelectric model excluded | 1 | Supported | none | High |
| C-01 | Angle dependence | 1 | Supported | none | High |
| C-02 | In-plane assignment from angle dependence | 2 | Partially Supported | Minor | High |
| C-03 | Angle data do not support the out-of-plane model | 2 | Supported | none | Medium |
| C-04 | Stripes not due to ferroelectric polarization | 3 | Partially Supported | Major | Medium |
| D-01 | 156 cm-1 mode after air exposure, cited to ref 45 | 1 | Unsupported | Minor | Medium |
| D-02 | P1 position as a phase criterion | 3 | Partially Supported | Major | Medium |
| D-03 | Peak transition from S7 to S1 | 2 | Partially Supported | Cosmetic | High |
| D-04 | Power series against heating | 1 | Cannot Evaluate | Minor | High |
| D-05 | Phase fractions and coexistence | 3 | Partially Supported | Major | Medium |
| D-06 | SHG and Raman maps correspond | 2 | Supported | none | High |
| D-07 | Linear SHG versus Raman ratio | 2 | Partially Supported | Minor | Medium |
| D-08 | Two wavelengths argue against heating | 1 | Supported | none | Medium |
| D-09 | Stripes arise from AFE and coexisting AFE/FE regions | 3 | Unsupported | Critical | Medium |
| D-10 | Intrinsic room-temperature antiferroelectricity | 3 | Unsupported | Critical | Medium |
| E-01 | Prior strain tuning | 1 | Supported | none | Medium |
| E-02 | Bending strain estimate | 2 | Partially Supported | Major | Medium |
| E-03 | SHG localized on the wire | 2 | Partially Supported | Minor | High |
| E-04 | Signal proves a strain-induced polar axis and transition | 3 | Unsupported | Major | Medium |
| E-05 | Selective strain-mediated AFE to FE transition | 3 | Unsupported | Critical | Medium |
| F-01 | Initial AFE-dominated state | 2 | Partially Supported | Major | High |
| F-02 | Threshold and unipolar hysteresis | 2 | Supported | none | Medium |
| F-03 | Critical field of about 20 kV/cm | 3 | Partially Supported | Major | Medium |
| F-04 | Contact asymmetry explains polarity | 2 | Unsupported | Minor | Medium |
| F-05 | Reversible field-induced SHG | 2 | Supported | none | Medium |
| F-06 | Switching from antiferroelectric to ferroelectric | 3 | Unsupported | Critical | Medium |
| G-01 | No earlier experimental room-temperature AFE | 1 | Supported | none | Low |
| G-02 | Applications of antiferroelectrics, with citations | 1 | Partially Supported | Cosmetic | Medium |
| G-03 | Recovery to FE when stimuli are removed | 2 | Supported | none | Medium |
| G-04 | Platform for ultralow-power programmable readout | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Catalan, Gruverman, Iniguez-Gonzalez, Meier, Trassin, A modern perspective on antiferroelectrics, Nature Materials 25, 557-565 (2026) | full_text | confirmed |
| C-002 | Chen et al., Strain-induced orientational dependent ferroelectric phase transition in anisotropic NbOCl2 flakes, Applied Physics Letters 126, 212102 (2025) | abstract | confirmed |
| C-003 | Mao, Jia, Gou, Liu, Zeng, Enabling intrinsic antiferroelectricity in two-dimensional NbOCl2: molecular dynamics simulations based on deep learning interatomic potential, Chinese Physics Letters 43, 010703 (2026) | full_text | confirmed |
| C-004 | Huang et al., Raman scattering evolution in temperature-induced ferroelectric phase transition of few-layer NbOCl2, Applied Physics Letters 124, 111901 (2024) | abstract | confirmed |
| C-005 | Ye et al., Manipulation of nonlinear optical responses in layered ferroelectric niobium oxide dihalides, Nature Communications 14, 5911 (2023) | full_text | confirmed |
| C-006 | Li et al., Anisotropic enhancement of second-harmonic generation in monolayer and bilayer MoS2 by integrating with TiO2 nanowires, Nano Letters 19, 4195-4204 (2019) | abstract | confirmed |
| C-007 | Pan, Huang, Huang, Screening large birefringent materials via halogen regulation in ternary d0-transition metal oxyhalides, J. Phys. Chem. C 128, 1518-1526 (2024) | abstract | confirmed |
| C-008 | Wang et al., Anisotropic memristive switching in NbOCl2 enabled by directional oxygen ion migration, Advanced Science, e76461 (2026) | abstract | confirmed |
| C-009 | Jia, Zhao, Gou, Zeng, Li, Niobium oxide dihalides NbOX2: a new family of two-dimensional van der Waals layered materials with intrinsic ferroelectricity and antiferroelectricity, Nanoscale Horizons 4, 1113 (2019) | abstract | confirmed |
| C-010 | Ding, Huang, Wu, Zhou, Strain-induced ferroelectric phase transition and second-harmonic generation enhancement in NbOCl2 monolayer, Applied Physics Letters 125, 151902 (2024) | abstract | corrected |
| C-011 | Liu et al., Ferroelectricity in niobium oxide dihalides NbOX2 (X = Cl, I): a macroscopic- to microscopic-scale study, ACS Nano 17, 7170-7179 (2023) | abstract | confirmed |
| C-012 | Hao et al., Observation of intrinsic and LED light-enhanced memristor performance in in-plane ferroelectric NbOI2, ACS Nano 19, 27654-27664 (2025) | abstract | confirmed |
| C-013 | Ding, Yan, Wu, Zhou, Exciton-driven and layer-independent linear and nonlinear optical properties in NbOCl2, J. Phys. Chem. Lett. 15, 7191-7198 (2024) | abstract | confirmed |
| C-014 | Correction to "2D Ferroelectrics and Antiferroelectrics for Neuromorphic Computing Devices", Advanced Functional Materials 36, e77390 (2026) | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Figures S1-S6 were not supplied (none in the arXiv listing).
- Several sources were read as abstracts only; refs 30 and 40 as arXiv versions.
- Values read from figures carry the stated reading uncertainty; raw data were not available.
- Of the background references only records were checked; refs 3 and 20 were found by title search and their abstracts read [C-012, C-013].
- The publisher correction to ref 37 was checked as a record only [C-014]; no finding relies on it.
- The searches for earlier work were limited.
