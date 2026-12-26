# Group B scrutiny

### B-01: calibration traces match simulation

**Claim (verbatim).** "agree well with a master equation simulation … leaving the readout contrast as the only free parameter per trace." (p.2-3)

**Internal evidence.** Figs. 2c-e and S8 show good agreement over almost two decades of ggain. SI V.D.2 (p.31) states that three contrasts Ag, Ae, Af are free and that a cavity detuning is fixed to a measured value at each ggain. The legend of Fig. 2 calls the lines 'Fit'.

**Literature.** Not needed.

**Alternatives.** With three free contrasts, offset and scale are absorbed; the time constants and oscillation frequency still test ggain.

**Standard practice.** P-11: an independent check of ggain, which is good practice.

**Strongest reading.** Simulations with the Stark-calibrated ggain reproduce the time scales and oscillation frequencies, with three readout contrasts free per trace.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.31, Eq. (S82)
- **Would settle it:** Correct the sentence and tabulate the fitted contrasts and detunings.
- **Summary:** Agreement is shown, but with three free contrasts per trace, not one.

### B-02: saturation above f attributed to leakage

**Claim (verbatim).** "saturation in the readout contrast above the |f⟩-value can be attributed to leakage to higher transmon levels" (p.3)

**Internal evidence.** Figs. 2c and 2e show the excess. No level-resolved measurement is shown. The calibration simulation keeps only three transmon levels (p.31) and still follows the slow rise in Fig. 2c.

**Literature.** No source cited.

**Alternatives.** Readout at ωb − χ gives contrasts for g, e, f that are free in the fit; slow relaxation toward g, which the three-level simulation contains, could produce the slow rise. Nothing excludes this.

**Standard practice.** P-25: leakage is normally shown by multi-state readout.

**Strongest reading.** The signal rises above the f reference at long times or large amplitude; the cause is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, p.31
- **Would settle it:** Single-shot or multi-frequency readout giving h-state population after long pumping.
- **Summary:** Leakage is offered without a measurement, and a three-level simulation already follows the rise.

### B-03: Stark-shift calibration of ggain

**Check.** Fig. S5b fits the measured g-e shift with c = 3.219 ± 0.006 V⁻¹; ggain = λ|δω|/2 follows from ggain = αλ|ξ|². The quoted uncertainty is statistical only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Method is described and consistent with the calibration traces.

### B-04: g-e shift closer to Floquet value

**Claim (verbatim).** "the prediction based on the |g⟩ - |e⟩ shift is closer to the Floquet value than the one based on the |e⟩ - |f⟩ shift." (p.29)

**Internal evidence.** No numbers or figure for the Floquet splitting of the transmon-cavity system are given. Fig. S5a shows only the single-transmon shifts.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** A comparison claim normally shows the compared values.

**Strongest reading.** The g-e shift follows the perturbative formula in Fig. S5a.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.29, Fig. S5a
- **Would settle it:** Plot the three ggain estimates against pump amplitude.
- **Summary:** The stated comparison is not shown.

### B-05: width of the gain resonance in pump frequency

**Claim (verbatim).** "a Lorentzian centered at ωp = ωgain with a full width at half maximum of κb ." (p.29, Eq. S79)

**Internal evidence.** The gain uses two pump photons (p.2; Eq. S44): 2ωp = ω_ef + ω_cav − shift. A pump offset δ detunes the two-photon resonance by 2δ. Putting 2δ into the cavity Lorentzian of Eq. (S66) gives κgain ∝ 1/(1 + 16δ²/κb²), a full width of κb/2 ≈ 429 kHz in ωp/2π. Eq. (S79) has 4δ²/κb².

**Literature.** Follows from the paper's own equations; no outside source needed.

**Alternatives.** The x axis of Fig. S7 could be a two-photon detuning, but it is labelled (ωp − ωgain)/2π.

**Standard practice.** P-24.

**Strongest reading.** The Lorentzian form holds; the width in pump frequency is half that stated.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.2, Eq. (S44), Eq. (S66)
- **Would settle it:** Correct Eq. (S79), or state that the plotted detuning is twice the pump offset if so.
- **Summary:** Two pump photons make the gain width κb/2 in pump frequency, not κb.

### B-06: width agreement as evidence for adiabatic elimination

**Claim (verbatim).** "This agreement indicates that the engineered gain arises from the adiabatic elimination of the cavity mode…" (p.30)

**Internal evidence.** Fig. S7: T1f peaks at resonance with fitted width 858 ± 36 kHz. The comparison is with κb/2π = 858 kHz. The text itself says T1f is not proportional to κgain here, so the T1f width need not equal the gain width, and the gain width is κb/2 (B-05).

**Literature.** Not needed.

**Alternatives.** Reviewer calculation: solving Eqs. (S80)-(S81) at 155 kHz with the factor of 2 and nth = 0.025 gives a T1 width of 830 kHz in pump frequency and T1 = 0.59 ms at 1 MHz offset, close to the data. So the data are compatible with the model, but for another reason than the one given.

**Standard practice.** P-24.

**Strongest reading.** A resonance of about cavity-linewidth scale is measured, and it is compatible with the full model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S7, Eq. (S44)
- **Would settle it:** Overlay the full-simulation T1f(ωp) on Fig. S7.
- **Summary:** The equality with κb is not the expected prediction, though the full model roughly reproduces the width.

## Group B summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
