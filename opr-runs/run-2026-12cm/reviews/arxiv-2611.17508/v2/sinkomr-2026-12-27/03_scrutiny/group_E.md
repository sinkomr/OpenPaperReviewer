# Scrutiny, group E: Drift and convention

### E-01: Conventions not separated

**Claim (verbatim).** "cannot discriminate between α = 0, 1/2 and 1, because the α-dependent mean shift is an order of magnitude smaller than that width." (Abstract; p. 4; Fig. 6b)

**Internal evidence.** Shift 138−46 = 92 nm; width 1100 nm; ratio 12.

**Literature.** Drift is first order in time and diffusion spreads as its square root, so this is expected.

**Alternatives.** Ensemble averaging can separate a shift smaller than the width, so the ratio limits single releases; here the standard error also prevents separation (1.2σ, 0.3σ, 1.9σ).

**Standard practice.** Bootstrap over releases (P-11).

**Strongest reading.** Neither a single release nor the held-out mean at 12 °C separates the conventions.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6b; Table S3
- **Summary:** The α=0 to 1 shift is 92 nm against a width near 1100 nm, and the mean 82±30 nm is within 2 standard errors of all three.

### E-02: Small mean motion

**Check.** Read from Fig. 3 at 400 dpi: 40 °C mean ≈115 nm at the start and ≈245 nm at 800 ms (±15 nm). The contrast with a spread of order 1 µm remains.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3, 40 °C panel
- **Would settle it:** Quote the measured shifts.
- **Summary:** At 40 °C the mean rises about 130 nm in 0.8 s.

### E-03: Zero drift at 2 and 40 °C

**Claim (verbatim).** "The ensemble spurious drift is consistent with zero at both ends of the temperature range" (Abstract; Table 2)

**Internal evidence.** Table 2: 2±31 (2 °C), −6±39 (40 °C).

**Literature.** No outside source is needed.

**Alternatives.** A bias (E-05) shifts the estimate and could cancel a real drift, so this is not evidence that the spurious drift vanishes. The verdict is for what the estimator returns; whether that quantity is the spurious drift is judged, and counted once, in E-05.

**Standard practice.** Errors are bootstrap statistical only (P-2).

**Strongest reading.** The estimator returns no significant drift at the two extreme set points.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 2
- **Summary:** 2±31 and −6±39 nm/s include zero within statistical errors; possible bias in the estimator is treated in E-05.

### E-04: Low R² of the regression

**Claim (verbatim).** "the regression for α never exceeds R2 = 0.22" (Abstract; Table 2)

**Internal evidence.** Largest value 0.22 at 6 °C.

**Literature.** No outside source is needed.

**Alternatives.** Low R² may reflect noise or a wrong regressor shape.

**Standard practice.** Reported openly.

**Strongest reading.** The regression explains little of the drift profile.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 2
- **Summary:** Table 2 lists R² from 0.00 to 0.22.

### E-05: Residual drift taken as spurious

**Claim (verbatim).** "Subtracting the measured geometric term D⊥ /ρ from the conditional radial velocity C(h) gives a model-free estimate of the spurious drift" (Results, p. 5)

**Internal evidence.** The residual contains any force drift. Methods remove releases with fused images, which conditions on the future of small-gap trajectories.

**Literature.** Measurement noise biases drift inference unless handled [C-012]. Dufresne et al. added salt to suppress electrostatics [C-011].

**Alternatives.** Calculation with assumed noise: binning on the noisy gap adds about σ²·∂ln p/∂h/Δt. For σ = 20 nm (assumed), p Gaussian of mean 250 and SD 200 nm, at h = 100 nm this is 400 nm² × 3.75×10⁻³ nm⁻¹ / 16.7 ms ≈ 90 nm/s; 10 and 40 nm give 22 and 360 nm/s. Table 2 values are 2–86 nm/s in size. The term changes sign with h: averaged over 100–900 nm with occupancy weights, the same assumptions give about −46 nm/s, which would lower Csp and α. Its size and sign depend on the real p(h) and σ, neither used here beyond this illustration.

**Authors' best reply.** The Discussion lists forces as something to exclude and proposes salt (p. 7), and leaves α undetermined. Neither noise bias in the binned gap nor the removal of fused releases is mentioned, and Table 2 is still presented as spurious drift.

**Standard practice.** Noise amplitude, force-free control and number of removed releases are absent (P-12, P-14).

**Strongest reading.** The residual is a model-light estimate of total non-geometric radial drift.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5; Methods p. 8; C-012; C-011
- **Would settle it:** Measure σ with immobilised beads and run synthetic force-free data through the full pipeline at α=1.
- **Summary:** C − D⊥/ρ is the spurious drift only if forces, localisation-noise bias and selection are negligible; none is shown to be, and no salt is reported.

