# Group C: Flux-qubit method and validation

### C-01: Sensitive frequency span

**Check.** Fig. 2a (calculated) shows the first excited branch falling from about 16 GHz to a few GHz before persistent current forms; the caption says about 13 GHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** The calculated spectrum shows a span above 10 GHz.

### C-02: 10 GHz in one T1 time

**Claim (verbatim).** "Each flux qubit characterization samples more than 10 GHz of frequency space in the time it typically takes to perform a single T1 measurement" (Sec. I, p.1)

**Internal evidence.** No acquisition times, shot numbers or per-qubit durations are given for either method. The span is calculated (Fig. 2a). Ramp times up to 3 µs (Fig. 2b) make a τD curve plausibly as quick as a T1 curve.

**Literature.** None cited.

**Alternatives.** Spectrum measurement and f0 calibration per qubit add time.

**Standard practice.** P-14: a speed claim needs times.

**Strongest reading.** A single τD curve integrates over more than 10 GHz; its duration is probably comparable to a T1 measurement.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Secs. I, III
- **Would settle it:** Wall-clock time per qubit for both methods.
- **Summary:** The speed comparison is plausible but no times are given.

### C-03: Exponential decay

**Check.** Fig. 2b shows one trace following an exponential with τD = 0.5 µs, falling from about 0.83 to a floor near 0.07. It is one representative trace and its selection is not described.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Summary:** The example trace is well fitted.

### C-04: Meaning of ΔΦ in Eq. 4

**Claim (verbatim).** "where the energy velocity is replaced with the numerical calculation as a function of flux, and ∆Φ is the flux window over which the qubit interacts with the TLS" (Sec. IV, Eq. 4, p.3)

**Internal evidence.** From Eq. 3, with a linear ramp of total flux span ΔΦ in time t, v = (df/dΦ)ΔΦ/t, so ΔΦ is the whole ramp span that t covers. The text calls it the window over which the qubit interacts with the TLS. The two differ if interaction stops near 0.7Φ0 of a ramp to Φ0, or if the start bias is moved (Fig. 3). Ramp linearity is not stated.

**Literature.** [16] concerns dissipative Landau-Zener tunnelling [C-014].

**Alternatives.** A nonstandard definition of anneal time would reconcile the two.

**Standard practice.** P-27.

**Strongest reading.** Eq. 4 holds if ΔΦ is the flux span covered in the anneal time.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Sec. IV, Eq. 4
- **Would settle it:** Define ΔΦ and the ramp waveform.
- **Summary:** The stated definition does not follow from Eq. 3.

### C-05: Step in τD

**Check.** The Fig. 3 inset shows τD rising from about 157 to 222 ns across the bias at which the anneal starts below one TLS, with flat plateaus on both sides.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3 inset
- **Summary:** The step is visible.

### C-06: Single-TLS validation

**Claim (verbatim).** "The comparison is shown in Fig. 3, and supports our model for the effect of strongly coupled TLS on τD ." (Sec. IV, p.4)

**Internal evidence.** Four points in Fig. 3 lie near the diagonal: about (0.86, 1.18), (1.86, 1.89), (4.05, 3.4 ± 1.2), (5.27, 5.0) µs⁻¹. The circled point matches the inset: 1/0.157 − 1/0.222 = 1.87 µs⁻¹. The inputs are measured independently, so this is a real test. The lowest point differs by about twice its error bar. How the four TLS were chosen is not said.

**Literature.** Step behaviour under start-frequency change follows [13] (abstract only) [C-010].

**Alternatives.** A common scale error would not produce agreement over a factor of six in ΔΓD.

**Standard practice.** P-19: four TLS; P-22: scatter is compatible with the errors except marginally for one point.

**Strongest reading.** For four individual strong TLS, the Landau-Zener rate predicts the change in ΓD to within tens of percent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Summary:** An independent-input test agrees for four defects.

### C-07: Novel technique for splits and wafer variation

**Claim (verbatim).** "We use this novel technique to identify the result of fabrication splits and determine wafer-to-wafer variations." (Sec. I, p.1)

**Internal evidence.** Figs. 5 and 6 compare splits; wafer-to-wafer results are shown only for the four BLP wafers in Fig. 5.

**Literature.** Sweeping a qubit to detect TLS by Landau-Zener leakage was published for phase qubits [13] (abstract) [C-010], which the paper cites only for the step in ΓD. The ensemble metric over a large span is not described in that abstract.

**Alternatives.** Not applicable.

**Standard practice.** P-14: state what is new relative to [13].

**Strongest reading.** An ensemble version of Landau-Zener TLS sensing, applied to fabrication splits, with BLP wafer spread shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-010; paper: Sec. I
- **Would settle it:** State the relation to [13].
- **Summary:** Prior Landau-Zener TLS detection exists; the ensemble use is the addition.

### C-08: Works with any sweepable qubit

**Claim (verbatim).** "this approach works with any qubit variety that can undergo fast flux sweeps" (Sec. III, p.3)

**Internal evidence.** No other qubit type is measured; the transmon example is hypothetical.

**Literature.** None cited.

**Alternatives.** A transmon has higher residual loss sensitivity and flux-noise behaviour during fast large sweeps; initial-state preparation differs.

**Standard practice.** P-12.

**Strongest reading.** The principle applies to tunable qubits; practical performance elsewhere is untested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III
- **Would settle it:** A τD measurement on a tunable transmon.
- **Summary:** Asserted without a demonstration.

### C-09: Preparation sweep

**Check.** The preparation ramp is 10 ns against anneals of hundreds of ns, so loss there is small for typical devices and affects amplitude rather than τD; for the shortest τD (about 25 ns) it would be sizeable (1 − e^(−10/25) = 33%).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: App. C
- **Summary:** Holds for typical τD; affects contrast only.

## Group C summary

- Verdicts: 5 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
