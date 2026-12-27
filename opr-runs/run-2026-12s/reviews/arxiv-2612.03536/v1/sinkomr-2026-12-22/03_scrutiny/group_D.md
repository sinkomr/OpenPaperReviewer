# Group D: Neutron diffraction

### D-01: Propagation vector

**Claim (verbatim).** "Single-crystal neutron diffraction reveals three-sublattice AFM order within the ab plane, characterized by a propagation vector k = (1/3, 1/3, 0)" (Abstract; p.6; Fig. 5(a))

**Internal evidence.** The 1.5 K − 20 K scan peaks at H ≈ 0.336; the powder data show intensity starting near 0.76 Å⁻¹, which is |(1/3,1/3,0)|.

**Literature.** [C-002] finds the same wave vector in the K analogue.

**Alternatives.** Nuclear or multiple scattering is excluded by the 20 K subtraction. A Q in this position does not fix the spin arrangement (collinear or 120°).

**Standard practice.** Adequate for the wave vector (P-7).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5(a,c); C-002
- **Summary:** A magnetic peak appears at (1/3,1/3,0) in both crystal and powder.

### D-02: In-plane peak width

**Claim (verbatim).** "The resulting peak is well described by a Gaussian profile, with a full width at half maximum (FWHM) of 0.077(6) r.l.u. (reciprocal lattice unit)" (Single-crystal neutron diffraction, p.6)

**Internal evidence.** The drawn Gaussian has a width of about 0.05 in H; a weighted refit of the points read from the figure gives 0.044 ± 0.005. Multiplying by √3, the length of (1,1,0) in units of a*, gives 0.077, so the number is consistent only in that unit: about 0.10 Å⁻¹.

**Literature.** Not applicable.

**Alternatives.** The width may be instrumental; the D23 resolution is not given.

**Standard practice.** State the unit and the resolution (P-22).

**Strongest reading.** FWHM of 0.044 in H, about 0.10 Å⁻¹.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5(a)
- **Would settle it:** State the axis unit and the resolution measured on a nuclear reflection.
- **Summary:** On the plotted H axis the width is 0.044; 0.077 matches only in units of a*, which is not stated, and no resolution is given.

### D-03: In-plane order

**Claim (verbatim).** "realizes an unusual two-dimensional (2D) magnetic state with well-developed spin order within individual layers" (Abstract)

**Internal evidence.** Fig. 5(c) is fitted with the magnetic Gaussian width fixed to that of (003), about 0.01 Å⁻¹, and the sharp onset at 0.76 Å⁻¹ follows the data. This indicates in-plane correlations of many lattice spacings. The single-crystal width, 0.10 Å⁻¹ (D-02), would mean only about 2 nm if it were intrinsic; the paper gives no resolution to separate the two. Sharpness is judged from noisy data and no lower bound on the length is fitted.

**Literature.** Not applicable.

**Alternatives.** Short-range frozen correlations of a few nanometres. The powder onset argues against this.

**Standard practice.** Extract a correlation length (P-22).

**Strongest reading.** As written, qualitatively; the word unusual is not tested here.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(c)
- **Summary:** A powder peak whose onset matches the nuclear resolution width supports well-correlated layers; no correlation length is quoted.

### D-04: Weak diffuse scattering along L

**Claim (verbatim).** "the scan along the L direction at fixed H = K = 1/3 exhibits only weak, broadly distributed diffuse magnetic scattering at 1.5 K" (Single-crystal neutron diffraction, p.6; Fig. 5(b))

**Internal evidence.** The difference is 500-700 counts from L = −0.3 to 0.3 with no peak, while the off-peak baseline of the HH scan is near zero, so the excess is tied to H = K = 1/3.

**Literature.** [C-002] sees similar rods along L in the K analogue (energy-integrated).

**Alternatives.** A temperature-dependent background along L; partly excluded by the HH baseline. No off-rod L scan is shown.

**Standard practice.** An off-rod control L scan is good to have (P-7).

**Strongest reading.** As written, within |L| ≤ 0.3.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5(b)
- **Summary:** The subtracted L scan is flat within errors over the measured window.

### D-05: Short interlayer correlation length

**Claim (verbatim).** "This broad scattering profile suggests a short interlayer magnetic correlation length" (Single-crystal neutron diffraction, p.6)

**Internal evidence.** The window is ±0.3 r.l.u., or ±0.098 Å⁻¹, against an in-plane FWHM of 0.10 Å⁻¹. A peak as narrow as the in-plane one would have fallen to under 10% at the edges. The paper says the length cannot be determined.

**Literature.** [C-002] reads rods in the K analogue as quasi-2D behaviour.

**Alternatives.** Coarser resolution along c* than in plane; stacking with a wave vector along c that puts peaks outside the window (argued against by the powder line shape, not tested).

**Standard practice.** A longer L scan (P-20).

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a,b)
- **Summary:** A flat profile over a window as wide as the in-plane peak supports a short interlayer length.

### D-06: 3D models fail

