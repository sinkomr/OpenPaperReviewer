# Group D: XPCS dynamics

### D-01: Equilibrium thermal fluctuations drive the decorrelation

**Claim (verbatim).** "In thermodynamic equilibrium, thermal fluctuations drive the temporal evolution of these domain wall boundaries." (p. 6)

**Internal evidence.** The only supporting procedure is a one-hour equilibration at each temperature (Sec. II). No result shows that the decorrelation is intrinsic: there is no static reference (for example the ISF of a structural Bragg peak, or of the magnetic peak at the lowest temperature, where Fig. 4h inset shows nearly flat curves at 170 to 190 K, which does serve as a partial reference for the (3 2 -4) series), no dose or flux dependence, no record of sample position or temperature drift over 30 min in a closed-cycle cryostat, no check of beam heating of a ~50 micrometre focused spot, and no repeat. Temperatures near T3D, where intensity depends steeply on temperature (Fig. 2a), are the most sensitive to small thermal drift. The timescales found (about 10^2 to 10^3 s) could be comparable to thermal or mechanical settling times of a closed-cycle cryostat (judgement, not a sourced figure); no such time is given.

**Literature.** [48] (Shpyrko et al., C-003) reports temperature-dependent speckle dynamics in Cr with arguments for intrinsic origin (a strong temperature dependence over a wide range and thermal activation, 20 percent uncertainty from counting statistics), which is the kind of evidence missing here.

**Alternatives.** Sample or beam drift, vibration, temperature drift, beam heating or dose, detector or source instability. Nothing in the paper excludes them.

**Standard practice.** Stability tests and a static reference (P-34, P-6).

**Strongest reading.** The speckle patterns decorrelate on the timescales shown; that this is thermal equilibrium domain dynamics is assumed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II p. 3 (equilibration only), Sec. IV C; C-003
- **Would settle it:** a static-reference ISF (structural peak or sample below the dynamic range) recorded under identical conditions, a dose or flux series, and a temperature log of the series
- **Summary:** The premise of intrinsic equilibrium dynamics is untested; no drift, dose or static reference is shown.

### D-02: Baseline g-infinity taken as unity

**Claim (verbatim).** "the asymptotic baseline g∞ is taken to be unity for simplicity, in accordance to the expected normalization of the intensity autocorrelation function in the limit of complete decorrelation." (p. 6)

**Internal evidence.** The convention is standard when the decay completes. It is stated for curves "that do not reach a well-defined long-time plateau". Fig. 4e shows the Q1 decay reaching about 0.5 at 2000 s with a fitted slow time of about 3000 s (Fig. 4i), beyond the 1800 s record (30 min at 1 Hz). For these curves the baseline is an assumption that fixes the shape and time of the slow channel. Contrast and ISF normalisation are not described: |F|^2 starts at 1 in every panel (Q-13).

**Literature.** [48] (C-003) uses the same double-exponential model for decays that complete within the window.

**Alternatives.** A free baseline or contrast would change tau and gamma of the slow channel.

**Standard practice.** Show fits with free baseline for incomplete decays, or restrict tau to a fraction of the record (P-32, P-33).

**Strongest reading.** Setting g-infinity to 1 is a legitimate convention for decays that complete; for the slow channel it adds an assumption that determines its time and exponent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV C p. 6; paper: Fig. 4e, i
- **Would settle it:** refits of the slow channel with free baseline and contrast, with the resulting tau and gamma
- **Summary:** Standard for completed decays; for the incomplete slow-channel decays it fixes the result by assumption.

### D-03: Two timescales at 100 K

**Check.** Fig. 4e-g show |F|^2 in two steps for Q2 and Q3 (an early decay over about 10 to 30 s followed by a plateau near 0.5 and 0.37, then a slow decay) and a small early step of about 0.2 at Q1. The fast times (about 13 to 16 s) and slow times (about 900 to 3000 s) in Fig. 4i differ by two orders of magnitude. This is one data set at one temperature, with scatter of about +/- 0.1 at long delay, but the two-step shape is visible by eye. The same two-timescale form was used for Cr in [48] (C-003).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 4e-g show a two-step decay at 100 K; one dataset, no repeat.

### D-04: Fast weight grows from Q1 to Q3

