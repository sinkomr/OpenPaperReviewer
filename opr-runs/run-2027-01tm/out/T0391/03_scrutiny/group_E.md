# Group E: THz modelling

### E-01: Drude linear response

**Check.** For a Drude conductor the radiated field tends to proportionality with the input as γ → 0 (App. D), the perfect-reflector limit. This is standard. The measured reflection is far from it (D-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The clean-limit Drude result is the standard perfect-reflector limit.

### E-02: theory matches the fitted bands

**Claim (verbatim).** "The theoretical spectrum indicates second and third-order activity should be dominant for the same frequencies as determined by the power analysis" (Sec. IV)

**Internal evidence.** Fig. 6a: third-order maxima near 1.05 and 2.6 THz, minimum near 1.9 THz; second-order maxima near 0.4 and 1.7 THz. Fig. 5b: cubic maxima near 0.35, 0.7 and 2.0 THz, where theory has its third-order minimum; quadratic weight near 0.55, 1.0 and 1.3–1.5 THz. No overlay or measure of agreement is given. The theory peaks are each normalized to themselves, so "dominant" cannot be read from them.

**Literature.** Not applicable.

**Alternatives.** Any two broad spectra derived from the same input overlap somewhere.

The two do share weight at third order between about 2.2 and 2.6 THz.

**Standard practice.** Overlay on a common axis with a stated criterion (P-6).

**Strongest reading.** Both have weight between 1.3 and 1.7 THz at second order.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b, Fig. 6a
- **Would settle it:** overlay of Fig. 5b on Fig. 6a with a quantitative comparison.
- **Summary:** Predicted and fitted third-order maxima do not coincide.

### E-03: air absorption explains the peak offset

**Claim (verbatim).** "This can be accounted for by the atmospheric (mostly water) absorption in the laboratory." (Sec. IV)

**Internal evidence.** Fig. 10c shows strong absorption near 1.7 THz, so a measured maximum there would be suppressed. The correction multiplies the theoretical harmonic by the transmission of the whole reflection path, although a harmonic made at the sample travels only the second part, and the measured input already carries the air absorption. The text writes "∼1.75 eV" and "∼1.5 eV" where THz is meant. In Fig. 6a the corrected second-order curve has comparable values from about 1.55 to 1.9 THz rather than one clear peak at 1.5.

**Literature.** Not applicable.

**Alternatives.** The 1.3–1.5 THz structure in Fig. 5b follows the linear spectrum.

**Standard practice.** Purged measurement, or transmission applied per path segment.

**Strongest reading.** Water absorption removes much of the weight near 1.7 THz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a, Fig. 10c
- **Would settle it:** measurement in the purged box.
- **Summary:** Air absorption does distort that region, but it is applied over the wrong path and the corrected peak is not sharp.

### E-04: injection current, ~100 fs

**Claim (verbatim).** "suggesting that the second-order activity extracted in Fig. 5(b) originates from an injection current process with a lifetime on the order of 100 fs." (Sec. IV)

**Internal evidence.** In Fig. 6c the low-frequency maximum relative to the 1.7 THz one runs from about 0.3 (τ = 0.05 ps) to 1 (0.5 ps); in Fig. 6d from about 0.05 to 0.2. The quadratic coefficients in Fig. 5b are about 0.01 near 0.1 THz and 0.07 near 1.3 THz (≈0.15, or ≈0.4 if these are intensities and Fig. 6 shows amplitudes). Either kernel with a suitable τ can give that. The theory maximum is at 0.3–0.4 THz, the data feature at 0.1 THz. No fit or χ² is shown.

**Literature.** In non-magnetic, time-reversal-symmetric materials the injection current vanishes under linearly polarized light [C-005]; the study cited for the kernels saw and modelled injection-type currents only in connection with circularly polarized pumping [C-006]. The THz pulse here is linearly polarized (p. 5–6) and PdTe2 is non-magnetic.

**Alternatives.** Shift current or intraband (drift-type) second-order response, both allowed at a C3v surface; photon drag at oblique incidence; or no second-order signal at all (D-06).

**Reply from the paper.** Sec. IV, after Eqs. 7–8, says that other mechanisms at THz energies take the same functional form in the semiclassical limit, and Sec. V leaves the injection versus shift nature to future helicity studies. So the kernel shape may stand as phenomenology while the name of the mechanism does not, and no conclusion of the paper rests on the name.

**Standard practice.** Symmetry check, then azimuth and polarization dependence (P-18).

**Strongest reading.** None for injection current; a shift-like kernel would be allowed if a second-order signal were established.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; C-006; paper: Fig. 5b, Fig. 6c,d
- **Would settle it:** crystal-azimuth dependence and a fit of both kernels to measured spectra.
- **Summary:** Injection current is symmetry-forbidden for linear polarization in a non-magnetic material, and the spectra do not discriminate.

### E-05: experiment reproduced

**Claim (verbatim).** "we found we could phenomenologically reproduce the experimental results using only the measured input pulse." (Sec. V)

**Internal evidence.** No figure compares model with measurement. Figs. 6 and 5b differ in the positions of the cubic features (E-02) and the low-frequency peak (E-04). The linear model gives at most unit reflection, unlike Fig. 4b.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Overlay of summed model on the measured spectrum.

**Strongest reading.** Some qualitative features of a second-order spectrum resemble the fitted coefficients.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4b, 5b, 6
- **Would settle it:** a model spectrum plotted on the data with fitted amplitudes.
- **Summary:** No comparison of the model with the data is shown, and the visible features differ.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
