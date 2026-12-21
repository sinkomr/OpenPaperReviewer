# Group D: XPCS dynamics

The XPCS results. Fig. 4 and SM Figs. 6-11 were re-read; lag-window values are my estimates from the figure axes (about 10 % uncertainty) and are stated as such.

### D-01: Two distinct timescales in the (1 2 0) XPCS at 100 K

**Claim (verbatim).** "At 100 K and across the Q-regions, the dynamics exhibit two distinct characteristic timescales for the (1 2 0) peak, indicating the coexistence of more than one dynamical processes." (Sec. IV.C, p. 6; Fig. 4(e-g,i); SM Figs. 6-8)

**Internal evidence.** Each ISF is fitted with five parameters (a, two times, two exponents). A plateau between about 30 s and 300 s is clear in Fig. 4(f,g); in Fig. 4(e) the fast step has amplitude 0.2 against scatter of 0.05-0.1. The fitted slow times (3000, 1500, 1000 s for Q1-Q3, Fig. 4(i)) are comparable to or longer than the 30 min (1800 s) series, and in Fig. 4(e) the ISF is still about 0.5 at the last lag, so the slow time is an extrapolation. SM Fig. 7 gives g2(1)-1 of 0.3-1.2 % with scatter of 0.04-0.1 %. Text search of the paper and SM finds no static-reference reflection, drift test, flux or attenuation setting, beam-heating test, or two-time (aging) analysis. No comparison with a single stretched exponential is shown.

**Literature.** C-005 (full text) fits a double exponential with a shared exponent near 1.5 at low temperature and shows a static Bragg speckle stable over 5 h as control; the present paper shows no equivalent control. The abstract of C-019 stresses two-time correlation analysis for non-equilibrium dynamics, which is not done here.

**Alternatives.** Slow drift of the sample or beam (the same order as the 1 h equilibration), a source or detector noise term near 10 s, and sample inhomogeneity. Nothing shown excludes them.

**Standard practice.** A static reference taken under the same conditions, model comparison, uncertainties, and a check for ageing (P-6, P-7, P-8, P-3).

**Strongest reading.** At 100 K the ISFs show a fast decay (about 10 s) and a slower one of order 10^3 s extrapolated beyond the window; whether both are magnetic is not separated from instrumental drift.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(e-g,i); paper: SM Fig. 7; paper: Sec. II; C-005; C-019
- **Would settle it:** The same 30 min series on a static reference (a charge or non-resonant Bragg peak) and two-time correlation maps of the (1 2 0) data.

### D-02: Compressed exponents of 1.3 to 2.4 at 100 K

**Check.** Fig. 4(j) at 100 K gives fast Q1 about 2.45 (error bar to about 3.1), fast Q2 and Q3 about 1.3-1.35, slow Q1 about 1.5, Q2 about 1.65 and Q3 about 2.15, so the stated range is a fair report of the fitted values. Their precision and dependence on the baseline are treated in D-04.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-03: Slow channel is 3D, fast channel is 2D XY-like critical

**Claim (verbatim).** "A slow relaxation channel (∼ 103 s) predominantly associated with 3D magnetic correlations, whereas a faster channel (∼ 101 s) is likely associated with correlations exhibiting 2D XY -like critical behavior." (Sec. I, p. 2; Sec. IV.C.1, pp. 7-8; Fig. 4(c-g))

**Internal evidence.** Fig. 4(e-g): the fast amplitude is about 0.2, 0.5 and 0.6 for Q1-Q3 while the slow amplitude falls from 0.8 to 0.37, in the direction expected if the 2D share of scattering rises with Q. The shares of 2D and 3D intensity in each ROI (Fig. 4(c,d)) are not quantified, so the correspondence is qualitative. Sec. IV.C.1 states that assigning the channels to magnetic dimensionality 'remains highly suggestive rather than definitive', since the times are 'convoluted by the magnetostructural coupling'. The fast channel is measured only at 100 K, 125 K below TN, so a '2D XY-like critical' character is not tested.

**Literature.** C-004 (full text) reports faster recovery of in-plane (2D) than 3D order after photo-doping, in picoseconds to hundreds of picoseconds, which is non-equilibrium and about 12 orders of magnitude faster; it supports only the direction. The abstract of C-027 reports relaxation times varying inversely with q in a gel, so a q dependence within one process would also be expected.

**Alternatives.** One relaxation process with q dependence over the three neighbouring ROIs; spatially distinct regions (surface and bulk, or domain walls) with different dynamics; drift (claim D-01).

