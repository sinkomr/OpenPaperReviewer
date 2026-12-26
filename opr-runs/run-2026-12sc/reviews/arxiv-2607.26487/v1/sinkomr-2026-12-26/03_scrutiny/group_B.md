# Phase 3: Group B, Spin-resolved observations at ν = 2

### B-01: Reproducible fluctuations

**Check.** No repeated sweep is shown here. The features persist across neighbouring bias values (Fig. 1f–h) and correlate at r ≈ 0.8 between adjacent gate points in the deposited data, far above what point noise would give. [11] reports patterns that change with vortex rearrangements [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f; C-001
- **Summary:** Fluctuations are continuous in bias and gate; repeat sweeps are cited, not shown.

### B-02: Unpolarized signal

**Check.** Deposited trace of Fig. 1c: 59% of points negative, mean −52 Ω, standard deviation 298 Ω [C-010]. The plotted traces are 3-point moving averages (Figure1allplot.m), which the paper does not say.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c; C-010
- **Summary:** The plotted trace is 59% negative with mean −50 Ω against a 300 Ω spread.

### B-03: Spin flips seen

**Claim (verbatim).** "the negative regions in (d) and positive regions in (e) are clearly visible, indicating that the h↑ and e↓ are also present. This observation directly proves the existence of spin-flip processes." (Fig. 1 caption; p. 3)

**Internal evidence.** In the deposited data for Fig. 1d,e, 18% of spin-up and 20% of spin-down points have the minority sign, with excursions of about −450 Ω [C-010]. Over the Fig. 2 window the fractions are 27% and 22%.

**Literature.** Spin–orbit coupling in the superconductor as the source of spin flips is the standard expectation [C-003], [C-004].

**Alternatives.** Filter leakage (not bounded, A-02) would contribute to minority signals at ν = 2. It cannot easily explain the holes at ν = 1, where only the spin-up channel exits (Fig. 4a, S3b), and the weak correlation between channels disfavours a large admixture. A noise explanation is excluded by the smooth structure in bias and gate and by the much larger amplitudes than the smallest measured spread.

**Standard practice.** A direct purity measurement would turn "proves" from an inference into a demonstration (P-4); the ν = 1 data serve as a partial control (P-3). (P-3, P-4)

**Strongest reading.** Spin-flip processes occur at this interface.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1d,e, 2, S3b; C-010
- **Summary:** Minority-sign signals are large and frequent, and also occur at ν = 1.

### B-04: Bias range

**Check.** Visible in Fig. 1f–h.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1f-h
- **Summary:** The maps show the same character across ±5 nA.

### B-05: Same-spin holes

**Claim (verbatim).** "We find robust evidence of spin-flips accompanying the Andreev processes: electrons can be reflected from the superconductor as holes in the same spin channel." (Abstract)

**Internal evidence.** The spin-up Peh is negative in 23–35% of points at ν = 2 and 22–43% at ν = 1 across the five field ranges of the deposited data [C-010].

**Literature.** Negative non-local resistance between spin-polarized edges has been reported in NbN/graphene [C-003].

**Alternatives.** Filter leakage is not the source at ν = 1. Offsets are not: both signs occur within single traces.

**Standard practice.** Purity of the filter is the main open item (A-02). (P-3, P-4)

**Strongest reading.** Same-spin holes are emitted downstream.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2e, 4b, S3; C-010
- **Summary:** Negative same-spin Peh appears across fields and at ν = 2 and ν = 1.

### B-06: Mirror symmetry

**Check.** The shapes are similar. In the deposited data the standard deviation of the spin-down Peh and the magnitude of its mean are 1.20 times the spin-up values (std ratio 95% interval 1.01–1.40, resampling field rows); the mean |Peh| is 1.09 times [C-010]. "Similar within about 20%" is what holds.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e; C-010
- **Would settle it:** The two widths with uncertainties.
- **Summary:** The spin-down distribution is about 20% wider than the mirrored spin-up one.

### B-07: Earlier histograms

**Check.** [11] shows a histogram "clearly peaked around zero" fitted by a symmetric triangle [C-001]. It calls the shape "roughly triangular" (linear scale, 1 µm interface, 1.4–1.5 T, 40 mK); the present paper reports exponential spin-resolved tails and does not mention the difference (see C-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** [11] reports spin-unresolved histograms peaked at zero and fits them with a symmetric shape.

## Group B summary

- Verdicts: 6 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other claims depend on: B-03
- Registry changes made in this phase: none
