# Group E: Microwave response

### E-01: Integer Shapiro steps

**Check.** The histogram of Fig. 4c has sharp lines at integer multiples of hf/2e up to at least ±2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Summary:** Integer lines in the voltage histogram.

### E-02: Half-integer steps

**Check.** Faint features at ±1/2 are visible near -20 to -17 dBm in the enlarged Fig. 4c. They are weak and no line cut is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Summary:** Faint half-integer features are present.

### E-03: Half-integer steps as transparency evidence

**Claim (verbatim).** "Their observation provides further evidence of the high transparency of the SNS interfaces." (p. 6)

**Internal evidence.** The junction sits in a SQUID loop with the SQPC and no test separates causes.

**Literature.** [75] attributes half-integer steps in an InAs nanowire junction to a skewed CPR [C-013].

**Alternatives.** Loop or environment dynamics and nonequilibrium effects can also give fractional steps; none is excluded.

**Standard practice.** Compare with the reference junction's own CPR or an RSJ simulation. (P-5)

**Strongest reading.** The half-integer features are compatible with a non-sinusoidal CPR.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; C-013
- **Would settle it:** A simulation of the driven circuit with and without harmonics.
- **Summary:** Other causes of fractional steps are not excluded.

### E-04: Photon-assisted MAR

**Claim (verbatim).** "Under microwave irradiation, the QPC exhibits photon-assisted multiple Andreev reflections at lower transparencies" (Abstract)

