# Phase 3: Group F, Magnet backgrounds and significance

### F-01: Magnet background requirement

**Claim (verbatim).** "requires approximately S 1/2 δB/B ≲ 10−23 Hz−1/2 in the analysis band." (Sec. VI, pp. 12-13)

**Internal evidence.** Eq. (79) with a 1e-23 target. The projections in the paper are of order 1e-21, and the requirement assumes a unit coefficient from h to flux.

**Literature.** No source needed for the algebra.

**Alternatives.** A smaller transduction coefficient tightens the requirement by the same factor.

**Standard practice.** P-14.

**Strongest reading.** For unit coupling and a 1e-23 target, δB/B below about 1e-23 is needed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (79), p. 13
- **Would settle it:** State the target used by Sec. V and the coefficient.
- **Summary:** Target differs from the projections and depends on A-02.

### F-02: Vibration noise estimate

**Claim (verbatim).** "gives SδB/B ≃ 10−25 / Hz, below a representative optimal-orientation strain-noise target of 10−23 / Hz." (Sec. VI.A, p. 13)

**Internal evidence.** 1e-4 × 1e-12 × 1e-9 = 1e-25 (recomputed). g_B = 1e-4 m^-1 is a very uniform field over a 0.2 m pickup in a 0.1 m bore and is not justified. H_rel = 1e-12 is a design figure for another suspension [C-011]. The paper says the values are not established.

**Literature.** [C-011] states a design goal of at least -240 dB at 900 Hz, with room-temperature measurements of one stage.

**Alternatives.** With g_B = 1 m^-1 (speculation for an unshimmed solenoid) the result is 1e-21, comparable to the projected sensitivity. Internal modes are not included.

**Standard practice.** P-4.

**Strongest reading.** The arithmetic holds for the assumed inputs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. VI.A; C-011
- **Would settle it:** A field map and measured transfer functions.
- **Summary:** Result is only as good as an unsupported gradient value; limitation stated.

### F-03: Permanent magnet penalty

**Check.** 14/1.5 = 9.3. This is a ratio of fields and holds for whatever the transduction coefficient is, at fixed geometry.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Simple ratio.

### F-04: Larger volume and better readout would help

**Check.** In the ideal model both S_d and the matched SQUID floor scale as 1/(B^2 V) at fixed coupling ratios, and lower ε lowers the floor. The wording is conditional. Practical limits are not examined.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Follows from the scaling in Sec. III.

### F-05: Concept could complement interferometers

**Claim (verbatim).** "This compact, tunable detector concept could complement interferometric gravitational-wave searches and motivate investigations of high-frequency astrophysical sources." (Abstract)

**Internal evidence.** The only support is the projected sensitivity (E-04). No source rate or strain estimate is compared with it.

**Literature.** Not evaluated beyond E-04.

**Alternatives.** None.

**Standard practice.** P-12.

**Strongest reading.** A motivation to study such detectors. Sec. VII makes it "Subject to these developments", including validation of the flux response, so a caveat suffices.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-04
- **Basis:** paper: Abstract; Sec. VII
- **Would settle it:** A validated transfer function and a comparison with expected source strains.
- **Summary:** Depends on a projection that is not established.

## Group F summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: F-05 headline flag set to no: an outlook sentence on which neither title nor results depend