### E-06: Effective α values

**Claim (verbatim).** "At 12 ◦ C it is (41 ± 26) nm s−1 and the effective convention is α = 0.38 ± 0.14 with R2 = 0.12." (Results, p. 5; Table 2)

**Internal evidence.** (1−0.38)/0.14 = 4.4 standard errors at 12 °C. Weighting the 2, 6, 12, 40 °C and 23 °C video values gives α = 0.22±0.06 (χ² = 5.1 for 4 degrees of freedom), 12 standard errors from 1. This combination is this review's calculation.

**Literature.** Thermal equilibrium selects α=1 [C-001], and it was found near a wall [C-002].

**Alternatives.** The authors answer this in the text: the quoted α is 'a ratio of two averages' (p. 5), the divergence inherits the unexplained diffusivity scale (pp. 6-7), centroids must agree 'before any α is quoted' (p. 7) and α 'remains undetermined' (p. 5). Systematics in the drift (E-05) or in the divergence, which uses a scaled hydrodynamic field with R² of 0.18–0.42, would explain it far more readily than new physics.

**Standard practice.** A systematic error budget and a test at known α are absent (P-2, P-4).

**Strongest reading.** These are regression outputs of this pipeline, not measurements of the convention; the paper does decline to claim a resolved α(h).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 2; pp. 1, 5-7; C-001; C-002
- **Would settle it:** Error budget including field form, centroid choice and noise; recovery of α=1 on realistic synthetic data.
- **Summary:** Error bars are statistical only and at face value exclude α=1; the paper states the systematic doubts and leaves α undetermined, so a caveat on the errors suffices.

### E-07: Disagreement of file and video gaps

**Claim (verbatim).** "The two centroid definitions share the fast motion but not the sub-hertz baseline" (Results, p. 5; Methods p. 8; S6)

**Internal evidence.** The high-pass removes a 69 ms moving average, so agreement is established only for fluctuations faster than roughly 10 Hz. Records last about 1 s.

**Literature.** No outside source is needed.

**Alternatives.** Two trackers of one Brownian pair should share a slow motion of hundreds of nm (√(2×0.085×1 s) ≈ 400 nm), so near-zero correlation suggests a fault in at least one record, or mispaired releases (hypothesis).

**Authors' best reply.** The mismatch is reported openly (p. 5, S6, Discussion p. 7) and the pair D agrees between records. Those caveats are applied to drift and α, not to the widths recovered up to 800 ms (D-02).

**Standard practice.** Overlaid example traces and a cross-spectrum would be expected (P-7). Widths and drifts at 2, 6, 12, 40 °C rest on the file records.

**Strongest reading.** Fast increments agree well (median 0.965); slow positions do not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Methods p. 8; S6
- **Would settle it:** Plot both gap traces for the 117 shared releases and track synthetic images to find which is wrong.
- **Summary:** Agreement was shown only above a 41-frame (about 70 ms) moving average, not down to 1 Hz; the raw gaps are uncorrelated (−0.06), which is unexplained.

### E-08: D said to be independent of centroid

**Claim (verbatim).** "so the drift, unlike D, depends on which centroid is used." (Results, p. 5)

**Internal evidence.** Pair: D∥ 0.089 (file) against 0.082 (video). Isolated sphere: Dy 0.242 against 0.138.

**Literature.** No outside source is needed.

**Alternatives.** In its context the sentence concerns the 23 °C pair, for which Table 1 bears it out to about 10 %. The isolated-sphere Dy discrepancy, stated on p. 3 and in the Fig. 5 caption, shows that it is not general. The file and video rows also use different release sets (149 and 607), and the two drifts differ by only about 1.4 combined standard errors, so a centroid effect on the drift rests mainly on S6.

**Standard practice.** D at four temperatures comes from file records only (P-7).

**Strongest reading.** For the 23 °C pair, D is much less sensitive to the centroid choice than the drift.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1; Fig. 5b
- **Would settle it:** Find the cause of the Dy discrepancy and retrack the other temperatures.
- **Summary:** True for the pair to about 10 %; not general, since the isolated-sphere Dy differs by 1.75 between records, as the paper itself reports.

### E-09: α left undetermined

**Check.** Consistent with E-05 to E-07 and with the scope statement on p. 2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 2; Discussion p. 7
- **Summary:** The centroid dependence, low R² and unquantified systematics leave α open.

## Group E summary

- Verdicts: 4 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-07
- Registry changes made in this phase: none
