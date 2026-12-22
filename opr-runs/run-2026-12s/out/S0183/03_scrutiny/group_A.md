# 03 Scrutiny, group A: Measurement method and samples

### A-01: The supplement was not obtainable, so the thermal model and uncertainty budget cannot be checked.

**Check.** S2 and S3 were not supplied, are not arXiv ancillary files, and the publisher page returned HTTP 403. The main text gives the fixed inputs and their uncertainties but not the model equations or the error propagation (P-1, P-2).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II.A, Supplementary Material statement
- **Would settle it:** Supplementary Secs. S2 and S3.
- **Summary:** The supplement was not obtainable, so the thermal model and uncertainty budget cannot be checked.

### A-02: Figs. 2 and 3 plot no sensitivity curve for G; the statement rests on an unshown calculation.

**Claim (verbatim).** "The SPS signals show negligible sensitivity to 𝐺 under all measurement conditions considered here (Figs. 2 and 3)" (Sec. II.A, p.7)

**Internal evidence.** The claim points to Figs. 2 and 3, but neither shows a curve labelled G or G/(h C). The text says the combined parameter G/(h C) is negligible for Fig. 2, which the absent curve is consistent with but does not show. Temperature dependence of G is not discussed; G is fixed at 200 MW/m²K, a room-temperature value.

**Literature.** A tutorial on thermoreflectance treats sensitivity analysis as the way to decide which inputs matter [C-005].

**Alternatives.** A curve omitted because it is near zero, or omitted by choice. The stated physical argument (fused silica dominates the cross-plane resistance) makes a small sensitivity plausible.

**Standard practice.** Sensitivity curves for every influential fixed parameter would be shown (P-21).

**Strongest reading.** G is very likely a weak parameter for these films; the figures cited do not display it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3
- **Would settle it:** Plot the G sensitivity for each configuration and temperature.
- **Summary:** Figs. 2 and 3 plot no sensitivity curve for G; the statement rests on an unshown calculation.

### A-03: The perturbation analysis is only in the unobtained supplement.

**Check.** Supplementary Sec. S4 was not available. The main text gives neither the size of the G variation used here (50% is quoted as an uncertainty) nor the refitted values (P-9).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II.A
- **Would settle it:** Supplementary Sec. S4.
- **Summary:** The perturbation analysis is only in the unobtained supplement.

### A-04: The quoted best-fit values give differences of 2.5% and 1.3% from the isotropic value.

**Check.** 7.8 and 8.1 against 8.0 W/mK give 2.5% and 1.25%. The anisotropic fit fixes C_m to the bulk value and has uncertainties of ±18% (in-plane) and ±10% (cross-plane), so it bounds anisotropy only loosely; the paper says weak anisotropy cannot be excluded. Room temperature only (P-9).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III.A, p.12
- **Summary:** The quoted best-fit values give differences of 2.5% and 1.3% from the isotropic value.

### A-05: The C_m intervals are narrower than, or comparable to, the thickness uncertainty that should feed them.

**Claim (verbatim).** "The 95% intervals of the extracted parameters were obtained from the covariance analysis described in Supplementary Sec. S3." (Sec. III.A, p.13, Table 2)

**Internal evidence.** Table 2 gives e-beam Al C_m = 2.44 [2.26, 2.62] (±7.4%) with h = 100±10 nm (±10%), and Ta C_m = 2.33±0.08 (±3.4%) with h = 170±8 nm (±4.7%). When thickness is an input and the data constrain the areal heat capacity h C_m, a fractional error in h passes about one-to-one into C_m. The figure error bars on C_m (about ±5% for thermal and e-beam Al) are likewise smaller than ±10%.

**Literature.** A thermoreflectance tutorial propagates the uncertainties of input parameters, including transducer thickness and heat capacity, into the fitted values [C-005].

**Alternatives.** The thickness uncertainty may be quoted at a wider coverage than the 95% interval, or the fit may constrain a different combination, for Ta in particular, where Fig. 3(e) shows S_h differs from S_C. Neither is stated.

