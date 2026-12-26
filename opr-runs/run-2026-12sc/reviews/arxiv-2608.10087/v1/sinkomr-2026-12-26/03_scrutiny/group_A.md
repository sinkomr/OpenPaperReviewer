# Group A: Measurement method

### A-01: Qubit frequency insensitive to the gate field

**Check.** Charge insensitivity is the defining design property of the transmon. The statement is taken as established background; reference [33] was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. Fast defect environment mapping
- **Summary:** Standard transmon charge insensitivity; other resonances coincide between sweep directions, so no global qubit shift is visible.

### A-02: Millisecond time resolution

**Check.** The sweep period read from Fig. 1b (about 4.8 s) divided by 4096 bins gives about 1.2 ms per bin (about 18 µs per repetition). Reference [11], read as arXiv:2506.09576v2, reports estimates "within a few milliseconds" [C-009].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 2; C-009
- **Summary:** A 4.8 s sweep in 4096 bins gives 1.2 ms per point; the cited tracker reports estimates within a few milliseconds.

### A-03: 64-shot averages resolve strong defects

**Check.** About half of the 64 repetitions are kept after post-selection, so one bin has a binomial scatter near 0.09 against dips of 0.1 to 0.2. That is enough to follow a strong defect by eye across adjacent bins, as Figs. 3 and 4 show, but not to classify single sweeps without a stated rule (see C-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1b, 2f, 3
- **Summary:** The strong resonances are visible as continuous traces in the unaveraged maps.

### A-04: Background step does not affect the comparison

**Check.** Both directions are recorded in every cycle, so a slow background step is common to them. The waveform of Fig. 1a (about 1.6 s ramps over about 16 V) and the features near 38 h indicate that Fig. 1b,c show the 10 V/s set (Fig. 2, Te above 80 h), not the 50 V/s set; the paper does not say which.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1b, 2
- **Summary:** Up and down ramps alternate within each cycle, so a slow background change is common to both.

## Group A summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03
- Registry changes made in this phase: none
