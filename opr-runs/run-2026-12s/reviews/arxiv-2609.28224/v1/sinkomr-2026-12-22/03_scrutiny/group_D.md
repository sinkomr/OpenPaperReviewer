# Group D: Velocity extraction and model

### D-01: Velocity model

**Claim (verbatim).** "This yields a plasmon velocity of the form: v1D = sqrt(eWG/(m∗Cµ))" (p.4; SI Eq. (9))

**Internal evidence.** Eq. (9) substitutes G = neµ, a diffusive sheet conductance, and the figures then use G as the measured channel conductance in units of 2e²/h. Calculation with G = 10 G0 = 7.75×10^-4 S, W = 3×10^-7 m, µ = 124 m²/Vs, m* = 0.067 m_e, C = Wε0·12.5/d = 3.3×10^-10 F/m: v² = eWG/(m*Cµ) = 1.5×10^10 m²/s², v = 1.2×10^5 m/s. Fig. 4 gives about 1.65×10^6 m/s, and vF = 2.6×10^5 m/s. The sheet conductance neµ is 0.073 S, about 90 times 10 G0; with it Eq. (9) gives 1.2×10^6 m/s, independent of the channel count. With C ∝ W, W also cancels, so the model as written contains no dependence on the number of channels.

**Literature.** The multichannel dependence of 1D plasmon velocity is established through mode counting and capacitance [C-003], not through mobility.

**Alternatives.** A reading in which G is sheet conductance matches no axis of Fig. 4.

**Strongest reading.** v ∝ sqrt(N) is a reasonable expectation for a multichannel wire, but this derivation does not give it (P-13).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.4; paper: SI Eqs. (8)-(9) p.22; paper: Methods p.6
- **Would settle it:** A derivation in terms of channel number (kinetic inductance per channel plus capacitance), evaluated numerically against Fig. 4.
- **Summary:** With measured conductance and stated parameters the formula gives 1.2×10^5 m/s, 14 times too small.

### D-02: Borrowed 2D velocity

**Claim (verbatim).** "The propagation velocity in the two-dimensional electron gas, vp2D , has previously been measured to be vp2D = 1.3 × 107 ms−1" (SI IV, p.20)

**Literature.** Wu et al. report an average pulse velocity of about 1.1×10^7 m/s [C-001], on a wafer with higher density (6.3×10^11 cm^-2 illuminated) and a different geometry. The thesis also cited could not be opened [C-004]. An earlier study by an overlapping team used (1.0 ± 0.2)×10^7 m/s [C-002].

**Internal evidence.** No measurement of v_p2D on this device is shown, although the depletion-gate and zero-gate data could constrain it. Ungated 2D plasmons are dispersive (v ∝ n/ω at fixed geometry), so a single value needs a frequency.

**Alternatives.** Using 1.0×10^7 m/s moves v_B(11 G0) from 1.73 to 1.92×10^6 m/s; 7×10^6 gives 2.42; 2.6×10^7 gives 1.48 (an illustrative range). In the authors' favour, the cited 1.0-1.1×10^7 m/s shifts v(10.25 G0) by only +7 to +11%, about the size of the plotted error bars; the concern is that no value was measured on this device and none carries an uncertainty.

**Strongest reading.** v_p2D is of order 10^7 m/s, known to perhaps a factor of 1.5 for this device.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; C-002; C-004
- **Would settle it:** Measure the 2D transit time on this device (gates grounded) and propagate its uncertainty.
- **Summary:** The opened source reports about 1.1×10^7 m/s on a different wafer; no uncertainty is propagated.

### D-03: Velocity values

**Claim (verbatim).** "At high conductance (G = 10 G0), the velocity reaches approximately 1.7 × 106 m s−1 . As the number of conducting channels is reduced, the velocity decreases continuously, reaching approximately 0.7 × 106 m s−1 at G = 2 G0 ." (p.4)

