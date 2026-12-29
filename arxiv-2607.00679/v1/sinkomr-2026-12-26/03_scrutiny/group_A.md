# Group A: Stress scale, sample and homogeneity

### A-01: Stress scale

**Claim (verbatim).** "the displacement-to-stress conversion was applied by bringing the rate of change of Tc over the stress range −0.92 < σzz < −0.20 GPa into agreement with the value reported in Ref. [16]." (Appendix, Strain-stress conversion, p. 8)

**Internal evidence.** The procedure is stated. Fig. 6d agreement over -0.92 to -0.20 GPa is by construction, so only the shape outside that window is a test; it is consistent there. Table I and the -3.7 GPa estimate carry no stress-scale uncertainty.

**Literature.** Ref. [16] gives dTc/dsigma = 76±5 mK/GPa (6%), from 5% force calibration and 3% area [C-001].

**Alternatives.** A different effective length or glue compliance is absorbed by the matching; a different dTc/dsigma for this crystal (lower onset Tc, pickup of unstrained ends) is not excluded.

**Standard practice.** A force sensor, or the reference uncertainty propagated (P-14, P-17).

**Strongest reading.** Stresses are known on the Ref. [16] scale to no better than about 6%, plus matching error.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8, Table I; C-001
- **Would settle it:** State the matched-slope uncertainty and add it to Table I and sigma_crit.
- **Summary:** Conversion is described and reasonable, but its uncertainty is not carried into any stress-dependent number.

### A-02: Double transition

**Check.** Fig. 6c shows a small step that moves little and a large one that shifts with stress; Fig. 2c keeps peaks near 3.00 kT at high stress. Both agree with the dumbbell geometry of Fig. 6b.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The small step stays near the zero-stress Tc and the FFTs keep a zero-stress alpha peak.

### A-03: Amplitude loss

**Claim (verbatim).** "as stress increases, the amplitude of the quantum oscillations decreases, which we attribute to strain inhomogeneity." (Sec. II A, p. 2; Fig. 2a)

**Internal evidence.** Fig. 2a shows a large loss already between 0 and -0.25 GPa. Unstrained ends and a neck stress gradient are shown (Fig. 6c). The masses also rise by -1 GPa, which lowers amplitude too, though by much less than the observed loss.

**Literature.** None cited.

**Alternatives.** Higher mass (small effect); change of coupling or mounting between gap-open zero-stress and loaded runs; bending; irreversible damage. No stress cycle back to zero is shown for the oscillations.

**Standard practice.** Dingle plots against stress and a return-to-zero trace (P-18).

**Strongest reading.** Amplitude falls with stress; a stress gradient is a likely major cause.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Fig. 3
- **Would settle it:** Dingle analysis at several stresses and a repeat zero-stress trace after unloading.
- **Summary:** Inhomogeneity is plausible but no Dingle or damping analysis isolates it.

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
