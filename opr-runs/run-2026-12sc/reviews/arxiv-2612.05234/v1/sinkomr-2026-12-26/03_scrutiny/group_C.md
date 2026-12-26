# Phase 3: Group C, Phase-insensitive gain

### C-01: Phase-insensitive gain

**Claim (verbatim).** "Using two pump tones symmetrically placed about the resonator operating frequency, we activate four-wave mixing and obtain phase-insensitive gain approaching 18 dB" (Abstract; Figs. 3, 6)

**Internal evidence.** Fig. 6b and App. C give 17.13 dB as the largest measured spectral gain; Fig. 3c shows 17.6 to 17.9 dB at low signal power; Fig. 7 about 17.4 dB. "Approaching 18 dB" covers these. No uncertainty is given and the 0.7 dB spread between data sets is not discussed. How the 0 dB level is defined in Fig. 3a is not stated; the spectra go to 0 dB far from resonance.

**Literature.** Consistent in size with the +16 dB of Anferov et al. at 95 GHz [C-001].

**Alternatives.** Gain relative to a pump-off dip could inflate the number, but the spectra are referenced to the far-detuned level and Fig. 4a shows about 17 dB increase of the probe tone at the analyser.

**Standard practice.** A pump-off trace referenced the same way would be good to have (P-4, P-11).

**Strongest reading.** The claim as written, with a spread of about 0.7 dB between data sets.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a; Fig. 3c; Fig. 6b
- **Summary:** Measured peaks are 17.1 dB in the spectra and 17.6 to 17.9 dB in the compression sweep.

### C-02: Gain model reproduces spectra

**Claim (verbatim).** "The model reproduces both the peak gain and the frequency dependence of the measured response." (Sec. III B, p. 5)

**Internal evidence.** The curves in Figs. 3a and 6a follow the data, with small excess on the high-frequency tail. The fit uses a shared asymmetry phase and imbalance and one pump power per spectrum, so the change with pump power is fitted, not predicted. Fig. 3a cites Eq. (5), which lacks the phase factor of Eq. (C1) that was fitted. The κ and φ panels of Fig. 6 are constant by construction.

**Literature.** Eq. (5) was rederived from Eqs. (B22) to (B33) and agrees.

**Alternatives.** Not applicable to a statement of fit quality.

**Standard practice.** Give the fitted imbalance, Ω0 and residuals (P-6).

**Strongest reading.** The claim as written, as a description of a fit.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6a; App. C
- **Summary:** The fitted curves follow the five spectra; pump power is a free parameter for each.

### C-03: Inferred on-chip pump power

**Claim (verbatim).** "the inferred total on-chip pump power is approximately −55 dBm." (Sec. III B, p. 5; App. C)

**Internal evidence.** App. C fixes K and fits the power; only the product of K and power is constrained, so the factor-2 uncertainty in K (B-02) carries over to about ±3 dB. App. C itself says the on-chip powers are not precisely known, while Fig. 6 prints them to 0.01 dB. The review's check: with K/2π = -2 kHz, Δ/2π = 130 MHz, -54.87 dBm and Ω0 taken from Fig. 7 (90.856 GHz), a self-consistent solution of Eqs. (B19)-(B20) with a 40:60 power split gives a detuning of 20 MHz and 17.0 dB gain, so the stated values are mutually consistent for that assumed Ω0 (n1 about 4.5e3, n2 about 7.7e4).

**Literature.** Not applicable.

**Alternatives.** Other combinations of K, imbalance and Ω0 may fit as well.

**Standard practice.** State the uncertainty and the fitted imbalance and Ω0 (P-6).

**Strongest reading.** About -55 dBm if |K|/2π = 2 kHz per photon, uncertain by about 3 dB.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. C; Fig. 6b
- **Would settle it:** An independent pump-line calibration, or the fit repeated at |K|/2π = 1 and 4 kHz with the resulting power range.
- **Summary:** The value is a fit output that scales with the assumed K, itself uncertain by a factor of two; no uncertainty is given.

