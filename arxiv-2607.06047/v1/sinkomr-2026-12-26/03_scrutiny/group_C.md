# Group C: Electrical and counting performance

### C-01: Metallic branch resistance at 3 K

**Claim (verbatim).** "At 3 K, we measure 𝑅𝑚 = 4.1 𝑘Ω." (Single photon counting performance, first paragraph)

**Internal evidence.** Only the value is given. Gold lying on NbTiN along its whole length is shorted below Tc, so the measurement needs either a test structure or a current-driven normal state, neither described.

**Literature.** None.

**Alternatives.** The value may include NbTiN normal resistance in parallel.

**Standard practice.** Method, structure, uncertainty.

**Strongest reading.** A metallic resistance of order kilo-ohms is plausible for a long, thin gold wire.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Single photon counting performance
- **Would settle it:** State the structure and method (separate gold wire, or current above Ic), with uncertainty.
- **Summary:** No method is given for measuring gold resistance in contact with a superconductor at 3 K.

### C-02: Hybrid and bare wire transients

**Claim (verbatim).** "Both exhibit nearly identical electrical transients (Fig. 3a), with peak amplitudes of ~100mV, rise time <1ns, and exponential decay constants of 6-7 ns." (Single photon counting performance; Fig. 3a)

**Internal evidence.** In Fig. 3a the red (hybrid) trace starts lower (≈90 vs ≈105 mV) and lies above the blue between about 5 and 18 ns. '6-7 ns' is a range, not a value for each device.

**Literature.** Not applicable.

**Alternatives.** Device-to-device differences in wire length (kinetic inductance) could produce or hide a difference.

**Standard practice.** Per-device τ with uncertainty, wire dimensions, averaging.

**Strongest reading.** Both devices give ~0.1 V pulses that recover on a nanosecond-to-ten-nanosecond scale.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Would settle it:** Fitted decay constants with uncertainties for both devices from averaged pulses.
- **Summary:** Amplitudes and decay scale are similar; the hybrid trace decays visibly more slowly and no fitted values are given per device.

### C-03: Metal inductance much smaller than kinetic inductance

**Claim (verbatim).** "The unchanged decay dynamics indicate that 𝐿𝑚≪𝐿𝑘 and that the metallic branch does not distort the reset process." (Single photon counting performance; Fig. 3a)

**Internal evidence.** After the hotspot closes, the recovery current flows mainly through L_k and the readout load R_L (normally 50 Ω; not stated). The metal branch carries of order R_L/R_m ≈ 50/4100 ≈ 1% of the signal current, so the decay time L_k/R_L is nearly independent of L_m.

**Literature.** The paper cites an electrical model of SNSPDs for the circuit; it was not opened here, and the argument above is from the circuit itself.

**Alternatives.** Identical decay follows from large R_m alone, whatever L_m.

**Standard practice.** Circuit fit.

**Strongest reading.** The gold branch does not strongly change the reset time.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a inset, R_m = 4.1 kΩ
- **Would settle it:** A circuit simulation showing how τ depends on L_m, or a direct L_m estimate.
- **Summary:** Pulses bound distortion of reset roughly, but a 4.1 kΩ branch beside a ~50 Ω readout cannot constrain L_m.

### C-04: Dark counts unchanged by the gold

**Claim (verbatim).** "comparable DCR for both the M-SNSPD (𝜇= 7.12 ± 3.4 counts) and the reference SNSPD (𝜇= 9.60 ± 3.8 counts), demonstrating that the metallic overlayer introduces no measurable excess dissipation or thermal hotspots" (Single photon counting performance; Fig. 3b)

**Internal evidence.** μ is in 'counts' per bin of unstated width. The scatter is near Poisson (√7.12 = 2.7, √9.6 = 3.1 against 3.4 and 3.8). I_c of each device is not given. The caption places the M-SNSPD on top; the panel labels place it below.

**Literature.** Not applicable.

**Alternatives.** Different I_c or wire width between the two devices can mask an effect at fixed I_b/I_c.

**Standard practice.** Rates in Hz against bias (P-13).

**Strongest reading.** At matched relative bias, one hybrid wire shows no more dark counts per bin than one bare wire.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b and caption
- **Would settle it:** DCR in counts per second against I_b/I_c, with I_c values, for several devices.
- **Summary:** One pair of devices; no bin width, so no dark count rate; caption swaps top and bottom.

