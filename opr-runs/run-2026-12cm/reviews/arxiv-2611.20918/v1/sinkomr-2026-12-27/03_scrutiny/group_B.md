# Group B: method

### B-01: far field depends only on force and modulus

**Claim (verbatim).** "Far from the contact, in the elastic limit, these lateral displacements depend solely on the friction force and the substrate stiffness" (Abstract)

**Internal evidence.** Eqs. 3-4 are the Cerruti surface solution at ν = 1/2 (checked: u = F(1 + x²/r²)/(4πμr), μ = E/3). The claim is stated 'in the elastic limit'; homogeneity, half-space and ν = 1/2 are stated in the paper.

**Literature.** Textbook elasticity. Surface-stress elasticity of silicone gels [C-012] would add a second material parameter; its size for Sylgard 184 at r ≥ 16 µm is not established.

**Alternatives.** Surface elasticity, a soft surface layer [C-005], or finite strain at r = 2a (surface strain of order u/r ≈ 0.2 from F̂ ≈ 100 µm²) would break it; agreement with rheology (C-01) limits the combined error to about 25%.

**Standard practice.** St. Venant requires r much larger than a; the fit starts at about 2a, with sensitivity to the cut shown only in the SI (P-16).

**Strongest reading.** For a homogeneous, linear, incompressible half-space, far-field displacements depend on the tangential force and E.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 3-4
- **Summary:** Standard elasticity under the stated assumptions.

### B-02: stiffness without any contact model

**Claim (verbatim).** "we introduce far-field traction force microscopy (FF-TFM) to extract stiffness without using any contact model." (Abstract)

**Internal evidence.** Eqs. 3-5 use only the total lateral force, a point-force field and fitted origin; no contact radius, adhesion energy or probe shape enters. The title says 'model-free': the method is free of a contact model, not of a model (linear elasticity, homogeneity, half-space, ν = 1/2, plus a calibrated force).

**Literature.** Using surface bead tracking with a known applied stress to obtain a gel modulus has a precedent in a flow cell [C-007].

**Alternatives.** The near-field cut Rex = 16 µm ≈ 2a uses a contact radius estimated by eye; it is a choice of data region, not a contact model.

**Standard practice.** The dependence on Rex is shown only in Fig. S7 (B-04).

**Strongest reading.** No contact-mechanics model is needed to extract E.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 3-5
- **Summary:** True as worded; the title's 'model-free' means contact-model-free.

### B-03: theory and data agree

**Check.** Fig. 3 data and fit agree in pattern and magnitude by eye; no residual map is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Summary:** Visual agreement is evident; residuals are not shown.

### B-04: insensitive to the excluded radius

**Check.** The only evidence is Fig. S7, not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II.B
- **Would settle it:** E against Rex from about a to 6a (Fig. S7).
- **Summary:** Evidence is in missing supplementary material.

### B-05: shape match confirms fitting; E from each point

**Claim (verbatim).** "The high fidelity of the shape agreement both confirms the accuracy of the displacement fitting procedure, and provides a method to extract E, not just from a single indentation experiment but from each data point of the friction curve." (Sec. II.B)

**Internal evidence.** F̂ and Flat/Ē share one free scale, so the match shows F̂ is proportional to Flat over much of the loop. It does not test absolute accuracy (scale or calibration). At the post-slip minima of Fig. 4D the fitted F̂ is about 34-39 µm² where Flat/Ē is 18-23 µm² (±3), so the per-point modulus Flat/F̂ there is roughly 0.55 Ē, about 45 kPa for Ē = 80 kPa.

**Literature.** None needed.

**Alternatives.** Frame timing or exposure (300 ms) during abrupt drops, residual strain after a slip, or the origin fit compensating could cause the offset; the paper addresses none.

**Standard practice.** A residual or Flat/F̂ time series with exclusion rules would be expected (P-14, P-19). Frames with F̂ near zero make Flat/F̂ ill-defined; their treatment is not stated.

**Strongest reading.** Displacement amplitude tracks force during loading and steady sliding, so E can be obtained from most frames; not from frames at post-slip minima.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4C,D; Eq. 5 text
- **Would settle it:** Plot Flat/F̂ against time for all samples and recompute Ē with the minima excluded.
- **Summary:** Proportionality is shown; absolute accuracy and every-point validity are not.

### B-06: F̂ and scaled force match in all phases

**Claim (verbatim).** "Flat /Ē (continuous curves) and F̂ (dots) match closely, both during the initial sticking (static friction) phase and the following sliding/stick-slip (dynamic friction) phase." (Sec. II.B)

**Internal evidence.** Stick and steady-sliding phases match within the line width (AP plateau: points slightly above). In Fig. 4D the four deep minima differ: points stop at about 34-39 µm² while the curve reaches 18-23 µm²; a shallower minimum differs by about 9 µm² (900 dpi render).

**Literature.** None needed.

**Alternatives.** Sparse sampling is unlikely to explain it: points are spaced about 0.4 µm in x_tip and the flanks rise by only a few µm² per point.

**Standard practice.** P-5: figure partly departs from the text.

**Strongest reading.** They match closely except near the post-slip force minima.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4D
- **Would settle it:** Frame-synchronised Flat and F̂ values around one slip event.
- **Summary:** Clear mismatch at stick-slip minima.

### B-07: torsional arm length of 75 µm

**Claim (verbatim).** "Together with kϕ and the torsional arm length (the bead diameter plus half the cantilever thickness, measured to be 75 µm as imaged by a microscope at an tilted angle)" (Sec. IV.B)

**Internal evidence.** The arm is defined as bead diameter plus half the cantilever thickness and given as 75 µm, while the effective bead diameter is given as 80 µm (p. 8), which would give about 82 µm. The force scales as 1/arm for a given twist, so the difference is about 9% in E.

**Literature.** In-plane bending and signal scaling must be handled in thermal lateral calibration [C-002]; the paper says bending is included.

**Alternatives.** Sintering may have flattened the bead to a height of about 73 µm while its width stayed 80 µm; the paper does not say so.

**Standard practice.** No independent check of the lateral factor is reported (P-24); direct methods agree to about 2% and a displacement-based method to 7% [C-001].

**Strongest reading.** A directly imaged arm length of 75 µm, if the bead height differs from its effective diameter.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.B
- **Would settle it:** State the measured bead height and width and the arm used.
- **Summary:** The two stated dimensions do not agree unless the bead is flattened.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02
- Registry changes made in this phase: none
