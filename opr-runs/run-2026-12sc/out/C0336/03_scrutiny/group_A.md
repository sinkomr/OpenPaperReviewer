# Phase 3: Group A, Methods and model

### A-01: 2D-CV localizes defects deterministically

**Claim (verbatim).** "a deterministic, non-parametric computer-vision framework (2d-cv) that achieves two-dimensional spectral localization by exploiting the temporal persistence of coherent population suppression" (Abstract, p. 1; Sec. III B)

**Internal evidence.** Eqs. 8-14 and Table I define a filter, rectification, percentile threshold and column projection with no random or iterative step; Figs. 7 and 8 show the output for one qubit. The output is a list of frequencies obtained from the 2D map, which is how 'two-dimensional spectral localization' is read here.

**Literature.** Scale-space filtering is standard; [18], [19] were not opened.

**Alternatives.** Not applicable to a description of an algorithm. Whether its detections are real defects is judged under B-04.

**Standard practice.** Parameters are listed (P-14). No robustness scan is shown (see A-04).

**Strongest reading.** A deterministic, fit-free localization step that uses the whole time-frequency map.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III B; Figs. 7, 8
- **Summary:** The algorithm as described is deterministic and fit-free in its localization step.

### A-02: Rectification and scale invariance

**Claim (verbatim).** "are mapped identically to zero, establishing scale invariance against device-level gain shifts and baseline contrast variations" (Sec. III B 2, p. 4)

**Internal evidence.** D = max[B - Z, 0] with B a linear filter of Z. An additive offset cancels in B - Z. A gain factor multiplies D by the same factor, so D itself is not gain invariant. The binary mask D > P85(D) is, because the percentile scales with D. The invariance therefore comes from the percentile threshold (Eq. 10), not from setting positive residuals to zero.

**Literature.** No source needed.

**Alternatives.** Not applicable.

**Standard practice.** Recomputed algebraically (P-4).

**Strongest reading.** The thresholded mask and the column occupancy are invariant to a global gain and offset; D and the darkness score S are not gain invariant.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 9-11
- **Would settle it:** State which quantities are invariant.
- **Summary:** The mask is gain invariant because of the percentile; rectification alone is not.

### A-03: Global rather than per-column threshold

**Claim (verbatim).** "a per-column threshold would force an identical fraction of active pixels across every frequency slice, artificially generating false-positive detections in flat, defect-free baseline regions" (Sec. III B 3, p. 4)

**Internal evidence.** With a per-column P85 every column would have 15% of its pixels above threshold, so column occupancy would equal 0.15 everywhere and exceed rho_th = 0.14. The statement holds. The same arithmetic applies to the average over columns of the global threshold (A-04).

**Literature.** No source needed.

**Alternatives.** Not applicable.

**Standard practice.** Sound reasoning.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 10-12
- **Summary:** Follows directly from the definitions.

### A-04: Occupancy threshold marks significant suppression

**Claim (verbatim).** "the fraction of the measurement timeline during which a given frequency channel exhibits statistically significant population suppression" (Sec. III B 3, p. 4 (rho(f), used with rho_th = 0.14 in Sec. III B 4))

**Internal evidence.** No significance level is defined or tested. theta = P85(D) is taken over the whole map, so by construction 15% of all pixels exceed it (if D has no tie at theta) and the mean of rho(f) over columns is 0.15. The candidate threshold rho_th = 0.14 lies just below that mean: any column with slightly below average or higher occupancy is a candidate, with or without a defect. A map of pure noise would also have 15% of its pixels above theta. Fig. 7 (right panel) shows rho crossing 0.14 many times (43 regions on Transmon-13).

**Literature.** [C-001] uses a physical threshold (10% population loss at 100 ns, i.e. g/2pi >= 0.5 MHz) and checks other threshold values.

**Alternatives.** Candidates can come from noise, from slow readout-contrast structure narrower than the 10 px filter width (the bands in Fig. 8), or from the late-time region where D is large (Fig. 7, third panel). None is excluded by a null map or injected-defect test.

**Standard practice.** A null or injected-signal test and a threshold scan are needed (P-9, P-16). Appendix D is titled 'Analysis Parameters and Sensitivity' but reports no sensitivity result.

