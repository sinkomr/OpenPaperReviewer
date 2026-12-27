# Group E: Calibration and bound on the magnetization

### E-01: Magnetization profile assumed in the simulation

**Claim (verbatim).** "The photo-induced magnetization was assumed to be spatially homogeneous within a thin disk whose diameter matched that of the pump beam and whose thickness corresponded to the pump penetration depth." (p. 8)

**Internal evidence.** The main text (p. 8) and Fig. 5a describe a homogeneous disk; S8 (p. 29) says "The spatial profile of the magnetization was assumed Gaussian, with a width equal to that of the pump beam diameter". The pump is a Gaussian beam (80 um 1/e2 diameter, S3.1). The calibration depends on which profile is used. My calculation (quasi-static, d = 0.5 um, GaP 60 um from 40 um above the layer, probe 40 um on axis, 1/e2 radius or disk radius of 40 um) gives the detector field per millitesla of peak magnetization as 0.47 microtesla for the Gaussian profile and 0.87 microtesla for the uniform disk. The two calibrations in the paper differ by the same factor: Fig. S8.2 gives 0.8 microtesla for 2 mT (0.4 per mT) and Fig. 5b and S8.3 give about 0.75 microtesla for 1 mT (reading uncertainty 15 %). The first matches the Gaussian case and the second the uniform disk. A magnetization created by a Gaussian beam is Gaussian, so the uniform-disk calibration overstates the field per unit of peak magnetization by about a factor of 1.9. Phase 7 check: the match is not unique. The same calculation for a Gaussian of 1/e2 radius 80 um (the other reading of "a width equal to that of the pump beam diameter") gives 0.92 microtesla per millitesla, above the uniform disk, and the 0.5 ps delay and negative lobe of Fig. S8.2 show that it includes retardation, which lowers a peak by itself. What is established is that Fig. 5b and Fig. S8.2 differ by 1.9 for the same nominal calculation, which the paper does not explain; the bound of 1 mT holds only if Fig. 5b, and not Fig. S8.2, is the detector response.

**Literature.** Not applicable.

**Alternatives.** Fig. 5b was computed with a different depth or width; the two statements describe the same Gaussian calculation and Fig. 5b differs for another reason (unresolved: the paper does not say).

**Standard practice.** Report the profile used for each calibration figure and carry the shape uncertainty into the bound (P-2, P-4, P-11).

**Strongest reading.** The calibration of Fig. 5b corresponds to a uniform disk; for the Gaussian profile stated in S8 the same measurement bounds the peak magnetization about 1.9 times less tightly.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 8; S8 p. 29; Fig. S8.2 p. 30; Fig. 5b p. 10; Fig. S8.3 p. 31
- **Would settle it:** The profile and parameters of the simulation behind Fig. 5b, and the bound recomputed for the Gaussian profile.
- **Summary:** Fig. 5b matches a uniform disk and S8.2 a Gaussian; the two differ by 1.9, which loosens the bound.

### E-02: The upper bound of 1 mT

**Claim (verbatim).** "The experimental uncertainty sets an upper bound for the phonon-induced magnetization of ... < 1 mT" (p. 9; Abstract: mu0 M < 0.001 T)