**Check.** Fig. 4e-g give fast-component amplitudes of about 0.2, 0.5 and 0.62 for Q1, Q2 and Q3 (read to +/- 0.05). The amplitudes come from fits to curves with scatter of about +/- 0.1, but the monotonic trend is clear. The ROI positions are shown in Fig. 4d.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The fast amplitude rises from about 0.2 to 0.62 across the three ROIs.

### D-05: Slow channel is 3D, fast channel 2D XY-like (headline)

**Claim (verbatim).** "A slow relaxation channel (∼ 103 s) predominantly associated with 3D magnetic correlations, whereas a faster channel (∼ 101 s) is likely associated with correlations exhibiting 2D XY -like critical behavior." (p. 2)

**Internal evidence.** The assignment rests on the ROI amplitudes of D-04 and on the static decomposition of the (1 2 0) profile at 100 K into 3D (Pk2) and 2D (Pk1) peaks (Fig. 4c, d), where the 3D peak is broad and dominant and the 2D peak a narrower shoulder. The ROIs lie across overlapping peaks, so each carries a mixture (the paper says Q2 is "mixed"). The slow time itself varies with Q (about 3000 s, 1500 s, 900 s) while the fast time does not, so the slow component is not a pure channel either. The "2D XY-like critical behaviour" part is not tested at all by XPCS: the (1 2 0) dynamics are shown only at 100 K, far below T_N where critical behaviour is not probed (the text mentions data at 200 and 205 K that are not shown, SM Fig. 6; Q-15). The paper itself calls the assignment "highly suggestive rather than definitive" (p. 8).

**Literature.** [50] (Dean et al., C-004) shows a different thing (photo-excited recovery of 2D versus 3D order, ps versus hundreds of ps; see D-12). [48] (C-003) does not address the dimensionality.

**Alternatives.** (i) The two peaks are different crystal regions or domains with their own dynamics, not different dimensionalities of one phase (A-15); (ii) different relaxation of regions near a pinning defect (the narrow component is considered extrinsic in [25], C-001); (iii) ROI mixing alone; (iv) instrumental drift acting differently on the narrow and broad speckle patterns (D-01). The paper has no test of these.

**Standard practice.** Peak-resolved or reflection-resolved dynamics (for example an L dependence), temperature dependence of each channel, repeat on another crystal (P-36, P-12).

**Strongest reading.** At 100 K the (1 2 0) speckle correlation decays in two steps, and the fast step is weighted more toward the high-Q side of the peak, where the narrower Pk1 component is relatively stronger. Assigning the steps to 3D and 2D XY-like correlations is a hypothesis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-06
- **Basis:** paper: Fig. 4c-g, i; paper: Sec. IV C 1 p. 8; C-001; C-004
- **Would settle it:** temperature-dependent XPCS of the (1 2 0) at several temperatures up to T_N with Q-resolved decomposition, and a repeat on another crystal
- **Summary:** A Q-dependent two-step decay is shown; its assignment to 3D and 2D XY correlations rests on overlapping ROIs and is called suggestive by the authors.

### D-06: Gamma between 1.3 and 2.4 at 100 K

**Check.** Fig. 4j gives fast Q1 about 2.45 (error bar from about 1.8 to 3.1), fast Q2 and Q3 about 1.3, slow Q1 about 1.5, slow Q2 about 1.65 and slow Q3 about 2.15; the text range 1.3 to 2.4 matches the plotted values. The uncertainty on some is large (the Q1 fast value), and the slow-channel values depend on D-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The text range matches Fig. 4j; some exponents carry large uncertainties.

### D-07: (3 2 -4) static at 170 to 190 K, then decorrelating

**Check.** Fig. 4h inset shows nearly flat |F|^2 at 170 and 180 K and a partial decay to about 0.7 by about 1000 s at 190 K; the main panel shows full decays at 200 to 220 K. The statement "nearly static at 170-190 K" is accurate for 170 and 180 K, and approximate for 190 K. This series is the most informative result of the XPCS data. A static response at low temperature also serves as a partial instrumental reference.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 4h: flat at 170 to 180 K, partial decay at 190 K, full decays at 200 to 220 K.

### D-08: All curves compressed-exponential (headline)

**Claim (verbatim).** "A common feature of all measured |F (q, τ )|2 curves is their compressed-exponential relaxation, quantitatively characterized by a relaxation exponent γ > 1." (p. 8)

