# Group B: Vortex imaging

### B-01: Sharper image at lower height

**Claim (verbatim).** "As ht decreased, both the image intensity and spatial resolution of the Abrikosov vortex’s magnetic image improved." (Results, p. 4)

**Internal evidence.** Fig. 2c: FWHM falls and ΔBz rises monotonically over five heights.

**Literature.** Expected for a vortex source [C-004].

**Alternatives.** None.

**Standard practice.** Adequate (P-7).

**Strongest reading.** As claimed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a–c
- **Summary:** Shown at five heights.

### B-02: Vortex imaged at 0.53 µm

**Claim (verbatim).** "successfully imaged an Abrikosov vortex in a niobium film with a minimal full width at half maxima (FWHM) of 0.53 µm" (Abstract; Results p. 5)

**Internal evidence.** Fig. 2c gives 0.533 µm along y at ht = 39 nm; the x width there is 0.68 µm (geometric mean 0.60 µm). Gaussian fits have visible baseline misfit. The monopole model below gives 0.57 µm.

**Literature.** A vortex above a film looks like a monopole λ below the surface [C-004]. With z = 285 + 90 nm, FWHM = 1.53 z = 0.57 µm and peak Φ0/(2πz²) = 2.3 mT. The measured peak is about 5.3 mT, about 2.3 times larger (λ = 90 nm assumed).

**Alternatives.** A V-to-B scale error would change the amplitude but, to first order, not the width.

**Standard practice.** Quoting both axes and comparing with the monopole model (P-13).

**Strongest reading.** An isolated vortex is imaged with widths 0.53 µm (y) and 0.68 µm (x).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c; C-004
- **Summary:** The value is the narrower (y) axis; width agrees with a monopole estimate.

### B-03: 520 nm against 0.53 µm

**Claim (verbatim).** "We imaged Abrikosov vortices in the niobium film with a minimal full width at half maxima of 520 nm" (Introduction p. 3; Conclusion p. 8)

**Internal evidence.** Abstract and Results give 0.53 µm, Fig. 2c reads 0.533 µm and the arXiv listing 530 nm.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** One value throughout (P-8).

**Strongest reading.** The value is 0.53 µm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 2c; Abstract; Results p. 5
- **Would settle it:** Correct to 530 nm.
- **Summary:** Conflicts with 0.53 µm elsewhere.

### B-04: Width set by junction-to-tip distance

**Claim (verbatim).** "constrained by the distance from the junction to the probe tip edge" (Abstract)

**Internal evidence.** At closest approach hJ = 246 + 39 = 285 nm, of which r sin15° is 246 nm. A monopole at hJ + λ gives 0.57 µm, matching the y width.

**Literature.** Monopole form of the vortex field [C-004].

**Alternatives.** The bridge and bank size or tilt add width along x (0.68 µm), a second contribution.

**Standard practice.** A comparison of probes with different r on the same vortex would be direct (P-10). This is optional given the geometry.

**Strongest reading.** Standoff, mostly r sin15°, is the largest term in the y width.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3, Fig. 2c; C-004
- **Summary:** Geometry and a monopole estimate agree.

### B-05: Inference from linearity

**Claim (verbatim).** "The observed linear dependence of FWHM on ht suggests that the current spatial resolution of magnetic imaging is primarily limited by the junction-to-tip distance" (Results, p. 5)

**Internal evidence.** A width linear in height arises for any standoff-limited source. The fitted slopes are about 2.4 (y) and 2.2 (x), against 1.53 for a monopole, and extrapolating the y line to hJ = 0 (ht = −246 nm) gives a negative width. Linearity over 39–151 nm does not by itself isolate r.

**Literature.** The monopole slope follows from C-004.

**Alternatives.** Height or tilt calibration error, or a finite sensor response, would change the slope.

**Standard practice.** A model fit with hJ free (P-13).

**Strongest reading.** The conclusion is plausible on geometry (B-04); this argument does not establish it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; C-004
- **Would settle it:** Fit Fig. 2b with a monopole model and compare fitted height with hJ.
- **Summary:** Slope is steeper than a point source gives.

### B-06: Agreement with Ref. 33

**Claim (verbatim).** "Our result is consistent with the simulation work reported in Ref. 33." (Results, p. 5)

**Internal evidence.** No quantitative comparison is made.

**Literature.** Ref. 33 models SQUID susceptometer pickup loops and their response to a monopole vortex [C-004]. It supports that standoff and sensor geometry set the image; it does not model a nanobridge or a junction-to-tip distance.

**Alternatives.** None.

**Standard practice.** State what is compared.

**Strongest reading.** Consistent only in the general sense that standoff sets width.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004
- **Would settle it:** Say which calculation is compared and overlay it.
- **Summary:** The cited work models pickup loops, not NBJs.

### B-07: x–y width difference

**Claim (verbatim).** "the FWHMs of the magnetic profiles in the x-direction were found to be 160 nm larger than those in the y-direction" (Results, p. 5)

**Internal evidence.** Fig. 2c differences at ht = 39, 48, 84, 103, 151 nm: 145, 156, 144, 134, 120 nm (±10 nm); mean 140 nm.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** State the mean and spread (P-9).

**Strongest reading.** x is wider by 120–155 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Would settle it:** Quote mean and range.
- **Summary:** Plotted differences average 140 nm.