**Internal evidence.** The bound reads off the band of +/-0.8 microtesla in Fig. 4b through the calibration of Fig. 5b (1 mT at 0.75 microtesla). Recomputed: with the Gaussian profile of S8 (0.47 microtesla per millitesla) the band of 0.8 microtesla corresponds to 1.7 mT; with the uniform disk (0.87) to 0.9 mT, which is the paper's value. Further factors that the paper carries only in part: the penetration depth (S8.3, a factor of 2.0 for 0.25 um and 0.65 for 0.75 um, stated in S8 and judged in E-04), the gap at the probe position (D-02; from 5 to 25 um a factor of 2) and the GaP thickness (44 um from the calibration against 60 um simulated). The range of the bound from these unstated or half-stated factors is about 1 to 4 mT for gaps up to 25 um and the Gaussian profile, i.e. it can be two to four times the stated bound. I verified the order of magnitude of the stray field independently (A-03, E-01); the model is quasi-static and ignores the probe's time of flight through the GaP (about 0.6 ps one way against a 0.7 ps signal; S7 puts the time resolution at about 1 ps), so my numbers are about 20 % uncertain, and the temporal averaging can only reduce the signal in the paper's calculation as well. Neither the uncertainty on the bound nor the confidence level of the band is given (P-3, P-21). Phase 7 additions: the error bars of Fig. 4b are about 0.25 to 0.3 microtesla on my re-reading (A-04), so the band is about 3 sigma of a single point rather than 2; and the sensitivity behind the microtesla scale of Fig. 4b is not settled (10.5 or 14.4 nrad per microtesla, A-03), a further factor of up to 1.4 towards a looser bound if the nominal value was used.

**Literature.** For the comparison with theory see F-04 and Ref. 11 (C-001): its value for SiC at its assumed drive is about 0.4 mT.

**Alternatives.** The assumed profile in time (that of the in-sample rotation, B-01), the direction (along the pump propagation, i.e. the c-axis) and the depth profile (uniform) are assumptions; a magnetization decaying faster than the rotation would be bounded less tightly.

**Standard practice.** A bound from a simulated calibration needs an error budget and, ideally, a positive control (P-4, P-24, P-26).

**Strongest reading.** A peak magnetization above about 2 mT (range 1 to 4 mT) in the pumped layer is excluded, at about the 2 to 3 sigma level of the single-point error bars. This is well below 0.3 T and above or at the theoretical value for this mode.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b,c p. 10; S8 p. 29-31; Fig. S8.2 p. 30; S6.1 p. 26
- **Would settle it:** The simulation rerun with the Gaussian profile, the measured gap and thickness at the probe position, and the band recast as a stated confidence level, with a positive control of known field in the same stack.
- **Summary:** The 1 mT figure matches a uniform disk at 5 um; the Gaussian profile and an undocumented gap give 1 to 4 mT.

### E-03: A magnetization of 300 mT is excluded

**Check.** The dashed curve in Fig. 5c is the expected signal for 300 mT, about 250 microtesla (Fig. 5b), against a band of 0.8 microtesla, a ratio of about 300. Even with the factors of E-02 (at most 4) a 300 mT magnetization would give a signal at least 70 times the band. The conclusion does not depend on the profile, the gap or the depth. The plotted dashed curve has the shape of the magnetization profile (peak at 0 ps), not of the simulated detector response of S8.2 (peak at +0.5 ps with a negative lobe); the amplitude comparison is unaffected (P-18).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A 300 mT signal would exceed the noise band about 300 times, far beyond the calibration uncertainties.

### E-04: Penetration-depth sensitivity of at most a factor of two

**Check.** Fig. S8.3 (300 dpi crop, reading uncertainty 15 %): the peak field at M = 1 mT is 0.37, 0.75 and 1.15 microtesla for d = 250, 500 and 750 nm. Relative to 500 nm the bound scales by 2.0 (250 nm) and 0.65 (750 nm), as stated; the stray field is proportional to the thickness of the magnetized layer (P-4, P-11).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The curves of Fig. S8.3 give factors of 2.0 and 0.65 for the stated depth range.

### E-05: More than two orders of magnitude below the equivalent-field inference

**Check.** 0.3 T / 1 mT = 300; with the bound of 1.7 mT (E-02) 175, and 75 at 4 mT. The sentence holds for bounds up to 3 mT. The equivalent field itself depends on an unstated depth (B-03: 0.16 to 0.3 T) (P-17).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A ratio of 300 (175 with the Gaussian profile) exceeds two orders; only bounds above 3 mT would change it.

## Group E summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