**Internal evidence.** For (3 2 -4) at 200 to 220 K the decays complete within the window and the plotted exponents are about 1.7 to 2.1 with small error bars (Fig. 4j): a firm result for these four curves. For the (1 2 0) at 100 K, fast Q2 and Q3 have gamma near 1.3, and the fast Q1 exponent is 2.45 with an error bar from about 1.8 to 3.1 on a component with amplitude 0.2; the slow components rest on decays that do not complete (D-02). The curves at 170 to 190 K are static and give no gamma, so "all measured curves" overstates. Exponents near 2 (Gaussian) are also what a uniform drift or ballistic displacement of the speckle gives. Counting statistics are not reported.

**Literature.** [48] (C-003) finds beta greater than 1 and about 1.5 at T below 100 K for Cr with 20 percent uncertainty in the times from counting statistics.

**Alternatives.** See D-01 (drift, vibration, heating).

**Standard practice.** Uncertainties from the fits and from counting statistics (P-3, P-32).

**Strongest reading.** The (3 2 -4) ISFs at 200 to 220 K are compressed with gamma of about 1.7 to 2.1, and most (1 2 0) components at 100 K have gamma above 1; the claim of "all" curves is broader than the evidence.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Fig. 4e-j; C-003
- **Would settle it:** refits with free baseline and contrast and stated parameter correlations, with counting-statistics uncertainties, and a static reference
- **Summary:** Compression is firm for four (3 2 -4) curves; for the (1 2 0) channels it depends on unfinished decays and on large-error exponents.

### D-09: gamma above 1 signals correlated collective dynamics (headline)

**Claim (verbatim).** "The observation of exponents γ > 1 indicates that the measured magnetic fluctuations cannot be described by independent, localized diffusive processes, but instead signify correlated collective dynamics [47, 49]." (p. 8)

**Internal evidence.** If the decay reflects intrinsic dynamics, gamma above 1 does exclude independent diffusion, which is the usual reading in XPCS. What the paper adds is "correlated collective dynamics", with no further evidence: the relaxation times and exponents are not tested for the wave-vector dependence expected for ballistic or stress-driven motion (tau proportional to 1/q), where the paper's own Q-regions would allow a test (the slow tau varies by a factor of 3 across Q1 to Q3, Fig. 4i). The alternative artefacts of D-01 give the same line shapes.

**Literature.** [47] (Chen et al.) and [49] (Kukreja et al.) are measurements in other systems (a spiral antiferromagnet, magnetite) interpreted this way; neither was opened (records match; [49] confirmed by metadata only, C-010). [48] (C-003) provides the same interpretation for Cr and calls beta of 1.5 a universal value for jammed soft matter.

**Alternatives.** Drift or vibration; beam-induced motion; a distribution of relaxation times with a hidden baseline.

**Standard practice.** Test the Q dependence of tau and the sign of gamma-minus-1 against the model; show a static reference (P-34, P-35).

**Strongest reading.** If the decorrelation is intrinsic, gamma above 1 is incompatible with independent diffusive fluctuations and suggestive of cooperative dynamics; that it is intrinsic and what the cooperation is are not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Sec. IV C 1 p. 8; paper: Fig. 4i, j; C-003
- **Would settle it:** the dependence of tau on |q| at several q and a static reference measurement under identical conditions
- **Summary:** gamma above 1 excludes independent diffusion if the data are intrinsic; the collective interpretation lacks controls and a q test.

### D-10: Critical slowing down near the transition (headline)

**Claim (verbatim).** "Above 200 K, τF increases systematically toward T3D ≈ 225 K, indicating a progressive slowing of magnetic fluctuations consistent with critical slowing down near the three-dimensional magnetic ordering transition." (p. 8)

**Internal evidence.** The evidence is four points of tau_F for (3 2 -4): about 220 s (200 K), 350 s (210 K), 400 s (215 K), 650 s (220 K), a threefold increase across 20 K. No fit to tau proportional to (T3D - T)^(-z nu), no exponent and no uncertainty are given; the data stop at 220 K, 5 K below T3D, and nothing is measured between 220 K and T_N of about 240 K or for the (1 2 0). Below 190 K the response is static (D-07), so tau is not a monotonic function that diverges at T3D but one that drops sharply between 190 and 200 K and then rises. As temperature approaches T3D the intensity falls steeply (Fig. 2a), which degrades the signal-to-noise ratio of the speckle correlation and may affect tau. The abstract's phrase "near the magnetic transition" applies to a transition at 240 K (T_N) in the paper's own terms.

