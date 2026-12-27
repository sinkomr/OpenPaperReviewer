# Review of "Direct Observation of Chirality-Dependent Berry Curvature Dipole via Cross-Axial Nonlinear Hall Effect in Trigonal Te"

| | |
|---|---|
| Paper | arXiv:2610.14367v1 |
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

The paper measures second-harmonic voltages in one left-handed and one right-handed Te device and reads the out-of-plane (cross-axial) signal as the Berry curvature dipole (BCD). The symmetry idea is sound: the BCD can enter chi_yxz and not chi_xxx, and the two devices give cross-axial signals of opposite sign. The paper does not show that the signal is the BCD. Neither the ratio to chi_xxx nor the resistivity scaling separates intrinsic from extrinsic terms, and the dipole extracted (0.06 to 0.07) is far above what the paper's own Fig. 3d gives near the valence-band edge (about 0.005 or less). That comparison is the single most important problem. The angular data also depart from the fitted model, Eq. (4) misses a term, and the resistivity panels and coefficient tables are inconsistent.

**In plain language.** Tellurium crystals come in left- and right-handed forms. The authors see a small sideways-generated voltage that flips sign between one crystal of each kind, which is a reasonable thing to expect. They say it measures a specific quantum property of the electrons. The evidence does not yet show that, and the number they quote is much larger than their own calculation gives for such samples.

## 2. What the paper establishes

- The symmetry analysis: the form of the dipole tensor and which susceptibility it can enter (A-01, A-02, A-03, F-08).
- A second-harmonic voltage quadratic in current at all angles (C-01), with zeros at 0° and 90°.
- Two devices giving cross-axial signals of opposite sign (the observed part of C-03); the cross-axial sign does not depend on how a flake is turned, so this geometry is a good choice for a handedness test.
- Fitted susceptibilities of similar size and opposite sign in the two devices (C-04).
- A calculated dipole that reverses between enantiomers, traceless, with a gradient pattern of mixed sign around H (D-02, D-03).
- A quadratic resistivity dependence of the plotted data (F-02).

## 3. Main problems

### 3.1 Critical

#### I-1: The signal is not shown to be the Berry curvature dipole (G-01, C-06, F-06, F-05, F-07, G-02)

chi_yxz admits side-jump and skew-scattering terms as well as the BCD, so its ratio to chi_xxx says nothing about the intrinsic share (C-06). In the scaling analysis Cin enters only δ, together with two extrinsic terms (F-06). The argument that equal signs of γ and δ exclude side jump fails because γ contains terms absent from δ, and γ is within about one standard error of zero in a refit (F-05). The in-plane data, which have no intrinsic term, also show a dominant ρ² dependence, and their γ is consistent with zero, so they do not show side jump either (F-07). No control excludes contact rectification or other spurious second harmonics [C-009]. The title claim therefore does not stand (G-01), and the general claim of a validated probe holds only as a statement of the selection rule (G-02). Resolution: separate the intrinsic part with disorder varied independently of temperature, on several devices, with the standard second-harmonic controls.

#### I-2: The extracted dipole disagrees with the calculation (E-04, D-04)

From Fig. 3d, |Dxx| is about 0.005 or less from the band edge to about 0.16 eV below it. On the valence side, values of 0.06 to 0.08 occur only near -0.68 eV, where the calculated sign for left-handed Te is opposite to the measured one. The devices are p-type, and an estimate from the Hall trace puts the Fermi level within roughly 0.1 eV of the edge (calculation; parabolic band, m* = 0.15 m0, thickness 50 nm assumed; the plotted resistivity would put it closer still). An independent first-principles study gives |Dxx| below 0.0025 within 0.06 eV of the edge [C-002]. The calculation therefore does not explain the measured signal. The abstract's attribution to the calculated texture (D-04) holds only for the chirality-odd sign of the dipole, not its size. Resolution: measure the carrier density of each device and mark it on Fig. 3d.

### 3.2 Major

#### I-3: The angle dependence does not follow the model that yields chi (C-02, C-05, C-07)

Eq. (3) requires V(22.5°)/V(45°) = 0.71; the data give 0.41 to 0.50 in the first quadrant of both devices, and the 45° points exceed the fitted curves by about 15 to 33%. In-plane data are 0.50 at both 22.5° and 67.5°, where the stated form requires 0.38 and 0.92. Device dimensions, resistances and uncertainties are not given, so chi_yxz cannot be recomputed and the ratio of 2.3 to 2.8 cannot be checked. Resolution: tabulate the inputs and find a model of the current flow that reproduces the angles.

#### I-4: Linear transport data are inconsistent (F-01, E-02)

