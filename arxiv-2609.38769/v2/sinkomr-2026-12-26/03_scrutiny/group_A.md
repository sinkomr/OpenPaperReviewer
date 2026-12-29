# Phase 3: Group A, Array, yield and analysis sample

### A-01: Resonance count and yield

**Claim (verbatim).** "we identify 776 individual resonances features, suggesting a fabrication yield of 759/864 KIDs (88%)." (Sec. III, p. 3)

**Internal evidence.** 759/864 = 87.8%, so the percentage follows. 776 features and 759 KIDs differ by 17 and the paper gives no rule (double counts, stray modes or something else).

**Literature.** Nothing cited. An earlier 864-pixel quadrant from this group reported 823 resonators, above 95% [C-006]; that is a different device, so it is context only.

**Alternatives.** Stray resonances or split dips could produce the extra 17; the paper does not say.

**Standard practice.** The rule from features to detectors should be stated (P-4, P-11). No VNA sweep is shown.

**Strongest reading.** 776 resonance features were found, implying at most 88-90% yield.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III; paper: Sec. VI
- **Would settle it:** State how the 17 extra features were assigned.
- **Summary:** The count is reported, but how 776 resonance features become 759 yielded KIDs is not explained.

### A-02: Resonance frequency span

**Check.** Plain measured values, consistent with the 500-1000 MHz design band of Sec. II A.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III
- **Summary:** Routine measured span, close to the 500-1000 MHz design band.

### A-03: Coupling quality factor

**Check.** 10^4.7 = 5.0e4, the design Qc of Sec. II A. The requirement is not given, and the meaning of the 0.2 dex (spread or error) is not said.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II A and III
- **Summary:** 10^4.7 = 5.0e4, the design value.

### A-04: 490 isolated resonators

**Check.** The cut and the number kept are given. 490/759 = 65% of yielded KIDs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III
- **Summary:** The selection rule and its outcome are stated.

### A-05: Representativeness of the sample

**Claim (verbatim).** "we characterize a statistically representative population of LEKIDs in a kilopixel array designed for use in TIM’s long wavelength module." (Sec. I, p. 2; also Sec. VI)

**Internal evidence.** 490 of 759 (65%) pass the 100 kHz isolation cut. Spatial and frequency coverage are stated but no map or histogram is shown. The paper itself calls the subset conservative (Sec. V) and lists near neighbours and degraded Q as dominant analysis failures.

**Literature.** A companion analysis on a TIM array reports that collided resonators can be calibrated and then follow a similar Sxx distribution [C-005]; that is a different dataset and analysis and is not used in this paper.

**Alternatives.** The kept detectors may be those that are easiest to drive and fit: collided or low-Q resonators would sit at higher noise or be unreadable. Nothing shown excludes this.

**Standard practice.** State coverage with a figure and the losses at each cut (P-7, P-11).

**Strongest reading.** The results describe the 490 frequency-isolated, analysable resonators of this array.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III; paper: Sec. V
- **Would settle it:** NEP at flight loading for all 759 tones, or for the excluded set, with the failure count at each step.
- **Summary:** 490 isolated resonators are a large sample, but the isolation cut removes about 35% and no comparison shows the removed ones behave alike.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
