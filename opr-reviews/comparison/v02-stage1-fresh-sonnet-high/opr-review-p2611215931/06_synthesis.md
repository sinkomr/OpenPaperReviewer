# Review of "Electrostatic and magnetic control of the anomalous Josephson phase in ferromagnetic hybrid junctions"

| | |
|---|---|
| Paper | arXiv:2611.21593, v1 (16 Nov 2026), with the Supplemental Material included in the PDF |
| Notices on the paper | none found (arXiv abstract page opened on 2026-12-17: no correction, expression of concern or retraction; no ancillary files) |
| Review | standard; 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0-dev (commit 3f77e34), unmodified |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Verification note: the outside sources were checked as far as they were opened in this run (see Appendix B). Five sources the review mentions (C-016, C-018 to C-021) were confirmed only as bibliographic records and are unverified; no verdict of Contradicted or severity of Critical rests on any outside source. Most full texts were read in the relevant passages, not end to end.

## 1. Summary

The paper reports phase-sensitive interferometry on two InAs/EuS/Al nanowire junctions with a non-magnetic reference. In the main device the interference pattern shifts continuously and hysteretically with axial field by an excursion of about 2.1 pi (Fig. 3) to 2.5-2.7 pi (Fig. 2c), leaves a zero-field remanent offset of about 0.8 pi between sweep directions, can be gate-tuned by about a factor of 4 with the back gate, and goes with a zero-field diode efficiency of -21% in the isolated junction. Simulations give a calculated Rashba coupling whose gate trends have the same sign as the measured response, from which the paper suggests a central role of spin-orbit coupling. The experimental observation of a continuous, hysteretic, gate-tunable shift of the pattern stands, and the contrast with the abrupt 0-pi switching of an earlier device (C-001) is real. What does not stand as written is the mechanistic attribution and the strength of the "platform" conclusion: the simulation agrees only in sign, in one device, with a calculated change of about 20% against a measured factor of 4; the model needs a transverse exchange component that is assumed and not shown (whereas the applied field is axial); the model phase is more than an order of magnitude smaller than the measured one; the second device has an opposite plunger-gate trend that is explained without a calculation; and the programmable phase is shown only as a 0.4 pi difference in one device. The single most important reason is the step from sign-level agreement to "central role".

**In plain language.** The authors put a thin magnet layer next to a superconducting nanowire junction and show that the quantum phase across the junction can be shifted smoothly by sweeping a magnetic field, stays shifted when the field is removed, and can be changed by voltages on nearby gates. These measurements look solid. What the paper does not show is why the voltage changes the shift: their computer model points in the same direction as the data but is much smaller in size, and a second sample behaves partly differently. The claim that this makes a ready-to-use tunable phase element is therefore a promising first demonstration, not an established platform.

## 2. What the paper establishes

- The device and basic transport are as described: a superconducting window of about +/-110 mT with hysteretic subgap structure and a gap of about 110 ueV from multiple Andreev reflection, consistent with the paper's own table value of the Al gap (B-02, B-03; the claim that the gap reduction comes from magnetic proximity is only partly supported, B-04).
- The interference period of 0.46 mT corresponds to one flux quantum through a loop of about 4.5 um^2 (C-01); the pattern shifts along H_perp with axial field (C-04).
- The shift is continuous and hysteretic and leaves distinct branches at zero field (C-05, C-07): about 35 points per sweep on smooth curves, saturating plateaus at +/-40 mT that also bound the effect of a linear field cross-talk, and a similar curve on a second device (G-01).
- It is reasonable to read this as a gate-tunable, mostly electronic phase shift of the target junction relative to the reference (C-09, medium confidence): the gate dependence (excursion 2.1 pi at VBG = 10 V against 0.5 pi at -7 V) cannot come from a gate-independent magnetic flux, which leaves at most about 0.5 pi (my inference, assuming additivity) for stray-flux effects.
- The contrast with the abrupt pi-to-0 switching of an earlier EuS-nanowire interferometer is supported by that work (C-06, H-01; C-001).
- The back-gate series shows a large suppression (D-02) and the plunger-gate series a weaker, monotonic opposite trend (D-04) in device 1.
- A sizeable zero-field nonreciprocity is measured (E-01), consistent with the quoted -21% and with the offset correction of the cited work being far smaller than the asymmetry.
- The simulation setup and its stated trends of alpha are reproduced by the paper's own figures (F-01 to F-03, F-06, F-07, F-09), and the cited links between the diode effect, higher harmonics and phi0 are in the sources (A-05).
- Methods done well: a reference-referenced interferometer with raw maps shown (Fig. 2a,b, Fig. 3 insets), both sweep directions after polarization, a second device, a gap extracted from several Andreev-reflection orders with a separate tunnelling check, a documented simulation (equations, parameters, code package), and an explicit statement that the simulated gate scale is not quantitative.