**Claim (verbatim).** "Conventional three-dimensional (3D) magnetic structure models fail to reproduce the neutron powder diffraction data" (Abstract; p.6; SM Note 3)

**Internal evidence.** Both refined models (in-plane collinear and 120°, k = (1/3,1/3,0)) put a peak near 0.82 Å⁻¹ that the data do not show, and neither gives the tail above 0.77 Å⁻¹ (Fig. S2). Only two models were refined and no R factors are given. The conclusion nevertheless extends further on the paper's own data: any long-range 3D order gives discrete resolution-limited peaks, not a continuous asymmetric tail, and the L scan (Fig. 5(b)) shows no peak at L = 0, where any k = (1/3,1/3,0) structure would put one (review reasoning).

**Literature.** The easy-axis result of [C-001] bears on the moment directions, not on this argument.

**Alternatives.** 3D order with a short coherence length along c, which is not a conventional 3D structure; this belongs to D-08.

**Standard practice.** R factors and a wider model list would be good to have (P-23); their absence does not change the outcome.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S2, Fig. 5(b,c), p.6
- **Summary:** The two refined 3D models miss the data, and discrete 3D Bragg peaks cannot give the observed smooth tail.

### D-07: Layer-disordered model describes data

**Claim (verbatim).** "which are instead well described by a layer-disordered 120° magnetic structure with uncorrelated interlayer stacking" (Abstract; p.7; Fig. 5(c))

**Internal evidence.** One free magnetic parameter, M, with the Gaussian width fixed from (003), reproduces the asymmetric peak at 0.77 Å⁻¹; the feature near 1.52 Å⁻¹ is only a few error bars high. No goodness of fit, background definition or fit range is given. The claim says the data are well described, not that the description is unique. Collinear in-plane layers with random stacking would give the same powder shape at half the intensity, but would need a largest site moment of about 3.1 µB (up-down-down) or 2.7 µB (up-zero-down), more than the about 2.45 µB of S = 1 (review estimate).

**Literature.** The line shape is the two-dimensional powder profile of Warren [C-013].

**Alternatives.** Tilted or out-of-plane 120° layers (a different angular factor than in Eq. 4), or stacking correlated over one or two layers. None was compared; uniqueness is judged under D-08.

**Standard practice.** A goodness of fit and a comparison with these alternatives (P-19, P-23).

**Strongest reading.** As written, as a statement of adequacy, not of uniqueness.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(c), p.6-7
- **Summary:** A one-parameter fit with a physical moment describes the data; this does not make the model unique.

### D-08: Vanishing interlayer coherence

**Claim (verbatim).** "robust in-plane magnetic order coexists with vanishing interlayer coherence" (Conclusion, p.7; title, abstract)

**Internal evidence.** Support: flat L profile (D-04) and a rod-like powder shape (D-07). The paper itself says the interlayer length cannot be determined from the L scan (p.6), yet the title, abstract and conclusion state vanishing coherence. No model with finite correlation was compared. A correlation between neighbouring layers only, peaked at L = 0, has a period of 3 r.l.u. in L, five times the scanned window, and would vary the intensity by less than about 10% there (review estimate), below what the scan can resolve.

**Literature.** [C-002] sees rods along L in elastic data on the K analogue and attributes them to inelastic scattering caught by the energy window; this does not test static stacking.

**Alternatives.** Correlation over one or a few layers; disorder-limited coherence in these crystals and powder; cancelling nearest-neighbour interlayer exchange in a 120° state (E-03).

**Standard practice.** A measured correlation length or a stated upper bound (P-9, P-22).

**Strongest reading.** Interlayer correlations are short compared with in-plane ones at 1.5-3 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b), Fig. 5(c), p.6
- **Would settle it:** Long L scans with resolution, and a fit giving an upper limit on the interlayer length.
- **Summary:** The data show short interlayer correlation; they do not bound it at zero.

### D-09: Powder profile formula

**Check.** Checked S6, S9 and the sphere integral of S10: the average gives π/(√3a²)·(2 − κ²/Q²)/(Q·sqrt(Q² − κ²)), as written. The shape is the known two-dimensional powder profile [C-013].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: SM Note 4; C-013
- **Summary:** Re-derivation of the key steps reproduces Eq. 4.

### D-10: Ordered moment

**Check.** 2.2 ± 0.3 covers both 2.0 and the g ≈ 2.4 implied by µeff (B-06). The error is conditional on the layer model and unstated background.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.7
- **Summary:** The value agrees with S = 1 within its stated error, model dependence aside.

### D-11: Shape reproduced without tuning

**Check.** In the Fig. 5(c) insets the 0.77 Å⁻¹ peak rises about 0.012 above background with errors near 0.003; the 1.52 Å⁻¹ feature about 0.004-0.005.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(c)
- **Would settle it:** Longer counting, with a goodness of fit.
- **Summary:** The first peak is well followed; the second is too weak to test the shape.

## Group D summary

- Verdicts: 8 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05, D-07, D-08
- Registry changes made in this phase: none
