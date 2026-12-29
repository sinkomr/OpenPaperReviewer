# Group D: Skyrmion experiment and comparison

### D-01: Skyrmion flux map

**Check.** Fig. 7(i) shows a flux maximum at the stated field and temperature, with neighbouring signal and striping that the paper acknowledges. [11] reports LTS skyrmion clusters in this field direction [C-003]. The arXiv v1 of [30] maps skyrmions at 35 ± 10 nm, not at 50 ± 10 nm [C-002], so this map was not found there.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A feature of the expected kind is measured.

### D-02: Micromagnetic DMI constant

**Claim (verbatim).** "an exchange stiffness of 0.42 pJ/m, a bulk Dzyaloshinskii-Moriya constant of 0.89 µJ/m2" (§IV)

**Internal evidence.** The helix period of a chiral magnet is about 4πA/D. With the printed values this is 4π × 0.42×10^-12 / 0.89×10^-6 = 5.9×10^-6 m. With D = 89 µJ/m² it is 59 nm.

**Literature.** The period in Cu2OSeO3 is 62 nm [C-003]. The arXiv v1 of [30] prints 0.35 pJ/m and 0.74 µJ/m², the same 100-fold pattern [C-002].

**Alternatives.** A unit slip in the text with correct simulation input: the simulated skyrmion size fits that.

**Standard practice.** Units should reproduce the known period (P-12).

**Strongest reading.** The simulation most likely used about 89 µJ/m².

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7; C-003
- **Would settle it:** The MuMax3 input file.
- **Summary:** As printed, D is about 100 times too small.

### D-03: Simulated and measured effective diameter

**Check.** The arXiv v1 of [30] gives a field period of 0.70 T for the He-FIB 15 nm device, so d_eff = √(4Φ0/(π × 0.70 T)) = 61 nm [C-002]. 64 against 62 nm agrees.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with [30].

### D-04: PSF widths of the measured device

**Claim (verbatim).** "the FWHM of the PSF along the x-direction is 63 nm and along the y-direction 58 nm, thereby verifying previous claims about the spatial resolution of our probes [30]." (§IV)

**Internal evidence.** Fig. 7(g): half-height widths about 61 and 57 nm, peak 0.32. The values are computed from a noise-free model; no measured PSF enters.

**Literature.** [30] (arXiv v1) claims resolution below 100 nm and extracts an 87 nm PSF from a measured dB_z/dz skyrmion image at 35 nm [C-002]. The model widths are consistent with both.

**Review calculation.** A thickness-averaged London kernel for an approximate outline of this device gives 68 x 59 nm and a peak of 0.35 (Topic 1), close to the paper's values.

**Alternatives.** Noise and data processing can make the resolution achieved in practice coarser; the conclusion says noise models are still needed.

**Standard practice.** Say that the widths are computed ones (the paper does, in this section).

**Strongest reading.** The model of this device has PSF widths of about 60-70 nm, consistent with the earlier sub-100 nm claim.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(f), (g); C-002
- **Summary:** Computed widths are reproduced approximately by an independent calculation and are consistent with the earlier sub-100 nm claim.

### D-05: Better resolution along y from the third cut

**Claim (verbatim).** "the anisotropy in the PSF hints towards better spatial resolution along the y-direction due to the implementation of a third junction by adding a cut from the tip of the cantilever." (§IV)

**Internal evidence.** Fig. 7(g): the cuts coincide at the peak and on the negative side and differ on the positive side, where y drops at the front cut and film edge. FWHM 58 against 63 nm.

**Literature.** No citation is offered.

**Alternatives.** The nearby cantilever edge also truncates y on that side; no model without the third cut is shown.

**Standard practice.** A with/without comparison.

**Strongest reading.** The computed kernel is slightly narrower along y, mainly by one-sided truncation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(g)
- **Would settle it:** The same model without the front cut.
- **Summary:** The anisotropy is seen; its attribution to the third cut is not isolated.

### D-06: PSF validated by convolution

**Claim (verbatim).** "Nevertheless, the PSF calculated from the single-dipole field is validated by convoluting it with the skyrmion field in Fig. 7(c)" (§IV)

**Internal evidence.** Φ_conv = PSF * B_z and Φ_sim (summed coupling factors) are two evaluations of the same linear model for the same source, and should agree. Fig. 7(j): peaks 1.89 against 2.43 mΦ0 (ratio 0.78, ±0.02); map labels FWHM_y 135 against 158 nm (ratio 0.85). The paper states that Φ_conv is weaker and attributes this to missing low-frequency components (p. 8-9).

**Literature.** Eq. 2 of the paper states the identity.

**Review calculation.** A thickness-averaged London kernel for an approximate outline, convolved with B_z read from Fig. 7(c), gives 2.34 mΦ0, near Φ_sim. This points to the deconvolved map rather than to Eq. 2, within the accuracy of the reading.

