# Group A

### A-01: Polarization and effective field

**Check.** Ref. [58] reports Pr = (22 ± 2) µC/cm² and E* = 340 kV/cm with ≈50 % theory uncertainty [C-001] (P-2). It gives the crystal diameter as 0.46 cm against 4.5 mm here, which is within rounding. Whether the crystal was re-poled between 2021 and May 2022 is not stated; the paper says fatigue was minimal.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II; C-001
- **Summary:** Values match the cited measurement.

### A-02: 207Pb NMR detected with broadband SQUID

**Check.** Fig. 3a shows a resolved absorption and dispersion pair at 4697 kHz; Fig. 3c shows pulse-by-pulse saturation, which interference would not do; Fig. 4 shows a response that follows carrier frequency. Only one spectrum is shown, so detection across all 22 fields rests on Fig. 3d (12 points).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a, 3c, 3d
- **Summary:** Resonance and saturation behaviour are shown.

### A-03: Linearity from pulse-length dependence

**Claim (verbatim).** "The observed proportionality verifies that both the spin readout and the SQUID response are linear over the small-tip-angle range used for the calibration" (Sec. II, p.4-5; Fig. 3b)

**Internal evidence.** Three points: 0.115 ± 0.038, 0.293 ± 0.012, 0.707 ± 0.034 mV at 10, 20, 40 µs. A/τ = 11.5, 14.7, 17.7 µV/µs, so the response per unit pulse length rises by 54 %. A(40)/A(20) = 2.41 ± 0.15 against 2 expected (2.7σ). The 20 µs point lies about 3.5σ below the plotted line through the origin. A line through the outer points has a negative intercept of about −0.08 mV.

**Literature.** No citation is offered for this statement.

**Alternatives.** A transformer or excitation-coil rise time, amplifier dead time or an effective pulse shorter than programmed would give such an offset. Pulse-edge effects do not imply SQUID nonlinearity. None of these is examined.

**Standard practice.** Linearity would normally be shown with more amplitudes or durations and a fit with a free intercept (P-7).

**Strongest reading.** The amplitude grows monotonically with pulse length. The tip angles in question (θ ≤ 0.18 rad, sin θ = θ to 0.5 %) and flux-locked-loop operation make detector nonlinearity unlikely, but these three points do not show proportionality.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** A pulse-length or pulse-amplitude series with at least five points and a free-intercept fit.
- **Summary:** The three points are not proportional within their errors, so they do not verify linearity; linearity itself remains likely and the calibration uses fitted tip angles.

### A-04: Transfer coefficient 3.6 ± 0.1 mV/rad

**Claim (verbatim).** "The ratio of the two quantities gives the value of the transfer function α = A0 /θ = 3.6 ± 0.1 mV/rad." (Sec. II, p.6; Fig. 3d)

**Internal evidence.** Re-fitting the 12 points read from Fig. 3d (x and y errors combined) gives α = 3.58 mV/rad with χ² ≈ 48 for 11 degrees of freedom. One point (θ ≈ 0.149, A0 ≈ 0.41) is about 6σ below the line, counting both error bars. The unweighted mean ratio is 3.68 ± 0.11 (standard error), so the quoted ±0.1 is about the size of the scatter-based error. The search used 22 fields but 12 points are shown. The frequency of each point is not given. Fig. 3c's curve levels off near 0.04 mV, which AN = A0 cos^N θ (Eq. 4) cannot do, so the fitted model includes an unstated offset, for example T1 recovery or noise bias.

**Literature.** Ref. [59] could be read only as an abstract [C-006].

**Alternatives.** Field-dependent circuit response (see A-05), a bad fit at one field, or T1 recovery during the pulse train would each produce scatter. The paper discusses none.

**Standard practice.** Show all fields, state exclusions, give α against frequency (P-2, P-7).