**Strongest reading.** rho(f) is the fraction of time pixels in a column that are among the darkest 15% of the map.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 10-12; Sec. III B; Table I
- **Would settle it:** Run the pipeline on synthetic maps with no defects and with injected defects, and scan theta and rho_th.
- **Summary:** No significance is defined; the threshold sits at the map-average occupancy.

### A-05: 1.5 sigma boundary as a significance test

**Claim (verbatim).** "A statistical significance boundary is defined as: Γbg 1 (fi ) = baselinei + 1.5 σi" (Sec. III A, p. 3, Eq. 6)

**Internal evidence.** The baseline is the rolling 15th percentile, about 1.04 sigma below the median for Gaussian noise. Adding 1.5 sigma puts the boundary only about 0.46 sigma above the median, so a channel with noise alone exceeds it with probability about 0.32 (1 - Phi(0.46)). A simulation of Eqs. 5-7 on 698 white-noise channels (400 trials, this review) flags 33% of channels, in about 150 contiguous runs. Real traces have correlated structure, so the run count does not transfer, but the threshold is far from a significance cut. Fig. 6 shows many flagged features of a few kHz or less near the baseline. The second cut, A >= sigma_local (Eq. 18), is also a one-sigma cut.

**Literature.** [C-004] fits Lorentzians to resolved resonances in 1/T1; it is not evidence for this threshold.

**Alternatives.** Fit scatter, readout drift across frequency and broad background curvature can all pass the cut; nothing in the paper excludes them.

**Standard practice.** A false-positive rate, or repeated scans of the same qubit, would be expected (P-9, P-20).

**Strongest reading.** The rule selects channels whose fitted rate exceeds a low-lying baseline by 1.5 robust sigma.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 5-7, 18; Fig. 6
- **Would settle it:** Measure the false-positive rate on repeated or synthetic defect-free traces and repeat the analysis with higher multipliers.
- **Summary:** For Gaussian noise about a third of channels pass the stated boundary.

### A-06: Fixed hyperparameters

**Claim (verbatim).** "all algorithmic hyperparameters and detection thresholds were fixed prior to multi-qubit processing and held strictly constant across all 52 transmon devices" (Appendix D, p. 11)

**Internal evidence.** Table I lists one value per parameter. That they were fixed before processing is a statement of procedure that nothing in the paper contradicts.

**Literature.** No source needed.

**Alternatives.** Not applicable.

**Standard practice.** Adequate as disclosure (P-19); it does not replace a robustness scan.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I
- **Summary:** One set of values is tabulated.

### A-07: Integrated loss strength and coupling

**Claim (verbatim).** "the weak-coupling limit of the open-system dynamics gives ITLS = π2 v⊥ 2 , proving that ITLS scales strictly with the square of the transverse coupling strength" (Sec. III D, p. 5; Eqs. A9-A15)

**Internal evidence.** Eq. A9 is Gamma = v^2 gamma2 / [2 (Delta^2 + gamma2^2)] with angular v, gamma2. Converting with v = 2 pi g, gamma2 = 2 pi gamma_f, Delta = 2 pi (f - f_TLS) gives Gamma = pi g^2 gamma_f / [(f - f_TLS)^2 + gamma_f^2]. Eq. A11 has g^2 gamma_f / 2 in the numerator: a factor 2 pi is lost. The integral over f is pi^2 g^2 = v^2/4, not (pi/2) g^2 (Eq. A15) or (pi/2) v^2 as printed. Proportionality to v^2 survives.

**Literature.** [C-004] gives 1/T1 = 2 g^2 Gamma / (Gamma^2 + delta^2) for angular g and delta; with g = v/2 this reproduces Eq. A9 and integrates over f to v^2/4.

**Alternatives.** Not applicable.

**Standard practice.** Recomputation (P-4).

**Strongest reading.** Within weak coupling, I is proportional to v^2; the prefactor in the paper is wrong.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. A9-A11; C-004
- **Would settle it:** Correct Eqs. A11, A13 and A15.
- **Summary:** A factor of 2 pi is lost in the unit conversion; the v^2 scaling is unaffected.

