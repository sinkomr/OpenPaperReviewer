# Group C: Properties of the extracted PSF

### C-01: PSF width invariant up to 100 nm

**Check.** Fig. 6, solid x curve: 104-110 nm from h ≈ 3 to 100 nm; Fig. 4 labels 107, 107, 107, 110 nm. This is the x direction; y is about 99 nm. My thickness-averaged kernel, which by construction does not depend on h, gives 123 nm (x).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The x width of the deconvolved map stays within 104-110 nm.

### C-02: PSF width is an intrinsic metric

**Check.** Reciprocity gives a kernel fixed by geometry and λ_L [C-004], so it has an intrinsic width; my calculation gives 123 x 113 nm for the Fig. 2 outline. The deconvolved estimate loses this above h ≈ 80 nm, which the paper states.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** An intrinsic, geometry-set width exists; reconstructing it needs a near source.

### C-03: Same PSF for three dipole orientations

**Check.** Fig. 5(g)-(i) look alike, as linearity requires. 'Independence from applied magnetic fields' here means the source stray field; a bias field that changes the film state was not studied.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Expected from linearity and seen in Fig. 5.

### C-04: Dipole field units in Fig. 5

**Claim (verbatim).** "(d)-(f) z-component of the magnetic dipole field at h = 50 nm." (Fig. 5 caption; colour bar "B (fT)", -0.6 to 1.5)

**Internal evidence.** For µ_B at 50 nm on axis, B_z = µ0 2µ_B/(4π z³) = 10^-7 × 2 × 9.27×10^-24 / (5×10^-8)^3 = 1.48×10^-8 T = 14.8 nT. The colour bar tops out near 1.5 fT, seven orders lower. Fig. 2(c) quotes 68.5 nT at 30 nm, which agrees with the formula (68.7 nT).

**Literature.** Textbook dipole field.

**Alternatives.** A colour-bar labelling or scaling error.

**Standard practice.** Units checked against the dipole formula (P-6).

**Strongest reading.** The maps have the right shape.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 2 caption, Fig. 5
- **Would settle it:** A corrected colour bar.
- **Summary:** The colour bar is wrong by orders of magnitude.

### C-05: One dipole carries enough frequencies

**Claim (verbatim).** "The saturation of the FWHM of the PSF for h ≲ 80 nm also indicates that the signals from a single magnetic dipole have enough frequency information to fully describe the width of the PSF." (§III)

**Internal evidence.** Fig. 6 shows a plateau. A plateau of a regularised reconstruction can also reflect the same regularisation at every height. No known kernel is recovered.

**Literature.** The kernel is available from the same simulation [C-004].

**Alternatives.** A consistent bias of the algorithm is not excluded by the paper. My thickness-averaged kernel (123 x 113 nm) is about 14 % wider than the plateau (≈ 107 x 99 nm); for the measured device the difference is 2-8 %. The outlines were read from figures, so this neither shows nor excludes a bias.

**Standard practice.** Compare with the known kernel (P-3).

**Strongest reading.** The plateau width is near the true width, to about 15 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; C-004
- **Would settle it:** Deconvolved width against the width of the thickness-averaged stream function.
- **Summary:** The width is plausible; the plateau alone does not show it is complete.

### C-06: Tilt has little effect

**Check.** Fig. 6 solid and dashed curves agree within a few nm where both exist.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown in Fig. 6.

### C-07: Effective diameter from the PSF integral

**Check.** Fig. 6 right inset ≈ 120 nm against 118 nm from a uniform-field run. It tests the integral only, not the shape. My London solution gives 134-144 nm for the drawn outline and domain sizes tried (outline approximate).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Internally consistent; it does not validate the PSF shape.

### C-08: Width insensitive to λ_L

**Check.** Fig. 9 curves for 60-150 nm coincide. Computed with two sheets, stated. The text gives λ_L = 100 nm and Fig. 8 gives 108 nm; by Fig. 9 the difference does not matter for width.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shown in Fig. 9.

### C-09: Anisotropic PSF

**Check.** The three cuts break rotational symmetry; Fig. 6 shows x and y widths differing by about 8 nm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from geometry and is seen.

### C-10: Height and tilt of the model

**Claim (verbatim).** "The SOL is at h = 30 nm with α = 10°, corresponding to the tip of the cantilever hovering 5 nm above the sample." (Fig. 2 caption)

**Internal evidence.** A front edge about 150 nm from the hole centre in projection sits 150 × sin 10° = 26 nm lower, so 4 nm above the sample if h is measured to the lower film face. Fig. 1(b) says h is measured from the centre of the hole without naming the face. With the film between h and h + t, the review's calculation reproduces the paper's flux values (A-04), which supports the lower-face reading.

**Alternatives.** h measured to mid-thickness would put the front of the film below the sample; it also fails to reproduce the flux.

**Standard practice.** State the reference surface of h relative to the sheets (P-6).

**Strongest reading.** As written, with h the distance to the lower face.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b), Fig. 2 caption
- **Summary:** Consistent if h is measured to the film's lower face, which the paper's flux values indicate; the text could say so.

### C-11: Junction width of the model

**Claim (verbatim).** "The junction width is w = 50 nm and the shortest distance between the SQUID hole and the cantilever edge is m = 100 nm." (Fig. 2 caption)

**Internal evidence.** Read from Fig. 2(a) at 600 dpi (3.3-3.4 px/nm): hole radius 25 ± 1 nm, m ≈ 100 nm, and hole edge to each of the three cut ends 39 ± 2 nm.

**Literature.** Not applicable.

**Alternatives.** The drawing may not be the simulated mesh.

**Standard practice.** Figure and caption should agree (P-6).

**Strongest reading.** m is as stated. Re-running my calculation with 50 nm changes d_eff by 6 % and widths by 3-6 %.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a) and caption
- **Would settle it:** The mesh coordinates.
- **Summary:** The drawn junctions are about 39 nm wide, not 50 nm.

## Group C summary

- Verdicts: 8 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: C-03 set to headline: no (not in the abstract or conclusion).
