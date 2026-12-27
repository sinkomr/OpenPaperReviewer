# Scrutiny, group D: Field scans with H ∥ c

### D-01: Line-shaped response at 310 K

**Claim (verbatim).** "at 310 K with H ∥ c, close to TSR , the response is more concentrated and line-shaped" (Abstract)

**Internal evidence.** Figs. 4a and SM3a show two narrow bars above and below the centre. They are clearly unlike the lobes of Fig. 3a. The bars lie just above and below the blank central square: their maxima are about one detector pixel outside it, and the pixel row in between holds roughly 30-50 % of the maximum. Their length in Qx (about ±0.001 Å^-1) is about the width of that square (reviewer's estimate from the image pixels). Their centroid, |q| about 0.0014 Å^-1, is just outside it, and the ROI's inner radius, 0.0005 Å^-1, is inside it. The Fig. 5a and SM2a lobes are likewise flat strips along the left and right edges.

**Literature.** Not applicable.

**Alternatives.** Intensity rising steeply toward Q = 0, cut by a square mask, appears as a line along whichever edges it favours. A hard mask alone would put the maximum in the first unmasked pixel, which is not the case here, but a partial beamstop shadow (penumbra) one pixel wide would give the observed fall toward the square. Nothing in the paper separates this from an intrinsic maximum. Scattering or refraction from the flat faces of the plate would also give a narrow streak along the face normal; no empty-geometry or rotation test addresses it.

**Standard practice.** A morphology claim needs the feature resolved clear of the beamstop (P-12).

**Strongest reading.** At 310 K there are two narrow, field-dependent bars, nearly perpendicular to the zero-field lobes above TSR, within about a pixel of the blanked region; whether this is the true line shape and peak position is not resolved.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4a, SM3a; Table S1
- **Would settle it:** Repeat at longer collimation or wavelength, or with a smaller beamstop, so the feature is resolved, with a sample rotation scan.
- **Summary:** Narrow low-Q bars are shown, but within about a pixel of the blanked beamstop square, so beamstop shadowing of their shape is not excluded.

### D-02: Persists to higher fields

**Claim (verbatim).** "The signal also decays more gradually with increasing magnetic field and remains visible up to the highest measured field." (p. 7)

**Internal evidence.** Signed sums at 700 Oe: 310 K, 5.6/8.7 = 0.64; 345 K, 4.4/14.4 = 0.31. At 900 Oe: 0.43 and 0.22. Fig. 4b reaches 1.75×10^3 at 1600 Oe, where positive-only noise contributes, so visibility at 1600 Oe itself is weak.

**Alternatives.** The applied fields are not corrected for demagnetization (E-01); that affects the explanation, not the observation in applied field.

**Standard practice.** Field grids differ between scans; single pass.

**Strongest reading.** As written, in applied field.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3b, 4b
- **Summary:** Relative to its zero-field value the 310 K signal keeps about two thirds at 700 Oe against about one third at 345 K.

### D-03: 400 K weaker than 310 K

**Claim (verbatim).** "The response is weaker, more diffuse and much less systematic in its field dependence than that at 310 K" (pp. 7-8)

**Internal evidence.** Fig. 5b: I = 15.0-17.7 ×10^3 at 400 K. Fig. 4b: 9.3×10^3 at most at 310 K. The Fig. 5 sector (0.0005-0.0025 Å^-1) is larger than that of Fig. 4 (0.0005-0.002) by (0.0025² - 0.0005²)/(0.002² - 0.0005²) = 1.6; dividing gives 9.4-11.1 ×10^3, still at least as large. The reviewer's signed sums are 17.2 and 8.7 ×10^3 at 0 Oe and 15.5 ×10^3 at 2000 Oe. In the maps the 400 K lobes are bright at colour scale ±1170, above the ±1030 of Fig. 4a. "Less systematic in field" is correct; "weaker" is not.

A sum over the same sector (0.0005-0.002 Å^-1) at both temperatures from the map pixels gives 13 against 9 ×10^3 at 0 Oe; this reconstruction does not reproduce the plotted Fig. 5b values (A-04), so it confirms the ordering only.

**Alternatives.** Different normalization or mask between the two figures would be a defence, but none is described, and both are said to be in counts per standard monitor.

**Strongest reading.** At 400 K the signal is nearly field independent to 2000 Oe and points horizontally; it is not weaker.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4a,b and 5a,b
- **Would settle it:** Plot both temperatures with one ROI, mask and normalization.
- **Summary:** The 400 K intensities (15.0-17.7 ×10^3) and lobes are larger than at 310 K (at most 9.3 ×10^3).

### D-04: 400 K returns to horizontal

**Check.** Fig. 5a at 0, 700 and 2000 Oe shows two lobes at positive and negative Qx.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a
- **Summary:** Fig. 5a lobes lie along Qx.

### D-05: 400 K as a geometry control

**Claim (verbatim).** "the line-shaped response observed for H ∥ c at 310 K is not a generic consequence of the scattering geometry, but is more pronounced in the vicinity of the spin-reorientation regime." (p. 8)

**Internal evidence.** At 400 K, with the same beam and field directions, the bars above and below the centre are absent and the signal lies left and right (Fig. 5a). A pattern made by the instrument or mask alone would not turn with temperature, so this part of the claim holds. The 400 K signal is, however, also a pair of straight-edged strips against the mask, with its maximum in the first unmasked pixel. The control therefore does not show that a straight line shape is specific to the reorientation region. It also changes temperature, direction and strength together, and is field independent (signed sums 17.2 to 15.5 ×10^3; SM4 differences consistent with zero).

**Alternatives.** Mask-edge or penumbra shaping of whatever anisotropic low-Q signal is present (D-01). A field scan above the ordering temperature, or with the crystal rotated, was not shown.

**Strongest reading.** The vertical 310 K pattern is not a sample-independent artefact of the geometry; that its line shape is intrinsic is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4a, 5a, SM2a, SM3a
- **Would settle it:** A paramagnetic-state field scan processed identically, and a rotation of the crystal about the beam.
- **Summary:** The 400 K data exclude a sample-independent origin of the vertical bars, but show equally straight strips at the mask, so an intrinsic line shape is not established.

### D-06: 400 K difference data are featureless

**Check.** Fig. SM4a shows mixed positive and negative pixels; signed sums are about ±1×10^3. SM4b plots 4-6 ×10^3 where the difference of Fig. 5b values is near zero or negative (A-04). It follows that the Fig. 5a lobes cancel between fields.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. SM4a
- **Summary:** The difference maps hold mixed-sign pixels and no stable lobe.

### D-07: 310 K signal is field dependent

**Check.** Fig. SM3a shows the bars at 0 and 700 Oe, weaker at 900, gone at 1200 Oe relative to 1600 Oe. Field dependence of this kind indicates a magnetic origin.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 4a,b, SM3a
- **Summary:** Difference maps show the bars fading with field.

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02
- Registry changes made in this phase: none
