# Phase 3, Group D: Design guidance

### D-01: suppression by choice of parasitic capacitances

**Claim (verbatim).** "we show that drive crosstalk can be suppressed with the right choice of parasitic capacitances" (Abstract)

**Internal evidence.** Fig. 5 computes null positions against capacitances within the model. Only one device is measured; no capacitance was set in advance to place a null, and the designed values do not predict the observed nulls (C-05). The title says "by designing".

**Literature.** That stray and induced capacitances set drive crosstalk in floating circuits is consistent with [C-001].

**Alternatives.** The measured dips may arise partly from paths the designer does not control (B-07).

**Standard practice.** A design claim is normally shown with at least two devices, or two lines, designed to differ (P-15, P-10).

**Strongest reading.** Within the circuit model, the null position depends on the drive capacitances, and the one device shows nulls.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-05
- **Basis:** paper: Fig. 5, Table I
- **Would settle it:** devices with deliberately different drive capacitances whose measured nulls move as predicted.
- **Summary:** Shown in a model; no measured structure was designed to test it.

### D-02: making both nulls coincide

**Claim (verbatim).** "This behavior provides flexibility to bring the two frequencies to coincide to achieve complete cancellation of control crosstalk through suitable choices of drive-to-coupler capacitances." (Sec. IV A)

**Internal evidence.** Fig. 5(a) varies Cdc with other values from Table I. Those values are one of a degenerate family (C-01). Starting from the equally good XY2 solution with Cdc = 0, raising only Cdc to 29.5 aF moves its null from 4.06 to 0.53 GHz (checks/ section 4), unlike the gentle slope of Fig. 5(a). Among sets that give identical Table I curves, adding 10 aF to Cdc moves the XY2 null from 4.07 to anywhere between 3.29 (Cdc = 0 member) and 3.93 GHz (35 aF member), and the XY1 null from 3.94 to between 3.49 and 3.85 GHz (checks/ section 8). Sec. IV A cautions that the trends depend on the target-island asymmetry and are not general to floating designs, but not that this asymmetry is undetermined for the measured device. "Complete cancellation" also needs the XY1 residual to be absent (B-07).

**Alternatives.** Not applicable.

**Standard practice.** Show the design curves for the range of parameter sets that fit (P-12).

**Strongest reading.** In the model, Cdc shifts the nulls, so coincidence is possible; the plotted sensitivity is not established for this device.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: Fig. 5(a), Table I; checks/
- **Would settle it:** electromagnetic extraction fixing all capacitances, then Fig. 5(a) recomputed.
- **Summary:** The Fig. 5(a) slopes depend on an arbitrary choice among equivalent fits.

### D-03: floating against grounded

**Claim (verbatim).** "Achieving this control appears easier for floating qubits than for grounded ones." (Sec. V)

**Internal evidence.** Fig. 5 compares one floating and one grounded parameter set (Table IV). Sec. IV A says the floating trends depend on target asymmetry and are not general.

**Alternatives.** Another grounded parameter set could reverse the comparison.

**Standard practice.** Sweep the parameters of both (P-9).

**Strongest reading.** For the two chosen parameter sets, floating nulls are closer together.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV A, Fig. 5
- **Would settle it:** a parameter sweep of both architectures.
- **Summary:** One example each; the paper's own caveat limits generality.

### D-04: weaker dependence at negative ΔCvictim

**Check.** A statement about the plotted model curve (Fig. 5c), which shows the flattening. Its values inherit the degeneracy of C-01 (P-3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Visible in the computed curve for the stated parameters.

### D-05: off-resonant population suppressed by orders of magnitude

**Claim (verbatim).** "In both cases, the population exhibits a pronounced minimum near the corresponding crosstalk-null frequency, where the unwanted excitation is suppressed by several orders of magnitude." (Sec. IV B)

**Internal evidence.** Fig. 6 is computed from the fitted model (Eqs. 25-30) and shows this. Using measured rates and Δ = 94 MHz, P = R²/(R²+Δ²): XY1 goes from 1.9e-3 at 4.06 MHz to 2.6e-4 at the measured floor of 1.5 MHz, a factor of 7; XY2 goes from about 1.5e-3 at 3.6 MHz to 1e-5 at 0.29 MHz, a factor of about 150 (checks/ section 6; XY2 by the same formula). The XY1 discrepancy is stated in Sec. III but not carried into this section.

**Alternatives.** Not applicable.

**Standard practice.** Predictions for the device use measured floors (P-9).

**Strongest reading.** The model predicts deep minima; the measured rates imply about one order of magnitude or less for XY1 and about two for XY2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3(b, d), 6
- **Would settle it:** a direct measurement of victim population under off-resonant drive.
- **Summary:** True of the model curve, not of the measured XY1 floor.

### D-06: nulls at a low-ZZ point

**Check.** Worded "could, in principle". The XY1 and XY2 nulls have ZZ of about 40 and 170 kHz against minima near 1 kHz elsewhere (Fig. 13, read by eye), so the two do not coincide in this device.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A hedged design possibility.

### D-07: complement or replace compensation

**Claim (verbatim).** "a design-based approach to mitigating microwave crosstalk, which could complement or replace more cumbersome existing compensation techniques." (Sec. V)

**Internal evidence.** No gate or error-rate measurement, and no comparison with compensation.

**Literature.** Not opened for [6]-[9]; no verdict rests on them.

**Alternatives.** Not applicable.

**Standard practice.** Simultaneous randomized benchmarking with and without the design change (P-9).

**Strongest reading.** A possible direction.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Secs. III-V
- **Would settle it:** gate errors on a designed device compared with active compensation.
- **Summary:** No gate-level evidence for complementing or replacing compensation.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
