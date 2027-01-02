# Group D: Excluding ordinary explanations

### D-01: Magnetization rules out extrinsic AHE

**Claim (verbatim).** "the similar nonlinear field dependence of the magnetization is absent, as discussed later, ruling out a dominant extrinsic contribution" (p. 5)

Fig. 4B saturates by 3-4 T and Fig. 2C keeps curving to about 12 T, so the intercept is not proportional to the measured nonlinear M. That does not exclude ordinary multi-carrier curvature, and the moment data carry the problems of C-06.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2C, Fig. 4B
- **Would settle it:** Magnetometry to 14 T.
- **Summary:** The shapes differ, so an anomalous term proportional to this M is disfavoured; it says nothing about intrinsic versus ordinary.

### D-02: Low mobility excludes nonlinear ordinary Hall

**Claim (verbatim).** "The magnitude of μ satisfies the low field criterion, ωcτ = μB ~ 10-3 ≪ 1. Therefore, a nonlinear OHE response is not expected in our films." (p. 6)

For two or more carriers R_H ∝ (n_h µ_h² - n_e µ_e²)/(n_h µ_h + n_e µ_e)², which goes to zero at compensation however large the mobilities are (established). The paper's own R_H and V_th change sign near 45-48 K. The estimate µB ≈ (0.1/400) × 13.5 = 3 × 10⁻³ is arithmetically right for the net Hall mobility but bounds no individual carrier.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3A-B, Fig. 3D; C-004
- **Would settle it:** A multi-carrier fit with magnetoresistance, or quantum-oscillation or ARPES mobilities.
- **Summary:** |R_H|/ρ is not a carrier mobility where electron and hole terms cancel, as the sign changes show they do.

### D-03: Multiband ordinary Hall excluded

**Claim (verbatim).** "the nonlinearities in 𝜌𝑥𝑦 of FeTe cannot be explained by multiband OHE and point towards the AHE mechanism underlying the observed nonlinear Hall response" (p. 6)

Calculation (this review): add to a linear background the ordinary term ΔR·B/(1+(B/Bc)²) and apply the paper's 12.5-13.5 T subtraction. ΔR = -0.19 µΩ·cm/T and Bc = 31 T reproduce the 49 K points of Fig. 2C to 0.002 µΩ·cm rms. This corresponds to µ = 1/Bc ≈ 300 cm²/Vs and a conductivity fraction |ΔR|Bc/ρ = 5.9/399 = 1.5 %, density ≈ 7 × 10¹⁷ cm⁻³ (order of magnitude; minority-carrier limit). Its expected magnetoresistance is about 0.25 % at 13.5 T, small enough to look negligible beside ρxy on Fig. S4 (unseen). It is a consistency demonstration, not a proof that this is the origin. Tsukada et al. saw FeTe-film nonlinearity specifically at 40-70 K where the Hall slope changes sign and analysed the films with two-band models [C-004].

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 2C, Fig. 3; C-004
- **Would settle it:** Simultaneous fit of σxx(B) and σxy(B), with magnetoresistance resolved at the 0.1 % level and fields well above 14 T.
- **Summary:** A small high-mobility channel reproduces the 49 K curve; no multi-carrier fit or magnetoresistance test was made.

### D-04: Thermopower sign change matches high-field R_H

**Claim (verbatim).** "This behavior is consistent with the sign change in the 𝑅𝐻𝐻𝑖𝑔ℎ" (p. 6; Fig. 3B, 3D)

The two crossings agree within reading error. The V_th crossing at 285 K has no R_H counterpart (R_H ≈ +0.11 at 300 K), so V_th sign and R_H sign are not interchangeable measures of carrier type; the paper does not discuss this.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3B, 3D
- **Summary:** V_th crosses zero at 45 K and R_H^High near 45.7 K.

### D-05: Carrier-type change is not the cause

**Claim (verbatim).** "The carrier type change is also not a good candidate as its crossover temperature is around 45 K, a little smaller than the Tp." (p. 8)

Fig. 3A: R_H^Low is -0.008 at 48 K and +0.018 µΩ·cm/T at 49 K (±0.005), so it crosses zero near 48.3 K, at the intercept peak (48-49 K) and the dρ/dT maximum. Only the high-field slope and V_th cross near 45-46 K. The low-field slope is the one set by carrier balance in the weak-field limit the paper invokes. The paper's own data therefore place the peak at the Hall compensation point.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3A, Fig. 2D
- **Would settle it:** Carrier densities and mobilities through the crossover from a multi-carrier analysis.
- **Summary:** The low-field Hall coefficient crosses zero at about 48.3 K, which is the peak temperature.

## Group D summary

- Verdicts: 1 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
