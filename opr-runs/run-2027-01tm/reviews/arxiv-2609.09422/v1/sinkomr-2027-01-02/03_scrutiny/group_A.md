# Phase 3: Group A, device, measurement and data reduction

### A-01: Residual resistance

**Check.** Fig. 4a (0 T, lowest T) has minima of about 0.7 (2/5), 1.2 (3/7), 1.6 (4/9), 0.9 (3/5) and 1.7 kΩ (2/3); ED Fig. 3a has about 0.5 kΩ at 2/5 and 3/7. The Methods give ~500 Ω for 3/7 and 3/5 only. "Hundreds of Ohms" holds for the best fractions on some line cuts, not for the set.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 4a, ED 3a; Methods p. 15
- **Would settle it:** A table of base-temperature Rxx for each fraction.
- **Summary:** Sub-kΩ residuals hold for the best fractions only; others are 1–2 kΩ in Fig. 4a.

### A-02: Factor of 15 improvement

**Check.** The earlier values are given only as "several kΩ" (p. 15); 15 × 500 Ω = 7.5 kΩ is compatible but not shown. The arXiv copy of ref. 16 that was read [C-001] does not contain the data for this device, and the repository copy of the accepted manuscript could not be reached.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p. 15; C-001
- **Would settle it:** The earlier and present Rxx of the same fractions side by side.
- **Summary:** The earlier residual resistance of this device is not in the material that could be read.

### A-03: Eleven fractional states

**Claim (verbatim).** "This allows us to observe a total of 11 fractional states (see Extended Data Fig. 3)." (p. 3)

**Internal evidence.** ED Fig. 3a and its caption show nine states as minima (2/5 … 2/3, including 6/11) and a small dip at 6/13. The eleventh, 1/3, is in ED Fig. 2 at 300 mK: Rxy touches about 3 h/e² as a peak, and Rxx dips to about 11 kΩ. No Rxy is shown against ν for 6/11 or 6/13.

**Literature.** Six fractions were reported first [C-001]; 5/11 and 5/9 were added later [C-002].

**Alternatives.** A weak Rxx minimum can arise from mesoscopic structure or a neighbouring phase; without Rxy or a Streda slope for 6/11 and 6/13 this is not excluded. At 1/3 a sharp Rxy peak is not yet a plateau.

**Standard practice.** A fractional Chern insulator is normally identified by Rxy near h/νe², an Rxx minimum and dispersion with C = ν (P-8). The figure cited shows only Rxx.

**Strongest reading.** Nine states show Rxx minima at base temperature, 6/13 a faint dip, and 1/3 a signature at 300 mK.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: ED Figs. 2, 3; C-001; C-002
- **Would settle it:** Rxy(ν) line cuts or Landau-fan slopes for 6/11, 6/13 and 1/3.
- **Summary:** The cited figure shows nine states and a faint dip; 6/11 and 6/13 lack Hall data.

### A-04: Resistivity from the mixed signal

**Check.** ρxy = Rxy for any geometry in which the Hall probes are antisymmetrized, and ρxx is proportional to Rxx at fixed current distribution (ED Fig. 1). Symmetrization at ±0.1 T is stated. The mixed probe pair makes the ρxx accuracy depend on cancelling a Hall signal up to tens of times larger, which is not quantified.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard field (anti)symmetrization, described.

### A-05: Simulated geometric factor

**Check.** A COMSOL calculation with an example map (ED Fig. 1) gives ρxx ≈ 1.32 Rxx. The mesh, dimensions and ρ values tested are not listed, so the number is taken as a routine calculation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** Routine finite-element estimate, shown by one example.

### A-06: Conversion factor used for the semicircles

**Claim (verbatim).** "we converted Rxx to ρxx by using a geometric aspect ratio of around 1.3 (see Methods)." (p. 3)

**Internal evidence.** The Methods (pp. 15-16) say that 1.32 agrees with the semicircle only at ν = 3/7; for other fillings "a different aspect ratio is needed to align the semicircles", within 30% of 1.32, that is anywhere from 0.92 to 1.72, a factor of 1.9. The values used are not given for any filling. The Methods also state that the simulation cannot explain a filling dependence.

**Literature.** The semicircle is a prediction for resistivities with a geometry fixed by the sample [C-003, C-006].

**Alternatives.** A scale chosen to align data with the curve removes the amplitude of ρxx as a test: only the shape ρxx² ∝ ρxy(h/νe² − ρxy) is then tested. Inhomogeneous current paths could make the effective factor vary, which the paper does not examine.

**Standard practice.** The factor should be fixed independently, or stated with its fitted values and uncertainty (P-6, P-12, P-13).

**Strongest reading.** At 3/7 the simulated factor works; elsewhere a per-filling fitted factor of unreported value was used.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Methods pp. 15-16
- **Would settle it:** A table of the factor used at each ν, and each semicircle replotted with 1.32.
- **Summary:** The factor is about 1.3 only nominally; it is tuned per filling to the curve and not reported.

### A-07: Electron temperature

**Check.** No thermometry of the electrons is shown. Saturation of Rxx below 50 mK is compatible with electrons above the mixing-chamber temperature but also with an intrinsic saturation, so it does not show thermalization at 50 mK. The Methods also quote a lowest electronic temperature of about 40 mK without saying how it was obtained.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods pp. 15-16
- **Would settle it:** An in-situ thermometer on the electrons, such as a calibrated thermally activated or Coulomb-blockade feature.
- **Summary:** Assumption; no electron thermometry is presented.

### A-08: Filling factor in a field

**Check.** The relation ν* = n/(B/Φ0 + nm) requires ν = n/nm at zero field. The dashed ν lines in Fig. 4a sit at n = 0.4307 (2/5), 0.5185 (1/2) and 0.6660×10¹² cm⁻² (2/3): slope (0.6660 − 0.4307)/(2/3 − 2/5) = 0.882×10¹² cm⁻² and intercept 0.4307 − 0.4×0.882 = 0.078×10¹² cm⁻² at ν = 0. Fig. 4b gives slope 0.923 and the same kind of intercept, and the slope change, 0.041, is near B/Φ0 = 0.048×10¹² cm⁻² at 2 T (reading ±0.004). So the relation holds for the slopes, but the n axis carries an offset of about 8×10¹⁰ cm⁻² that is nowhere explained.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a, b
- **Would settle it:** The definition of n in Fig. 4, including any offset.
- **Summary:** The formula matches the slopes, but the plotted n axis does not vanish at ν = 0.

## Group A summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: A-06, A-07
- Registry changes made in this phase: none
