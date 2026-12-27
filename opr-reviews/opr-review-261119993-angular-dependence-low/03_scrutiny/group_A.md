# Group A: Background, sample and methods

Re-read: Sec. I, Sec. II.A–B, Sec. III.B (angular offset), Sec. III.D (Kittel-mode shift), Figs. 2, 4(h).

### A-01: LTS and tilted conical only along ⟨100⟩

**Check.** Background claim from the literature. [21] (C-006) shows the extra features for ⟨100⟩ and their absence for ⟨110⟩, and cites SANS for ⟨111⟩; [16] (C-002) measured ⟨110⟩ and ⟨111⟩ and found the LTS only near ⟨100⟩; [14] (C-001) shows the ⟨111⟩ phase diagram without it. [22] (theory) was not opened.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-02: Sample dimensions and orientation

**Check.** Dimensions and edge directions are stated; Laue orientation is standard. No orientation accuracy is given (P-23), which matters for the angular limits (see A-07), but not for this claim.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-03: Rotation geometry

**Check.** Rotation about [11̄0] keeps the field in the (11̄0) plane, which contains [001], [111] and [110]. The angle between [001] and [111] is arccos(1/√3) = 54.74°, as stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-04: Second sweep equivalent to high-field cooling

**Check.** The sweep starts at +150 mT, above the largest |Hc2| = 123 mT (Sec. III.B), so the sample is in the field-polarized state, which carries no memory of earlier textures. [16] (C-002) defines HFC as cooling in a field above Hc2 and sweeping from there. Strictly, cooling in zero field and then polarizing at 5 K is not identical to cooling in field, but the starting state is the same uniform polarized state; the equivalence is standard.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-05: Initial ZFC sweep reproduces the increasing-field signatures

**Claim (verbatim).** "Data recorded during the initial sweep after zero-field cooling reproduce the signatures observed under increasing absolute field strength (not shown)." (Sec. II.A, p. 2)

**Internal evidence.** None shown. The statement is plausible and in line with [16] (C-002), which found ZFC and HFC data similar except near Hc1.

**Literature.** [16] (C-002) reports essentially the same behaviour under ZFC and HFC except for the Hc1 signature.

**Alternatives.** The ZFC branch starts from an equal helical domain population, which in [16] changes the H_c1 signature; whether it does here cannot be seen.

**Standard practice.** Data described as reproducing a result are normally shown, at least for one angle (P-15).

**Strongest reading.** The authors state that the ZFC data agree; no data are shown. No conclusion of the paper depends on it, since all figures use the second sweep.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.A ("not shown"); C-002
- **Would settle it:** an overlay of the ZFC and the increasing-field HFC branch for α = 0° and one oblique angle.

### A-06: In-plane excitation perpendicular to the static field

**Check.** The static field rotates in the plane spanned by the signal line ([001]) and the CPW normal ([110]); the in-plane excitation is perpendicular to the signal line in the CPW plane, i.e. along [11̄0], the rotation axis, and hence perpendicular to the static field for every α. The geometry is correct.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-07: Angular uncertainty of 2–3°

**Claim (verbatim).** "These asymmetries are consistent with an offset of the angular scale of about 2° to 3°, which therefore represents the uncertainty of the angular limits stated in the following." (Sec. III.B, p. 4)

**Internal evidence.** Fig. 2 shows the tilted-conical boundaries for −α at slightly smaller |α| than for +α, and H_s1^d resolved at −25° but not at +25°. An offset of the angular zero of 2–3° explains both. This is a sound internal estimate of a zero offset. But the angular limits are also sampled on a 5° grid: H_s1^d is seen at 20° and not at 25°, so the limit lies somewhere in 20°–25° regardless of the offset. In the microwave data shown, the cycled series is shown at 0°, 10°, 20° and 30° only, so the limit there is bracketed by 20° and 30°. The 2–3° figure therefore understates the uncertainty of the limits.

**Literature.** Not applicable.

**Alternatives.** The ±α asymmetry could also come from a tilt of the rotation axis out of the (11̄0) plane (sample mounting), which the paper does not discuss; it would have a similar effect.

**Standard practice.** The rotator's specified accuracy and the mounting accuracy are normally given (P-23); the step size enters the uncertainty of any threshold angle (P-21).

**Strongest reading.** The angular zero is uncertain by about 2–3°; the angular limits are additionally uncertain by the 5° sampling step (magnetometry) and, for the microwave data shown, by a 10° step.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.B; Fig. 2; Sec. II.A–B (5° steps); Fig. 4(a)–(d)
- **Would settle it:** magnetometry at 1°–2° steps between 15° and 30°, plus the rotator calibration.

### A-08: Demagnetization cannot explain the Kittel-mode shift

**Check.** Both setups rotate the field about [11̄0] from [001] to [110] on the same sample, so the relation between applied and internal field is the same at a given α; a shape effect would be present in both. The argument is correct. It also relies on the two experiments probing the same transition, which the agreement for α ≲ 40° (D-11) supports.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-09: Remanent fields and offsets of the vector magnet

**Claim (verbatim).** "We attribute it to remanent fields and field offsets of the vector magnet used for the microwave spectroscopy, which increase with the field component perpendicular to the CPW plane." (Sec. III.D, p. 5)

**Internal evidence.** The shift is about 15 mT at 90° (Fig. 4(h); D-12) and absent for α ≲ 40°. No field calibration of the vector magnet (Hall probe, paramagnetic reference, or comparison of sweep directions) is reported.

**Literature.** None cited.

**Alternatives.** (i) A misalignment of the out-of-plane coil axis would change the effective angle, not only the magnitude, at large α. (ii) The Kittel-mode minimum and the dM/dH Hc2 criterion need not coincide exactly in a multidomain conical state. Nothing in the paper excludes these.

**Standard practice.** The field at the sample is normally calibrated, especially in vector magnets with superconducting coils (P-27, P-34).

**Strongest reading.** A field-direction-dependent offset of the microwave setup is a plausible cause; it is not demonstrated. The LTS claims (α ≤ 30°) are not affected, because the two techniques agree there.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.D; Fig. 4(h)
- **Would settle it:** a calibration of the vector magnet at α = 90° with a reference sample of known resonance (e.g. a paramagnetic marker) or a Hall probe at the sample position.

## Group A summary

- Verdicts: 6 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03 (all angular claims), A-07 (angular limits in E-02, E-05)
- Registry changes made in this phase: none