**Standard practice.** Quantitative weights of the static 2D and 3D intensity in each ROI against the amplitudes, and the temperature dependence of each channel (P-8, P-12).

**Strongest reading.** At 100 K a fast (about 10 s) and a slow (about 10^3 s) channel have weights that move with ROI position as expected if the fast one is richer in 2D-like scattering. The 'critical' character of the fast channel is not tested.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c-g,i); paper: Sec. IV.C.1; C-004; C-027
- **Would settle it:** Fit the ROI amplitudes against the measured 2D and 3D static weights and follow both channels from 100 K to the transition.

### D-04: Exponent gamma > 1 in all cases

**Claim (verbatim).** "The value of the exponent (γ) was found to be > 1 for all the cases, indicating a compressed exponential function." (Sec. IV.C, p. 7; Fig. 4(j))

**Internal evidence.** The ten central values in Fig. 4(j) are all above 1.28. The main text says that where no plateau is reached 'g_inf is taken to be unity'. In SM Fig. 9 the fitted g2(infinity) is 1.0847, 1.0728, 1.0039 and 1.0021 at 200-220 K against contrasts of 0.0089, 0.0118, 0.0026 and 0.0054: the offset above unity is about 9.5 and 6.2 times the contrast at 200 and 210 K (recomputed in Phase 7). Fig. 4(h) shows every ISF reaching zero just before the last lag, so the zero level is set within a truncated window. The (3 2 -4) series at 170-190 K is 'nearly static' and not fitted. SM Fig. 11 calls the model a 'stretched exponential' (alpha, beta, tau_c). No test of gamma against baseline or window choice is given.

**Literature.** C-006 (full text) states that when tau is not small compared with the relevant time 'an effective exponent somewhat larger than 3/2 can be observed', so values above 1.5 are not unexpected in that model; C-005 reports 1.5.

**Alternatives.** A wrong baseline or a truncated window raises an apparent exponent; a double-exponential model can also trade amplitude against exponent.

**Standard practice.** Fits with the baseline free and fixed, alternative windows, and parameter uncertainties (P-3, P-11, P-22).

**Strongest reading.** The fitted central values of gamma at 100 K and at 200-220 K are all above 1.2 under the chosen baseline convention; the significance of the excess over 1 for each channel is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(h,j); paper: SM Fig. 9; paper: Sec. IV.C; C-005; C-006
- **Would settle it:** Refit with free and fixed baselines and several maximum lags and report gamma with its covariance with the baseline.

### D-05: Critical slowing down of the (3 2 -4) dynamics towards T3D

**Claim (verbatim).** "Above 200 K, τF increases systematically toward T3D ≈ 225 K, indicating a progressive slowing of magnetic fluctuations consistent with critical slowing down near the three-dimensional magnetic ordering transition." (Sec. IV.C.2, p. 8; Fig. 4(h,i))

**Internal evidence.** Fig. 4(i) gives about 217, 361, 400 and 658 s, rising by a factor of 3 over 20 K; there is no fit of a divergence (tau ~ (T3D - T)^(-z nu)) and no uncertainties beyond small symbols. At 170-190 K the ISF is 'nearly static' with times above 10^3 s, so tau is not monotonic in temperature below T3D. From the axes of Fig. 4(h) I estimate the largest plotted lag at about 0.48, 0.80, 0.92 and 1.45 x 10^3 s at 200-220 K (about 10 % uncertainty), so tau/(maximum lag) is about 0.43 to 0.45 at all four temperatures: the fitted time is a near-constant fraction of the plotted window, which a window chosen from the decay would produce, although the curves themselves do shift to longer lags with temperature (re-measured in Phase 7; a figure-based estimate, not a finding). The paper says intensity falls substantially above 200 K, reducing the reliability of fits; the last point is 5-7 K below T3D, which is itself given as 225 and 227 K.

**Literature.** Not applicable beyond the definition: C-005 shows a static control and discusses non-critical aging of the speckle; no cited source reports critical slowing in a Bragg-speckle XPCS of this type.

**Alternatives.** A window that lengthens as the decay slows, drift, or ageing; and the fact that speckle decorrelation of domain walls need not be the critical order-parameter relaxation.

**Standard practice.** A divergence fit with the transition temperature fixed from the static data, a constant window for all temperatures, and temperature points on both sides of T3D (P-9, P-11, P-23).

**Strongest reading.** Between 200 and 220 K the fitted relaxation time of the (3 2 -4) speckle increases about threefold on warming; the critical-slowing-down interpretation is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(h,i); paper: Sec. IV.C.2; paper: Table I; C-005
- **Would settle it:** Fit tau(T) with a fixed window and report it with its uncertainty from 200 K through T3D and above.

