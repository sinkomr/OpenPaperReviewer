# Group B: Measurement principle and model

### B-01: Cross-polarised doublet

**Check.** Fig. S1a shows peaks near 2383.8 and 2384.5 meV and S1b axes at 25 and 110 degrees, close to orthogonal. Fig. 2b shows the same splitting in cavity.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S1, Fig. 2b
- **Summary:** Fig. S1 shows the doublet with polarisation axes about 85 degrees apart and 0.7 meV splitting.

### B-02: Vibrations sweep the cavity across the lines

**Check.** Fig. S3a shows an envelope of FWHM about 6 meV, against a 0.7 meV splitting and 0.25 meV linewidth. The envelope is measured, so the sweep range is shown directly.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S3a
- **Summary:** The measured envelope (FWHM about 6 meV) is far wider than the doublet and each line.

### B-03: Stated finesse and Q range

**Claim (verbatim).** "yielding a finesse F ≃ 1500 and a quality factor Q = 25000 − 50000 depending on the longitudinal mode order p." (Methods, p. 7)

**Internal evidence.** The photon energy is 2.384 eV and kappa at p = 15 is 106 ueV, so Q = 2.384e6/106 = 22 500. With F = 1500, Q = pF runs from 22 500 (p = 15) to 39 000 (p = 26), not 25 000 to 50 000. The same range appears in ref. [17] [C-001], which also covers p = 14.

**Literature.** Consistent with [17]'s kappa of about 110 ueV at p = 14.

**Alternatives.** The range may refer to a wider set of modes than those used here.

**Standard practice.** A table of kappa per mode would settle it (P-23).

**Strongest reading.** F about 1500 and Q about 22 000 to 39 000 for the modes used.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods p. 7, p. 8; C-001
- **Would settle it:** Tabulate kappa for each mode used.
- **Summary:** kappa = 106 ueV at p = 15 means Q about 22 500, below the stated range.

### B-04: Dips halved without polarisation analysis

**Check.** Eqs. (S1)-(S3) are correct for two orthogonal, degenerate modes. Equal reference intensity in the two dipole polarisations is assumed and stated; the figures of 19% and 14% polarisation-resolved are this conversion, not a measurement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Supplementary Note 1
- **Summary:** Follows from incoherent addition of two polarisations with equal reference weight, an assumption the paper states.

### B-05: Gaussian reference

**Claim (verbatim).** "this Voigt profile differs from a Gaussian by less than 1% in width, which justifies fitting the empty cavity envelope with a Gaussian to obtain the experimental reference" (Methods, p. 8)

**Internal evidence.** Fig. S3a shows the fit; the data lie above the Gaussian in the far tails.

**Literature.** Not needed.

**Alternatives.** A biased reference would scale all dip depths. The reviewer simulated Eq. (2) with kappa = 106, g = 37, gamma+gamma* = 250 ueV, sigma = 2.5 meV, fitted a Gaussian outside a 2 meV window and then two Lorentzians: amplitudes were 8.59-8.76% against 8.55-8.71% with the exact reference for offsets 0-3 meV. At 6 meV offset the bias reached about +-15%, depending on the fit range, which the paper does not give.

**Standard practice.** Showing the result for another window width is optional (P-16). In Figs. 2c and S4 the normalised points near +-1 meV lie mostly above the fit curve, which suggests residual baseline structure of order 1%.

**Strongest reading.** Adequate for the offsets shown in Fig. 2, at the 1-2% level in an ideal model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Methods p. 8; Fig. S3a
- **Summary:** Reviewer simulation of the paper's model recovers dip amplitudes within about 2% for offsets up to 3 meV.

### B-06: Lorentzian dip with cooperativity

**Check.** In the broad-vibration limit the normalised transmission is (kappa/2)/A_r; with A_r from Eq. (S5) this gives a Lorentzian of amplitude C/(1+C) and FWHM (gamma+gamma*) sqrt(1+C). The input-output basis [C-010] and phenomenological pure dephasing [C-009] are standard.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 1, 7, S4-S8; C-009; C-010
- **Summary:** Algebra from Eq. (1) checked.

### B-07: Offset independence in the full model

**Claim (verbatim).** "The dip depth, given in the legend of (b), varies by less than 0.2 percentage points." (Fig. S6 caption)

**Internal evidence.** Evaluating the paper's Eq. (S7) with hbar kappa = 106, g = 30, gamma+gamma* = 270 ueV and sigma = 2.5 meV, at the emitter frequency, gives these depths for offsets 0, 1.2, 2.4, 3.6, 4.8, 6.0 meV: 11.36, 11.34, 11.27, 11.13, 10.87, 10.36%. The change is 1.0 point, not below 0.2. A direct numerical average of Eq. (1) gives the same behaviour. The cause is the Lorentzian tail of the cavity line, which stops being negligible against the Gaussian 2.4 sigma from its centre. The legend of Fig. S6b itself reads 11.3, 11.3, 11.2, 11.2, 11.1, 11.1% for these six offsets, a spread of 0.2 points, so the caption matches its figure; the legend departs from Eq. (S7) only at the larger offsets (10.9 and 10.4% computed at 4.8 and 6 meV). The curves of Fig. S6a also level off near 0.9 far from the centre, a floor that Eq. (S7) does not produce. Adding a uniform background to the cavity-frequency distribution, about 0.3 of the Gaussian peak so as to give that floor, reproduces the legend to within 0.1 point (11.32, 11.30, 11.24, 11.15, 11.07, 11.04%). The simulation therefore appears to include a background that neither Eq. (6) nor the caption states.

**Literature.** Not needed.

**Alternatives.** An added uniform background, as above, explains both the floor and the legend; neither the paper nor its figure states one. If such a background exists in the measured spectra, the offset dependence there would be weaker than Eq. (S7) gives; the paper does not say so.

**Standard practice.** Stating the integration used would settle it (P-2).

**Strongest reading.** Under the model as stated (Eq. 2 with the Gaussian of Eq. 6), the depth is constant to about 0.1 point up to 2.4 meV offset and falls by about 1 point (9%) by 6 meV. The paper's conclusions survive for typical offsets.

Calculation: depth = 1 - I/R, with I = pi (kappa/2)^2/A_r x V(A_i; sigma, HWHM A_r) and R = pi (kappa/2) x V(offset; sigma, HWHM kappa/2), A_r = kappa/2 + 2 g^2/(gamma+gamma*), A_i = offset.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. S7, Fig. S6 caption
- **Would settle it:** Publishing the simulation code, including the integration range.
- **Summary:** Eq. (S7) with the caption's parameters gives 11.4% to 10.4% over 0-6 meV; the legend's 11.3-11.1% needs an unstated background.

## Group B summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-07
- Registry changes made in this phase: none