### A-08: Invariance to TLS linewidth

**Claim (verbatim).** "is fundamentally invariant to variations in intrinsic defect decoherence or dephasing linewidths" (Sec. III D, p. 5)

**Internal evidence.** Appendix A derives the result by adiabatic elimination in weak coupling and integrates the full Lorentzian. It does not cover g comparable to or larger than the linewidth, which is the regime of the coherent chevrons the paper describes, nor the effects of the threshold subtraction (Eq. 7), which removes part of each line by an amount that depends on its width and height.

**Literature.** [C-011] treats strong coupling separately and finds that dense weakly coupled fluctuators can mimic a single strong one.

**Alternatives.** A change in linewidth changes how much of a line lies above the threshold and whether a single exponential fits.

**Standard practice.** No check of the weak-coupling condition on the fitted tail (P-24).

**Strongest reading.** For an isolated weakly coupled TLS and a full Lorentzian, the integral does not depend on the linewidth.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III D; Appendix A; C-011
- **Would settle it:** Show g/gamma for the fitted resonances.
- **Summary:** Holds for the ideal weak-coupling line, not for the thresholded or strongly coupled data.

### A-09: 2D-CV removes fitting failures and biases

**Claim (verbatim).** "eliminating the convergence failures and parameter biases inherent in uncoupled 1D single-exponential fitting" (Sec. VI, p. 8)

**Internal evidence.** The sentence concerns isolating avoided crossings directly from the 2D map, and that step uses no fit (Sec. III, Sec. III B). It does not carry further: Sec. III B 4 extracts T1 at each 2D-CV frequency with the single exponential of Eq. 3, and Sec. III D, which says so openly, quantifies each 2D-CV candidate on 'the identical 1d-drf-derived' spectrum. Loss values and lifetimes reported for 2D-CV therefore inherit any failures and biases of the 1D fits. No failure or bias rate is reported for either method.

**Literature.** No source needed.

**Alternatives.** Not applicable.

**Standard practice.** A comparison on synthetic data with known truth would be needed (P-25).

**Strongest reading.** 2D-CV proposes candidate frequencies without fitting; quantification still uses the 1D fits.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III B 4; Sec. III D, p. 5
- **Would settle it:** Restrict the sentence to localization, or quantify loss from a 2D model of the swap map.
- **Summary:** True of localization only; 2D-CV losses and lifetimes come from 1D single-exponential fits.

### A-10: Open-source implementation

**Claim (verbatim).** "The open-source implementation of both pipelines, matching algorithms, and synthetic map generators is available in Ref. [32]" (Sec. III C, p. 5)

**Internal evidence.** A repository URL is given. It was not opened in this review (the run was limited from reading other GitHub repositories), so neither its existence nor its content is checked. No data-availability statement is given (P-1).

**Literature.** Not opened.

**Alternatives.** Not applicable.

**Standard practice.** Code link given; data not stated.

**Strongest reading.** A code link is stated.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. III C; Ref. [32]
- **Would settle it:** Inspect the repository and deposit the per-qubit maps and candidate lists.
- **Summary:** The repository was not inspected.

### A-11: Existing routines use 1D slices

**Claim (verbatim).** "Existing characterization routines typically reduce these rich two-dimensional measurement maps into isolated one-dimensional decay-rate slices Γ1 (ωq ), discarding the spatial coherence and temporal persistence" (Sec. I, pp. 1-2)

**Internal evidence.** Background motivation.

**Literature.** [C-012] maps T1 against frequency and time, consistent. [C-001] uses the population loss at one fixed delay (a 1D slice, not a decay rate). [C-005] performs swap spectroscopy and fits resonant interactions in the two-dimensional time-frequency plane, with Bayesian learning, so it is not an example of the reduction described.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Many routines reduce swap data to a 1D spectrum; [14] is not an instance.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; C-001; C-012
- **Would settle it:** Replace or qualify [14].
- **Summary:** One of the three cited works does not do what is described.

## Group A summary

- Verdicts: 3 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-07, A-08
- Registry changes made in this phase: none