**Standard practice.** A budget listing each input's contribution (P-3, P-4). It is referred to S3.

**Strongest reading.** The intervals may be right; the main text does not show how a 10% thickness uncertainty is compatible with a 7% interval on C_m.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 2, Table 1, Fig. 4(b)
- **Would settle it:** The uncertainty budget with the coverage factor of each input.
- **Summary:** The C_m intervals are narrower than, or comparable to, the thickness uncertainty that should feed them.

### A-06: C_m matches bulk far more closely than 5-10% thickness errors allow; how thickness entered cannot be checked.

**Claim (verbatim).** "This agreement provides an important internal consistency check for the SPS thermal model and parameter-extraction procedure, supporting the reliability of the signal normalization, film-thickness input" (Sec. III.B, p.15)

**Internal evidence.** Plotted C_m lies within -4.1% to +0.2% of the TPRC curve at every point, and the mean offset of each of the five films is between -0.35% and -1.1% (read from the vector figures). Thickness, from SEM, carries 4.5-10% uncertainty (Table 1). An error in h shifts all of one film's C_m values by the same fraction, so five independent thicknesses would be expected to leave offsets of several percent. None does.

**Literature.** No outside source is needed; this is error propagation.

**Alternatives.** (a) The SEM thicknesses are much more accurate than quoted. (b) Thickness or the fit was adjusted towards bulk C. The paper states that h was fixed at its independently measured value (Sec. III.A, p.11), which speaks against (b); on that statement the agreement is a real check, and the closeness most likely means the thickness bounds are conservative. Whether the statement holds for every film and temperature rests on the supplement.

**Standard practice.** Report the C_m obtained with the raw SEM thickness and state any prior on C_m (P-20, P-22).

**Strongest reading.** The fitted C_m equals bulk closely. Whether this independently validates the extraction is not established from what is shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 4(b), 5(b), 6(b), Table 1
- **Would settle it:** SEM images with the thickness values before any fitting, and the fitted C_m and its sensitivity to h (Supplementary S1, S3, S5).
- **Summary:** C_m matches bulk far more closely than 5-10% thickness errors allow; how thickness entered cannot be checked.

### A-07: Plotted resistivity and L_app points for the Al films extend down to about 135 K.

**Check.** Fig. 4(c,d) shows thermal Al points at 135 and 147 K and a sputtered Al point at 141.5 K (read from the vector figure), below the stated 150 K limit. No contact-geometry, uniformity or resistivity uncertainty is given, and no error bars appear on rho (P-3, P-23).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(c), 4(d); Sec. II.C
- **Would settle it:** The measured (T, R_s) table and probe-station thermometry calibration.
- **Summary:** Plotted resistivity and L_app points for the Al films extend down to about 135 K.

### A-08: Stated as tentative; the resistivity value fits less well than said once its temperature dependence is considered.

**Claim (verbatim).** "the Ta film is therefore tentatively described as β-Ta-rich. Its high measured electrical resistivity is consistent with this assignment" (Sec. II.B, p.8)

**Internal evidence.** No XRD or electron diffraction was done, and the paper says so. The room-temperature value, 139 µΩ cm, is high.

**Literature.** Bias sputtering can induce beta-Ta, while unbiased low-pressure sputtering gave bcc Ta in ref. 38 [C-011], so room-temperature deposition alone does not fix the phase. Ref. 37 could not be read [C-016].

**Alternatives.** Disordered or impurity-rich alpha-Ta, a mixed-phase film, or oxygen uptake would also raise rho.

**Standard practice.** Phase would be measured by diffraction (P-7). The paper states the limitation.

**Strongest reading.** A high-resistivity Ta film of undetermined phase. See C-07 on dρ/dT.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.B; C-011
- **Would settle it:** XRD of the Ta film.
- **Summary:** Stated as tentative; the resistivity value fits less well than said once its temperature dependence is considered.

## Group A summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
