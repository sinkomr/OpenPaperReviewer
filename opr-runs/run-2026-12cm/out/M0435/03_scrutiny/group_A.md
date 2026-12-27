# Group A: Observation

### A-01: Blueshifted non-integer harmonics exist

**Claim (verbatim).** "we report giant blueshifted, non-integer HHG in a cuprate Mott insulator Sr2CuO3 produced by mid-infrared excitations." (abstract)

**Internal evidence.** Fig. 1a shows spectra moving progressively above the odd-integer grid; Fig. S3 shows the line shapes on a harmonic-order axis, where the HH13 peak sits near 13.7 and HH19 near 20.6 at the top field. These are shifts far larger than any plausible reading error and visible in the unprocessed line shapes, without the centroid.

**Literature.** Ikeda et al. report redshifts in the same compound at 0.263 eV drive and up to 12.3 MV/cm [C-001]. That is a shorter wavelength, matching the paper's redshift regime (Fig. 3c), so it does not conflict.

**Alternatives.** Spectrometer calibration error would not vanish at low field or depend on field, and the integer comb at low field (Fig. 1a, 1d) and in semiconductors (Fig. S5) excludes it. What causes the shift is judged in B-02 and D-04.

**Standard practice.** Wavelength calibration and repeat runs are not described (P-5, P-16); optional for an effect of this size.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1a, 1d, S3; C-001
- **Summary:** Large field-dependent blueshifts are visible directly in the spectra and vanish at low field.

### A-02: Onset and size of the shift

**Claim (verbatim).** "it sets in above ∼16 MV/cm and grows with harmonic order, reaching 0.27 eV at the 19th harmonic without clear saturation" (p.2)

**Internal evidence.** Read from Fig. 1d at 300 dpi: HH19 ≈ 0.27 ± 0.005 eV, onset near 16 MV/cm, monotonic ordering HH5 < … < HH19. Fig. S3 agrees: HH19 near order 20.6, so 1.6 × 0.164 eV ≈ 0.26 eV. The curves flatten at the top but still rise. Fig. S3 shows HH17 and HH19 riding on a sloping baseline comparable to half the peak, while Eq. S1 integrates "excluding the spectral background" without saying how; the HH19 value therefore has an unstated systematic uncertainty (P-8, P-9). No uncertainties are given anywhere (P-3). The fields are vacuum values (SI Secs. 2, 10).

**Literature.** None needed.

**Alternatives.** Background slope could move the centroid at the highest orders; lower orders are unaffected and show the same trend.

**Standard practice.** Error bars, repeat measurements and a stated centroid window would be expected; their absence does not change the sign or size at the level claimed.

**Strongest reading.** As written, with "≈0.27 eV" carrying an unquantified processing uncertainty.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1d, S3; Eq. S1
- **Summary:** Values agree between Figs. 1d and S3; no uncertainties or background procedure are given.

### A-03: Asymmetric line shape

**Claim (verbatim).** "the non-integer HHs become increasingly asymmetric relative to the peak, with a broader tail on their low-energy side" (p.2)

**Internal evidence.** In Fig. S3 a low-energy shoulder or tail is visible for HH9 to HH15. HH5 and HH7 look close to symmetric, and HH17 and HH19 sit on a rising baseline that can produce the appearance of a tail. No asymmetry measure is plotted.

**Alternatives.** A sloping background, or a spectrum integrating emission with different instantaneous shifts from any time-dependent phase (gating, or free-carrier phase modulation), gives a tail. The tail therefore does not single out gating, despite SI Sec. 3 calling it "a direct spectral hint"; Fig. S4 is a drawing, not a calculation.

**Standard practice.** A third-moment or two-sided width versus field and order, with the background model shown (P-9).

**Strongest reading.** Intermediate orders develop a low-energy tail at high field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S3
- **Would settle it:** Asymmetry parameter against field for every order after a stated background subtraction.
- **Summary:** Tail is visible for middle orders, not clearly for the lowest, and is not quantified.

### A-04: Polarization dependence

**Check.** Figs. 1b and S8 show two-lobed patterns peaked along b for orders 5 to 19, as expected for chain-confined currents. The SI says patterns up to HH19 are "shown" there while Fig. S8 stops at HH17; HH19 is in Fig. 1b.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Two-lobe anisotropy along the chains is shown directly.

### A-05: Departure from perturbative scaling

**Claim (verbatim).** "the field dependence of the integrated harmonic intensities exhibits a clear deviation from perturbative In ∝ E2n scaling" (p.2)

**Internal evidence.** With In ∝ E^(2αn), the perturbative value is αn = n. Fig. 1c gives α9 = 5.6, α13 = 5.1, α17 = 6.0, well below n, and all curves bend over above about 15–20 MV/cm. But α5 = 4.8 is indistinguishable from 5 without an uncertainty, although SI Sec. 8 says the exponents of orders including HH5 are "all far below" n.

**Alternatives.** Detector nonlinearity is not discussed; the order-dependent bending argues against it.

**Strongest reading.** High orders are non-perturbative at all fields; HH5 is consistent with perturbative scaling below 15 MV/cm and departs above.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 1c, S9
- **Would settle it:** Fit uncertainties on α5.
- **Summary:** True for high orders; the HH5 low-field exponent is about perturbative.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
