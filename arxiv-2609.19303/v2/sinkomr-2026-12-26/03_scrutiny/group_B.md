# Group B: Gaussian Tc-distribution analysis

### B-01: Gaussian fit quality

**Check.** The fit follows Fig. 3a on a linear scale (digitized residual rms about 0.2 Ω of 21.8 Ω, 30 to 150 K). On the log scale of the same data it lies far below them at low R: model 0.019 Ω against about 0.078 Ω at 70 K and 0.0003 Ω against about 0.006 Ω at 65 K (computed from Eq. 3). The noise model behind the reduced chi-square is not stated (P-2, P-7).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Holds on the linear scale; the low-resistance tail is not reproduced.

### B-02: Gaussian parameters

**Claim (verbatim).** "The extracted parameters are Tc0 = 84.44 ± 0.01 K, σ = 4.62 ± 0.01 K, and Rn = 21.76 Ω." (Sec. IV A)

**Internal evidence.** Evaluating Eq. 3 with these values tracks the digitized R(T): midpoint 84.4 K, R = 3.56 Ω at 80 K against 3.66 Ω from the model. The central values are reproduced. The quoted ±0.01 K can only be a statistical fit error.

**Literature.** None needed.

**Alternatives.** Thermometry offset, choice of fit range, and the normal-state plateau (the data rise slowly from 92 to 110 K) would each move Tc0 and σ by more than 0.01 K; nothing in the paper bounds them.

**Standard practice.** A width and midpoint from one film are normally quoted with systematic uncertainty (P-2).

**Strongest reading.** Tc0 ≈ 84.4 K and σ ≈ 4.6 K describe this R(T) curve.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV A, Fig. 3a
- **Would settle it:** Refit with stated fit ranges and thermometry uncertainty.
- **Summary:** Central values reproduce the data; the ±0.01 K uncertainties are fit errors only, not uncertainties of the quantities.

### B-03: Distribution within the model

**Check.** Within Eq. 2 the fitted width reproduces the broadening; the sentence is explicitly conditional on the model. Whether the model is the right one is judged under B-04 and E-06.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A correct statement about the model as defined.

### B-04: Superconducting fraction from resistance

**Claim (verbatim).** "It increases gradually from nearly zero to unity over approximately 92–70 K, reflecting the progressive development of superconductivity across regions with different local Tc values." (Sec. IV A, Fig. 3c)

**Internal evidence.** Cs(T) is not measured separately: Eqs. 2 to 5 define Cs = 1 − R/Rn, so Fig. 3c is the resistance curve turned over. The values (≈0.05 at 92 K, ≈1 at 70 K) follow from the fit. The paper also says zero resistance is reached when a superconducting path percolates, which Eq. 2 does not contain: Eq. 2 gives R = 0 only when every region is superconducting.

**Literature.** For a random two-dimensional resistor network with a distribution of local Tc, effective-medium theory has global superconductivity at a superconducting weight of 1/(1+α) = 1/2 (α = 1 in two dimensions), and the resistance is not proportional to the non-superconducting weight [C-001]. In that model R/Rn = 1 − 2 Cs above percolation, so the same R(T) implies about half the paper's Cs, and about 0.5 only where R reaches zero.

**Alternatives.** Homogeneous fluctuation or phase-slip broadening produces a smooth R(T) with no spread of local Tc (the paper's own AH fit is an example). Nothing in the paper excludes it.

**Standard practice.** A volume fraction is normally obtained from a probe that sees volume (tunnelling maps, specific heat, calibrated screening), or the resistance is inverted with a stated transport model (P-8).

**Strongest reading.** If broadening is entirely a Gaussian spread of Tc and regions add in series, Cs(T) = 1 − R/Rn. R(T) alone does not establish either premise.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 2-5; C-001
- **Would settle it:** Invert R(T) with an effective-medium or network model and compare with an independent fraction probe.
- **Summary:** Cs is 1 − R/Rn by assumption (series addition); a percolating film would give different values, and resistance alone measures no volume fraction.

### B-05: 10-90 width against data

**Check.** 2√2 erf⁻¹(0.8) = 2.563, times 4.62 K gives 11.8 K. The digitized R(T) of Fig. 5a gives 12.3 ± 0.3 K between 10% and 90% of 21.8 Ω (78.2 to 90.5 K). The agreement is within about 5%. The paper does not print the experimental number; it should. The ΔT column of Table I is 2.56σ, not a separately measured width.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The experimental width read from the plotted data is close to the model value.

### B-06: Shape of dR/dT

**Claim (verbatim).** "The derivative exhibits a single, approximately symmetric peak centered near Tc0." (Sec. IV A, Fig. 3a inset)

**Internal evidence.** The inset of Fig. 3a falls to about −1 Ω/K at 95 K and is about +0.35 Ω/K at 76 K. A local-slope derivative of the resistance data digitized from the vector plot of Fig. 5a is about +0.2 Ω/K at 95 K and stays at or above about zero up to 100 K. Around the peak the two agree (about 2 Ω/K near 84 to 85 K).

**Literature.** None needed.

**Alternatives.** Over-smoothing or a polynomial smoothing artefact at the edge of the window can produce the negative lobe; the smoothing is not described.

**Standard practice.** The smoothing method and window are normally stated (P-4).

**Strongest reading.** There is a single derivative peak near 84 to 85 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a inset and Fig. 5a
- **Would settle it:** State the smoothing and replot the derivative from the data.
- **Summary:** The central peak is real, but the plotted curve goes negative above 92 K where the resistance does not fall, so it is not symmetric there.

### B-07: Internal consistency

**Check.** FWHM 9.85 K gives σ = 4.2 K against 4.62 K fitted. Both come from the same R(T), so this checks Gaussian shape, not an independent quantity; the claim says only internal consistency.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fit and derivative of the same data agree to about 10%.

### B-08: Doping values from the dome

**Check.** (1 − 84.44/92)/82.6 = 9.95×10⁻⁴, square root 0.0315, so p = 0.1285 or 0.1915, as stated. The relation is the one the paper cites [C-008, not opened], with Tc max = 92 K assumed for this film.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Arithmetic is correct under the assumed dome and maximum Tc.

### B-09: Doping-equivalent width

**Check.** |dTc/dp| = 165.2 × 92 × 0.0315 = 479 K per unit p; 4.62/479 = 0.0096. The paper calls it an effective doping-equivalent measure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Arithmetic is correct and the paper states its meaning is only effective.

### B-10: Disorder length estimate

**Check.** ξ σp/δp0 = 1.5 nm × 0.010/(0.02 to 0.03) = 0.5 to 0.75 nm. The paper calls it an order-of-magnitude scale that neglects geometry and other sources of suppression. The input δp0 was not checked against the paper's refs [1] and [44].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** The arithmetic follows; the paper itself limits it to an order of magnitude.

## Group B summary

- Verdicts: 7 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-04
- Registry changes made in this phase: none
