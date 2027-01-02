# Review of "Photon Momentum Enabled Symmetry Breaking and Nonlinear Photocurrents in the Centrosymmetric Dirac Semimetal PdTe"

| | |
|---|---|
| Paper | arXiv:2605.11113v1 |
| Notices on the paper | none found (arXiv abstract page, 2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports polarization-resolved photocurrents in PdTe films and says that photon momentum breaks inversion symmetry, that surface photogalvanic, shift and photon-drag currents are separated, and that the helicity current has a bulk part. The measured facts that stand are currents that follow waveplate angle, with a helicity term that is odd in the angle of incidence, vanishes at normal incidence and is much weaker in the other plane of incidence. The mechanisms are not established: those facts are shared by surface, bulk and photon-drag sources, and no measurement separates them. The figures also disagree with each other (angle sign, L1 values, half-wave-plate coefficients), and a transverse term assigned to photon drag is forbidden for it by symmetry if the film has the expected mirror.

**In plain language.** Shining laser light on thin PdTe films at a slant produces a small current that changes with the light's polarization. That observation is credible. The paper's explanation, that the push of the light's momentum creates it, has not been tested against other common explanations. Several plots and labels also need correcting before the numbers can be relied on.

## 2. What the paper establishes

- Polarization-dependent currents at oblique incidence, sampled densely at 21 angles, two planes of incidence and both signs of angle, with QWP traces that repeat every 180 degrees and follow a four-term form closely (B-05, B-07).
- The helicity term C vanishes at normal incidence and is odd in the angle (C-01), and falls by a factor of about 7 when the plane of incidence contains the contacts (C-05, C-06). The linear terms are odd in the angle too (D-01).
- The film-to-film increase of C over three nominal thicknesses is a measured trend, without uncertainties (C-08).
- The theory the paper cites does allow photon-drag currents in centrosymmetric crystals (A-04), and a related effect is reported in PtSe2.
- Method done well: beam placed at the device centre with awareness of the thermoelectric signal, lock-in detection, a power series and a second waveplate configuration were all included, although each has the problems below.

## 3. Main problems

### 3.1 Critical

#### I-1: Nothing isolates photon momentum (E-01, D-09, E-02)

Oblique incidence changes the in-plane photon momentum and, at the same time, gives the field an out-of-plane component, both proportional to sin(theta). Zero at normal incidence and odd parity therefore follow for surface or interface photogalvanic currents as well as for photon drag. Mikheev et al. state that the two have almost indistinguishable polarization and angle dependences [C-006]. No measurement reverses or changes the momentum with the interfaces and fields fixed, and no size estimate or PdTe calculation is compared with the data. No quantum-geometric quantity is extracted (E-02). To resolve: front- against back-side illumination on a characterized film, or a photon-energy series compared with a calculated photon-drag tensor.

#### I-2: Helicity mechanisms and surface states are not separated (C-03, C-04)

The two-sine fit to C(theta) is offered as CPGE plus circular photon-drag shift current, but both have the same symmetry, the two amplitudes are not printed, and the departure from a pure sine can come from optics: a one-amplitude curve, t_s t_p sin(theta_internal), fits the digitized points nearly as well for a low assumed index (rms 0.029 against 0.027 nA cm^2/W at 1.5), though not for a high one (0.038 at 5). The assignment to spin-polarized surface states rests on parity and on the plane-of-incidence test, which any in-plane isotropic source passes. The cited PdTe Fermi arcs are on the (010) side surface, and their authors say they cannot be observed on (001) [C-003]; the films' orientation is not reported. To resolve: as I-1, plus film orientation and surface modification or capping.

#### I-3: Thickness series does not show a bulk or a strain-free origin (C-09, C-10, C-08)

Three nominal thicknesses, one value each, with no measured thickness, absorption, conductivity, strain or device geometry. An increase with thickness can come from absorbed power, film quality or thermal response, so it does not place the source in the bulk, and a bulk source would not by itself be photon drag. The strain argument compares with another material's trend [C-010, abstract only] and measures no strain. To resolve: several devices per thickness, absorption-normalized C over a wider range, and XRD strain.

### 3.2 Major

#### I-4: Angle sign, L1 values and HWP coefficients are inconsistent (C-02, D-08)

Fig. 3 carries the opposite sign of theta to Figs. 2, 4 and 5a: its values at -50 degrees match the trace labelled +50. L1 at one nominal condition reads about 0.12, 0.18 and 0.23 nA cm^2/W in the traces, Fig. 4c and Fig. 5b.

![Fit values from Fig. 2 traces against Fig. 3 points, and Fig. 5a values against power](figures/angle_sign_and_power.png)

*What to look at: in the first three panels the two sets have opposite signs at every angle label; in the last, the Fig. 5a amplitudes are proportional to power, as a current would be (see B-09 in section 4). Redrawn by the reviewer from values digitized from Figs. 2, 3 and 5a of Nath et al., arXiv:2605.11113v1.*

Fig. 7a assigns A and B opposite to the stated formula. The QWP and HWP runs give currents of opposite sign for the same P-polarized state at theta = -50, phi = 90 (about -0.54 and +0.23), so the claimed mutual confirmation holds only as a qualitative trend. To resolve: define angles and signs, replot, and repeat QWP and HWP scans back to back.

#### I-5: Terms that the film's response should not contain, and no thermal control (D-04, B-03)

The measured current is transverse to the plane of incidence at phi = 0. For a film with the y -> -y mirror, only the sin4a and helicity terms can be transverse; cos4a and constant terms cannot. Xie and Nagaosa's tensors say the same [C-001]. Yet in the traces and Fig. 4c L2 is larger than L1, and it is assigned to linear injection and photon drag, using an angle form that belongs to the current along the momentum. McIver et al. traced such L2 to absorption modulating the constant current D [C-005]. They also suggested transverse photon drag from the anisotropic bulk bands of Bi2Se3 as its origin; that reply needs crystal axes that break the mirror, which is not shown for these films. Here a polarization-independent current of about 1.2 nA cm^2/W remains at normal incidence, about twice the largest C in the same angle series, and no position scan is shown. This finding assumes the mirror; orientation is not reported. To resolve: position maps, absorptivity against waveplate angle, and an in-plane sample rotation.

#### I-6: Films are not characterized (B-01)

No phase, composition, orientation, thickness or transport data. Every symmetry argument, the Fermi-arc argument and the thickness series depend on them. To resolve: XRD, composition, thickness and resistivity.

#### I-7: L1 assigned to the surface photogalvanic effect on angle dependence alone (D-03)

The paper's own source says this dependence is shared with photon drag [C-006]. To resolve: a variable that distinguishes them, such as wavelength or surface roughness.

## 4. Minor and cosmetic points

- A-01 (Minor): Inversion symmetry alone forbids the bulk electric-dipole term; time reversal is not what does it.
- A-03 (Minor): The abstract gives a surface-state explanation and no optical symmetry breaking; the full text was not available.
- A-05 (Cosmetic): The cited study is on centrosymmetric PtSe2, as its title says.
- B-02 (Minor): Text and Fig. 1 name different substrates.
- B-04 (Minor): The scan is described but not shown.
- B-06 (Minor): Equivalent P settings give different currents, a term Eq. (1) omits and the optics do not allow.
- B-08 (Minor): The polar legends are exchanged relative to the Cartesian traces.
- B-09 (Minor): Fig. 5b is labelled current/intensity yet rises in proportion to power. The caption calls it photocurrent, so the label is probably wrong and linearity holds; the units and the definition of intensity need correcting.
- C-07 (Minor): Holds at small angle; optical transmission factors change it at the angles used.
- D-02 (Minor): Roughly sinusoidal, but residuals are systematic and the values disagree between figures.
- D-05 (Minor): The constant term of a QWP scan includes half of the s-p anisotropy.
- D-06 (Minor): The printed value is about half of the plotted line and points.
- D-07 (Minor): The "HWP angle" axis is really the polarization azimuth, as the arrows show (a second-order signal behind a half-wave plate repeats every 90 degrees of plate angle), and the formula omits a constant.
- E-03 (Minor): No device metric supports the outlook.
- Text cross-references: the setup is cited as Fig. 2(a) (it is Fig. 1); panels "Fig. 2(d,e)" do not exist; the HWP fit is called Eq. (2) in a caption but is not displayed as one; "usinh" in the Fig. 7 caption.

## 6. References

Supports: [21], [33] (C-002, C-008). Supports in part: [22], whose symmetry also excludes the paper's transverse L2 in a film with the mirror (C-001); [23], [24], whose Fermi arcs are on a side surface (C-003, C-004); [31], which says its angle dependence does not identify the mechanism (C-006); [32], centrosymmetric and not "acentrosymmetric" (C-007); [25] supports the plane-of-incidence test; it traces its L2 to absorption modulating D, of bulk origin and possibly photon drag (C-005). Could not access beyond the abstract: [14], [12], [30] (C-009, C-010, C-011).

## 7. Methods

- Decomposition: dense, smooth data and a standard Fourier form; undefined sign conventions, a disallowed cos2a term, and no residuals or parameters.
- Films: no characterization.
- Backgrounds: centring only; no position map or absorptivity.
- Normalization: definition of intensity and current density missing; power series inconsistent with its label. The size cannot be checked: a rough momentum-transfer estimate (methods Topic 4, all inputs assumed) gives about 0.1 nA, while the signal is about 0.6 nA if the axis is really current, or about 300 nA if it is a ratio applied to a 40 mW, 100 um spot.
- Angle analysis: optics inside the film ignored.
- Thickness and replication: one point per thickness; number of devices not given.
- Data: on request; no code.

## 8. What would settle the open questions

Smallest set for the Critical findings: items 1 to 3.

1. Front- against back-side illumination (transparent sapphire allows it), with transfer-matrix fields: separates momentum-driven from interface-field-driven currents (I-1, I-2).
2. XRD, composition, measured thickness, resistivity and strain of each film (I-2, I-3, I-6).
3. Several devices per thickness, absorption-normalized, over a wider thickness range (I-3).
4. Corrected and defined angle axes and signs, and raw current against power (I-4, B-09).
5. Position maps, absorptivity against waveplate angle, in-plane rotation (I-5).
6. A calculated photon-drag tensor for PdTe at 691 nm with an absolute size, compared with the data (I-1).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: photon momentum acts as the symmetry-breaking mechanism | not established |
| C-03: CPGE and photon-drag shift currents coexist and are resolved | not established |
| C-01: C vanishes at normal incidence and reverses with angle | established |
| C-04: C reflects coupling to spin-polarized surface states | not established |
| C-08: C scales with thickness | established in part |
| C-09: a bulk contribution enabled by momentum transfer | not established |
| C-10: not from strain | not established |
| D-09: linear terms are photon drag | not established |
| E-02: access to quantum geometric tensors | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Symmetry selection rule | 1 | Partially Supported | Minor | High |
| A-02 | Cd3As2 helicity-dependent current | 1 | Supported |  | Medium |
| A-03 | Optical fields break symmetry in Cd3As2 | 2 | Cannot Evaluate | Minor | Medium |
| A-04 | Photon drag allows currents in centrosymmetric crystals | 1 | Supported |  | High |
| A-05 | THz study described as acentrosymmetric | 1 | Contradicted | Cosmetic | High |
| B-01 | Films are stoichiometric, centrosymmetric PdTe | 2 | Unsupported | Major | High |
| B-02 | Substrate | 1 | Contradicted | Minor | High |
| B-03 | Thermoelectric background reduced by centring the beam | 2 | Unsupported | Major | High |
| B-04 | Reversal of current with spot position | 1 | Cannot Evaluate | Minor | High |
| B-05 | Period of the QWP traces | 1 | Supported |  | High |
| B-06 | Traces described by Eq. (1) | 1 | Partially Supported | Minor | High |
| B-07 | Amplitude grows with angle | 1 | Supported |  | High |
| B-08 | Polar panels show the same data | 1 | Contradicted | Minor | High |
| B-09 | Second-order, linear power regime | 2 | Partially Supported | Minor | Medium |
| C-01 | C vanishes at normal incidence and is odd in angle | 1 | Supported |  | High |
| C-02 | Fitted amplitudes against angle | 2 | Contradicted | Major | High |
| C-03 | CPGE and circular photon-drag shift current separated | 3 | Unsupported | Critical | High |
| C-04 | C reflects surface spin states | 3 | Unsupported | Critical | High |
| C-05 | Suppression of C in the y-z plane | 1 | Supported |  | High |
| C-06 | Suppression fits surface states | 1 | Supported |  | High |
| C-07 | Expected angle laws | 2 | Partially Supported | Minor | Medium |
| C-08 | C grows with thickness | 2 | Partially Supported | Major | High |
| C-09 | Thickness trend establishes a bulk contribution | 3 | Unsupported | Critical | High |
| C-10 | Not from strain | 2 | Unsupported | Critical | Medium |
| D-01 | Linear terms odd in angle | 1 | Supported |  | High |
| D-02 | L1 follows sin(theta) | 2 | Partially Supported | Minor | High |
| D-03 | L1 assigned to the surface photogalvanic effect | 2 | Unsupported | Major | High |
| D-04 | L2 assigned to linear injection and photon drag | 2 | Contradicted | Major | Medium |
| D-05 | D is a polarization-insensitive background | 1 | Contradicted | Minor | High |
| D-06 | Value of D | 1 | Contradicted | Minor | High |
| D-07 | Half-wave-plate traces follow a two-term form | 2 | Partially Supported | Minor | High |
| D-08 | HWP and QWP analyses agree | 2 | Partially Supported | Major | High |
| D-09 | Linear currents are photon drag | 3 | Unsupported | Critical | High |
| E-01 | Photon momentum breaks the symmetry | 3 | Unsupported | Critical | High |
| E-02 | Access to quantum geometry | 3 | Unsupported | Critical | High |
| E-03 | Route to devices | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Xie, Nagaosa, Photon-drag photovoltaic effects and quantum geometric nature, Proceedings of the National Academy of Sciences 122, e2424294122 (2025) | full_text | confirmed |
| C-002 | Shi, Zhang, Chang, Song, Geometric photon-drag effect and nonlinear shift current in centrosymmetric crystals, Physical Review Letters 126, 197402 (2021) | full_text | confirmed |
| C-003 | Yang et al., Coexistence of bulk-nodal and surface-nodeless Cooper pairings in a superconducting Dirac semimetal, Physical Review Letters 130, 046402 (2023) | full_text | confirmed |
| C-004 | Chapai et al., Evidence for unconventional superconductivity and nontrivial topology in PdTe, Scientific Reports 13, 6824 (2023) | full_text | confirmed |
| C-005 | McIver, Hsieh, Steinberg, Jarillo-Herrero, Gedik, Control over topological insulator photocurrents with light polarization, Nature Nanotechnology 7, 96 (2012) | full_text | confirmed |
| C-006 | Mikheev, Saushin, Styapshin, Svirko, Interplay of the photon drag and the surface photogalvanic effects in the metal-semiconductor nanocomposite, Scientific Reports 8, 8644 (2018) | full_text | confirmed |
| C-007 | Cheng et al., Giant photon momentum locked THz emission in a centrosymmetric Dirac semimetal, Science Advances 9, eadd7856 (2023) | full_text | confirmed |
| C-008 | Ma et al., Observation of the nonlinear Hall effect under time-reversal-symmetric conditions, Nature 565, 337 (2019) | full_text | confirmed |
| C-009 | Wang et al., Spatially dispersive helicity-dependent photocurrent in Dirac semimetal Cd3As2 nanobelts, Physical Review B 108, 165405 (2023) | abstract | confirmed |
| C-010 | Liang et al., Strain-induced circular photogalvanic current in Dirac semimetal Cd3As2 films epitaxied on a GaAs(111)B substrate, Nanoscale 14, 2383 (2022) | abstract | confirmed |
| C-011 | Gurevich, Laiho, Photomagnetism of metals: microscopic theory of the photoinduced surface current, Physical Review B 48, 8307 (1993) | abstract | confirmed |

## Appendix C: Limits of this review

- [14], [12] and [30] were read as abstracts only. [21] to [25] and [33] were read as arXiv preprints; the published versions were not opened. Searches are recorded in the reference files.
- Checklist-card benchmarks and the paper's background references were not opened; no finding rests on them.
- Values from figures were digitized by the reviewer (about +/-0.02 to 0.03 nA cm^2/W); raw data are not public. Where figures disagree, this review cannot tell which is correct, and draws no conclusion about how the disagreement arose.
- The index values used in the Fresnel-type comparison are assumed; optical constants of these films are unknown.
- The symmetry argument assumes the films have an in-plane mirror (true for polycrystalline or c-axis films of this structure); orientation is not reported.
- No supplementary material exists or was referred to.