**Strongest reading.** The detection chain has an average scale near 3.6 mV/rad, with point-to-point scatter of about 10 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, 3d, Eq. (4)
- **Would settle it:** A table of α, θ, A0 and frequency for all 22 fields, with the fit model including its offset.
- **Summary:** The mean scale is supported; excess scatter, ten fields not shown and an unstated fit offset are not addressed.

### A-05: Frequency independence of α

**Claim (verbatim).** "This results in the ratio of amplitude to tip angle to be frequency independent." (Sec. II, p.5)

**Internal evidence.** The argument uses θ ∝ 1/f and A0 ∝ θ. But α = A0/θ is the voltage per unit angle, and the transverse magnetization per radian is Mz, which by the paper's Eq. (2) is proportional to Bz, hence to f. For the untuned flux-transformer pickup drawn in Fig. 1 the SQUID input current follows flux, not its time derivative, so α should scale as f: 5.3/4.6 = 1.15. Separately, θ in Fig. 3d spans 0.079–0.175 rad, a factor 2.2, whereas 1/f across 4.6–5.3 MHz gives 1.15.

**Literature.** Ref. [59] abstract does not address this [C-006].

**Alternatives.** A resonance of the transformer-fed excitation circuit could explain the spread in θ but not remove the Mz ∝ f dependence.

**Standard practice.** Fit α(f) = k f and compare with a constant (P-2).

**Strongest reading.** Over this narrow range α is constant to roughly ±8 % about its mean if it follows f.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (2), Fig. 1, Fig. 3d
- **Would settle it:** α plotted against frequency.
- **Summary:** Eq. (2) gives Mz ∝ f, so α should change by about 15 % across the bands; the effect on g_d is below that.

### A-06: Agreement with the earlier calibration

**Claim (verbatim).** "The transfer function obtained from this calibration procedure is in agreement with Ref. [59], which used the same experimental setup." (Sec. II, p.6)

**Internal evidence.** No value from Ref. [59] is quoted, so nothing can be compared.

**Literature.** The abstract of Ref. [59] confirms it studied 207Pb in PMN-PT with small-tip pulses; the full text was not reached [C-006].

**Alternatives.** Not applicable.

**Standard practice.** Quote the earlier value with its uncertainty (P-2).

**Strongest reading.** Ref. [59] performed a related calibration.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II; C-006
- **Would settle it:** The value and uncertainty of α in Ref. [59].
- **Summary:** The earlier value is not quoted and the source's full text could not be opened.

### A-07: T2* and linewidth

**Claim (verbatim).** "The best-fit decoherence time was T2∗ ≈ 30 µs at 5 MHz, which corresponds to the full width at half maximum (FWHM) linewidth" (Sec. II, p.6)

**Internal evidence.** 1/(π × 30 µs) = 10.6 kHz, not 9 kHz; 9 kHz corresponds to T2* = 35 µs. The half-maximum width in Fig. 3a read from the plot is about 10–11 kHz. The text gives this at 5 MHz while the figure is at 4697 kHz.

**Literature.** Not needed.

**Alternatives.** Rounding of T2* explains up to about 10 %, not 18 %.

**Standard practice.** Quote both with uncertainties (P-2, P-6).

**Strongest reading.** The linewidth is about 9–11 kHz and T2* about 30–35 µs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II, Fig. 3a
- **Would settle it:** The fitted Γ with its uncertainty.
- **Summary:** The two quoted numbers differ by 18 %.

### A-08: Agreement with 2000 ppm CSA width

**Check.** Ref. [58] found a 78 kHz excitation-spectrum width at 39 MHz (2000 ppm), attributed to CSA [C-001]. 2000 ppm of 4.6 MHz is 9.2 kHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II; C-001
- **Summary:** The field scaling reproduces the measured width.

### A-09: T1 at 4.6 MHz

**Check.** Ref. [60], by overlapping authors, reports (17 ± 2) s at 4.6 MHz for PMN-PT by saturation recovery [C-003]. The recovery curve is not shown here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II; C-003
- **Summary:** Consistent with the companion report.

