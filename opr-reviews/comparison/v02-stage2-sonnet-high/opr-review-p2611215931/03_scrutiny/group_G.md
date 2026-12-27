# Group G: Simulations and the role of spin-orbit coupling

### G-01: description of the electrostatic method

**Claim (verbatim).** "The simulations solve the coupled Schrödinger–Poisson equations, explicitly including the semiconductor, ferromagnetic insulator, and superconductor on equal footing, following the methods described in Refs. [30, 37]." (p. 3)

**Internal evidence.** p. 3 says the simulations 'solve the coupled Schrödinger–Poisson equations'. SM p. 11 says the Poisson equation is solved self-consistently with the mobile charge in the Thomas–Fermi approximation (Eq. S5), and the resulting potential is then used in a BdG Hamiltonian for the spectrum and LDOS. Table I lists a scaled-down geometry (InAs 80 nm, Al 10 nm, EuS 4 nm against about 100, 20 and 2 nm in the device).

**Literature.** C-010 uses Thomas-Fermi 'instead of performing a full Schrödinger-Poisson calculation' and checks it against Schrödinger-Poisson in an appendix, finding slight overestimates near the superconductor and wire boundary.

**Alternatives.** Not applicable (a method description); the wording difference does not change the trend results by itself.

**Standard practice.** The main text should name the approximation actually used (P-2, P-34).

**Strongest reading.** The method is the Thomas-Fermi-Poisson plus BdG approach of C-010 in a scaled-down geometry, not a full Schrödinger-Poisson solution.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3 versus SM p. 11 (Eq. S5, Table I); C-010
- **Would settle it:** Naming the Thomas-Fermi approximation and its checks in the main text, and a test with the real shell thicknesses.
- **Summary:** Main text says Schrödinger-Poisson; the SM describes Thomas-Fermi charge.

### G-02: calculated α trends

**Claim (verbatim).** "The calculated α exhibits contrasting responses to the two gate geometries: decreasing the back-gate voltage suppresses α, whereas decreasing the plunger-gate voltage enhances it [Fig. 4(a)]." (p. 4; Fig. 4a)

