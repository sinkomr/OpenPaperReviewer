# Group A: Platform, material and instrument

### A-01: All-optical write and read

**Check.** Fig. 1B and §4.2 show an LED writing and a photodiode reading with no contacts to the film. Encoding, digitisation and readout training are electronic, so "all-optical" describes the interface to the material, not the whole computer.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: §4.2
- **Summary:** Sample is written and read only by light; electronics sit outside it.

### A-02: Band gap

**Check.** Fig. S1 shows the exciton peak and an edge extrapolation at 542 nm; 1239.84/542 = 2.29 eV, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S1
- **Summary:** Fig. S1 gives 542 nm, 2.29 eV.

### A-03: Instrument-response amplitude

**Claim (verbatim).** "the IRF amplitude stays below 0.5% in all cases" (Fig. S5 caption, p. 26)

**Internal evidence.** Fig. S5C, rendered at 600 dpi, shows the normalised mirror signal peaking at about 1.007 (±0.0005 reading) at full drive (#55) and about 1.008 for the noisy low-drive run. The excess is 0.007, above 0.005. The structure is smooth at full drive and decays over times up to ~1 s, so it is not noise.

**Literature.** None needed; the panel is the evidence.

**Alternatives.** LED thermal droop, amplifier settling or photodiode tails would all give such a history-dependent instrument term; the paper does not say which.

**Standard practice.** The mirror run is a good control (P-3) and is rare in this kind of paper. The number quoted from it should match it.

**Strongest reading.** The instrument term is about 0.7%, against a sample transient of roughly 30% (Fig. S5B), so the sample dominates the raw switch-on transient.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S5C
- **Would settle it:** Quote the measured peak overshoot and its decay times.
- **Summary:** The plotted mirror-run plateau overshoots by about 0.7%.

### A-04: Instrument interaction terms are 38 times weaker

**Check.** Fig. S5D scales the full-drive mirror map by ×38 to share the sample colour scale, which supports the ratio for quadratic ridge weights. The mirror run omits the spectral filters and uses different light levels, so it bounds instrument nonlinearity only approximately.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S5D
- **Summary:** Panel scale factor ×38 at full drive; mirror run lacks spectral filters.

### A-05: Reproducibility across samples and ageing

**Claim (verbatim).** "the overall transient behavior and main characteristic interactions stay consistent between different samples and aging states" (Fig. S4 caption, p. 25)

**Internal evidence.** Fig. S4 shows four 1 h runs (two spots of film B, film B after 3 days, film D after 3 days). Transients and map patterns look alike by eye; no similarity measure is given. The strongest map features sit near τ ≈ 10⁴ s, longer than the 3600 s record. The caption lists runs 99 and 100; the panels are labelled #99 and #101.

**Literature.** No outside source is needed.

**Alternatives.** A filter with τ far above the record length is nearly a ramp in time. Its products with other features can fit the slow decay in Fig. S4A, which every run has, and so look "consistent" without identifying a material timescale.

**Standard practice.** Two films is a small replication (P-2), and none of the benchmarks is repeated on a second film.

**Strongest reading.** Short-time transients and the gross map pattern are similar for two films and after 3 days in air.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S4
- **Would settle it:** Fit the maps with τ limited to well below the run length and report their correlation between runs; repeat one benchmark on a second film.
- **Summary:** Transients look alike for two films; the strongest map features lie at timescales longer than the run.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