### C-04: Gain-bandwidth product

**Claim (verbatim).** "with an average gain–bandwidth product of 37 MHz." (Abstract; App. C; Fig. 6e)

**Internal evidence.** Fig. 6e values are about 38.8, 36.9, 36.0, 35.9 and 36.2 MHz, mean 36.8 MHz. Eq. (C3) with κc/2π = 65.03 MHz, κ/2π = 66.71 MHz and Δc/2π = 23 MHz gives 32.5 x sqrt(1+(46/66.7)^2) = 39.5 MHz, matching the dashed line. The values come from fitted curves, which follow the data. No uncertainty is given.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** An uncertainty from the fit would be good to have (P-2).

**Strongest reading.** The claim as written, as a fit-derived value.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6e; App. C
- **Summary:** Fitted values 36 to 39 MHz average 37 MHz and sit below the analytic high-gain value.

### C-05: 1 dB compression power

**Claim (verbatim).** "The amplifier exhibits a 1-dB compression power of P1dB ≈ −77 dBm at the device input, with an uncertainty set by the input-line attenuation calibration." (Abstract; Sec. III B; Fig. 3c)

**Internal evidence.** Low-power gain is about 17.7 dB; 16.7 dB is crossed near -76.8 dBm (±0.3 dB reading). The power axis rests on "approximately 100 dB" of attenuation, with ±3 dB quoted. No itemised budget is given; the fixed elements in App. A and Fig. 5 (45 dB, 30 dB, 25 to 30 dB line, coupler) are of that order.

**Literature.** Not needed.

**Alternatives.** Gain drift during the power sweep could mimic part of the roll-off; no repeat or reversed sweep is shown.

**Standard practice.** A repeat sweep and an itemised attenuation budget would strengthen it (P-3).

**Strongest reading.** The claim as written, with the stated calibration uncertainty.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; Sec. III B
- **Summary:** Fig. 3c falls by 1 dB near -77 dBm; the ±3 dB rests on an estimated attenuation that is stated.

### C-06: No pump tone at the centre frequency

**Claim (verbatim).** "The two pumps define the 4WM center frequency Ω0 ; we do not apply a physical pump tone at this frequency." (Sec. III B, p. 4)

**Internal evidence.** App. A: the ×6 source drives the mixer as local oscillator and the two tones are "symmetrically detuned from the LO frequency", so the oscillator sits at Ω0. Carrier suppression is not given (P-13).

**Literature.** Not needed.

**Alternatives.** A residual carrier at Ω0 would be a third tone inside the gain band, at the degenerate point, 25 mHz from the probe in Fig. 3b.

**Standard practice.** Measure and report carrier leakage (P-13).

**Strongest reading.** No pump at Ω0 is applied on purpose; how much leaks there is unknown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. A; Fig. 5
- **Would settle it:** A spectrum of the combined input or output with pumps on and probe off, showing the carrier at Ω0 relative to the pumps.
- **Summary:** The pumps are IQ-mixer sidebands of a local oscillator at Ω0, whose residual leakage is not reported.

### C-07: Advantages of the two-pump scheme

**Check.** Xu et al. state that their off-resonant two-tone scheme allows analysis without filtering the drive and largely suppresses spurious processes (C-005).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-005
- **Summary:** The cited work states both advantages for its two-tone scheme.

### C-08: Pump-power consistency check

**Claim (verbatim).** "Comparing the detected pump tones with the more accurately calibrated probe tone gives a power separation of approximately 35 dB, providing an experimental consistency check on these estimates." (App. C, p. 11)

**Internal evidence.** The spectrum is not shown, and the probe power and line transmission at pump frequencies 130 MHz away are not given.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Show the data behind a calibration check (P-3).

**Strongest reading.** A reported cross-check that a reader cannot evaluate.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: App. C
- **Would settle it:** The output spectrum with both pumps and the probe, and the line transmission used at each frequency.
- **Summary:** No spectrum or numbers beyond the 35 dB figure are shown.

## Group C summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-05
- Registry changes made in this phase: none