The ρ_l of Fig. 4a equals half the right-handed ρxx of Suppl. Fig. 3, and that of Fig. 4c half the left-handed one, at all ten temperatures to 0.2%. A ratio of exactly one half would need ρzz = 0 under Suppl. Note 4. Only one Hall trace is shown, the 308 fs scattering time has no data behind it, and the trace, the resistivity and a thickness of tens of nanometres differ by a factor of about 60 to 140. Resolution: show raw ρ_l(T), and per-device Hall and thickness data.

#### I-5: Handedness and replication (B-01, C-03)

The STEM figure gives no tilt sense or simulations [C-007] and does not say the imaged flakes are the measured devices. There is one device per handedness, and no wiring-polarity or lead-reversal check.

#### I-6: The "hedgehog" texture (D-01)

The plotted curvature vanishes at H, points inward in-plane and outward along kz. That is a linear saddle pattern, not a radial monopole; the band is not named and no topological charge is computed. Weyl points at H sit at the bottom of the conduction band, while the valence-band edge is non-degenerate [C-002].

## 4. Minor and cosmetic points

- Eq. (4) keeps only the E_x E_z ordering; including chi_yzx, which carries Dzz = -2Dxx, multiplies the prefactor by 3/2 [C-001] (E-01). Table 1 does not follow from Eq. (4) as printed (which would give 0.093 and 0.115): the left-handed value matches the corrected formula (0.062), while the right-handed inputs give 0.077, not 0.068 (E-03). Neither changes the order of magnitude or the comparison with Fig. 3d.
- Table 2 and Suppl. Table 2 powers of ten do not reproduce the plots (F-03); β and γ reversal is within scatter (F-04).
- chi_xxx agrees with earlier work but its fit shape does not match (C-08).
- The extraction route needs stated geometry (A-04).
- Refs. 30 and 43 measured field-induced and thermoelectric effects (A-05); "direct access has remained elusive" is broader than the paper's own citations allow (A-06).
- Fig. 4b left-handed value at 10 K (1.64×10⁸ V/A²) differs from Fig. 2e at 45° (1.28×10⁸) by 28%.
- The text cites Fig. 3c for the dipole (it is 3d); Eq. (1) lacks ħ²; "eqation.1"; two notes are numbered S2 in the Supporting Information list; the Suppl. Fig. 3 title says cross-axial but shows in-plane data; the Fig. 2b scale bar has no length.

## 6. References

Sodemann and Fu support Eq. (1) [C-001]. Suárez-Rodríguez et al. support the tensor and scaling form, but their side-jump conclusion rests on a different coefficient pattern [C-003]. Cheng et al. support the description of in-plane work [C-004]. Niu et al. [C-005] and Nomoto et al. [C-006] were read as abstracts and measure other effects. Dong and Ma describe a handedness method with more information than the paper shows [C-007]. Du et al. give the scaling form but not the sign rule drawn from it [C-008]. The statement on circular photogalvanic effect cites a study of second-harmonic response of insulators [C-010], which by its abstract supports a narrower point. Kim et al. report the quantum-metric measurement cited [C-011]. Not cited: the first-principles BCD study of p-Te [C-002].

## 7. Methods

Sound: quadratic current scaling; a well-chosen cross-axial geometry; a hybrid-functional, spin-orbit calculation that obeys symmetry. Gaps: model misfit and missing geometry; no spurious-signal controls; handedness not verifiable; scaling analysis not able to separate mechanisms; Eq. (4); inconsistent linear transport; no data statement.

## 8. What would settle the open questions

