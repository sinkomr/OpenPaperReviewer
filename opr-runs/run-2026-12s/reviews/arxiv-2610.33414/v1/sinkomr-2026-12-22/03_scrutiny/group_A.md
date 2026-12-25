# Group A: Calibration and pulse conditions

### A-01: Self-consistent calibration framework

**Claim (verbatim).** "These results identify the microscopic origin of the sensitivity gap in graphene calorimeters and establish a self-consistent calibration framework for ultrafast nanoscale thermal detectors." (Abstract, p. 2)

**Internal evidence.** The paper shows pulses, a reflectometry-based absorption estimate, threshold curves and thermal parameters on one device. The internal consistency it claims (p. 13) is partial: Fig. 2(d) is not reproduced (B-05) and two values of α appear (C-07). A derivation the paper does not make: in Eq. (1), multiplying Ppulse, Σ and α by one factor k leaves Te(t) unchanged. Σ comes from input power and α from τth×3ΣATe², so an error k in the power scale moves measured Ep, Σ, α and the simulated Ep together. The agreement of simulation and data therefore tests the shape of the thermal model and the Ic(T) mapping, not the energy scale.

**Literature.** The procedure is that of the earlier bolometer work of [14] [C-003], which gives a steady-state method, not an independent check of pulse energy.

**Alternatives.** An error in line attenuation or in the graphene's share of the absorbed power would leave every internal comparison intact. Nothing in the main text excludes it.

**Standard practice.** A calibration paper normally states the uncertainty of its energy scale (P-2, P-3, P-17). The method is in SI S1, not supplied.

**Strongest reading.** The device's switching response to calibrated-by-reflectometry nanosecond pulses is measured and a thermal model is built from measurements on the same device.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 7, Eq. (1), Fig. 2(b); C-003
- **Would settle it:** An energy uncertainty budget (attenuation, S11 reference, absorbed fraction) or an independent in-situ power calibration, such as Johnson noise thermometry.
- **Summary:** A working pulse-calibration procedure is shown; internal consistency is partial and shares the input-power scale, so it cannot verify absolute energy; no calibration uncertainty is given in the main text.

### A-02: Absorbed-energy calibration and 90% absorption

**Claim (verbatim).** "The resonator exhibits a broad 3-dB bandwidth (Δf ∼ 0.9 GHz; Fig. 2(b)), resulting in a spectrum-averaged absorption of ~ 90 % for the tp = 2 ns pulses." (p. 7)

**Internal evidence.** Fig. 2(b) shows a dip of about −23 dB and a band below −3 dB roughly 0.9 GHz wide, which agrees with the stated Δf. Off resonance, S11 ripples between about 0 and −5 dB, so the reference subtraction leaves a residual that bears on the absorbed fraction.

**Literature.** The method is cited to [14] [C-003]. That paper notes that contact resistance could dissipate photon energy outside the graphene.

**Alternatives.** Loss in the resonator metal, contacts or lines would be counted as absorption in graphene.

**Standard practice.** Loss channels should be separated or bounded (P-17).

**Strongest reading.** Most of the pulse power is not reflected near resonance.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b), p. 7
- **Would settle it:** SI Fig. S1 with the reference traces and the uncertainty of the absorbed fraction.
- **Summary:** The absorption estimate depends on SI Fig. S1, which was not supplied; off-resonance S11 ripple of several dB is visible.

### A-03: Pulse much longer than resonator response

**Check.** Recomputed: 1/(2π × 0.9×10⁹ s⁻¹) = 1.77×10⁻¹⁰ s. tp ≥ 1 ns is more than five times longer.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 9
- **Summary:** 1/(2π×0.9 GHz) = 0.18 ns, well below the pulse widths.

### A-04: Ep at 2 ns within 20% of the zero-width limit

**Check.** Read from Fig. 3(c): 22.6 meV at 2 ns and about 19 meV extrapolated to zero width, a difference of about 19% (±3%).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(c)
- **Summary:** Fig. 3(c) gives about 22.6 meV at 2 ns against an extrapolation near 19 meV.

### A-05: Origin of saturation below 2 ns

**Claim (verbatim).** "At shorter pulse widths (tp < 2 ns), a saturation-like behaviour is observed, likely originating from distortions in the microwave delivery chain rather than the intrinsic detector response." (p. 10)

**Internal evidence.** The points at 1–2 ns lie above the simulated line. No measurement of the delivered pulse shape is shown.

**Literature.** None cited.

**Alternatives.** AWG bandwidth, the IQ mixer, the resonator, or a finite electron thermalisation or junction response time would all flatten the curve.

**Standard practice.** P-5: the cause should be measured or left open.

**Strongest reading.** The data flatten below 2 ns.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c), p. 10
- **Would settle it:** Measured pulse envelopes at the fridge input for tp = 1–2 ns against the nominal shapes.
- **Summary:** The delivery-chain explanation is offered without any measurement that tests it.

### A-06: Linear Ep–tp slope set by cooling

**Check.** Slope (39 − 22.6 meV)/8 ns ≈ 2.0 meV/ns = 3×10⁻¹³ W. Cooling ΣA(T³ − T0³) with Σ = 1.03 W m⁻² K⁻³, A ≈ 2.1 µm² (inferred from Fig. 4(c)) and T = 0.5 K is 2.7×10⁻¹³ W.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c), Eq. (1)
- **Summary:** The measured slope of about 2.0 meV/ns matches the cooling power near the peak temperature.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
