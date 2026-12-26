# Group E: Mechanism

### E-01: Thermal retrapping

**Claim (verbatim).** "Consequently, 𝐼r is primarily set by thermal relaxation and heat diffusion processes within the NbN film and the substrate" (Sec. 2, p. 4)

**Internal evidence.** P = Ir²Rn = (20 µA)² × 1.3 kΩ = 0.52 µW, as printed; Figs. 1 and 4 give Rn ≈ 1.5 kΩ (0.60 µW).

**Literature.** Ref. [42]'s abstract attributes retrapping current primarily to heating in MoGe wires [C-006].

**Alternatives.** Phase-dynamics retrapping is not tested, but the same source argues against it in wires.

**Standard practice.** No Ir(T) data are shown.

**Strongest reading.** Consistent with thermal retrapping.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a); C-006
- **Summary:** Field- and sign-independent Ir is what heating predicts.

### E-02: Meissner superposition model

**Claim (verbatim).** "This redistribution can be understood through a phenomenological model of current superposition with Meissner screening current under small magnetic field[6]." (Sec. 2, p. 4)

**Internal evidence.** Branches are roughly linear in B below 500 G (≈ 0.1 µA/G). As an order of magnitude, δI ≈ B W² d/(2µ0λ²) gives about 70 µA at 500 G for W = 118 nm and λ ≈ 200 nm (assumed); λ is not given.

**Literature.** Ref. [6] gives Ic± = S(jc ± aB) for films with unequal edges [C-001].

**Alternatives.** Field-dependent vortex edge barriers give the same linear law.

**Standard practice.** No λ or fit is given.

**Strongest reading.** Consistent with the model at low field.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a); C-001
- **Summary:** A linear, opposite shift matches the low-field data.

### E-03: Switching-instability origin

**Check.** Uniform suppression cannot move the two branches oppositely, and symmetric heating cannot by itself choose a sign. This does not identify the switching mechanism (see E-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a)
- **Summary:** Opposite shifts of the branches and reciprocal Ir exclude a uniform suppression.

### E-04: Solely designed geometry

**Claim (verbatim).** "inversion-symmetry breaking is introduced solely by the asymmetric geometry." (Abstract; Conclusion ("curvature-induced edge asymmetry provides the essential inversion-symmetry breaking"))

**Internal evidence.** The arc breaks the needed mirror symmetry (inner against outer edge), so a field-odd diode effect is allowed, and ≈ 28 % is shown. The control is a short straight constriction, not the same wire without the bend; it has larger Ic, a different lead layout, and one trace at 400 G. Zero-field symmetry is required by time reversal for any geometry without remanence, so it does not test the source of inversion breaking. No curvature, radius or width series is shown.

**Literature.** Films with no defined asymmetry show about 20 % efficiency from fabrication edges [C-001]; straight NbN bridges show about 30 %, with three of seven identically made devices showing none [C-008].

**Alternatives.** Unequal edge roughness or damage, and current crowding where the arc meets the electrodes; neither is excluded.

**Standard practice.** Same-wire straight controls, full field sweeps, several devices and mirrored designs (sign should follow the design) (P-3, P-12).

**Strongest reading.** The arc device shows a large field-odd diode effect and one constriction shows little at 400 G; the arc is a plausible cause.

**Authors' best reply.** "Solely" means no magnets, multilayers or gates (Introduction), and the control, at about 2 % where the arc shows about 20 % or more, argues that fabrication edges alone do little. The first part stands. The second rests on one trace of one differently shaped device, while identically made bridges can differ [C-008].

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1(d), 2; C-001, C-008
- **Would settle it:** Several mirrored arcs (inner edge up and down) and straight wires of the same width, each swept in field: the diode sign should follow curvature.
- **Summary:** One single-field control cannot separate curvature from edge imperfections or lead geometry.

### E-05: Depairing mechanism plausible

**Claim (verbatim).** "this empirical agreement suggests that a nonreciprocal depairing process is a plausible underlying mechanism for the observed diode effect" (Sec. 2, p. 6)

**Internal evidence.** The argument is the fit of D-02: the drawn curve fits, but it is 1 − (T/Tc)^(3/2), not a depairing law. A temperature law shared by |Ic| would not by itself separate depairing from vortex-barrier switching. The paragraph goes on to say vortex effects cannot be ruled out.

**Literature.** Films are usually limited by vortex surface barriers well below depairing [C-001, C-008].

**Alternatives.** Vortex-barrier switching.

**Standard practice.** Compare Ic with an estimated depairing current from ρ and Δ.

**Strongest reading.** Mechanism undetermined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: Eq. (3), Fig. 4(b)
- **Would settle it:** Depairing-current estimate from measured resistivity and ξ.
- **Summary:** The agreement it rests on does not hold for the depairing law as printed.

### E-06: Vortex-ratchet interplay

**Claim (verbatim).** "the observed nonreciprocal critical currents likely arise from an interplay among curvature-induced current crowding, Meissner screening, asymmetric vortex-entry barriers, and abrupt superconducting switching." (Sec. 2, p. 3)

**Internal evidence.** No current-density or vortex calculation for this geometry is given.

**Literature.** Ref. [44] simulates a closed ring with circumferential current, not an open arc between leads [C-007].

**Alternatives.** Edge imperfections alone.

**Standard practice.** P-4: a GL simulation of the actual geometry would be normal for this claim.

**Strongest reading.** These are reasonable candidates.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 3, 6; C-007
- **Would settle it:** TDGL simulation of the measured outline with a predicted η(B) compared with Fig. 2.
- **Summary:** No measurement or simulation of this device separates the listed effects.

## Group E summary

- Verdicts: 3 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04
- Registry changes made in this phase: none
