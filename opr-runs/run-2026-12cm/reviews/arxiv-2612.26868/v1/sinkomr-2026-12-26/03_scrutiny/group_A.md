# Group A: Samples, method and validation

### A-01: film textures

**Check.** Fig. 1d,e show no dominant colour. The maps are reused from earlier work; no pole figure or texture index is given. Ref. [19] also reports no strong out-of-plane texture [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d,e; C-002
- **Summary:** IPF maps show mixed colours; Al-100 texture is only expected, as the text says.

### A-02: grain sizes

**Claim (verbatim).** "Manual tracing of bright-field TEM images gives mean grain sizes of 16 ± 4 nm for Ni, 55 ± 14 nm for Al-100, and 93 ± 29 nm for Al-200." (Sec. 2.1)

**Internal evidence.** No tracing, histogram or grain count is shown; the meaning of ± is not stated.

**Literature.** Fig. 1e is a crop of Fig. 1d of Ref. [19] (image correlation 0.94, submitted manuscript), a 200 nm Al film with 57 ± 30 nm mean grain size, annealed 2 h at 450 °C [C-002]. By that figure's 500 nm bar, the Fig. 1e bar labelled 150 nm spans about 240 nm, so one of the two bars is wrong. This manuscript mentions no anneal, but refers to [17]–[19] for fabrication details, and Sec. 3.2 speaks of "the same specimens reported in Refs. [18, 19]".

**Alternatives.** Different batches; sizes traced after deformation had coarsened the grains (the paper does not say when; [19] reports stress-driven growth); tracing only high-contrast, larger grains; or different size definitions.

**Standard practice.** The number of grains, the definition of diameter and the images used are needed (P-3, P-13), because the Al grain-size comparison rests on 55 versus 93 nm.

**Strongest reading.** The authors traced their own films and Fig. 1e is only illustrative. No passage shows that tracing, so the 55 versus 93 nm contrast cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1, Fig. 1e; C-002
- **Would settle it:** Size histograms with counts from the tested Al films, and a statement of which batch Fig. 1e maps.
- **Summary:** No traced data or counts; Fig. 1e is a map from Ref. [19], whose film measures 57 nm.

### A-03: creep during hold

**Check.** Fig. S1 shows the apparent strain rising by about 1.2% over 5 min for Ni. Stress relaxation is inferred, not measured here, as the paper says on p.12. No corresponding Al history is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1
- **Summary:** Fig. S1 shows strain accumulating at a falling rate in Ni.

### A-04: centerlines follow GBs

**Claim (verbatim).** "The predicted centerlines closely follow the visible GB network, allowing individual GBs to be tracked over time" (Sec. 3.1, Fig. 3a)

**Internal evidence.** Fig. 3a shows a plausible network on one Al image. Training and validation images are synthetic; no accuracy figure on real images is given.

**Literature.** U-Net segmentation of bright-field grain boundaries has been validated against hand tracing elsewhere [C-016], which does not validate this network.

**Alternatives.** Diffraction contrast or overlapping grains can be segmented as boundaries, most likely in 16 nm Ni.

**Standard practice.** Pixel or boundary-level precision and recall against hand tracing for each material (P-6).

**Strongest reading.** On the Al image shown, predicted lines look consistent with visible boundaries.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1, Fig. 3a
- **Would settle it:** Precision and recall against hand-traced frames of each specimen.
- **Summary:** Visual agreement on Al only; no precision or recall, and nothing for Ni.

### A-05: fraction tracked

**Check.** Stated for one Al-200 transient video. The two percentages imply that only about 0.22/0.79 = 28% of boundaries are visually traceable, so population results describe a minority subset (P-16).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1
- **Summary:** Stated validation figures for one Al-200 video.

### A-06: temporal association accuracy

**Check.** The arithmetic 50 × 29 = 1450 is consistent. It covers one Al-200 video; temporal coverage is 61%. Who traced, and whether blind to the tracker, is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1
- **Summary:** Stated result; 50 boundaries over 29 frames of one video.

### A-07: displacement accuracy

**Claim (verbatim).** "Comparison of the automated and manual displacement histories yielded a mean absolute difference of 0.31 nm, equivalent to approximately 0.41 pixels at a spatial calibration of 0.75 nm pixel⁻¹" (Sec. 3.1, Fig. 3d)

**Internal evidence.** Fig. 3d curves agree to a few tenths of a nm; 0.31/0.75 = 0.41 pixel is correct.

**Literature.** No outside source needed.

**Alternatives.** Manual and automated tracing may share contrast-driven errors, which a comparison between them cannot reveal.

**Standard practice.** Nine boundaries on one Al-200 video (P-13). The Fig. 3d axis reads 0–2 s although tracking steps are 3.1 s, so about thirty points cannot span 2 s; minutes is the likely unit (P-11). This is a labelling error.

**Strongest reading.** The stated difference holds for these nine boundaries.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1, Fig. 3d
- **Summary:** Fig. 3d curves agree to a few tenths of a nm; time axis unit looks wrong.

### A-08: affine registration

**Claim (verbatim).** "Affine registration was performed to remove apparent GB displacement arising from global specimen deformation and image drift, allowing migration to be quantified from the residual normal displacements" (Sec. 2.2, Eqs. (1)–(5), Fig. S3)

**Internal evidence.** Fig. S3a shows close overlap for a nearly unloaded specimen; no residual displacement distribution or velocity is given for it. S2 states that heterogeneous deformation and contrast changes may remain.

**Literature.** No outside source needed.

**Alternatives.** Local plastic strain, grain rotation and bending would appear as normal displacement.

**Standard practice.** A velocity histogram from the unloaded video processed identically (P-5).

**Strongest reading.** Global affine motion is removed; residual motion is not all migration.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.2, Eqs. (1)–(5), Fig. S3
- **Would settle it:** The unloaded-video velocity distribution.
- **Summary:** Removes affine motion; heterogeneous motion remains, and no residual is quantified.

### A-09: image strain agreement

**Claim (verbatim).** "Although both the measured strain and strain rate are in good agreement with the corresponding specimen-averaged measurements (not shown), we refer to the image-derived strain as the apparent axial strain" (Sec. 2.3)

**Internal evidence.** Not shown. From p.11 and Fig. 4, monotonic rates are about 0.16%/132 s = 1.2×10⁻⁵ s⁻¹ (Ni) and 0.26%/140 s = 1.9×10⁻⁵ s⁻¹ (Al-200), 5 to 8 times below the nominal 10⁻⁴ s⁻¹ of Sec. 2.1, and below the transient rates of up to about 6×10⁻⁵ s⁻¹.

**Literature.** No outside source needed.

**Alternatives.** The nominal rate may be an actuator rate, with compliance absorbing most of it; or the field of view strains less than the gauge.

**Standard practice.** The specimen-averaged curves beside the image-derived ones (P-11).

**Strongest reading.** The image-derived strain is an in-view measure whose agreement with the gauge cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1, Sec. 2.3, p.11, Fig. 4c
- **Would settle it:** Plot both strain histories for each data set.
- **Summary:** Comparison is not shown; monotonic image rates are far below the nominal rate.

### A-10: noise reduction

**Claim (verbatim).** "Averaging local normal displacements along each GB segment and evaluating net displacements over extended time intervals reduced localization noise" (Sec. 2.4, SI S1)

**Internal evidence.** Velocity is |net displacement|/Δt (S1), a positive quantity even for a still boundary. Δt is nowhere stated. With the 0.31 nm difference of A-07 as a scale, the floor is about 0.3 nm/Δt: 0.10 nm/s at Δt = 3.1 s, above every reported mean, so much longer windows must have been used. Keeping the floor below one third of Al-100's 0.033 nm/s needs Δt ≳ 28 s. Against a large floor effect: Ni values reach about 0.009 nm/s, so if Δt, pixel size and noise are common to all sets, the Al values are several times the floor.

**Literature.** No outside source needed; this is the mean of the absolute value of noise.

**Alternatives.** Differences in pixel size (0.6–0.75 nm), contrast or Δt between specimens would shift velocities.

**Standard practice.** State Δt and calibration per data set, and show velocities against Δt with a still-boundary control (P-5, P-9).

**Authors' reply from the paper.** S1 accumulates displacements before taking the magnitude. Ni reaches about 0.009 nm/s (Fig. 5a), and the three nearly stationary boundaries of Fig. 3d travel under 1 nm over the whole record (below about 0.01 nm/s if the axis is minutes). A floor of that size leaves the reported falls and Al-100/Al-200 contrast in place, if settings are shared.

**Strongest reading.** Averaging reduces noise; how much bias remains in each reported velocity is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.4, SI S1, Fig. 3d, Fig. 5a
- **Would settle it:** Δt per data set and the velocity obtained from the unloaded video.
- **Summary:** Window length and noise-floor velocity are not given; the plotted data suggest a small floor.

### A-11: framework capability

**Claim (verbatim).** "The ML-assisted GB tracking framework enables quantitative, time-resolved measurements of migration kinetics across thousands of GB tracks, capturing the spatial heterogeneity, temporal evolution, and collective behavior of GB migration" (Conclusion 1; Abstract)

**Internal evidence.** Figs. 3–7 show time-resolved histories and distributions for 5,518 tracks. Validation uses one Al-200 video. In the Ni data the mean tracked segment (about 20 nm, Fig. 6b) exceeds the 16 nm grain size, which a polygonal network would not give (sides near half the diameter; in Al the ratio is about 0.45, in Ni about 1.2): either long boundaries are preferentially kept or boundaries are missed or merged. Ni is 100 nm thick with 16 nm grains, so grains may overlap in projection; the paper does not say whether they are columnar.

**Literature.** Ref. [19] describes columnar grains in its Al film [C-002]; this does not address the Ni.

**Alternatives.** Tracked subsets may differ from untracked boundaries in mobility.

**Standard practice.** Per-material validation, a stated through-thickness structure, and a comparison of tracked with traceable boundaries (P-16, P-18).

**Strongest reading.** The pipeline yields time-resolved kinetics for a tracked subset, validated on Al-200; its accuracy for Ni and Al-100 is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1, Fig. 6b
- **Would settle it:** Manual validation on a Ni and an Al-100 video, with the segment-length distribution of hand tracing.
- **Summary:** Time-resolved tracks shown; validated on one Al-200 video only, covering a minority of boundaries.

### A-12: track count

**Check.** The counts sum to 5,518. S1 states that fragmented tracks make this larger than the number of distinct boundaries.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Abstract; Sec. 3.3
- **Summary:** 593 + 3,219 + 1,706 = 5,518.

## Group A summary

- Verdicts: 6 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