### D-06: (3 2 -4) and (1 2 0) dynamics are comparable

**Claim (verbatim).** "The characteristic relaxation times (τF ) and compressed-exponential exponents (γ) extracted from the (3 2 4̄) reflection are comparable in magnitude to those associated with the predominantly 3D-like correlations of the (1 2 0) reflection" (Sec. IV.C.2, p. 8; Fig. 4(i,j))

**Internal evidence.** (3 2 -4): tau 217-658 s and gamma 1.72-2.09 at 200-220 K. (1 2 0) slow channel: tau 1000-3000 s and gamma 1.5-2.15 at 100 K. No (1 2 0) time is reported above 100 K in Fig. 4(i,j); the 200 K (1 2 0) ISFs in SM Fig. 6(c-e) scatter widely (up to 0.2-1.2 in Q3) and the 205 K g2 curves in SM Fig. 6(h-j) are flat to within about 0.005. The (3 2 -4) series at 170-190 K, with times above 10^3 s, is closer to the 100 K values.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Same-temperature, same-window comparison (P-16).

**Strongest reading.** The compressed exponents of the two reflections occupy overlapping ranges; times differ by a factor 1.5 to 14 and are taken at different temperatures.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(i,j); paper: SM Fig. 6
- **Would settle it:** Measure both reflections at the same temperatures with one analysis window.

### D-07: gamma > 1 signifies collective, jamming relaxation

**Claim (verbatim).** "A compressed exponential shape (γ > 1) represents collective relaxation or pinning-induced jamming behavior, where local magnetic stress fields or domain boundary constraints yield long-range spatial inhomogeneities [49, 51]." (Sec. IV.C.1, p. 8)

**Internal evidence.** The paper tests no property that distinguishes collective stress relaxation from other causes of gamma > 1: no Q dependence of tau of each channel (a ballistic signature is tau proportional to 1/q), no two-time correlation, no age dependence.

**Literature.** The abstract of C-013 (spiral antiferromagnet) reports gamma = 1.5 from stress release in a jammed domain-wall network; C-027 (gel) reports gamma about 1.5 and tau ~ 1/q; C-006 (full text) derives 3/2 for random force dipoles in an elastic medium. The abstract of C-014 (magnetite orbital domains) does not mention gamma. Those systems carry the signature with q or age tests; none is asserted to generalise to any gamma > 1.

**Alternatives.** Baseline and window effects (claim D-04), drift, and heterogeneous dynamics mixed by the double-exponential model.

**Standard practice.** Q dependence of tau and a two-time analysis, as in the cited work (P-8, P-12).

**Strongest reading.** Gamma above 1 is compatible with collective, stress-driven relaxation of the kind reported in jammed systems; it does not by itself show it.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-013; C-014; C-006; C-027; paper: Fig. 4
- **Would settle it:** Wave-vector dependence of each channel, and two-time maps at fixed temperature.

### D-08: Average exponent is about 1.8

**Check.** Recomputed from the ten central values in Fig. 4(j) (2.45, 1.30, 1.35, 1.5, 1.65, 2.15, 1.95, 1.97, 1.72, 2.09): the sum is 18.13 and the mean 1.81, matching about 1.8. The mean mixes channels, temperatures and uncertainties from 0.05 to 0.65 and has no direct physical meaning.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-09: 2D recovers faster than 3D, as in tr-RIXS

**Claim (verbatim).** "This interpretation is consistent with previous time-resolved resonant inelastic X-ray scattering (RIXS) studies on Sr2 IrO4 , which revealed faster recovery timescales for (2D) in-plane correlations than (3D) long-range magnetic order [50]." (Sec. IV.C.1, p. 8)

**Internal evidence.** The paper's own timescales (about 10 s and 10^3 s) differ from the cited ones by about 12 orders of magnitude.

**Literature.** C-004 (full text): 'The magnetism recovers its two-dimensional (2D) in-plane Neel correlations on a timescale of a few ps, while the three-dimensional (3D) long-range magnetic order restores over a far longer, fluence-dependent timescale of a few hundred ps'. The ratio is about 100 in both studies, which is a coincidence unless a mechanism links them.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Both studies find faster in-plane than 3D dynamics; the regimes and scales are unrelated.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004
- **Would settle it:** State the difference between non-equilibrium recovery and equilibrium fluctuations.

## Group D summary

- Verdicts: 2 Supported, 7 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03, D-05, D-07, D-09
- Registry changes made in this phase: none
