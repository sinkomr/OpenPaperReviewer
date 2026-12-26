# Scrutiny: group F, Quantum beats

### F-01: Zero-field quantum beats

**Claim (verbatim).** "Occasionally, we observe quantum beats, without external magnetic fields." (p. 6, Fig. 4; Sec. IV)

**Internal evidence.** Fig. 4a raw data scatter by of order 10 % at late times; the residual ripples in Fig. 4b after about 4 ns are smaller. Fig. 4b starts with a large onset excursion that enters the FFT. In Fig. 4c the 0.63 GHz bar is tallest but bars near 0.5 and 0.35 GHz reach about 0.7 and 0.57 of it. Fig. 4b appears to be a smoothed curve, although the caption says raw data were subtracted; the smoothing is not described.

**Literature.** Wolf et al. see no beats without a field and about 5 % beats above 0.1 T, 0.6 GHz when the field lies along the stacking axis [C-005]. Curran et al. predict, for hopping times of about 100-200 ps, no zero-field beats or decay within 1 ns [C-006].

**Alternatives.** Smoothed counting noise, imperfect monoexponential subtraction, instrument ringing, or after-pulses; none excluded. Stray magnetic fields are not discussed.

**Standard practice.** P-23, P-19.

**Strongest reading.** One decay shows ripples of period about 1.6 ns whose significance is not established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-005; C-006
- **Would settle it:** Repeated traces with counting-noise band, spectra of residuals from unsmoothed data including a control spot without beats, and field on/off.
- **Summary:** One occasional trace with no noise level, control or repeat; the FFT peak is one of several low-frequency bars, and prior work found no zero-field beats.

### F-02: Predicted beat frequencies

**Claim (verbatim).** "Predicted fundamental beating frequencies for rubrene are 0.48 GHz without Zeeman splitting and 0.6 GHz with external magnetic field [41, 42]." (p. 6)

**Literature.** [C-006] lists 0.48, 3.09 and 3.57 GHz for slow hopping and 0.16, 1.15, 1.31, 2.29 and 2.45 GHz for fast hopping at zero field, and about 0.6 GHz at high field. [C-007] confirms field-dependent beats.

**Alternatives.** None.

**Standard practice.** P-14.

**Strongest reading.** 0.6 GHz at high field along the stacking axis.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-006; C-007
- **Would settle it:** Quote the full zero-field set and its hopping-time condition.
- **Summary:** 0.48 GHz is one of three zero-field frequencies in the slow-hopping limit, not a fundamental value; other limits give others. The 0.6 GHz figure is supported.

### F-03: Support from simulations

**Claim (verbatim).** "This is compatible with Monte-Carlo simulations [42]." (p. 6)

**Internal evidence.** The observation is 0.63 GHz visible to about 12 ns.

**Literature.** [C-006]: persistent zero-field beats for picosecond hopping are at 0.16-2.45 GHz (five frequencies); for 10 ns dwell times at 0.48, 3.09, 3.57 GHz; for 100-200 ps, none or decay within 1 ns. Its authors' experiments estimate about 300 ps [C-007].

**Alternatives.** Hopping in this sample could differ; the paper does not argue this.

**Standard practice.** P-13.

**Strongest reading.** As the paper's p. 6 introduction of [42] puts it, beats can in principle occur without a field in some hopping regimes. That narrower statement holds; agreement with the observed frequency and lifetime is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-006
- **Would settle it:** Simulate the measured geometry and show 0.63 GHz beats lasting about 10 ns at zero field with a realistic hopping time.
- **Summary:** The cited simulations allow zero-field beats only in limits with other frequencies, and predict none or sub-ns decay near the estimated hopping times.

### F-04: Diffusion preserving coherence

**Claim (verbatim).** "Quantum beating in areas nearby but outside laser excitation is observable, suggesting diffusion is key to preserve decent coherence." (Sec. IV; abstract)

**Internal evidence.** Fig. 4 shows one trace; the offset is not stated and no directly excited trace is shown.

**Literature.** [C-006] describes hopping as a source of decoherence, with recovery only for very fast hopping.

**Alternatives.** Lower density away from the spot, or chance ripples; vibrational heating is asserted without estimate.

**Standard practice.** P-6.

**Strongest reading.** The paper reports seeing ripples off-spot more often; this is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** F-01
- **Basis:** paper: Fig. 4, p. 6; C-006
- **Would settle it:** On-spot and off-spot residuals from the same crystal, with offset distance and counting statistics, at several offsets.
- **Summary:** No on-spot comparison or offset dependence is shown, and the cited theory says hopping between inequivalent sites destroys coherence in much of parameter space.

## Group F summary

- Verdicts: 0 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
