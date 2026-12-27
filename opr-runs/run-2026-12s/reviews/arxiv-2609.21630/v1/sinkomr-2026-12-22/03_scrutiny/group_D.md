# Group D: Model comparison and interpretation

### D-01: Field-induced surface charges

**Claim (verbatim).** "An applied in-plane magnetic field distorts the vortex-state magnetization, generating edge-localized magnetic surface charges" (Abstract)

**Internal evidence.** The edge signal appears with the 10 mT field, is strongest along the field axis (fitted φ = 76°) and is absent at zero field.

**Literature.** A rigid-vortex model describes the displaced state [C-001]. With β = L/R = 0.025 and susceptibility 2π/(β[ln(8/β) − ½]) ≈ 48 (the bracket is the approximation quoted in [C-006]), the expected mean μ0M at 10 mT is about 0.48 T, so a large in-plane moment is expected.

**Alternatives.** A transition to another state would also give edge charges; only one field value and no field reversal or sweep is shown.

**Strongest reading.** As written, at 10 mT.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, 3d; C-001; C-006
- **Summary:** Field-on edge maxima along the field axis match expected vortex-disk magnetostatics.

### D-02: Model reproduces distribution and amplitude

**Claim (verbatim).** "An edge-charge model reproduces the spatial distribution and amplitude of the reconstructed field" (Abstract; Fig. 4c,d)

**Internal evidence.** Eq. 9 has free b0, c and φ, so the amplitude is fitted to the data, not predicted. The data minima are 4.3-4.5 mT; model C falls to 2.15 mT. Model C peaks at 12.3 mT on one edge against 11.4 mT in the data. Re-digitized data give RMS 1.67 mT for the plotted curve (matching the paper); letting the floor term vary gives 0.97 mT with a floor of 5.3 mT, well above E0/γ ≈ 2.2 mT. No 2D comparison or residual is shown. Eq. 9 also keeps E0 and a bias term c, although p. 11 says both were removed from the reconstruction; the profile may be uncorrected.

**Alternatives.** Transverse fields (C-02), blurring and the radial extraction could raise the floor; none is modelled in the main text.

**Strongest reading.** A charge density ∝ cos(θ − φ) accounts for the two maxima and their positions; its amplitude is calibrated on the data.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c, Fig. 4d, Eqs. 8-9
- **Would settle it:** A forward calculation from measured geometry and standoff with no fitted amplitude, shown with a 2D residual map.
- **Summary:** The model follows the angular trend, but its amplitude is fitted and it misses the floor of the data.

### D-03: Model C preferred

**Claim (verbatim).** "Model C yields a root-mean-square deviation of only 1.67 mT, substantially lower than the alternative models." (Results, p. 13; Fig. 4c)

**Internal evidence.** From the 24 plotted points, a constant equal to their mean has RMS 2.20 mT. Quoted values are A 6.46, B 3.28, C 1.67 mT. A and B do worse than a constant, so as plotted they are not competitive alternatives; C improves on the constant by 0.53 mT. A mean plus cos 2θ term (3 parameters) gives 1.12 mT.

**Alternatives.** Definitions and fitted parameters of A and B are in S8; they may be constrained by construction.

**Strongest reading.** As written: of the three plotted curves C is clearly closest (p. 13, Fig. 4c). The sentence does not show that the edge-charge picture beats a serious competitor; that limit is carried by D-02 and D-08.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c, p. 13
- **Summary:** The quoted RMS ordering holds, but A and B fit worse than a constant, so it is a weak test.

### D-04: Independent amplitude agreement

**Claim (verbatim).** "the fitted field amplitude (11.4 mT) agrees with the independently reconstructed peak field ( 11.2 mT ) to within approximately 2% , demonstrating the internal consistency of the reconstruction procedure." (Results, p. 13)

**Internal evidence.** b0 is obtained by fitting an angular profile from the same measurement as the 11.2 mT peak, so agreement is expected for any curve that follows the data. The profile reaches 11.4 mT, above the roughly 10.4 mT visible in Fig. 4a, so it may not be bias-corrected. The caption calls 11.5 mT the "fitted peak field" while the text gives 11.4; the plotted curve itself peaks at 12.3 mT, 10% above 11.2.

**Defence.** The paper claims only "internal consistency" (p. 13). That much holds; it is not an independent check.

**Strongest reading.** The fit's amplitude parameter is consistent with the data it was fitted to.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c and caption
- **Would settle it:** An amplitude predicted from independent inputs.
- **Summary:** The numbers agree, but fit and peak come from the same data, so the comparison is not independent.

### D-05: Magnetization axis

**Claim (verbatim).** "The fitted angle, 𝜙 = 76∘ indicates that the field-aligned magnetization is oriented predominantly along the vertical (y-axis) direction" (Results, p. 13)

**Check.** A free fit to the digitized points gives 77°. The 14° offset from y is not discussed and no uncertainty is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Summary:** The profile maxima fix an axis near the applied field.

### D-06: Effective magnetization

**Claim (verbatim).** "we estimate that the field-aligned magnetization is 𝜇0 𝑀𝑒𝑓𝑓 ≈ 0.51 T" (Results, p. 14)

**Internal evidence.** The method is in S9. A forward calculation (methods topic 4) shows the 11 mT peak corresponds to 0.51 T only at a standoff near 300 nm; at 50 to 600 nm the implied value runs from about 0.2 to 1 T.

**Literature.** Rigid-vortex susceptibility predicts about 0.48 T at 10 mT (D-01) [C-001] [C-006], which agrees.

**Strongest reading.** Plausible order of magnitude; the measurement's own constraint cannot be checked. The conclusion that the disk is not saturated does not depend on the precise value.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 14; C-001; C-006
- **Would settle it:** Section S9 with standoff, resolution and uncertainty, or an independent measurement of standoff.
- **Summary:** Depends on an unstated standoff; the value matches rigid-vortex theory.

### D-07: Bias-field forward calculation

**Claim (verbatim).** "At the experimental bias field of approximately 0.9 mT, only a small asymmetry is introduced" (Results, p. 14; Fig. 4d)

**Check.** With an 11.4 mT amplitude and 0.9 mT bias, |b ± 0.9| − 0.9 gives 11.4 and 9.6 mT, a small asymmetry as shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4d
- **Summary:** Follows from |bias + stray| arithmetic.

### D-08: Validation of the inversion

**Claim (verbatim).** "the agreement between the reconstructed magnetic-field distribution, the edge-charge model, and the forward ODMR calculations validates the pixel-resolved inversion approach" (Results, p. 14; repeated in conclusion, p. 15)

**Internal evidence.** The three items are not independent: the forward maps of Fig. 4d are calculations from the same model and are not set against measured maps; the signed map takes its sign from the model (C-06); the amplitude is fitted (D-04).

**Alternatives.** Agreement of this kind would also arise if the inversion carried a scale or offset error, which the fitted b0 and c would absorb.

**Standard practice.** Validation against an independent reference (P-4).

**Strongest reading.** The reconstructed magnitudes are consistent with the expected edge-charge pattern. That narrower statement stands; validation of the inversion's accuracy does not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c, Fig. 4d, p. 11
- **Would settle it:** An inversion tested against a known field (uniform field steps, or a calculation with independent inputs or a second magnetometer).
- **Summary:** Shows consistency, not validation: the model supplies the signs, its amplitude is fitted, and the forward maps are not compared with data.

## Group D summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02
- Registry changes made in this phase: none