1. Carrier density, thickness and ρ for each device, with the calculated D at that density. (smallest set, with 2 and 3)
2. Separation of intrinsic and extrinsic parts with disorder varied independently, with uncertainties. (smallest set)
3. Corrected Eq. (4), and device inputs with a model that fits the angle dependence. (smallest set)
4. Frequency, phase, lead-reversal and contact checks.
5. STEM tilt series on the measured devices; more devices of each handedness.
6. Raw ρ_l(T) and corrected coefficient tables.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| G-01: BCD observed via cross-axial NHE | not established |
| C-03: transverse response reverses with chirality | established in part |
| C-05: chi_yxz exceeds chi_xxx more than twofold | established in part |
| C-06: ratio indicates strong BCD contribution | not established |
| D-03: calculated BCD reverses between enantiomers | established |
| D-04: calculation attributes the behaviour to the texture | established in part |
| E-04: extracted dipole within calculated range | contradicted |
| F-06: intrinsic BCD dominates | not established |
| G-02: symmetry-selective probe of quantum geometry | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Form of the BCD tensor | 1 | Supported | none | High |
| A-02 | BCD selection rule | 1 | Supported | none | High |
| A-03 | Tensor form | 1 | Supported | none | High |
| A-04 | Angle-resolved extraction route | 2 | Partially Supported | Minor | Medium |
| A-05 | Prior work and the BCD | 1 | Partially Supported | Minor | High |
| A-06 | Access to quantum geometry | 2 | Partially Supported | Minor | High |
| B-01 | Handedness assignment | 2 | Unsupported | Major | Medium |
| C-01 | Quadratic current scaling | 1 | Supported | none | High |
| C-02 | Fit of the angular dependence | 2 | Contradicted | Major | High |
| C-03 | Sign reversal between devices | 2 | Partially Supported | Major | Medium |
| C-04 | Magnitudes in the two devices | 1 | Supported | none | Medium |
| C-05 | The ratio of chi_yxz to chi_xxx | 2 | Partially Supported | Major | Medium |
| C-06 | Ratio as evidence for the BCD | 3 | Unsupported | Critical | High |
| C-07 | Extracted chi_yxz | 2 | Cannot Evaluate | Major | Medium |
| C-08 | Extracted chi_xxx | 2 | Partially Supported | Minor | Medium |
| D-01 | Hedgehog texture | 3 | Partially Supported | Major | Medium |
| D-02 | Texture reversal between enantiomers | 1 | Supported | none | High |
| D-03 | Calculated sign reversal | 1 | Supported | none | High |
| D-04 | Calculation as explanation of the data | 3 | Partially Supported | Major | Medium |
| E-01 | Relation between field and dipole | 2 | Contradicted | Minor | High |
| E-02 | Scattering times | 2 | Partially Supported | Major | Medium |
| E-03 | Extracted dipole values | 2 | Contradicted | Minor | High |
| E-04 | Comparison with the calculation | 2 | Contradicted | Critical | High |
| F-01 | Resistivity versus temperature at 45° | 2 | Contradicted | Major | High |
| F-02 | Quadratic scaling fit | 1 | Supported | none | High |
| F-03 | Tabulated scaling coefficients | 2 | Contradicted | Minor | High |
| F-04 | Sign reversal of coefficients | 2 | Partially Supported | Minor | Medium |
| F-05 | Sign argument against side jump | 3 | Unsupported | Major | High |
| F-06 | Dominance of the intrinsic term | 3 | Unsupported | Critical | High |
| F-07 | In-plane side-jump attribution | 2 | Unsupported | Major | High |
| F-08 | No intrinsic term in-plane | 1 | Supported | none | High |
| G-01 | Observation of the BCD | 3 | Unsupported | Critical | High |
| G-02 | Cross-axial transport as a probe | 3 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | I. Sodemann, L. Fu, Quantum nonlinear Hall effect induced by Berry curvature dipole in time-reversal invariant materials, Physical Review Letters 115, 216806 (2015) | full_text | confirmed |
| C-002 | S. S. Tsirkin, P. Aguado Puente, I. Souza, Gyrotropic effects in trigonal tellurium studied from first principles, Physical Review B 97, 035158 (2018) | full_text | confirmed |
| C-003 | M. Suárez-Rodríguez et al., Odd nonlinear conductivity under spatial inversion in chiral tellurium, Physical Review Letters 132, 046303 (2024) | full_text | confirmed |
| C-004 | B. Cheng et al., Giant nonlinear Hall and wireless rectification effects at room temperature in the elemental semiconductor tellurium, Nature Communications 15, 5513 (2024) | full_text | confirmed |
| C-005 | C. Niu et al., Tunable chirality-dependent nonlinear electrical responses in 2D tellurium, Nano Letters 23, 8445 (2023) | abstract | confirmed |
| C-006 | T. Nomoto et al., Observation of the nonlinear chiral thermoelectric Hall effect in tellurium, Nature Physics 21, 1920 (2025) | abstract | confirmed |
| C-007 | Z. Dong, Y. Ma, Atomic-level handedness determination of chiral crystals using aberration-corrected scanning transmission electron microscopy, Nature Communications 11, 1588 (2020) | full_text | confirmed |
| C-008 | Z. Z. Du et al., Disorder-induced nonlinear Hall effect with time-reversal symmetry, Nature Communications 10, 3047 (2019) | full_text | confirmed |
| C-009 | Q. Ma et al., Observation of the nonlinear Hall effect under time-reversal-symmetric conditions, Nature 565, 337 (2019) | full_text | confirmed |
| C-010 | M. S. Okyay et al., Second harmonic Hall responses of insulators as a probe of Berry curvature dipole, Communications Physics 5, 303 (2022) | abstract | confirmed |
| C-011 | S. Kim et al., Direct measurement of the quantum metric tensor in solids, Science 388, 1050 (2025) | abstract | confirmed |

## Appendix C: Limits of this review

- The journal version (ACS Nano) and its supporting file were not read; this review is of arXiv v1.
- No raw data exist to check; values read from figures or digitised from embedded images carry the stated reading uncertainties.
- C-005, C-006, C-010 and C-011 were read as abstracts.
- The Fermi-level estimate assumes a parabolic band and a 50 nm thickness.
- The lead polarity and axis convention are unstated, so absolute signs could not be checked.
