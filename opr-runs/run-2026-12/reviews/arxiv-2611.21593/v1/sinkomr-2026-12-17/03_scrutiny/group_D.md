# Group D: Josephson diode effect

### D-01: Diode efficiency of -21% at zero field

**Check.** Fig. 6(b): I_SW^+ about 5.0 to 5.5 nA (mean about 5.2) and |I_SW^-| about 7.7 to 8.1 nA (mean about 7.9); eta = (5.2 - 7.9)/(5.2 + 7.9) = -21% (+-2% from reading), matching the stated (-21 +- 2)%. The stated uncertainty reflects the histograms. The offsets of source and amplifiers were subtracted "following [44]", but their size here is not stated; in [44] (C-004) the offset was 175 pA, and a residual of 0.2 nA applied to each sign of 13 nA total would move eta by about 3 points. The magnetic history before the zero-field run is not stated (Q-11), though [44] reports that the zero-field effect needs a controlled demagnetisation. The measurement is of one junction in one state.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** I recompute -21% from the histograms; the offset value and magnetic history are not stated.

### D-02: Single-junction nonreciprocity is evidence of intrinsic symmetry breaking

**Claim (verbatim).** "Since the nonreciprocity is observed in the isolated target junction, it cannot arise from interference between two individually reciprocal junctions [47], providing independent evidence … for intrinsic symmetry breaking." (p. 3)

**Internal evidence.** With the reference junction depleted there is no loop in which two junctions interfere, so the interferometer route of [47] (C-005, full text) does not apply; the nonreciprocity must come from the target junction itself, whose breaking of inversion and time reversal (EuS remanence) is then implied. The data are the dc histograms of Fig. 6. That the reference is fully depleted is stated, not shown.

**Literature.** [47] (C-005): diodes from interferometers need flux and nonsinusoidal CPR; the argument is applied within its conditions. [44] (C-004): the same material class shows field-free nonreciprocity after demagnetisation, and the diode polarity does not follow the sign of the axial magnetisation. [21] (C-003) notes that a trivial diode effect appears in asymmetric SQUIDs, which is exactly the route removed here.

**Alternatives.** Extrinsic single-junction routes: geometric asymmetry plus self-field, current-source offsets (handled by the [44] procedure), and an unreported magnetic history. None changes the conclusion that symmetry is broken in the target junction; whether the symmetry breaking is that of the phase shift measured in the interferometer is not tested (no joint measurement of eta and phi_0 in one state).

**Standard practice.** Control on a nonmagnetic junction (done in [44], not here); optional.

**Strongest reading.** The target junction alone is a Josephson diode at zero field, with eta = -21%, so inversion and time-reversal symmetry are both broken in it; it does not by itself tie that to the interferometric phase.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; End Matter B; C-005; C-004
- **Summary:** With the reference depleted, a single-junction diode effect cannot come from interference of reciprocal junctions; link to the measured phase is not tested.

### D-03: Diode effect linked to phi_0 through higher harmonics

**Check.** [21] (C-003, full text) states "the SDE also relies on the presence of higher harmonics in the CPR" and links the diode effect to the phi_0 shift; [46] (C-006, full text) shows that non-collinear magnetisation or spin-orbit coupling in leads and junction give a diode effect with higher harmonics. The sentence applies them within their stated conditions (spin-orbit-coupled junctions).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both sources, read in full text, state the harmonic requirement and the link to phi_0.

## Group D summary

- Verdicts: 3 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
