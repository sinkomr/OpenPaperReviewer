# Group A: Samples and basic transport

### A-01: Composition and phase purity

**Check.** [42] (read as arXiv v1) shows EDS giving 1:1 Pd:Te and a PXRD pattern for crystals grown this way [C-001]. Whether the crystals measured here are from that batch is not stated; composition matters for the Hall sign [C-003], so stating it would be useful.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** The cited preprint shows EDS and PXRD for melt-grown PdTe from the same procedure.

### A-02: RRR

**Check.** Fig. 1a: rho(300 K) ≈ 132 µΩcm, ratio 34 implies rho0 ≈ 3.9 µΩcm, consistent with the low-temperature curve. RRR of the order of 40 is reported for other PdTe crystals [C-001, C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1a
- **Summary:** Fig. 1a gives about 132 µΩcm at 300 K and rho0 near 3.9 µΩcm.

### A-03: Superconducting onset

**Check.** The inset shows a sharp drop to zero with onset ≈ 4.6 K, matching [42] [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1a inset
- **Summary:** The inset shows a sharp drop with onset near 4.6 K.

### A-04: Multiple carriers

**Check.** The 5 K rho_xy(B) curve to 8.5 T is clearly curved, and quantum oscillations and band calculations give several pockets [C-004]. More than one band is the ordinary reading.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c inset; C-004
- **Summary:** The 5 K Hall curve is visibly nonlinear and PdTe is a multiband metal.

### A-05: Two-band densities and mobilities

**Claim (verbatim).** "The fitting yields the electron carrier density, ne = 0.9 × 1021 cm−3 , hole carrier density, nh = 5.9 × 1022 cm−3 , electron mobility, µe = 2512 cm2 /V s, and hole mobility, µh = 1766 cm2 /V s at 5 K" (Sec. II, p. 2; Fig. 1b,c)

**Internal evidence.** Zero-field conductivity from the quoted numbers: sigma = e(ne mu_e + nh mu_h) = 1.602e-19 C × (0.9e27 × 0.2512 + 5.9e28 × 0.1766) m^-1 V^-1 s^-1 = 1.71e9 S/m, so rho = 0.059 µΩcm. Fig. 1a gives about 4.6 µΩcm at 5 K: a factor of about 78. At 75 K (mu ≈ 350 and 150 cm2/Vs, n ≈ 0.92e21 and 6.33e22 cm^-3, read from Fig. 1b,c) the prediction is 0.64 µΩcm against about 40 µΩcm (read from Fig. 1a, ± 3): a factor of about 65. The fit does reproduce rho_xy (0.090 µΩcm at 8.5 T against 0.087 plotted), but the same parameters give rho_xx = 0.062 µΩcm and an MR of only 5% at 8.5 T, where Fig. 2a shows several tens of percent. A fit to rho_xy alone does not constrain the scale of n and mu.

**Literature.** The two cited sources do not report these values: [46] finds single-band electron conduction near ambient pressure, ne ≈ 1.8e22 cm^-3 and mu_e ≈ 350 cm2/Vs [C-002]; [45] reports Hall coefficients whose sign depends on Pd content, analysed with one band: for a Pd-rich crystal the hole density is about 4e22 cm^-3 at 1.8 K (read from its Fig. 5f) and 5.7e22 cm^-3 at 25 K (its Table 2), comparable to the quoted nh, with no two-band densities or mobilities [C-003].

**Alternatives.** A units or scaling error in either rho(T) or the fitted parameters; a degenerate two-band fit (four parameters, one nearly featureless curve to 8.5 T). The measured rho(T) and RRR are the more direct quantities. Nothing in the paper reconciles them.

**Standard practice.** A two-band analysis normally fits rho_xy and rho_xx (or sigma_xy and sigma_xx) together, or constrains n and mu by rho(0), and gives uncertainties (P-12, P-13).

**Strongest reading.** The Hall data show more than one carrier type; the quoted densities and mobilities are one parameter set that reproduces rho_xy but not rho_xx.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1a; C-002; C-003
- **Would settle it:** A simultaneous fit of sigma_xx(B) and sigma_xy(B) from the same contacts, with rho(0) as a constraint and parameter uncertainties.
- **Summary:** These values imply a zero-field resistivity near 0.06 µΩcm, about 80 times below the measured one.

### A-06: Agreement with previous reports

**Claim (verbatim).** "consistent with previous reports [45, 46]." (Sec. II, p. 2)

**Internal evidence.** The sentence compares the fitted ne, nh, mu_e, mu_h with [45, 46]; the paper quotes no values from them.

**Literature.** [46], at 0.8 GPa: negative Hall resistivity, one electron band, ne ≈ 1.8e22 cm^-3, mu_e ≈ 350 cm2/Vs (read from its Fig. 2, preprint) [C-002]. [45]: Hall coefficient negative for Pd-poor and positive for Pd-rich crystals, analysed with one band; for Pd1.017Te the hole density is about 4e22 cm^-3 at 1.8 K (Fig. 5f) and 5.7e22 cm^-3 at 25 K (Table 2) [C-003].

**Alternatives.** Sample composition can explain differences in Hall sign [C-003]; the paper does not state its composition.

**Standard practice.** A comparison states the values compared (P-5).

**Strongest reading.** The hole density is of the size [45] finds for a Pd-rich crystal. The electron density and both mobilities are not reported by either source, and [46] finds electron-only conduction with a far lower mobility.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-003
- **Would settle it:** A table of this work's and the cited n and mu, with compositions.
- **Summary:** Only the hole density has a comparable value, in a Pd-rich crystal; the other parameters are not reported or differ.

### A-07: Temperature trends of n and mu

**Claim (verbatim).** "the carrier concentrations increase, whereas carrier mobilities decrease with increasing temperature for both electron and hole carriers." (Sec. II, p. 2; Fig. 1b,c)

**Internal evidence.** Fig. 1c: mobilities fall by about a factor of 7 to 12 from 5 to 75 K, in the direction rho(T) requires. Fig. 1b: ne changes by 2% and nh by 7%, from a fit with no stated uncertainty and with the scale problem of A-05.

**Literature.** No outside source is needed.

**Alternatives.** Correlated fit parameters can produce percent-level drifts.

**Standard practice.** Uncertainties on fitted parameters (P-12).

**Strongest reading.** Fitted mobilities fall strongly on warming.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b,c
- **Would settle it:** Fit uncertainties for n at each temperature.
- **Summary:** The mobility fall matches rho(T); the 2 to 7 percent density changes have no uncertainties.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