**Internal evidence.** At -570 mV the low-bias resistance features split into V-shaped fans whose arms move apart with drive amplitude (Fig. 4d,e; Fig. S10 at 3 GHz). Sidebands at discrete offsets of hf/(ne) are not marked or visibly resolved: at 2.25 GHz, hf/e = 9.3 µV, about 0.12 Δ*/e (taking device A's 76 µeV). Excitation amplitude and bias configuration for these panels are not stated.

**Literature.** [76] analyses microwave splitting of MAR with a modified Tien-Gordon equation [C-014].

**Alternatives.** A slow (classical) modulation of the bias by the drive averages dV/dI over a sinusoid and also splits each feature in two, linearly in drive amplitude. Nothing shown distinguishes it from photon assistance.

**Standard practice.** Show quantized sidebands or their scaling with f and n (P-16). (P-5, P-16)

**Strongest reading.** Microwaves split the MAR-like features in proportion to drive amplitude in the low-transparency regime.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d,e; C-014
- **Would settle it:** Line cuts showing sidebands spaced hf/(ne) at two frequencies.
- **Summary:** Splitting of MAR features is shown; photon quantization is not.

### E-05: MAR features leave the window

**Claim (verbatim).** "For gate configurations matching the first and second conductance plateau of the SQPC, these MAR features shift to bias voltages beyond the measured range and a power dependence at zero bias dominates (Fig. 4(f,g))." (p. 6)

**Internal evidence.** Fig. 4f,h span ±2 Δ*/e, which contains every MAR position 2Δ/ne at zero drive. The features are not resolved there; a shift beyond the range at low power does not follow.

**Literature.** None.

**Alternatives.** At high transparency the MAR structure is weak and merges into a broad zero-bias dip.

**Standard practice.** Show the structure or say it is not resolved. (P-5)

**Strongest reading.** At these gates the response is dominated by the zero-bias feature and MAR structure is not resolved.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4f,h
- **Would settle it:** Low-power line cuts at these gates.
- **Summary:** Features are unresolved rather than shown to leave the window.

### E-06: Shapiro replicas

**Claim (verbatim).** "For small bias voltages, Shapiro replicas are observed as modulations of the resistance occur as multiples of the applied frequency hf /2e (Fig. 4(h,i))." (p. 6; Abstract)

**Internal evidence.** Fig. 4g,i show resistance modulations spaced by one unit of hf/2e (4.65 µV at 2.25 GHz). The methods give a 5 µV AC excitation for voltage bias, comparable to this spacing, and do not say how these panels were measured. Fig. S10 (3 GHz) shows the pattern again.

**Literature.** None needed.

**Alternatives.** Standing features from the circuit would not scale with f; Fig. S10 repeats them at 3 GHz.

**Standard practice.** State the excitation used. (P-16, P-3)

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4g,i; Fig. S10
- **Summary:** Periodic modulation at hf/2e is visible.

### E-07: Skewness under drive

**Claim (verbatim).** "Above P = −20 dBm, the CPR becomes increasingly forward-skewed, while additional features emerge near ϕ = π at the highest applied power, P = −18 dBm." (p. 6, Fig. 5a)

**Internal evidence.** The top traces of Fig. 5a have an amplitude of about 1 nA with scatter of similar size; a deviation from the theory curve near the arrows is visible. Skewness is not quantified and increasing forward skew is hard to see.

**Literature.** None.

**Alternatives.** Noise and reference-junction response at high power.

**Standard practice.** Harmonic amplitudes against power with uncertainties. (P-2, P-8)

**Strongest reading.** The trace shape departs from the adiabatic curve at the highest powers.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a
- **Would settle it:** Second-harmonic amplitude and phase against power.
- **Summary:** Departure visible; skew trend not quantified.

### E-08: Opposite skew trends at two frequencies

**Claim (verbatim).** "Moreover, comparison of the two highest-power traces reveals opposite trends in the evolution of the CPR skewness at the two excitation frequencies." (p. 6, Fig. 5)

**Internal evidence.** At 11.5 GHz the data are visibly distorted relative to theory; the sign of the skew change at 2 GHz is not evident at this noise level. No number is given. Powers at the two frequencies refer to the generator and are not matched at the sample.

**Literature.** None.

**Alternatives.** Noise.

**Standard practice.** Quantify the skewness. (P-2)

**Strongest reading.** The distortions differ between the two frequencies.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 5a,b
- **Would settle it:** A skewness measure with uncertainty for each trace.
- **Summary:** No quantitative skewness to compare.

### E-09: Adiabatic model

**Claim (verbatim).** "This model reproduces the measured reduction in CPR amplitude but does not account for the observed evolution of the skewness or the emergence of additional features." (p. 6, Fig. 5)

**Internal evidence.** The fit curves follow the amplitude at 2 GHz. At 11.5 GHz the data at several powers differ from the curves in shape and peak position, and at the top trace in size. How α was set for each power is not stated; if fitted per trace, the amplitude agreement is partly built in.

**Literature.** Adiabatic treatment as cited [C-012] for context.

**Alternatives.** Not applicable.

**Standard practice.** State the α values and check α ∝ 10^(P/20). (P-6, P-3)

**Strongest reading.** With some α per trace the model follows the amplitude suppression at 2 GHz and misses shape features.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Would settle it:** α against power.
- **Summary:** How α was obtained is not stated.

### E-10: Non-equilibrium Andreev dynamics

**Claim (verbatim).** "The observed microwave-induced modifications of the CPR further highlight the rich non-equilibrium dynamics of Andreev bound states in these devices." (Conclusions, p. 7)

**Internal evidence.** The only evidence is that the adiabatic model with a sinusoidal phase drive does not fit. The text on p. 6 says this 'suggests' a role; the conclusion states it as found. The drive also acts on the reference junction, whose switching current falls with power (Fig. 4a), and no CPR control with the SQPC response separated is shown.

**Literature.** Non-equilibrium occupation explains microwave CPR changes in diffusive SNS junctions [C-011] [C-012].

**Alternatives.** Response of the reference junction, so that its phase is not fixed; heating; drive-dependent switching dynamics; noise at small amplitude. None is tested.

**Standard practice.** A reference-only control and a frequency dependence tied to an ABS energy. (P-4, P-5, P-10)

**Strongest reading.** The driven CPR deviates from the adiabatic prediction; non-equilibrium occupation is one candidate.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6, Fig. 4a, Fig. 5
- **Would settle it:** The same measurement with the SQPC pinched off or compensated, and resonance conditions against gate and frequency.
- **Summary:** Deviation is shown; its non-equilibrium origin is not established.

## Group E summary

- Verdicts: 3 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
