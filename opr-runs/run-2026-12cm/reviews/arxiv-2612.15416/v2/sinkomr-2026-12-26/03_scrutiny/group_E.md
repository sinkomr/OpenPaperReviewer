# Phase 3: Group E, Gold on glass

### E-01: Simultaneous determination

**Claim (verbatim).** "Applied to a gold-coated glass substrate, this analysis enables the simultaneous determination of the thermal conductivities of transducer and substrate." (Introduction; Abstract; Sec. 4.4; Sec. 5)

**Check.** With C_glass, C_Au and thickness fixed, as the paper states, the reviewer finds the two conductivities nearly uncorrelated (r = -0.08) on the Fig. 6 grid. The dependence on the fixed values is large and is stated only in part (E-07), but assuming heat capacities is normal practice.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 4.4, Fig. 6
- **Summary:** Separable given the fixed heat capacities and thickness.

### E-02: Crossover criterion

**Claim (verbatim).** "we present an empirical criterion predicting the frequency at which this crossover occurs" (Abstract; Sec. 4.4; Sec. 5)

**Check.** f = k_g² D_g/(4π(k_Au d)²) is the dimensional scaling expected for a sheet on a half-space, with a fitted factor. The reviewer located the zero of ∂S_φ/∂x0: for base values 746-764 Hz at x0 = 30-50 µm against 832 Hz from the formula; changing k_Au d by 2 or 0.5, k_g by 2 or C_g by 2 keeps the ratio within about 0.7-0.95 there, and down to about 0.5 at x0 = 10-20 µm. Useful as an estimate; the offset dependence should be stated.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 4.4, Fig. 5b
- **Summary:** Scales correctly; accurate to about 30 % at 30-50 µm offsets.

### E-03: Fitted conductivities and errors

**Claim (verbatim).** "The fit yields 𝑘glass = 0.87 ± 0.01 W m−1 K −1 and 𝑘Au = 124 ± 1 W m−1 K −1 , with errors indicating the fit-derived 1𝜎 uncertainties." (Sec. 4.4)

**Check.** The errors are fit statistics only, as said. In the reviewer's model, d ln k_glass/d ln C_glass = 1.01 and d ln k_Au/d ln C_glass = 0.99; an offset-scale error of 1 % gives 2 % in k_glass and 3 % in k_Au; thickness moves k_Au by 1 % per 1 %. A 5 % uncertainty in C_glass alone is five times the quoted error on k_glass.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.3, Sec. 4.4
- **Would settle it:** An uncertainty budget including C_glass, offset calibration and film thickness.
- **Summary:** Values stand; the total uncertainty is several times the quoted fit error.

### E-04: Glass against literature

**Claim (verbatim).** "The value for the glass agrees with the literature value for soda-lime glass of 0.937 W m−1 K −1 [41] to within < 10 %." (Sec. 4.4)

**Check.** (0.937-0.87)/0.937 = 7 %. The handbook [41] was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.4
- **Summary:** Arithmetic holds; handbook value unverified.

### E-05: Gold film below bulk

**Claim (verbatim).** "The conductivity of the Au film lies below that of bulk gold (317 W m−1 K −1 ), as expected for a 45 nm thick film owing to boundary and grain-boundary scattering of electrons." (Sec. 4.4)

**Check.** Direction and size are ordinary for thin evaporated films. The "45 nm Au" is 40 nm Au on 5 nm Ti (Sec. 3.2), so 124 is a sheet-averaged value (note).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.2, Sec. 4.4
- **Summary:** Expected for a thin Au/Ti film.

### E-06: Fit reproduces data

**Claim (verbatim).** "the model reproduces both the phase and the amplitude over the full frequency range of 63–5000 Hz and offset range of 10–50 µm" (Sec. 4.4)

**Check.** The lines follow the symbols; small systematic phase departures are visible at some intermediate frequencies at large offsets. Residuals are not shown. Offsets beyond about 31 µm are not plotted at the highest frequencies, consistent with the stated noise cut.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Summary:** Visual agreement; no residuals.

### E-07: Which parameters are correlated

**Claim (verbatim).** "Because the heat capacity of the glass is correlated with 𝑘Au (Sec. 4.4, Fig. S4), it was fixed to its literature value" (Sec. 4.4)

**Check.** C_glass is correlated with both conductivities: freeing it in the reviewer's model makes C_glass, k_Au and k_glass degenerate (correlation 1.000), because a common scaling of all three only rescales the amplitude that the free constants absorb. So k_glass depends one-for-one on the assumed C_glass, not only k_Au.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 4.4
- **Would settle it:** State that both conductivities scale with the assumed substrate heat capacity.
- **Summary:** Fixing C_glass is necessary, and it sets k_glass as much as k_Au.

### E-08: Separating feature at the crossover

**Claim (verbatim).** "Because they have no counterpart in the sensitivities of other parameters, they allow 𝑘glass to be separated from the remaining parameters of the two-layer model." (Sec. 4.4; Abstract wording "crossover ... enables")

**Check.** The sign change is present. It is not what is needed for separation: using only the frequencies above 800 Hz the reviewer finds r = 0.07 and errors 1.07 and 1.23 times the full-set values, while the frequencies below 800 Hz alone give r = -0.67 and errors about 2 to 4 times larger. And separation from C_glass is not achieved (E-07).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b
- **Would settle it:** Show fit covariance with and without the frequencies around the crossover.
- **Summary:** Separation from k_Au holds, but does not require data on both sides of the crossover.

### E-09: In-plane conductivity of an insulator

**Claim (verbatim).** "BO-FDTR with a line-shaped heater can determine the in-plane thermal conductivity of a thermal insulator beneath a highly conductive metal transducer" (Sec. 4.4)

**Check.** Shown on an isotropic glass with a fit assuming isotropy, so the in-plane component is not separated from the cross-plane one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 4.4, Sec. 2.4
- **Would settle it:** Fit an anisotropic reference substrate with separate in-plane and cross-plane values.
- **Summary:** Conductivity of an isotropic insulator is obtained; in-plane specificity is untested.

## Group E summary

- Verdicts: 5 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
