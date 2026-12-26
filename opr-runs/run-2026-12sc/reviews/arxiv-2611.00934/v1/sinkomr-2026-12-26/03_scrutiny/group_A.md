# Phase 3: Group A, Model and feasibility

### A-01: Reversed-Kerr mechanism

**Check.** Ref. [17], opened in full as its preprint [C-002], demonstrates phase matching by sign reversal of the Kerr nonlinearity in a 700-cell SNAIL line, and Fig. 1(e) shows the sign change.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(e); C-002
- **Summary:** Ref. [17] introduces this mechanism; Fig. 1(e) shows g4 negative at half flux.

### A-02: Model of coupling and mismatch

**Check.** Rederived: the resonant cubic terms of Eq. (A8) give the prefactors of Eqs. (A11), (A12), (A14), (A15) and the six-permutation coupling of Eq. (A21); (A16)-(A19) follow algebraically. The Taylor coefficients (A3)-(A5) agree with expansion of Eq. (A1).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (A1)-(A22)
- **Summary:** The self-phase, cross-phase and coupling coefficients follow from Eq. (A8).

### A-03: Dual against single-pump mismatch

**Claim (verbatim).** "At Φext /Φ0 = 0.5, the mismatch remains below the single-pump value up to ∼ −77 dBm" (Sec. II.A, Fig. 2(a,b))

**Internal evidence.** Read from Fig. 2 at 600 dpi (±0.001 1/a). Flux 0.5, single pump: Δk ≈ 0.000 at −100 dBm, 0.002 at −77 dBm. Dual pump: ≈ 0.003 at −100 dBm, 0.018 at −77 dBm. The dual-pump value is larger at both ends and everywhere between. The comparison is at equal power per pump, so the dual case carries twice the total power and also has a linear offset.

**Literature.** Not a literature claim.

**Alternatives.** "The single-pump value" may mean the single-pump saturation value the preceding paragraph states (Δk ≃ 0.02 a⁻¹) rather than the single-pump curve at the same power. The dual-pump curve reaches that value near −77 dBm, so on this reading the sentence holds. A comparison at equal total power would move the dual curve by 3 dB (to about 0.009), still above the single-pump curve (0.002).

**Standard practice.** P-5.

**Strongest reading.** The dual-pump mismatch stays below the single-pump saturation value up to about −77 dBm per pump. Compared power for power at flux 0.5, it is the larger of the two throughout.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a,b)
- **Would settle it:** Plot the single- and dual-pump mismatch for one flux on one axis.
- **Summary:** True against the single-pump saturation value; false if the two curves are compared at equal power.

### A-04: Phase matching preserved

**Claim (verbatim).** "This analysis shows that dual-pump driving preserves phase matching at low pump powers, while at higher powers the phase mismatch increases more rapidly" (Sec. II.A, Fig. 2(b))

**Internal evidence.** Fig. 2(b) gives Δk per cell. The line has 700 cells, and gain depends on Δk·N. From the plot: flux 0.5 near the optimum (about −77.6 dBm per pump), Δk ≈ 0.017, so Δk·N ≈ 12 rad; flux 0.0 (about −74 dBm per pump), Δk ≈ −0.026, so Δk·N ≈ −18 rad. Even at −100 dBm the flux-0.5 offset gives 0.003 × 700 ≈ 2 rad. Appendix F's Fig. 11(b) shows mismatch changes of only ±0.7 rad over ±10 dB of imbalance, which points to a much smaller total nonlinear mismatch than Fig. 2 implies; U for Fig. 11 is not given.

**Literature.** Ref. [17] [C-002] matches phase by cancelling linear against Kerr mismatch for one pump; it does not treat this dual-pump case.

**Alternatives.** The plotted values may use a unit other than one cell, or pump amplitudes referred to a different point than the experimental powers. Neither is stated.

**Standard practice.** A feasibility calculation states the circuit parameters and compares Δk·N with |χ|N (P-2, P-17). Neither parameters nor χ are given.

**Defence.** The sentence ends "without precluding degenerate 4WM" (Sec. II.A), which the squeezing measurements of Figs. 4-6 show directly, and Sec. IV says the measurements do not isolate phase matching. No measured conclusion rests on the calculated values, so the finding calls for a correction or clarification only.

**Strongest reading.** The mismatch grows with pump power; it is small compared with 1/N only well below the operating powers, on the plotted values.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b), Sec. II (700 SNAILs), Fig. 11(b)
- **Would settle it:** Circuit parameters, χ, and Δk·N at the experimental operating points, compared with the measured dual-pump gain.
- **Summary:** At the measured optima the plotted mismatch times 700 cells is of order 10 rad.

### A-05: Simulated single-pump profiles at half flux

**Check.** Fig. 2(c) shows broad two-lobed profiles and a higher 6.5 GHz curve at 5.15 GHz. Note: the quoted pairs equal I²×50 Ω (0.5 µA gives −79 dBm); the port convention behind this is not stated, and other conventions for a current source differ by several dB.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c)
- **Summary:** Fig. 2(c) shows this; the current-to-power convention is not stated.

### A-06: Simulated profiles at zero flux

**Check.** Fig. 2(d) shows bell-shaped profiles crossing near 5.15 GHz at about 3 dB. The measured single-pump curves in Fig. 9(b) also agree within about 0.5 dB.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(d), 9(b)
- **Summary:** Fig. 2(d) shows two similar gains of a few dB at 5.15 GHz.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
