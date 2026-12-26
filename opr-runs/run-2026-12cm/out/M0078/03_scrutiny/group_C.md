# Phase 3: Group C, particle tracking

### C-01: Translation benchmarks validate tracking

**Claim (verbatim).** "Benchmark translation experiments validate the particle tracking workflow by comparing prescribed rigid-body displacements with recovered particle motion and deformation gradients." (Abstract, Results)

**Internal evidence.** Fig. 5b follows 1:1 to about 10 um with x and z slopes near 0.96. Fig. 7 gives det(F) - 1 for one data set. The test has no motion within a stack, no strain, and no surface, and F is reported only through its determinant.

**Literature.** [51] characterizes this estimator: truncation error rises and measurement error falls as the estimating radius grows, and measurement error scales with displacement noise [C-006].

**Alternatives.** Agreement in translation does not test time-skew correction, linking under large strain, or pixel-scale errors (a common scale factor per axis cancels in diagonal F).

**Standard practice.** A validation of fracture fields would add a known deformation or a moving target and component-wise errors (P-12, P-14).

**Authors' reply.** Sec. 3.2 calls the result a noise floor and a lower bound for deforming samples. That covers F's noise, but the abstract still says the translations and tensile tests validate the method used for moving, deforming fracture fields.

**Strongest reading.** Tracking recovers static rigid translations of up to about 200 um within about 10 um, with median |det F - 1| of 1.4 % in one data set.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5, 7; C-006
- **Would settle it:** Component-wise F errors for all translations, plus a moving-target test run through the full pipeline.
- **Summary:** It validates static rigid translation to about 10 um and percent-level det(F), not moving or deforming fields.

### C-02: Close agreement in three directions

**Claim (verbatim).** "the locally measured displacements shown in Fig. 5(a) agree closely with the prescribed values over the full tested range for translations along x, y, and z, as shown in Fig. 5(b), with standard deviations smaller than the marker size." (Sec. 3.1, p. 8)

**Internal evidence.** Digitized from Fig. 5b (+/-1.5 um): RMS departure 6.5 (x), 3.2 (y), 5.7 um (z); largest about 10-11 um; slopes 0.956 +/- 0.010, 1.002 +/- 0.011, 0.962 +/- 0.016. These are larger than the 4 um z-step and, being bigger than the particle-to-particle spread, are offsets common to each stack. No residual plot or number is given.

**Literature.** None needed.

**Alternatives.** Stage error, error in the stated 'true' value, or optical scale error; the paper does not say how the true value was obtained.

**Standard practice.** Residuals against the reference are normally plotted with the reference's uncertainty (P-2).

**Strongest reading.** Tracked and stage displacements agree to about 10 um over +/-200 um.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b
- **Would settle it:** A residual plot and the stage readback accuracy.
- **Summary:** Points depart from 1:1 by up to about 10 um, with about 4 % slope deficit in x and z.

### C-03: Resolves motion at the fracture scale

**Claim (verbatim).** "This test confirms that the imaging, particle locating, and linking pipeline can reliably resolve 3D sample motion at the required displacement scale for the fracture experiments." (Sec. 3.1, p. 8)

**Internal evidence.** Fig. 5b spans about +/-205 um; the colour bar of Fig. 8 runs to 400 um.

**Literature.** None needed.

**Alternatives.** Linking to the reference uses a predictor built from adjacent stacks, which a single translation step does not exercise.

**Standard practice.** Range of validation should cover range of use.

**Strongest reading.** The pipeline resolves static translations up to about 200 um.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 5b, 8
- **Would settle it:** A multi-step translation or stretch series reaching 400 um.
- **Summary:** Tested to about 200 um and static; fracture displacements reach about 400 um and move.

### C-04: No systematic bias in det(F)

**Claim (verbatim).** "The spatial map in Fig. 7(a) shows that det(F) − 1 is centered close to zero, without a strong systematic bias across the field of view" (Sec. 3.2, p. 10)

**Internal evidence.** In Fig. 7a, blue points cluster at x below about 700 um and red ones above about 1300 um; the amplitude is a few per cent, read by eye from the colour scale. Fig. 5a shows a left-to-right trend in z-displacement too (different rendering, possibly the same data).

**Literature.** None needed.

**Alternatives.** Scan non-linearity, sheet tilt, field distortion or sheet-thickness variation across x (App. C) could each produce it; this is a hypothesis.

**Standard practice.** A binned mean of det(F) - 1 against x, y and z would quantify it (P-10).

**Strongest reading.** The global mean is near zero; a spatially correlated error of order a few per cent appears to remain.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7a
- **Would settle it:** Binned mean det(F) - 1 along x, y, z.
- **Summary:** The mean is near zero, but the map is predominantly negative on the left and positive on the right.

### C-05: Error percentiles

**Check.** Matches Fig. 7b; the first figure is the median of |det F - 1|, not a median absolute deviation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches Fig. 7b; the first figure is the median of |det F - 1|, not a median absolute deviation.

### C-06: Noise floor of local kinematics