## 3. Main problems

### 3.1 Critical

None. No headline claim is contradicted or wholly unsupported on the evidence shown.

### 3.2 Major

**M1. The attribution to spin-orbit coupling (F-04, F-05, F-08, G-05, with G-04; abstract's last sentence).** The calculated alpha has the same sign of response as delta-phi0 for each gate in device 1 (two sign comparisons). It differs in size: alpha changes about 20% per gate step (7.1 to 8.5 to 10.3 meV nm, Fig. 4a), delta-phi0 by a factor of 4 (back gate) and about 10% (plunger gate, Fig. 3b), and the paper's own model has phi0 roughly proportional to alpha (Fig. 7c, read from a log axis); over the whole colour scale of Fig. 4(a) alpha spans only a factor of about 2 (6 to 12 meV nm), so a 4-fold change cannot follow from alpha alone by that relation. The calculated exchange field falls with VBG, "opposite to the measured trend" (SM p. 12); alpha times h_ex changes by only 2% between the first two labelled points. The model phase is -0.12 pi against a measured excursion of 2.1-2.7 pi, a gap the paper does not discuss. The model requires an exchange component along y, which is an assumed input (B = (0.1, 0.1, 0) meV); the cited theory (C-007) finds no effect in its Rashba model for a field along the wire, which is what the experiment applies, and the proposed origin (noncollinear EuS magnetization, F-08) has no measurement behind it. Device 2 shows the opposite plunger-gate trend and the paper explains it by the shell orientation without simulating device 2 (G-04), while the orientation of device 1 is itself inferred from a micrograph (G-05). Resolved by: the simulated phase (alpha, h_ex and Delta together, in the junction geometry) on the experimental gate axes for both devices.

**M2. Strength and interpretation of the gate control (D-05, G-02, D-06).** The back-gate effect is large in device 1 (about 4-fold) and about 20% in device 2 (two points, no error bars). The interpretation as sensitivity to the "transverse electronic structure" rests on the simulation and on the contrast between two gates, without any measured density or subband occupation. The paper's own model identifies lead-versus-junction chemical potential and the number of occupied modes as alternatives (mu_S = mu_N reduces phi0 about six-fold; the phase needs at least two modes). Resolved by: the density or subband occupation at each gate point and a full gate series with error bars on device 2 (the current ratios and junction-gate voltages would also help, D-01).

**M3. Programmability and "platform" (C-08, H-02).** The programmed quantity is a difference between two prepared remanent offsets, rising to about 0.4 pi (Fig. 5b, one device) with a baseline of about 0.1 pi at zero excursion; no retention, repeat-cycle or second-device data are given, although the phase battery is a memory-like claim; and a previous magnetically polarized InAs phase battery exists (C-014). "Establish ... as a platform" goes beyond two devices at 20 mK with differing gate behaviour. Resolved by: repeated write-read cycles with time series and several devices.

## 4. Minor and cosmetic points

- D-01: the compensation that keeps the current ratio constant is described but not quantified (ratios and junction-gate voltages are not given); for sinusoidal relations the pattern position does not depend on the ratio, so this mainly affects the pattern shape.
- G-04: the opposite plunger-gate trend of device 2 is attributed to the shell orientation by a qualitative argument, with no simulation of device 2.
- C-03: a sinusoid is fitted to a visibly skewed pattern (Fig. 2b); only the positive branch is analysed and screening by the loop inductance is not discussed, so the numerical values of delta-phi0 carry unquantified systematic error (the pattern shift itself does not).
- D-03: the excursion at VBG = 10 V, VPG = 5 V is about 2.13 pi in Fig. 3 but reads about 2.5-2.75 pi in Fig. 2(c), stated to be at the same gates (Q-2).
- E-02, E-03: the "independent evidence for intrinsic symmetry breaking" from the diode effect rests on the reference being fully depleted (its residual critical current is not given) and on the offset correction; the sign reversal of the diode efficiency with magnetization, which would settle the origin, is not shown.
- A-03: the cited theory applies to a field component along the spin-orbit axis; the paper does not say that the applied axial field lacks one. A-04: [35] and [48] support the existence of stray fields and an orbital diode mechanism, not a stray-field phase shift; the stray flux through the loop is not estimated although it is the main alternative to the spin-orbit explanation.
- A-02: 0-pi switching is reported in [41] only; [42] and [43] show domain-dependent superconductivity.
- B-04: the "reduced gap" has no same-batch EuS-free control with a 20 nm Al shell.
- Fig. 1 caption gives VPG = -5 V while the other main-text figures give +5 V (Q-1); Fig. 3(a) shows no visible error bars although the caption describes them (Q-13).
- No data and code availability statement is given.
- Reference notes: [44] was cited as v1 (title "Voltage-tunable field-free Josephson diode"); the current v2 carries a different title. Errata exist for [17] and [48] (reasons not read). A Matters Arising disputes the interpretation of [39], which the paper cites only for spin-split states.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns were given.

## 6. References

- Supports the use made of it: [21] and [46] (link between diode effect and anomalous phase, A-05); [41] (abrupt 0-pi switching, C-06, H-01); [44] (field-free diode effect and offset procedure, E-01); [47] (interference mechanism, with its flux-bias condition).
- Supports in part: [14] (the mechanism is for a field component along the spin-orbit axis; a field along the wire gives no effect in its model, A-03); [35] and [48] (stray field and orbital mechanism exist, neither treats a stray-field phase shift, A-04); [42] and [43] (domain-dependent superconductivity; no 0-pi switching, A-02, F-08).
- Not opened: [39], [30], [37], [33], and the Al-gap reference of Table I (marked unverified; Appendix B).

## 7. Methods

Interferometry (Topic 1): sound for existence and sign of the shift; numerical phase has unquantified systematic error. Gate-series protocol (Topic 2): a gap (compensation not quantified, which matters little for sinusoidal patterns; no saturation check at each point; no visible error bars in Fig. 3a). Magnetic-state control (Topic 3): sound for hysteresis, with the plateau bounding cross-talk; gaps in retention, alignment uncertainty and the state before the diode measurement. Alternatives for the origin (Topic 4): partly sound (gating, hysteresis, diode); no stray-flux estimate and no EuS-free control. Diode measurement (Topic 5): sound for the measured asymmetry; artefact tests and magnetization reversal not shown here. Gap and transport (Topic 6): sound. Simulations (Topic 7): described and documented, but compared with experiment by sign only. Replication and statistics (Topic 8) and availability (Topic 9): gaps.

## 8. What would settle the open questions

1. A simulated phase on the experimental gate axes (alpha, h_ex, Delta together, junction geometry), for both devices, showing the opposite plunger-gate trend of device 2 (M1).
2. A measurement or calculation that shows a transverse exchange component in the measured geometry (magnetometry or the real shell geometry in the model) (M1, F-08).
3. A stray-flux estimate for the loop, and the same protocol on an EuS-free interferometer, to bound the non-electronic part of the shift (C-09, A-04).
4. Density or subband characterization at each gate point, the current ratios and junction-gate voltages, and a full device-2 gate series with error bars (M2, D-01).
5. Repeat write-read cycles and retention of the programmed offset, on more than one device (M3).
6. The diode efficiency after saturation in both field directions, the residual current of the depleted reference and the applied offset correction (E-02, E-03).
7. The excursion extracted from both current polarities and an alternative fit, and the reconciliation of Fig. 2(c) with Fig. 3 (C-03, D-03).

The smallest set that would resolve the Major findings M1 to M3: items 1, 2, 4 and 5. There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-05: "the phase offset evolves continuously between opposite saturated values" | established |
| C-07: hysteretic branches and a remanent phase bias at zero field | established |
| C-08: remanent bias programmable, a Josephson phase battery | established in part |
| C-09: a continuously evolving anomalous Josephson phase | established |
| D-05: gating strongly modifies the phase response, revealing sensitivity to the transverse electronic structure | established in part |
| F-04: calculated alpha follows the measured gate-dependent response | established in part |
| F-05: suggesting a central role of spin-orbit coupling | established in part |
| H-01: going beyond discrete 0-pi switching | established |
| H-02: ferromagnetic hybrid nanowires established as a platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | phi0 observed in dots, topological insulators and semiconductor-superconductor structures | 1 | Supported | none | Medium |
| A-02 | prior EuS-nanowire experiments | 1 | Partially Supported | Cosmetic | Medium |
| A-03 | mechanism statement for phi0 | 1 | Partially Supported | Minor | High |
| A-04 | stray-field orbital contribution | 1 | Partially Supported | Minor | Medium |
| A-05 | link between diode effect and phi0 | 1 | Supported | none | Medium |
| B-01 | junction definition leaving EuS intact | 1 | Supported | none | Medium |
| B-02 | superconducting window of about +/-110 mT | 1 | Supported | none | High |
| B-03 | gap of 110 ueV from multiple Andreev reflections | 1 | Supported | none | Medium |
| B-04 | magnetic proximity from reduced gap and hysteretic subgap structure | 1 | Partially Supported | Minor | Medium |
| C-01 | oscillation period of 460 uT equals one flux quantum | 1 | Supported | none | High |
| C-02 | asymmetric regime makes modulation sensitive to the target | 1 | Supported | none | Medium |
| C-03 | phase extracted by a sinusoidal fit to the switching-current pattern | 2 | Partially Supported | Minor | Medium |
| C-04 | shifts of the interference pattern with axial field | 1 | Supported | none | High |
| C-05 | continuous evolution between saturated values | 2 | Supported | none | High |
| C-06 | contrast with abrupt 0-pi transitions of [41] | 2 | Supported | none | Medium |
| C-07 | hysteresis and remanent phase bias | 2 | Supported | none | High |
| C-08 | programmable remanent bias and phase battery | 2 | Partially Supported | Major | Medium |
| C-09 | the shift is a continuously evolving anomalous Josephson phase of the target junction | 2 | Supported | none | Medium |
| D-01 | compensation to keep the switching-current ratio constant | 1 | Partially Supported | Minor | Medium |
| D-02 | suppression to at most pi/2 at VBG = -7 V | 2 | Supported | none | Medium |
| D-03 | excursion of about 2 pi at VBG = 10 V | 2 | Partially Supported | Minor | Medium |
| D-04 | weaker, systematic enhancement with decreasing plunger-gate voltage | 2 | Supported | none | Medium |
| D-05 | strong gate control revealing sensitivity to transverse electronic structure | 2 | Partially Supported | Major | Medium |
| D-06 | dependence on the spatial distribution of states, not only carrier density | 2 | Partially Supported | Minor | Medium |
| E-01 | diode efficiency of -21% at zero field | 1 | Supported | none | Medium |
| E-02 | nonreciprocity in the isolated junction cannot come from interference | 2 | Partially Supported | Minor | Medium |
| E-03 | field-free diode as additional evidence of intrinsic symmetry breaking | 2 | Partially Supported | Minor | Medium |
| F-01 | Schrodinger-Poisson simulation on equal footing | 1 | Supported | none | Medium |
| F-02 | calculated alpha responds oppositely to the two gate geometries | 2 | Supported | none | Medium |
| F-03 | states shift away from Al with VBG, raising alpha | 2 | Supported | none | Medium |
| F-04 | simulated alpha follows the measured gate-dependent phase response | 2 | Partially Supported | Major | Medium |
| F-05 | central role of electrostatically controlled spin-orbit coupling | 2 | Partially Supported | Major | Medium |
| F-06 | model phi0 grows with alpha and width | 2 | Supported | none | Medium |
| F-07 | transverse-direction exchange component is required in the model | 1 | Supported | none | High |
| F-08 | noncollinear EuS magnetization as the origin of the y component | 2 | Unsupported | Major | Medium |
| F-09 | phi0 sensitive to the leads | 2 | Supported | none | Medium |
| G-01 | device 2 shows continuous, hysteretic phase evolution | 2 | Supported | none | Medium |
| G-02 | back-gate response of device 2 is consistent with device 1 | 2 | Partially Supported | Major | Medium |
| G-03 | plunger-gate response of device 2 is opposite | 2 | Supported | none | Medium |
| G-04 | orientation explains the opposite plunger-gate responses | 2 | Unsupported | Minor | Medium |
| G-05 | shell orientation inferred from micrographs and growth geometry | 1 | Partially Supported | Major | Medium |
| H-01 | going beyond discrete 0-pi switching | 2 | Supported | none | Medium |
| H-02 | platform for programmable and tunable phase biases | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | D. Razmadze et al., Supercurrent reversal in ferromagnetic hybrid nanowire Josephson junctions, Phys. Rev. B 107, L081301 (2023) | full_text | confirmed |
| C-002 | S. Telkamp, J. Zhao, S. Vaitiekenas, Voltage-tunable field-free Josephson diode, arXiv:2508.12056 (2025) | full_text | confirmed |
| C-003 | N. Nandi et al., Magnetic texture modulated superconductivity in superconductor/ferromagnet shells of semiconductor nanowires, arXiv:2601.22051 (2026) | abstract | confirmed |
| C-004 | J. Zhao et al., Spin-split superconductivity in spin-orbit coupled hybrid nanowires with ferromagnetic barriers, Phys. Rev. Lett. 136, 086302 (2026) | abstract | confirmed |
| C-005 | S. Reinhardt et al., Link between supercurrent diode and anomalous Josephson effect revealed by gate-controlled interferometry, Nat. Commun. 15, 4413 (2024) | full_text | confirmed |
| C-006 | A. Maiani et al., Nonsinusoidal current-phase relations in semiconductor-superconductor-ferromagnetic insulator devices, Phys. Rev. B 107, 245415 (2023) | abstract | confirmed |
| C-007 | T. Yokoyama, M. Eto, Y. V. Nazarov, Anomalous Josephson effect induced by spin-orbit interaction and Zeeman effect in semiconductor nanowires, Phys. Rev. B 89, 195407 (2014) | full_text | confirmed |
| C-008 | M. Davydova, S. Prembabu, L. Fu, Universal Josephson diode effect, Sci. Adv. 8, eabo0309 (2022) | abstract | confirmed |
| C-009 | Y. Liu et al., Semiconductor-ferromagnetic insulator-superconductor nanowires: Stray field and exchange field, Nano Lett. 20, 456 (2020) | full_text | confirmed |
| C-010 | R. Seoane Souto, M. Leijnse, C. Schrade, The Josephson diode effect in supercurrent interferometers, Phys. Rev. Lett. 129, 267702 (2022) | abstract | confirmed |
| C-011 | D. B. Szombati et al., Josephson phi0-junction in nanowire quantum dots, Nat. Phys. 12, 568 (2016) | abstract | confirmed |
| C-012 | A. Assouline et al., Spin-orbit induced phase-shift in Bi2Se3 Josephson junctions, Nat. Commun. 10, 126 (2019) | abstract | confirmed |
| C-013 | W. Mayer et al., Gate controlled anomalous phase shift in Al/InAs Josephson junctions, Nat. Commun. 11, 212 (2020) | abstract | confirmed |
| C-014 | E. Strambini et al., A Josephson phase battery, Nat. Nanotechnol. 15, 656 (2020) | abstract | confirmed |
| C-015 | S. Vaitiekenas et al., Evidence for spin-polarized bound states in semiconductor-superconductor-ferromagnetic-insulator islands, Phys. Rev. B 105, L041304 (2022) | abstract | confirmed |
| C-016 | S. Vaitiekenas et al., Zero-bias peaks at zero magnetic field in ferromagnetic hybrid nanowires, Nat. Phys. 17, 43 (2021) | metadata | unverified |
| C-017 | Matters Arising from S. Vaitiekenas et al., Zero-bias peaks at zero magnetic field in ferromagnetic hybrid nanowires, Nature Physics 2021, arXiv:2501.03986 (2025) | abstract | confirmed |
| C-018 | S. D. Escribano et al., Effects of the electrostatic environment on superlattice Majorana nanowires, Phys. Rev. B 100, 045301 (2019) | metadata | unverified |
| C-019 | S. D. Escribano et al., Tunable proximity effects and topological superconductivity in ferromagnetic hybrid nanowires, Phys. Rev. B 104, L041404 (2021) | metadata | unverified |
| C-020 | S. D. Escribano, A. Levy Yeyati, E. Prada, Improved effective equation for the Rashba spin-orbit coupling in semiconductor nanowires, Phys. Rev. Research 2, 033264 (2020) | metadata | unverified |
| C-021 | W. Chang et al., Hard gap in epitaxial semiconductor-superconductor nanowires, Nat. Nanotechnol. 10, 232 (2015) | metadata | unverified |

## Appendix C: Limits of this review

- Sources were read in the passages relevant to the cited statement and searched by keyword, not read end to end; Nandi (C-003), Zhao (C-004), Maiani (C-006), Davydova (C-008), Seoane Souto (C-010) and the abstracts of [17]-[20] and [40] were read at abstract level, plus keyword searches for the first four.
- Not opened: the method sources of the simulation ([30], [37], [33]), the paper [39], the Al gap reference of Table I; the reasons of the errata on [17] and [48] were not read; the simulations and the effective model were not rerun.
- Values read from plots (Figs. 2c, 3, 4a, 5b, 7c, S2, S5) carry the reading uncertainties given in `00_extraction.md`; two of the quantitative inconsistencies (D-03, M1) depend on those readings, and the 0.4-0.6 pi difference in D-03 is larger than the estimated reading uncertainty.
- The stray-flux alternative was not quantified here (no estimate of the loop geometry or of the EuS magnetization beyond what the paper and C-009 give).
- Novelty was judged only against the sources opened (C-001, C-002, C-013, C-014); no wider literature search for earlier continuous phase evolution in EuS wires was made.
- No separate supplementary files exist; the Supplemental Material is in the PDF and was read. The cross-talk correction procedure is not detailed there.
- The whole method was run by one agent (no sub-agents); Phase 7 was not done in a fresh context (see `07_verification.md`).