**Alternatives.** Source mismatch: the caption of Fig. 7(c) gives the field at 10° tilt, and Eq. 2 needs it on a plane parallel to the scan. Either way the two curves differ.

**Standard practice.** A validation states a tolerance and meets it (P-11).

**Strongest reading.** The convolution reproduces the response to within about 20 % in peak and 15 % in width. The abstract's 'confirming the calculated PSF' does not carry this limit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7(e), (h), (j); Eq. 2
- **Would settle it:** Agreement of PSF * B_z with Φ_sim using the thickness-averaged stream function.
- **Summary:** The test recovers the forward simulation only to 22 % in peak and 15 % in width.

### D-07: Deficit blamed on low frequencies

**Claim (verbatim).** "We attribute this decrease in signal strength to a lack of low-frequency components in the PSF … The extraction of spatial resolution from the PSF is only slightly affected by this effect" (§IV)

**Internal evidence.** A z-dipole field has no uniform component, so a dipole deconvolution constrains low frequencies poorly; the attribution is plausible. It is not tested. The PSF integral (66 nm against 64 nm d_eff) shows no deficit at zero frequency in the window used. The paper shows no calculation of the effect on the width.

**Literature.** None offered.

**Alternatives.** Early stopping can also lower the peak. The review's independent kernel has similar widths (68 x 59 nm, D-04), which supports the second half of the claim.

**Standard practice.** Compare spectra of the deconvolved map and the known kernel (P-10).

**Strongest reading.** Low-frequency loss may be the cause; the widths are probably little affected.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(g), (h), (j)
- **Would settle it:** Spectral comparison with the known kernel, and width against iteration number.
- **Summary:** The cause is not tested in the paper; the widths appear sound on the review's own estimate.

### D-08: Coupling-factor simulation matches the measurement

**Claim (verbatim).** "We see that the SQUID signal simulated by the coupling factors matches the measured data of the skyrmion." (§IV)

**Internal evidence.** Fig. 7(j): peak 2.66 (measured) against 2.43 mΦ0 (ratio 1.09); map labels FWHM_y 172 against 158 nm (ratio 1.09). The paper states h = 50 ± 10 nm and lists geometry, thickness, sample and background as error sources (p. 9).

**Review calculation.** Raising h by 10 nm lowers the computed peak from 2.34 to 1.94 mΦ0, so the difference is within what the height uncertainty allows. An independent kernel and the field of Fig. 7(c) give 2.34 mΦ0 and 144 nm.

**Alternatives.** The comparison is one skyrmion and one y cut, with the zero level not fixed; maps (e) and (i) differ in detail. No x cut or residual map is shown.

**Standard practice.** State the free offsets and give a residual map (P-2, P-7).

**Strongest reading.** As written, for this cut: agreement to about 10 %.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(e), (i), (j), p. 9
- **Summary:** Peak and width agree to about 10 % on one cut, within the stated height uncertainty.

### D-09: Width excess blamed on missing reference

**Check.** No fit or background test shows that an offset accounts for the 14 nm excess.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** Width against the chosen zero level.
- **Summary:** A plausible cause, not tested.

### D-10: Width verified far below 70 nm

**Claim (verbatim).** "Nevertheless, the FWHM of the PSF can still be verified to be far below 70 nm" (§IV)

**Internal evidence.** The paper's widths are 63 and 58 nm: below 70, but not far below. The measured feature is 172 nm wide, set by probe and source together, and no analysis inverts it for a probe width.

**Literature.** Not applicable.

**Review calculation.** The independent kernel gives 68 x 59 nm (D-04). In rough convolutions the signal peak changes strongly with the lateral size of the kernel (1.4, 2.3, 3.7 mΦ0 for scale 0.7, 1, 1.4) and the width little, so the data could bound the probe size if h and calibration are propagated.

**Alternatives.** 'Far below' may be loose wording, or set against the 87 nm of earlier work.

**Standard practice.** Fit or bound the probe width from the data (P-13).

**Strongest reading.** The model PSF of this device is below 70 nm wide.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(g), (j)
- **Would settle it:** A probe-width bound from the measured map.
- **Summary:** 'Below 70 nm' holds for the model; 'far below' and verification by the data are overstated.

### D-11: Skyrmion field too smooth to deconvolve

**Check.** B_sim has FWHM 93 nm (Fig. 7c), wider than the kernel sought, so it cannot constrain it well.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Correct reasoning.

## Group D summary

- Verdicts: 5 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-06, D-08
- Registry changes made in this phase: D-06 set to headline: no (a method step, not in the abstract or conclusion). Phase 7 set D-10 to headline: no (a body-text restatement of D-04).