**Claim (verbatim).** "These results define the experimental noise floor for the local kinematic measurements, and provide a lower bound for the uncertainty expected when the same pipeline is applied to samples undergoing deformation." (Sec. 3.2, p. 10)

**Internal evidence.** The lower-bound wording is sound: deformation, motion and surfaces can only add error. 'Local kinematic measurements' covers F, but only its determinant is reported, for one stack pair.

**Literature.** [51] gives the error as a trade between truncation and noise set by neighbourhood radius [C-006].

**Alternatives.** Cancellations between components can make det(F) look better than individual strains.

**Standard practice.** Report the error of each component and the gauge length (P-12). Estimate (calculation): 11950 particles in about 2.1 x 1.6 x 0.32 mm is 1.1e4 /mm^3, so 15 neighbours span a radius of about 70 um.

**Strongest reading.** The static det(F) noise of this pipeline is about 1.4 % median for that data set.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.2, Fig. 7; C-006
- **Would settle it:** RMS error of each component of F - I from the translation data.
- **Summary:** A valid lower bound for det(F) from one data set; component errors and spatial resolution are not given.

### C-07: Gaussian refinement reduces pixel locking

**Check.** PL drops from 0.3-2.8 to about 0.05 in Figs. 12-13.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** PL drops from 0.3-2.8 to about 0.05 in Figs. 12-13.

### C-08: Mass threshold does not improve PL

**Claim (verbatim).** "Increasing the mass threshold removes weak detections and reduces the number of particles available for tracking, but it does not improve PL." (App. E, p. 17)

**Internal evidence.** Fig. 14b: x and y rise with threshold; z falls, then rises to the unfiltered value at the 70th.

**Literature.** None needed.

**Alternatives.** Differences of 0.01 may be within sampling noise, which is not estimated.

**Standard practice.** A sampling error on PL would settle it.

**Strongest reading.** The filter does not improve x or y and has no clear overall benefit for PL.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 14b
- **Would settle it:** PL with a bootstrap uncertainty.
- **Summary:** True in x and y; in z PL improves from 0.064 to about 0.047-0.051 at the 30th and 50th percentiles.

### C-09: Chosen setting retains more particles

**Claim (verbatim).** "This setting gives nearly the same mean PL as the smaller (3, 5, 5) diameter, while using a less aggressive axial seed size, and retains more particles than the larger diameter settings." (App. E, p. 18)

**Internal evidence.** Mean PL: 0.066 for the final setting against about 0.051 for (3,5,5); both small. Counts: final 11950; (5,7,7) 15576; (9,7,7) 11302 (Figs. 13, 14). The statement holds only at matched filtering (23897 for unfiltered (5,5,5)).

**Literature.** None needed.

**Alternatives.** Not interpretive.

**Standard practice.** Compare settings at the same filtering (P-9).

**Strongest reading.** Before mass filtering, (5,5,5) retains more particles than the larger diameters.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 13, 14
- **Would settle it:** Counts for all settings after the same filter.
- **Summary:** After the mass filter it keeps 11950 particles, fewer than the unfiltered (5,7,7) setting with 15576.

### C-10: Final localization metrics

**Check.** Agrees with Figs. 14 and 15.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Agrees with Figs. 14 and 15.

### C-11: Adjacent-stack links are reliable

**Claim (verbatim).** "Because the deformation between consecutive stacks is small, this step provides reliable short-range links" (App. D, p. 16)

**Internal evidence.** No number for the motion between stacks is given; with a 50 um search radius and estimated particle spacing near 45 um, reliability depends on it.

**Literature.** For linking, [48] added a DIC predictor in a much slower experiment [C-005], and [46] predicted positions from each particle's recent velocity [C-004].

**Alternatives.** Fig. 8 shows coherent vectors, which suggests most links are right; it does not give a failure rate.

**Standard practice.** Report displacement per step and fraction of particles linked and rejected.

**Strongest reading.** The fracture links look spatially coherent.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. D
- **Would settle it:** Histogram of adjacent-stack displacements and linked fraction.
- **Summary:** No inter-stack displacement, speed or link-failure rate is reported.

### C-12: Neighbour filter preserves deformation

**Claim (verbatim).** "This filter removes isolated mismatches while preserving spatially coherent deformation." (App. D, p. 16)

**Internal evidence.** A particle is removed if a displacement component differs from the neighbour mean by more than 10 um. For a smooth field that difference is about the displacement gradient times the offset of the neighbours' centroid. Estimate (calculation, assumes the 70 um neighbourhood of C-06 and a half-ball at a free surface): offset about 3/8 x 70 = 26 um, so gradients above about 0.4 trip the limit.

**Literature.** [51] addresses estimation near free boundaries [C-006].

**Alternatives.** The effect is negligible if near-surface gradients are small; the paper gives no count of removed particles.

**Standard practice.** Show removed particles and results with and without the filter (P-6).

**Strongest reading.** The filter removes isolated mismatches; its effect near the tip is untested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: App. D
- **Would settle it:** Map of removed particles and W with a relaxed threshold.
- **Summary:** No test shows that the 10 um limit spares real gradients near free surfaces.

## Group C summary

- Verdicts: 3 Supported, 7 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-06
- Registry changes made in this phase: none