**Internal evidence.** Read from Fig. 4: 1.65×10^6 m/s at 10.25 G0, 0.79 at 2.2 G0 and 0.73 at 1.55 G0, so the 2 G0 value in the text is about 10% below the plot. The error bars (±7-12%) are not defined. Fig. 4 spans 1.55-10.25 G0 although SI IV states 2-11 G0, and its upper points do not sit at the abscissae of Fig. S17.

**Alternatives.** The values scale with the fringe assignment (C-04) and v_p2D (D-02). Recalculated from the digitized points, v(10.25 G0) ranges over 1.43-2.27×10^6 m/s for v_p2D = 2.6×10^7 to 7×10^6, while v(2.2 G0) stays at 0.76-0.84. The low-G values, from the 30 µm segment, are robust to about 7%.

**Standard practice.** Time of flight over two or more known lengths removes the offsets (P-10).

**Strongest reading.** v of order 10^6 m/s rising by a factor of about 2 (1.7-2.7) between 2 and 10 G0.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; paper: SI IV; C-001; C-002
- **Would settle it:** Transit times for several segment lengths, with a full uncertainty budget.
- **Summary:** Trend holds; absolute values depend on an assumed cavity and borrowed 2D velocity.

### D-04: Square-root scaling

**Claim (verbatim).** "The observed conductance dependence follows a square-root scaling, in agreement with previous experiments in the GHz regime" (p.4)

**Internal evidence.** A power-law fit to the digitized points gives exponent 0.46; apart from the lowest point they lie within 3% of a √G curve, much closer than the ±7-12% error bars, which suggests the bars are dominated by correlated terms or that the positions come from smooth fitted curves (P-8). Recomputing with v_p2D = 1.0-1.8×10^7 m/s gives 0.52-0.42; 0.7-2.6×10^7 gives 0.64-0.39.

**Literature.** Gate and channel-number control of 1D plasmon speed is established [C-002, C-003].

**Strongest reading.** Approximately √G for the assumed constants.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-002; C-003
- **Would settle it:** Raw fringe times versus G and an exponent fit with propagated uncertainty.
- **Summary:** Plotted points fit about G^0.46, but the exponent depends on the assumed 2D velocity.

### D-05: Consistency check

**Claim (verbatim).** "As an independent consistency check, the measured values of δ for configuration (ii) can also be used to calculate vB (G), yielding consistent results as shown in Fig. S17." (SI IV, p.21)

**Internal evidence.** The τ route uses v_C(5 G0), itself obtained with v_B(11 G0) from the δ route. The setting short 11 G0/long 5 G0 belongs to both configurations, so the τ route returns the configuration (i) value (1.73×10^6 m/s) there by construction; the δ route of configuration (ii) gives 1.64. Both routes use the same v_p2D and Eq. (7). What is new is that the variation of τ and of δ with V_S agree, which is a test of consistency of the segment-B transit change.

**Alternatives.** Any cavity or v_p2D error that rescales v_B(11 G0) propagates into both.

**Strongest reading.** The gate-induced changes of τ and δ are mutually compatible within the errors.

**Severity.** The paper claims consistency only (SI IV p.21; Fig. S17 caption), and that holds. The missing test of the absolute scale is counted under C-04, D-02 and D-03; here the correction is to drop "independent".

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI IV Eqs. (5)-(7); paper: Fig. S17
- **Would settle it:** A route independent of v_p2D and of the cavity assignment.
- **Summary:** Both routes share v_p2D and the cavity model, so agreement does not validate the absolute scale.

### D-06: Fermi wavelength

**Check.** λF = sqrt(2π/n) = 41 nm for n = 3.66×10^15 m^-2 (58 nm dark). The conclusion that several transverse modes are occupied in 300 nm still holds.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods p.6
- **Would settle it:** Correct the value.
- **Summary:** The stated density gives about 41 nm, not 13 nm.

## Group D summary

- Verdicts: 0 Supported, 4 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
