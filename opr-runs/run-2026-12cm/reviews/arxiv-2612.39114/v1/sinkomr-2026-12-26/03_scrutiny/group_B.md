# Group B: OD-FMR signal and cavity enhancement

### B-01: Signal peaks on resonance, but falls about 13-fold with the 25 nm mirrors; net enhancement is not shown.

**Claim (verbatim).** "By tuning the optical wavelength to the cavity resonances, we observe cavity-enhanced dynamical modulation of the light polarization induced by microwave-driven magnon excitations in YIG" (Abstract; Conclusion)

**Internal evidence.** Within each sample the OD-FMR amplitude is periodic in wavelength (Fig. 2). Across samples the colour-scale maxima are 1.3×10⁻⁴ mV (no mirrors), 8×10⁻⁵ mV (10 nm) and 1×10⁻⁵ mV (25 nm): the best cavity gives about 13 times less signal than no mirrors. The paper does not mention this. Dividing by the lower-panel peak heights (0.72, 0.30, 0.030) gives 1.8, 2.7, 3.3 ×10⁻⁴, a rise of about 1.8. This is only indicative: colour maxima are not fitted peaks, and the lower-panel quantity is unclear (A-08). Finesse rises by about 3. The Fig. 2 labels (10⁻⁵ to 10⁻⁴ mV) are also about a thousandfold below the Fig. 3 values for the 25 nm sample (14 µV; scale 2.3×10⁻² mV), so a unit label may be wrong; the 13-fold ratio assumes all three share one unit.

**Literature.** Multipass enhancement of Faraday rotation in a resonator is expected in principle; no source is needed to fault the comparison.

**Alternatives.** The authors could point to Fig. 2a, where on-resonance points ("cavity-enhanced MO") stand above a "generic MO" level; the panel's quantity is ambiguous (A-08) and it is not normalized to transmitted power. Periodic modulation of the signal also follows from the transmitted power being periodic. Unequal laser power, drive or lock-in settings between samples could change the absolute values; none are stated, and if they differ the samples cannot be compared at all.

**Standard practice.** Rotation angle (or signal divided by transmitted power) with and without mirrors at the same drive (P-10).

**Strongest reading.** Magnon-driven polarization modulation is detected in these cavities and is resonant at the optical modes. The absolute detected signal is not larger with mirrors; a modest gain per transmitted photon may exist but is not quantified.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a-c colour scales and lower panels
- **Would settle it:** Faraday rotation angle per transmitted power for the three samples at identical input power, drive and field, with uncertainties.
- **Summary:** Signal peaks on resonance, but falls about 13-fold with the 25 nm mirrors; net enhancement is not shown.

### B-02: Bright columns at the optical resonances in all three maps.

**Check.** All three maps show columns spaced like the optical resonances; for 25 nm Au the signal between columns is near the noise. This is a within-sample statement, unlike B-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** Bright columns at the optical resonances in all three maps.

### B-03: Geometry allows it and the signal follows the magnetic resonance field.

**Check.** In-plane bias with normal incidence gives a normal dynamic component, so linear Faraday modulation is allowed. The signal moves with drive frequency (Fig. 4), which excludes a field-independent pickup. No polarization-angle test separates a quadratic (Cotton-Mouton) contribution.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2-4
- **Summary:** Geometry allows it and the signal follows the magnetic resonance field.

### B-04: No data or quantitative derivation show proportionality, and absolute signal falls as finesse rises.

**Claim (verbatim).** "the combination of multi-pass interaction and polarization-intensity conversion leads to an enhancement of the MO effect. ... The enhancement is proportional to the total number of light reflection." (Results, p.4)

**Internal evidence.** A qualitative argument (rotation adds on reflection, B-05), but no quantitative derivation and no plot of signal against finesse. Between tAu = 0 and 25 nm the finesse rises about 3-fold while the colour-scale maximum falls about 13-fold; normalized by lower-panel peak height the rise is about 1.8 (B-01).

**Literature.** Accumulation of non-reciprocal rotation over round trips is textbook, but the detected voltage also depends on transmission, mirror loss and the splitting between the two polarization resonances.

**Alternatives.** Mirror absorption and lower transmission; unequal settings.

**Standard practice.** A coupled two-polarization cavity model compared with measured signal per input power.

**Strongest reading.** Multiple passes can increase rotation per transmitted photon; the scaling is not tested. The authors could say the sentence is textbook expectation, not a result, and that abstract and conclusion do not state it; but p.4 highlights it as the reason for the cavity enhancement, so it needs evidence or weaker wording.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.4; Fig. 2 colour scales
- **Would settle it:** Normalized rotation for several finesse values at fixed drive, compared with a transfer-matrix model.
- **Summary:** No data or quantitative derivation show proportionality, and absolute signal falls as finesse rises.

