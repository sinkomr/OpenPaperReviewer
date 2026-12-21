# Group A: Samples, setup and baseline controls

### A-01: growth and composition

**Check.** The description (sputtered 30 nm film, MgO(110), x = 0.14 by ICP, MgO/W cap) is a standard growth statement and nothing contradicts it in the paper. The ICP result and its uncertainty are not given, and the number of films is not stated (P-3, P-12); these limit reproducibility but do not affect what the sentence claims. Composition matters later (A-05, E-06) because x = 0.14 lies outside the range studied in [43] (x = 0.2 to 0.65) [C-002].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-02: out-of-plane kagome orientation from XRD

**Claim (verbatim).** "Room-temperature X-ray diffraction confirms the hexagonal D019 phase ... which indicates an out-of-plane kagome orientation with the (0001) planes normal to the substrate surface [29]." (p. 2, Fig. 1b)

**Internal evidence.** Fig. 1b is a log-scale theta-2theta scan with labelled (01-10), (02-20), (02-23) and (04-40) reflections beside MgO substrate peaks. A predominant (02-20) family reflection implies the film normal is perpendicular to c, so the (0001) kagome planes stand on edge: this inference is standard. The weak (02-23) peak shows some tilted grains, as the paper itself says in the Eeven discussion. A theta-2theta scan gives no information on the in-plane direction of c. MgO(110) is two-fold, so two in-plane variants (c along either substrate in-plane axis) are possible, and nothing in the paper excludes a mixture. The paper also does not say how the in-plane axes were located in the cryostat (the definition of φ = 0).

**Literature.** [29] (abstract only [C-014]) reports epitaxial Mn3Ga films with controlled kagome-plane orientation, consistent in kind. Not read in full.

**Alternatives.** Mixed in-plane variants or a twinned film would blur the azimuthal pattern and could change both amplitude and phase in Fig. 3. Nothing excludes this.

**Standard practice.** Epitaxy claims normally show a phi-scan or reciprocal-space map and a rocking curve (P-27). None is shown. Optional for the out-of-plane statement; needed for "epitaxial" and for Fig. 3.

**Strongest reading.** The film is crystalline D019 Mn3Ga with the kagome planes standing on edge, with a minority of tilted grains. Single-variant in-plane epitaxy is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b; C-014
- **Would settle it:** an XRD phi-scan on an asymmetric reflection and the in-plane epitaxial relation to MgO(110).

### A-03: bare-substrate control

**Check.** Fig. 1c,d shows the bare MgO at 7 T as a small trace, well below the film signal; the field independence is not shown in the paper itself (one field only) but the cited [32] was opened and reports the same cryostat-window background as field independent, supported by its Supplementary Fig. S3 as referenced [C-003]. The control lacks the MgO/W cap but that layer is 3 nm and nonmagnetic. The attenuation by the film is argued from the reduced echo near 3 ps, which is plausible for a metallic film.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-04: bandwidth limit

**Check.** Fig. 1d shows a spectrum peaking near 0.8 THz and vanishing by about 2.5 to 3 THz, as expected for a 2 mm (110) ZnTe detector with a 35 fs probe; the limit is asserted, not shown, and not important to any conclusion. The sentence is reasonable but is recalled practice, not demonstrated here.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-05: octupolar order retained to cryogenic temperatures

**Claim (verbatim).** "hexagonal Mn3 Ga orders below T N ≈ 470 K [26, 27] and can retain its antichiral octupolar order down to cryogenic temperatures [28, 29]." (p. 1)

**Internal evidence.** The film's magnetic state is not characterized: no M(T), M(H), Hall or neutron data. The 10 K state is taken to be the antichiral octupolar state, while the paper later invokes a "magnetoelastic distortion and spin reorientation" near 190 K (E-06).

**Literature.** [43] (full text [C-002]) reports a composition-dependent low-temperature instability in Mn3-xGa: for Mn2.8Ga (x = 0.2) "a structural phase transition from the hexagonal phase to the monoclinic phase" near 160 K, an enhanced net in-plane moment in that phase, and, below Td, "the antiferromagnetic spin configuration is completely suppressed, resulting in ferromagnetic-like behavior". This sample (x = 0.14) is more Mn-rich than any studied there. [42] (abstract [C-011]) reports, for another composition, an orthorhombic distortion below 170 K with "a steep increase of spontaneous magnetization". [27] (abstract [C-005]) reports a weak distortion below 100 K; [28] [C-006] a room-temperature weak moment of about 0.05 muB per f.u. for Mn2.4Ga. The cited sources support TN and room-temperature order; the sources the paper itself uses suggest the low-temperature state is composition dependent and may carry a larger net moment.

**Alternatives.** A distorted or partly ferromagnetic-like state at 10 K instead of the pure antichiral octupole.

**Standard practice.** Characterize the 10 K state in the same film (P-26). Not done.

**Strongest reading.** TN near 470 K and antichiral order at and above room temperature are supported. Octupolar order at 10 K in this x = 0.14 film is assumed, not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 1, p. 4; C-002
- **Would settle it:** magnetization and Hall (or neutron) measurements on this film at 10 K and 0 to 7 T.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02 (D-01), A-05 (B-07, C-06, E-06)
- Registry changes made in this phase: none
