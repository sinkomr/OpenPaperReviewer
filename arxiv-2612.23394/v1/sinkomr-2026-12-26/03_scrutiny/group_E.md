# Group E: Temperature dependence

### E-01: No contrast from 300 to 235 K

**Check.** The 300 K panel is featureless and its histogram single; separations at 235-300 K are 0-1.2 units (Fig. 3c).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Summary:** The 300 K image and histogram show one narrow peak and fitted separations stay near the noise.

### E-02: Onset at 180 K

**Claim (verbatim).** "At 180K, the onset of contrast appears, and the pixel intensity distribution broadens and forms a double-peak gaussian" (Temperature dependence, p. 8; Fig. 3b)

**Internal evidence.** The 180 K histogram is about 1.8 times wider than at 300 K (about 5.5 against 3 units full width) and has a single maximum. Stripes are already visible in the 180 K image.

**Alternatives.** Two equal Gaussians of width σ show two maxima only for separation above 2σ; with σ of at least 1.3 units, separations near 1-2 are not identifiable, and fitted values up to 1.2 appear at 300 K, above TN.

**Strongest reading.** Contrast rises above the 300 K noise at or above 180 K; the onset temperature is not determined. The paper itself calls 180 K a detection threshold on p. 8.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, c
- **Would settle it:** Fit uncertainties, or image variance against temperature with the noise variance subtracted.
- **Summary:** Broadening is visible at 180 K, but the 180 K histogram has one maximum, so 180 K is a detection limit of the fit.

### E-03: Linear rise of peak separation

**Check.** Cooling points 7.2, 4.7, 2.2 at 50, 105, 150 K give slopes of 0.045 and 0.056 units per K, linear within reading error. Between 150 and 185 K the values scatter from 0.3 to 2.2 with no error bars. Single-colour difference images are not normalised for temperature-dependent reflectivity or a shift of the 540 nm resonance, so the trend is not an order-parameter curve.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Would settle it:** Error bars from the fit and a normalised contrast (difference divided by reference).
- **Summary:** The points rise roughly linearly below about 150 K; near the onset the fitted values are within noise.

### E-04: Heating follows cooling

**Check.** Heating reads 6.4 against 5.8 near 80 K, 5.8 against 4.7 at 105 K, 5.3 against about 4 near 115 K and 3.8 against 3.0 near 137 K. Either a small hysteresis or a systematic offset between runs; no uncertainties are given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Would settle it:** Repeated cycles with fit uncertainties.
- **Summary:** The trend is shared, but the heating points between 80 and 170 K lie above the cooling points.

### E-05: Electronic structure as cause of the low onset

**Claim (verbatim).** "A possible origin of this lower onset could be related to the temperature evolution of the electronic structure, which determines the magneto-optical response at 540 nm." (Temperature dependence, p. 8)

**Internal evidence.** Kerr spectra exist only at 70 and 310 K.

**Alternatives.** A linearly falling signal crossing a detection floor near 180 K explains Fig. 3c without any electronic change; a shift of the resonance away from 540 nm is another.

**Strongest reading.** A hypothesis, clearly hedged.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, Fig. 3c
- **Would settle it:** Kerr spectra at intermediate temperatures; the hypothesis fails if the 540 nm angle stays finite well above 180 K.
- **Summary:** Offered as a possibility with no intermediate-temperature spectrum, and the noise floor is not considered.

### E-06: Other probes vanish below TN

**Check.** Ref. 19 [C-002] Fig. 3d: spontaneous AHE near zero from about 225-250 K, although its text says the signals vanish on approaching 310 K. Ref. 25 [C-001]: XMCD contrast absent at 250 K. Ref. 41 [C-003]: splitting apparently disappears from 270 K (preprint version). 'Significantly below' holds for these; 70-90 K still separate them from 180 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; C-002; C-003
- **Summary:** The sources show loss near 225-270 K against TN of 300-310 K, though none near 180 K.

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