### B-05: Standard non-reciprocity; the cavity lifetime is far shorter than the microwave period.

**Check.** Faraday rotation is non-reciprocal and adds on the return pass. Photon lifetime Q/(2πf) = 1.5×10⁴/(2π×194 THz) ≈ 12 ps against a 250-290 ps drive period, so magnetization is quasi-static during storage.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.4
- **Summary:** Standard non-reciprocity; the cavity lifetime is far shorter than the microwave period.

### B-06: Finesse measures the effective number of round trips.

**Check.** The effective number of round trips is set by the finesse [C-001]; Q also grows with cavity length.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** Finesse measures the effective number of round trips.

### B-07: Assignment is reasonable; the field is about 50 Oe below the paper's own Kittel formula.

**Check.** With γ = 2.8 MHz/Oe and Ms = 1750 Oe, 4 GHz needs H = 800 Oe; the peak is at 750 Oe. At 3.4 GHz: 622 against 583 Oe. Anisotropy or field calibration could account for this (speculation); neither is discussed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; p.5
- **Summary:** Assignment is reasonable; the field is about 50 Oe below the paper's own Kittel formula.

### B-08: Extra field resonances are consistent with magnetostatic modes set by the drive line.

**Check.** Satellites on both sides of the main line move with frequency (Fig. 4). Thickness exchange modes of an 11 µm film would be spaced far below 1 Oe (exchange field about 5×10⁻⁹ Oe·cm² × (π/t)², about 0.04 Oe; estimate), so lateral magnetostatic modes are the likely kind. No dispersion analysis is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2-4
- **Summary:** Extra field resonances are consistent with magnetostatic modes set by the drive line.

### B-09: The OD-FMR fit curve is 0.104 nm wide.

**Check.** The OD-FMR fit in Fig. 3c has FWHM 0.104 ± 0.005 nm, Q ≈ 14,900. This is the OD-FMR line; the cavity transmission line is wider (B-10, A-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Summary:** The OD-FMR fit curve is 0.104 nm wide.

### B-10: The widths are similar (about 0.11-0.13 and 0.10-0.12 nm), not shown to be equal.

**Claim (verbatim).** "The linewidth matches with the OR signal measured from the same device and laser location" (Results, p.4)

**Internal evidence.** Fig. 3c at 600 dpi: the drawn OR curve is about 0.11-0.12 nm wide and the OD-FMR curve about 0.104 nm, depending on the baseline taken. The reviewer's own Lorentzian fits to the plotted points give 0.125-0.129 and 0.099-0.119 nm. The OR line is wider by roughly 8-25%.

**Literature.** Not needed.

**Alternatives.** The OD-FMR response is a product of two polarization responses and can be narrower; the paper claims equality.

**Standard practice.** Quote both fitted widths (P-7).

**Strongest reading.** The two lines have similar widths, within about 25%; both are about 0.1 nm, as the paper's rounded value says.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Would settle it:** Both fitted widths with uncertainties.
- **Summary:** The widths are similar (about 0.11-0.13 and 0.10-0.12 nm), not shown to be equal.

### B-11: About 5 Oe only at half of squared amplitude; half of plotted amplitude spans about 13 Oe.

**Claim (verbatim).** "For the Kittel mode as marked by the orange line, the full-width-half-maximum (FWHM) field linewidth is ∆H = 5 Oe" (Results, p.4; Fig. 3b)

**Internal evidence.** Fig. 3b: maximum about 23 µV at 583.5 Oe; half (11.5 µV) is crossed near 572.6 and 586.2 Oe, 13.6 Oe, including a shoulder at 575-578 Oe. At 23/√2 = 16.3 µV (half power for a magnitude signal) the width is about 5.4 Oe. The drawn arrow sits near 15 µV. No magnetic-resonance fit is shown. Also, Fig. 3b reaches about 23 µV at 583 Oe while the Fig. 3c peak at 583 Oe is about 14 µV, although 3b is described as the fitted peak amplitudes; the difference is not explained.

**Literature.** Not needed: for a Lorentzian, the magnitude's half-maximum width is √3 times the power width.

**Alternatives.** The 5 Oe may be a half-power width; the text does not say.

**Standard practice.** A multi-peak complex-Lorentzian fit (P-11).

**Strongest reading.** The main line has a half-power width near 5 Oe, with an overlapping neighbour.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b, 3c
- **Would settle it:** A multi-mode fit of Fig. 3b stating the width definition, and the reconciliation of the 3b and 3c amplitudes.
- **Summary:** About 5 Oe only at half of squared amplitude; half of plotted amplitude spans about 13 Oe.

## Group B summary

- Verdicts: 7 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-03, B-09
- Registry changes made in this phase: none