**Literature.** None specific to critical dynamics of Sr2IrO4 was opened.

**Alternatives.** Temperature drift or signal-to-noise effects as intensity falls; a gradual rise of the relaxation time between 200 and 220 K not related to a divergence.

**Standard practice.** A critical dynamic exponent requires a divergence over a range of reduced temperature, with an independent T_c (P-11, P-22).

**Strongest reading.** For (3 2 -4), the relaxation time rises from about 2×10^2 s to about 6.5×10^2 s between 200 and 220 K as the sample approaches T3D, from a static response below 190 K; whether it diverges at T3D is not tested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Fig. 4h, i; paper: Sec. IV C 2 p. 8
- **Would settle it:** tau(T) at 2 K steps from 215 to 235 K with a power-law fit and fixed independent T_c, for the (3 2 -4) and (1 2 0)
- **Summary:** Four points show tau tripling from 200 to 220 K; no scaling or divergence is demonstrated.

### D-11: (3 2 -4) comparable to the 3D-like (1 2 0) channel

**Claim (verbatim).** "The characteristic relaxation times (τF ) and compressedexponential exponents (γ) extracted from the (3 2 4̄) reflection are comparable in magnitude to those associated with the predominantly 3D-like correlations of the (1 2 0) reflection ... suggesting that the observed relaxation dynamics may share some common underlying mechanism owing to the inter-layer coupling." (p. 8)

**Internal evidence.** (3 2 -4): tau about 220 to 650 s, gamma 1.7 to 2.1, at 200 to 220 K. (1 2 0) slow channels: tau about 900 to 3000 s, gamma 1.5 to 2.15, at 100 K (Fig. 4i, j). The exponents overlap; the times differ by a factor of 3 to 15, and at conditions where the (3 2 -4) is static (170 to 190 K) the 100 K (1 2 0) slow channel is dynamic. The comparison is across 100 K versus 200 to 220 K, so it does not test a common mechanism, which is anyway hedged ("may share").

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4i, j
- **Would settle it:** both reflections measured at the same temperatures
- **Summary:** The exponents overlap but the times differ by 3 to 15 times, at different temperatures; a common mechanism is not tested.

### D-12: Consistency with time-resolved RIXS

**Claim (verbatim).** "This interpretation is consistent with previous time-resolved resonant inelastic X-ray scattering (RIXS) studies on Sr2 IrO4 , which revealed faster recovery timescales for (2D) in-plane correlations than (3D) long-range magnetic order [50]." (p. 8)

**Internal evidence.** Cited only.

**Literature.** [50] (Dean et al., full text, C-004) reports that after photo-doping the "magnetism recovers its two-dimensional (2D) in-plane Néel correlations on a timescale of a few ps, while the three-dimensional (3D) long-range magnetic order restores over a far longer, fluence-dependent timescale of a few hundred ps". The ordering of fast 2D and slow 3D matches; the timescales (ps) are about 13 orders of magnitude shorter than those here (10 s to 1000 s), and the experiment is a non-equilibrium recovery after photo-excitation, not an equilibrium domain fluctuation. Both ratios are about 100 (few ps against few hundred ps; 10 s against 1000 s).

**Alternatives.** Not applicable.

**Standard practice.** A comparison across such different regimes shows only a qualitative ordering.

**Strongest reading.** The source reports that 2D in-plane correlations recover faster than 3D long-range order after photo-doping; the ordering is consistent with the paper's assignment, but the regime is different.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004
- **Would settle it:** state that the comparison is qualitative and between different regimes
- **Summary:** [50] shows 2D recovering before 3D in a ps photo-excited experiment; only the ordering transfers.

## Group D summary

- Verdicts: 4 Supported, 7 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate (D-03, D-04, D-06, D-07 Supported; D-02, D-05, D-08, D-09, D-10, D-11, D-12 Partially Supported; D-01 Unsupported)
- Claims that other groups depend on: D-01, D-05, D-08
- Registry changes made in this phase: none
