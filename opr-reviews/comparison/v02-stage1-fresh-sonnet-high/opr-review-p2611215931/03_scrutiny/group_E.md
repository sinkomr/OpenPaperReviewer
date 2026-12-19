# Group E: Josephson diode effect

### E-01: diode efficiency of -21% at zero field

**Check.** Fig. 6(b) shows histograms of I_SW+ at about 5.0 nA and |I_SW-| at about 7.5-8 nA, clearly separated. Recomputed from the round values in the text, eta = (5 - 8)/(5 + 8) = -0.23, which agrees with the stated (-21 +/- 2)% within the rounding of "approximately 5" and "approximately 8" (for example 5.05 and 7.8 nA give -21.4%). The magnetic state before the zero-field measurement is not stated (Q-6). The offset correction follows [44] (C-002), where the correction is 175 pA; the observed asymmetry here (difference 3 nA) would need a common offset of 1.5 nA, about 9 times larger, to be an offset alone. The paper states no value of the correction used. No sign reversal with magnetization or a non-magnetic control wire is shown in this paper (the control exists in [44]).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 6 histograms give separated I_SW+ (about 5 nA) and |I_SW-| (about 8 nA), consistent with -21%.

### E-02: nonreciprocity in the isolated junction cannot come from interference

**Claim (verbatim).** "Since the nonreciprocity is observed in the isolated target junction, it cannot arise from interference between two individually reciprocal junctions [47]" (p. 3)

**Internal evidence.** The inference holds if the reference junction carries no supercurrent and no flux bias exists. The reference is described as "depleted", but its residual critical current is not given, and no H_perp dependence of the diode data is shown. The benchmark interferometer notes that an asymmetric SQUID is itself a trivial diode (C-005, Supplementary Sec. XI), and [47] requires a magnetic flux bias, which a remanent EuS stray field could supply in principle (C-010).

**Literature.** [47] establishes the interference mechanism with flux bias (C-010).

**Alternatives.** A weak residual current in the reference junction in a loop with flux from the EuS remanent magnetization; instrumental offset (E-01).

**Standard practice.** Report the residual critical current of the depleted junction and the dependence of the diode asymmetry on H_perp (P-26, P-28).

**Strongest reading.** If the reference is fully off, interference of two reciprocal junctions is excluded; the paper does not show that it is.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; C-010; C-005
- **Would settle it:** the residual critical current of the depleted reference junction and the diode asymmetry against H_perp.
- **Summary:** Holds if the reference carries no supercurrent; its residual current is not shown.

### E-03: field-free diode as additional evidence of intrinsic symmetry breaking

**Claim (verbatim).** "The independent observation of a field-free Josephson diode effect provides additional evidence for intrinsic symmetry breaking in the ferromagnetic hybrid junction." (p. 4)

**Internal evidence.** The efficiency of -21% is large; the junction is measured at zero applied field, so time-reversal breaking would come from the remanent EuS (the paper says so, App. B). There is no data in this paper showing that eta flips sign with the remanent magnetization direction or depends on the history, which would be the discriminating test against artefacts and against stray-flux effects; in [44] the sign changes with the field in the finite-field case and the efficiency depends on the demagnetization history (C-002).

**Literature.** C-002 for the same material class; C-006 states that noncollinear magnetization alone can give a diode effect, so a diode does not distinguish spin-orbit inversion breaking from magnetization texture.

**Alternatives.** Instrumental offset, residual interference (E-02), non-sinusoidal current-phase relations from geometry (C-006).

**Standard practice.** Show reversal of the diode sign with magnetization and a control (P-29).

**Strongest reading.** A sizeable zero-field nonreciprocity is measured in the target junction; it is compatible with broken inversion and time-reversal symmetry, which any magnetized spin-orbit junction would show; it is not shown to be a separate test of the origin of the phase shift.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; C-002; C-006
- **Would settle it:** eta measured after saturation in both field directions.
- **Summary:** A large zero-field diode effect is shown; its sign reversal with magnetization is not.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01 (E-02, E-03)
- Registry changes made in this phase: none
