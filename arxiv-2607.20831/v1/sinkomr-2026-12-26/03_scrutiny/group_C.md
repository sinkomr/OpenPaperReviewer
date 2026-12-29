# Scrutiny, group C: SQUID impedance inference

### C-01: SQUID effective input impedance from the variation

**Claim (verbatim).** "From this variation, we infer the SQUID effective input impedance." (Abstract; Sec. III A; Appendix A)

**Internal evidence.** The impedance algebra (Eqs. A1–A4) checks. RSQ = −(Lr/Mr)² R0 δQ/Q0 with (Lr/Mr)² = 78.3 reproduces Fig. 4 (−5.6 to +8.1 mΩ). The model assumes that every change in resonator loss and frequency acts through a series element in the readout loop. The filter paragraph tests this: with the filter, Q = (9.7 ± 0.3)e5, so R = 1.21 mΩ. The Fig. 4 resistances referred to the resonator, (Mr/Lr)² RSQ = −0.07 to +0.10 mΩ, would still give Q from 9.0e5 to 1.03e6, a 14 % swing against a quoted 3 % uncertainty. The paper reports that the flux dependence disappeared.

**Literature.** [17], which the paper cites, found frequency shifts explained by SQUID dynamic inductance but Q changes pointing to feedback from SQUID output to input circuit [C-008].

**Alternatives.** Output-to-input feedback, possibly through wiring including the injection line, would give a resistance whose sign follows the sign of dV/dΦ, as seen (positive on the steep negative slope, negative on the positive slope). An order-of-magnitude intrinsic term, ω²Min²/Rd with ω = 1.56e6 s⁻¹, Min = 690 pH and an assumed Rd of 0.1–10 Ω, is 0.1–12 µΩ, far below the 7 mΩ inferred. The first-stage SQUIDs described in [28] are built with asymmetric loop inductance that gives self-feedback [C-002]; if the chip used here is of that kind, part of the flux-dependent resistance belongs to the device and to its effective input impedance. That would not explain why the flux dependence vanishes with the filter. Nothing in the paper excludes external feedback.

**Standard practice.** No check of the model against a changed circuit (P-14); SQUID parameters are not given (P-12).

**Strongest reading.** The bias-dependent change in Q and fr can be written as an effective series R and offset-free L variation in the readout loop. Whether this is the input impedance of the SQUID itself, rather than of SQUID plus feedback paths, is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Appendix A, Fig. 4, Sec. III B filter paragraph; C-008
- **Would settle it:** Ringdown flux sweeps with a known added series resistance, or with the input filter fitted, comparing measured Q(Φ) with the prediction from Fig. 4.
- **Summary:** The algebra gives an effective flux-dependent loop R and L; identifying them with the SQUID input is not established and the filter result conflicts with it.

### C-02: Resistance range and sign pattern

**Check.** Recomputed: δQ/Q0 = −0.156 gives +7.9 mΩ; +0.117 gives −6.0 mΩ. The peak-to-peak swing (about 14 mΩ) is robust. The offset is set by Q0: 5 % of (Lr/Mr)² R0 = 50.9 mΩ is ±2.6 mΩ, affecting signs near the crossings.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4, Table I, Eq. (A5)
- **Would settle it:** Propagate Q0 uncertainty into Fig. 4.
- **Summary:** The range and variation follow from the data, but the zero level carries at least ±2.6 mΩ from the 5 % uncertainty of Q0, which is not propagated.

### C-03: Zero crossing at zero gain

**Check.** Gain minima are near Φ = 0.12 and 0.73. RSQ crosses zero near 0.75, matching the second, but near 0.18 for the first, where |dV/dΦ|norm ≈ 0.18; at the gain minimum it is +1 to +3 mΩ. Within the Q0 offset uncertainty of C-02 this is not significant.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 4
- **Would settle it:** Propagate Q0 uncertainty and mark the crossings.
- **Summary:** One crossing matches a gain minimum; the other is at gain about 0.18, with R near +2 mΩ at the gain minimum.

### C-04: Inductance variation amplitude

**Check.** Fig. 4 points span −16 to +33 nH (49 nH), as Appendix A also states; the smoothed curve spans about 43 nH. The maximum near the gain minimum is as described.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Appendix A
- **Would settle it:** Say which curve the 44 nH refers to.
- **Summary:** Appendix extrema (−16 to 33 nH) and the plotted points give about 49 nH; 44 nH fits the smoothed curve.

### C-05: Range of the average inductance

**Check.** The range follows only if LSQ crosses zero. Fig. 6a lets LSQ stand for the input coil together with the SQUID, whose total inductance need not cross zero; if Lr already contains the input coil, the text does not say so. [15] was not read [C-004]. Taking fr,0 from Table I at face value, the mean δfr of about −0.31 Hz gives an average near +150 nH; the appendix attributes this to an offset from changed output settings, which is not measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a, Appendix A, Table I
- **Would settle it:** Measure fr,0 through the same chain as the biased sweep, and define which inductances Lr and LSQ contain.
- **Summary:** The bound rests on the premise that LSQ changes sign, which is not shown for the element LSQ represents here.

## Group C summary

- Verdicts: 0 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