**Internal evidence.** Fig. 4a and SM Fig. S5c: α at the labelled points is 7.1 (VBG ≈ -1.5 V, VPG ≈ -0.2 V), 8.5 (VBG ≈ -0.4 V, same VPG) and 10.3 meV nm (same VBG ≈ -0.4 V, VPG ≈ -0.6 V), as read from Fig. 4a in Phase 7 (Phase 3 gave -0.6 V and -0.5 V for the last two; the caption's description of (b) to (c) as a VBG step and (c) to (d) as a VPG step is what the marker positions show), changes of about +20% and +21%. The map has horizontal banding and a dark band near VPG ≈ -0.55 V, so the dependence on VPG is not smooth. The trends stated agree with the labelled values. The gate ranges (-1.5 to 0 V; -1 to 0 V) are about a tenth of the measured ones.

**Literature.** C-009 and C-010 give the method; neither tests the trends.

**Alternatives.** Numerical artefacts in the banding; subband crossings.

**Standard practice.** A convergence or mesh check would normally accompany a trend map (P-34); none is shown.

**Strongest reading.** In the model, α rises with VBG and with falling VPG by about 20% over the simulated ranges, with some roughness.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 4; Fig. 4a
- **Summary:** The stated trends match the labelled values in Fig. 4a and S5c, with banding in the map.

### G-03: origin of the α trends

**Claim (verbatim).** "Increasing the back-gate voltage shifts the states away from the Al shell and further into the semiconductor [Figs. 4(b) and 4(c)], where the reduced hybridization enhances the effective α." (p. 4; Fig. 4b,c)

**Internal evidence.** Fig. 4b-d show LDOS maps: in (b) the states sit in one corner near the shells, in (c) they spread across the semiconductor, and in (d) they concentrate again near the InAs/EuS/Al corner; this matches the text. The explanation (reduced hybridisation raises α; stronger interface field raises α) is the model's, not a measurement.

**Literature.** C-009 gives the local-field Rashba formula; Escribano's earlier model includes the same dependence on the local electric field.

**Alternatives.** None needed for a model description.

**Standard practice.** A sensitivity test to parameters such as the band offset and the interface disorder would be normal (P-34).

**Strongest reading.** The LDOS panels show the redistribution the text describes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 4; Fig. 4b,c
- **Summary:** LDOS panels match the described redistribution; the explanation is internal to the model.

### G-04: calculated exchange field falls with VBG

**Check.** SM Fig. S5a labels hex = 97, 83 and 79 µeV at points (b), (c), (d); the stated decrease with VBG reads directly. The paper states that this is opposite to the measured δφ0 trend.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: SM p. 12; Fig. S5a
- **Summary:** The labelled values in Fig. S5a show hex decreasing with VBG.

### G-05: calculated α follows the measured gate dependence

**Claim (verbatim).** "Self-consistent electrostatic simulations show that the effective Rashba spin–orbit coupling follows the measured gate-dependent phase response" (Abstract; p. 4; Fig. 3, 4a, S5c)

**Internal evidence.** Two comparisons are made in device 1: VBG down gives α down and δφ0 down; VPG down gives α up and δφ0 up. Magnitudes: α changes by about 20% over the simulated ranges, while δφ0 changes by a factor of about 4 over -7 to 10 V and about 10% over the VPG range; the ranges and the geometry are not matched (the paper says so). Device 2 shows the opposite plunger-gate sign and no simulation is done for it (E-06). The calculated hex and Δ fall with VBG (97 to 83 µeV; 190 to 140 µeV), against a rising δφ0; as a naive proxy, α·hex changes by about +2% from (b) to (c) (7.1 × 97 = 689; 8.5 × 83 = 706), my arithmetic from the labelled values.

**Literature.** C-010 and C-009 provide the method; no source reports a comparison of α with an anomalous phase in these wires.

**Alternatives.** Alternatives: other gate-dependent quantities (exchange coupling, hybridisation, density, mode number, transparency) with the same signs; with two sign comparisons the chance of agreement for one unrelated quantity is about one in four.

**Standard practice.** A quantitative or at least rank-order comparison across several gate points, with each device's own geometry, would normally support 'follows' (P-33).

**Strongest reading.** For device 1, the calculated α changes in the same direction as δφ0 for both gate sweeps; no magnitude, range or second-device correspondence is shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4a; paper: SM Fig. S2c, Fig. S5; paper: p. 4 and SM p. 12 statements on scaling; C-009; C-010
- **Would settle it:** A calculation of δφ0 (or φ0) itself in the full geometry over the measured gate range, for both devices' orientations.
- **Summary:** Same-sign trends for two gate sweeps in one device; not the stated correspondence.

### G-06: central role of spin-orbit coupling

**Claim (verbatim).** "suggesting its central role in the electrostatic control of the anomalous Josephson phase" (Abstract; p. 4; SM p. 12)

**Internal evidence.** The claim rests on G-05, the toy model (G-07 to G-09) and cited theory (C-004). Against it: (1) hex and Δ trends do not follow the measured one; (2) device 2's plunger trend is opposite, with no device-2 calculation; (3) the toy model needs an exchange component along y, while the EuS is magnetised along the wire axis, and no mechanism by which the axial field sweep sets it is modelled; (4) the toy model gives |φ0| ≈ 0.12π at α = 25 meV nm and about 0.005-0.01π at α ≈ 10 meV nm (Fig. 7c, my reading), against a measured excursion of 2.1π-2.7π; a lead-versus-junction mismatch (μS = μN) changes φ0 by a factor of six, a density effect not attributed to α; (5) no calculation of φ0 in the real geometry.

**Literature.** C-004: φ0 requires an exchange component along the spin-orbit axis and spin-dependent Fermi velocities; with the field along the wire axis and one Rashba channel it gives no φ0. C-007: anomalous effects need several symmetry-breaking ingredients.

**Alternatives.** Alternatives: gate-dependent exchange coupling or proximity (hex falls with VBG in the model); band mismatch between leads and junction (the toy model's own sensitivity); junction transparency and harmonic content; magnetic texture changes.

**Standard practice.** A mechanism claim of this tier needs a calculation of the observable, not of one ingredient (P-12, P-32, P-33).

**Authors' strongest reply (Phase 7).** The abstract only says 'suggesting', and the SM says the calculations are meant 'to capture qualitative trends'. Answer: the main text (p. 4) goes on to 'suggest that electrostatically controlled spin-orbit coupling plays a central role' and the conclusions say 'reveal a correspondence'; the counter-evidence (hex trend opposite, device 2, premise of the toy model) is in the SM and End Matter and is not carried into those statements, so the paper's conclusions do ignore it and the Major severity stands.

**Strongest reading.** The calculated α trends are compatible with, and weakly suggest, a contribution of spin-orbit coupling to the gate dependence in device 1; a central role is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SM Fig. S5a (hex trend opposite), Fig. 7c, End Matter C; paper: Fig. S2; C-004
- **Would settle it:** The same calculation chain applied to φ0: a gate-dependent φ0 in the real geometry, including the exchange direction, compared with both devices.
- **Summary:** Weak, qualitative compatibility with an α role; no calculation of the phase and one ingredient trending the other way.

### G-07: toy-model dependence on α and width

**Claim (verbatim).** "Complementary Josephson calculations using an effective multichannel Rashba nanowire model show that the anomalous phase shift increases in magnitude with both spin–orbit coupling and nanowire width" (p. 4; End Matter C; Fig. 7c)

**Internal evidence.** Fig. 7c: |φ0|/π rises with α from about 1e-4 (W = 20 nm, α = 5) to about 0.1 (W = 100 nm, α = 25), ordered by width. Parameters are fixed (μN = 2 meV, μS = 10 meV, B = (0.1, 0.1, 0) meV, LN = 100 nm). The width dependence also changes the number of modes in the leads (SM p. 13).

**Literature.** C-004 reports the same increase of φ0 with SO strength in a related model.

**Alternatives.** None needed for a model result; the 'width' dependence includes mode count.

**Standard practice.** A model result in one parameter set; a variation of the field direction and length would normally be shown (P-35).

**Strongest reading.** In this toy model, |φ0| increases with α and with W at the stated parameters.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 4; End Matter C; Fig. 7c; C-004
- **Summary:** Fig. 7c shows the stated monotonic dependences at one parameter set.

### G-08: y-component of the exchange field is required

**Claim (verbatim).** "In this model, a finite exchange-field component along y, parallel to the effective Rashba field associated with longitudinal motion, is required to generate an anomalous phase shift." (End Matter C, p. 7)

**Internal evidence.** End Matter C states the condition and uses B = (0.1, 0.1, 0) meV, with a nonzero y component. It is consistent with C-004 (field along the spin-orbit axis) and with C-007. It also means that the model's φ0 arises from a transverse component, while Fig. 2 sweeps the axial field; the source of the y component is attributed to local noncollinearity [43, 44] without calculation.

**Literature.** C-004: for a field along the wire axis and one Rashba channel, only 0 and π states appear; C-007.

**Alternatives.** None needed for a model condition.

**Standard practice.** The model condition is standard; the link to the experiment is the open point (see G-06).

**Strongest reading.** In the toy model a y-component of the exchange field is needed for φ0, as in the cited theory.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: End Matter C, p. 7; C-004; C-007
- **Summary:** Matches the cited theory (field along the spin-orbit axis).

### G-09: sensitivity of φ0 to the leads' electronic structure

**Claim (verbatim).** "Setting µS = µN reduces φ0 from approximately −0.12 π to −0.02 π. The anomalous phase is therefore sensitive to the electronic structure of the superconducting leads, not only to that of the weak link" (End Matter C, p. 7-8)

**Internal evidence.** End Matter C: φ0 ≈ -0.12π at μS = 10 meV, μN = 2 meV (Fig. 7b) and -0.02π at μS = μN, stated in the text only. The 'therefore sensitive to the electronic structure of the leads' follows within the model; the link to Fig. 4 is by plausibility.

**Literature.** No cited source.

**Alternatives.** None needed for a model result.

**Standard practice.** One parameter change; no scan of μS is shown (P-35).

**Strongest reading.** In the toy model φ0 depends on the lead chemical potential relative to the junction by a factor of about six between two points.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: End Matter C, p. 7-8
- **Summary:** Two parameter points show the stated sensitivity in the model.

## Group G summary

- Verdicts: 6 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