### B-08: Cause of anisotropy

**Claim (verbatim).** "This anisotropic distortion of the vortex image is likely attributed to differences in the width 𝑤 and length 𝑙 of the NBJ.33" (Results, p. 5; Discuss p. 7)

**Internal evidence.** w − l = 121 − 17.5 ≈ 104 nm; the width difference averages 140 nm, and Gaussian widths do not add linearly with sensor size, so a bridge-size effect of this size is not shown. No modelling is given; the paper says it is needed (p. 7).

**Literature.** Ref. 33 treats pickup loops and their leads, not a nanobridge's w and l [C-004].

**Alternatives.** Flux focusing by the micrometre banks, the 15° tilt, or scan-direction effects.

**Standard practice.** A 90° rotation of scan or probe, or a response model.

**Strongest reading.** The image is anisotropic; its cause is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 3, 5, 7; C-004
- **Would settle it:** Model the sensor response including banks and tilt.
- **Summary:** Not tested; the citation does not address it.

### B-09: Position artefact excluded

**Claim (verbatim).** "Since we used an optical interferometer to monitor the sample position precisely, this suggests that the distortion is related to the NBJ sensor rather than an artifact of position miscalibration." (Discuss, p. 7)

**Internal evidence.** The interferometer records positions; its calibration on the two axes is not reported, but a 25 % scale error would be unusual for one.

**Literature.** None.

**Alternatives.** Scan-axis dependent noise or filtering lag along the fast (x) axis; not excluded.

**Standard practice.** A rotated scan would test it.

**Strongest reading.** Position scale is an unlikely cause.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Methods p. 9
- **Summary:** Interferometric positions make a scale error unlikely.

### B-10: Pinning sites rising with field

**Claim (verbatim).** "As Bz increased, the number of vortex-pinning sites in the Nb film also rose." (Results, p. 5)

**Internal evidence.** Pinning sites are set by film disorder; what rises with cooling field is the number of vortices, hence of occupied sites. Expected density Bz/Φ0 gives about 12 vortices in 25 µm² at 1 mT, in line with Fig. 3a.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** Wording.

**Strongest reading.** Vortex number rises with cooling field.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Would settle it:** Say 'vortices'.
- **Summary:** Images show vortices, not the count of pinning sites.

### B-11: Energy-minimising clusters

**Claim (verbatim).** "At higher magnetic fields, some vortices formed clusters to minimize the system’s total energy." (Results, p. 5)

**Internal evidence.** Fig. 3a shows merged bright regions at 2–7 mT. Merging is expected when the image width (0.82 µm) exceeds the mean spacing (0.64 µm at 5 mT).

**Literature.** None.

**Alternatives.** Overlap of unresolved vortices; random pinning.

**Standard practice.** Vortex positions would need to be resolved.

**Strongest reading.** Signals overlap at high field; clustering is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a,b
- **Would settle it:** Resolved positions and their pair-correlation statistics.
- **Summary:** Blur alone produces the merged patches.

### B-12: Apparent shrinking

**Claim (verbatim).** "Interestingly, the diameter of individual vortices appeared to decrease with the increase of the magnetic field. To understand this effect, we performed a line-cut analysis" (Results, p. 5)

**Internal evidence.** The line cuts at 1–3 mT are drawn with the unchanged 0.82 µm Gaussian, and the text says 'appeared'. At 1 mT the data agree with the sum of the drawn curves. At 3 mT the pair about 0.8 µm apart dips to about 1.8 mT where the sum on a 0.5 mT base gives about 2.3 mT, so the closest pairs are not reproduced by that width and base.

**Literature.** None.

**Alternatives.** Colour-scale minima rise with field, which visually shrinks bright spots.

**Standard practice.** Adequate as an appearance.

**Strongest reading.** Spots appear smaller, as stated; at 1 mT the profiles are compatible with an unchanged width.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Summary:** Stated as an appearance; at 1 mT overlap accounts for it.

### B-13: Resolving vortices closer than the FWHM

**Claim (verbatim).** "the image can distinguish the adjacent vortices of distances less than the FWHM." (Fig. 3 caption; Results p. 5)

**Internal evidence.** Two equal Gaussians of FWHM 0.82 µm (σ = 0.348 µm) have a minimum between them only if their separation exceeds 2σ = 0.70 µm. At 0.57 µm the sum is 1.43 A at the midpoint and 1.26 A at each centre (A is the single-peak height); at 0.49 µm, 1.56 A and 1.37 A. The data instead dip by about 0.15 mT. The two drawn Gaussians are never summed against the data. (The 5 and 7 mT cuts are drawn horizontal in Fig. 3a, though Fig. 3b labels the axis y.)

**Literature.** Elementary superposition; no source needed.

**Alternatives.** Narrower vortex images than 0.82 µm, other vortices, background, scan streaks or noise could create the dips; a fit is needed to tell.

**Standard practice.** Fit the sum of all vortices plus background to the profile.

**Strongest reading.** Dips are measured at those positions; that they are two vortices resolved below the FWHM is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b and caption, FWHM 0.82 µm
- **Would settle it:** A two-dimensional multi-vortex fit with residuals.
- **Summary:** The drawn Gaussians would sum to no dip, so the dips do not show what is claimed.

## Group B summary

- Verdicts: 5 Supported, 3 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