### A-10: Field dependence of T1

**Check.** Ref. [60] reports 1550 ± 40 s at 40 MHz and 17 ± 2 s at 4.6 MHz [C-003]; Ref. [58] gives 25.8 min at the higher field [C-001]. The field ratio is 8.7 (about 10). The mechanism is modelled in Ref. [60], not here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II; C-001; C-003
- **Summary:** Measured T1 values at the two fields support a strong field dependence.

### A-11: Spin lineshape from a carrier-frequency sweep

**Claim (verbatim).** "In order to characterize the nuclear spin frequency response lineshape λ(ω), we varied the carrier frequency of the excitation pulses and recorded the spin FID response" (Sec. II, p.5; Fig. 4)

**Internal evidence.** The response in Fig. 4 is about 4 times wider than the 9 kHz line of Fig. 3a. A rectangular 40 µs pulse excites with amplitude sinc(πΔτ): 0.94 at Δ = 5 kHz and 0.76 at 10 kHz, FWHM 30 kHz. The points (≈17 at 5 kHz, 13.7–13.9 at ±10 kHz, peak 18.4) follow this: 0.75–0.76 at ±10 kHz. Convolving with a Lorentzian of T2 = 35 µs gives 0.79 and FWHM 33 kHz. The dashed curve's peak of 18.4 implies, for unit area, FWHM = 2/(π × 0.0184 µs) = 35 kHz, and only if the axis unit is 1/MHz; with the printed 1/kHz the area cannot be unity.

**Literature.** Ref. [58] measured a width much larger than the pulse bandwidth effect at 39 MHz (78 kHz) [C-001]; that does not carry to 4.6 MHz, where the line is about 9 kHz. Ref. [58] took its excitation spectrum with 1.6 ms pulses [C-001], forty times longer than here.

**Alternatives.** A second broad spin component would also widen Fig. 4, but Fig. 3a and T2* exclude a 35 kHz line as the FID width. The pulse bandwidth accounts for the width without new physics.

**Standard practice.** Use long, weak pulses or a CW sweep, or deconvolve the pulse spectrum (P-10).

**Strongest reading.** Fig. 4 shows the joint response of the spins and a 40 µs pulse. It is not the spin lineshape λ(ω).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a, Fig. 4; C-001
- **Would settle it:** The λ used in the limit, and a lineshape measured with pulses longer than about 300 µs (bandwidth below 4 kHz).
- **Summary:** Fig. 4's width is that of the 40 µs excitation pulse, about four times the spin linewidth, and its axis unit is inconsistent with unit area.

### A-12: Detection and small-tip calibration demonstrated

**Claim (verbatim).** "Our results demonstrate the detection and small-tip angle calibration of low-field 207 Pb nuclear magnetic resonance" (Abstract)

**Internal evidence.** Detection is shown (A-02). The paper defines the small-tip calibration as the transfer coefficient α = V/θ (Sec. II, p.4), with θ fitted from saturation (Fig. 3c) and α from 12 field settings (Fig. 3d). The scatter (A-04), the frequency argument (A-05) and the lineshape (A-11, Fig. 4) are separate matters; the sentence claims no precision and no lineshape.

**Literature.** Ref. [59] abstract reports small-tip-angle calibration in the same class of samples [C-006].

**Alternatives.** Not applicable.

**Standard practice.** Calibration of the amplitude chain as done; a resonant search also needs the spin response function, judged under A-11 and D-03 (P-10).

**Strongest reading.** 207Pb NMR was detected at low field and the voltage per radian measured to roughly 10 %.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II, Fig. 3
- **Summary:** Detection and a small-tip voltage-per-radian scale are shown; the lineshape problem is judged under A-11.

## Group A summary

- Verdicts: 6 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-04, A-11
- Registry changes made in this phase: none