### C-05: High count rates and low dark counts retained

**Claim (verbatim).** "while retaining the high-count rates and low dark count rates of conventional SNSPDs" (Abstract)

**Internal evidence.** The largest rate shown is ≈65 kHz (Fig. 3c,d). The 6–7 ns recovery suggests higher rates are possible but none is measured. No DCR in Hz is given (C-04), and no detection efficiency anywhere.

**Literature.** Standard figures of merit for SNSPDs are listed in [C-001].

**Alternatives.** Not applicable.

**Standard practice.** Standard SNSPD figures of merit: efficiency, DCR (Hz), maximum count rate, jitter (P-13). Efficiency and jitter are not claimed; rates are.

**Strongest reading.** The gold overlayer does not visibly degrade pulse shape or dark counts relative to one bare wire made the same way.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,b,c,d
- **Would settle it:** Count rate versus flux to saturation, DCR in Hz versus bias, and system detection efficiency.
- **Summary:** Only similarity to one bare reference wire is shown; no maximum count rate, dark count rate in Hz or detection efficiency.

### C-06: Linear pixel follows Malus law

**Check.** C/(2A + C) = 27.1/100.7 = 0.269, as stated. The points scatter by up to ≈±4 kHz around the fit, about 15 times Poisson noise for a 1 s count at 60 kHz (≈0.25 kHz); the integration time and the cause (source power drift is the obvious candidate) are not stated, and A and C carry no uncertainty. The sinusoidal dependence is clear.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Summary:** C/(2A+C) = 0.269 and the data follow the fit within their scatter.

### C-07: Linear pixel is a projective H/V measurement

**Claim (verbatim).** "The count rate maxima and minima coincide with |H⟩ and |V⟩, confirming a projective measurement onto the geometrically defined linear polarization basis." (Single photon counting performance; Fig. 3c)

**Internal evidence.** The extrema sit at HWP angles ≈±π/8 from the plot origin, i.e. 90° apart in polarization. That these are H and V relative to the chip depends on a zero that is not described. With visibility 0.27 the minimum rate is (1−0.27)/(1+0.27) = 57% of the maximum.

**Literature.** Generalized measurements are characterized by their POVM [C-012].

**Alternatives.** Not applicable.

**Standard practice.** Detector tomography of each pixel (P-9).

**Strongest reading.** The pixel has a preferred linear axis with modest contrast.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Would settle it:** State the waveplate calibration and write the measured POVM element.
- **Summary:** Visibility 0.27 is a weak POVM element, not a projector; the waveplate zero is not stated.

### C-08: Fit of chiral pixel response

**Check.** The fit tracks the points to within a marker; extremes ≈60.8 and ≈20.4 kHz agree with A ± (C ± B). The fitted phases and uncertainties are not reported.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Summary:** The curve follows the points closely and its extremes match the stated amplitudes.

### C-09: Circularity 0.86

**Claim (verbatim).** "yields a circularity of |𝐶|/(|𝐵| + |𝐶|) ≈ 0.86, confirming dominant circular dichroism and a strong preferential response to |L⟩ over |R⟩." (Single photon counting performance; Fig. 3d)

**Internal evidence.** Behind a QWP at angle θ, an input H gives S1 = cos²2θ = (1+cos4θ)/2, S2 = sin4θ/2, S3 = ±sin2θ. A linear Stokes response of size b_lin therefore appears with amplitude b_lin/2 at 4θ, while the circular response b3 appears in full at 2θ. So b_lin = 2B = 6.4 kHz against b3 = 19.3 kHz: circular share 19.3/25.7 = 0.75 (or 19.3/√(19.3²+6.4²) = 0.95 as a vector direction, ≈18° from the pole).

**Literature.** Standard Stokes calculus [C-011].

**Alternatives.** Not applicable.

**Standard practice.** Report the response vector.

**Strongest reading.** The pixel prefers L over R by about 3:1 in rate (≈61 against ≈20 kHz) and has a smaller linear component.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d fit values
- **Would settle it:** Report the pixel's fitted Stokes response vector.
- **Summary:** Circular response does dominate, but the ratio halves the linear term; equal-footing amplitudes give 19.3/(19.3+6.4) = 0.75.

## Group C summary

- Verdicts: 2 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-06, C-08
- Registry changes made in this phase: none
