# Group B: Transverse Seebeck measurement

### B-01: Field direction and transverse Seebeck response

**Claim (verbatim).** "Multi-terminal voltage measurement determines the direction of the induced internal electric field and establishes the transverse Seebeck response." (abstract)

**Internal evidence.** Fig. 2c shows V_ij/L following a single cosine over the full circle. I refitted the 56 plotted points, taken from the PDF vector graphics: amplitude 23.1 uV/mm, angle -64.1 deg, R^2 = 0.951. The y component, about -21 uV/mm, over the quoted gradient of 2.5 K/mm is 8.5 uV/K. (S_aa - S_cc)/2 from ref. 25 is about 10 uV/K, and its own 45-degree measurement gave S_yx = 8 uV/K at 300 K [C-001]. Sign and size agree with the drawn axes.

**Literature.** Ref. 25 (Fig. 7) had already measured a transverse thermopower in MoSi2 [C-001]. The paper cites ref. 25 for the principal-axis polarity and says its own work reconstructs the field direction; it does not mention that the transverse voltage itself had been measured.

**Alternatives.** A gradient tilted away from x would make a y field from the longitudinal thermopower, but with S_xx - S_Au of only a few uV/K it would need a transverse gradient larger than the longitudinal one. Lead thermopower adds only along the gradient. A Nernst signal is absent without field.

**Standard practice.** No control with the gradient along a or c, where the transverse signal should vanish (P-3); optional, given the agreement with ref. 25. Contact size and gradient direction are not carried into the angle (P-10), see B-02.

**Strongest reading.** The claim as written, with the direction known to a few degrees at best.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c; C-001
- **Summary:** Clean cosine dependence with the sign and size expected from known thermopowers.

### B-02: Fitted field vector and its errors

**Claim (verbatim).** "(Eeff,x , Eeff,y ) = (10.18 ± 0.91, −21.29 ± 0.77) and C = −0.03 ± 0.58 in µV/mm, and the field vector Eeff is directed toward α = −64.45 ± 2.26 degrees" (p. 3)

**Internal evidence.** Refit of the plotted points gives (10.09 +/- 0.89, -20.75 +/- 0.75), C = -0.03, angle -64.1 deg: close to the paper, within one quoted error, though not identical (|E| 23.1 against 23.59). The 56 readings are 28 contact pairs read twice: V_ij + V_ji over L is below 0.2 uV/mm for every pair, against a fit residual RMS of about 4.1. The two polarities are therefore not independent, and errors computed from 56 points are too small by about a factor of 1.4 (about +/- 1.3, +/- 1.1 uV/mm and +/- 3 deg). The fitted E_x also contains the gold-lead term (about +5 uV/mm), which Eq. 3 includes: the field in the crystal alone would point near -76 deg, not -64 deg.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Errors should use the 28 independent pairs and include contact-position and gradient-direction uncertainty (P-2, P-7, P-10).

**Strongest reading.** The measured voltage vector, leads included, lies roughly 64 deg from the nominal gradient, with an uncertainty larger than quoted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c, d; Eq. 3
- **Would settle it:** Refit one average per contact pair and report the gradient direction from Fig. S1 and a contact-position uncertainty; quote the lead-corrected angle as well.
- **Summary:** Errors assume 56 independent points where there are 28; angle includes the gold-lead term.

### B-03: Conversion occurs in MoSi2

**Check.** The y component cannot come from the gold leads for a gradient along x, and its size matches the crystal's known anisotropy [C-001]. The word "predominantly" is loose but the attribution stands.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Transverse voltage is intrinsic to the sample.

### B-04: Extracted S_aa and S_cc

**Claim (verbatim).** "The obtained tensor components are Saa ≈ 7 µV/K and Scc ≈ −11 µV/K, which are close to the values in the earlier report" (p. 3)

**Internal evidence.** Recomputed from the stated inputs: E = (10.18, -21.29) uV/mm, gradient -2.5 K/mm, S_Au = 2 uV/K, angle 45 + 2 deg. Exact Eqs. 3-4 give S_aa = 7.1 and S_cc = -10.0 uV/K. Eqs. 5-6 give the same. With delta = -2 deg they give 5.9 and -11.2. The quoted pair is recovered with a gradient near 2.35-2.4 K/mm, which "approximately 2.5" may hide, but the paper does not give that number. No uncertainties are given for S_aa, S_cc or the gradient.

**Literature.** Ref. 25 measured about 7.6 and -12.8 uV/K [C-001]; -10 is about 20 % below in magnitude.

**Alternatives.** Not applicable.

**Standard practice.** The gradient value used and propagated errors (P-2, P-6).

**Strongest reading.** Components of the right sign and roughly the right size.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 3-6, p. 3; C-001
- **Would settle it:** State the gradient used, its uncertainty and the sign convention of delta, and give S_aa and S_cc with errors.
- **Summary:** The stated inputs give S_cc near -10, not -11, and no errors are given.

### B-05: Reversal check

**Check.** In the plotted data each pair reverses sign with the connections to within 0.2 uV/mm, so no polarity-independent offset is visible. The paper does not state the result, only the purpose.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reversal holds in the plotted data.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
