# Phase 3: Group B, Surface resistance

### B-01: parallel-field resistance increase

**Claim (verbatim).** "yielding a minimal field-induced increase of only ∆Rs∥ = 5.13±0.15 µΩ at 8 T" (Results, p. 8)

**Internal evidence.** Read from the inset (±0.03 × 10^6): parallel Q0 is about 1.05 × 10^6 at 0 T and 1.18 × 10^6 at 8 T. Eq. (10) applied to the data gives 104.8 × (1/1.18e6 − 1/1.05e6) = −11 µΩ. The quoted +5.13 µΩ is measured from the intercept of a fit to data above 2 T. The paper says the intercept is a fit parameter and that the ±0.15 µΩ is fit covariance only.

**Literature.** A study with the same resonator type states a 10% error on Rs from rutile centring and tape inhomogeneity [C-007].

**Alternatives.** Low-field behaviour (flux penetration, mode structure, as the paper offers) could shift the reference.

**Standard practice.** Systematic error and fit-range dependence should be quoted (P-2, P-12, P-15).

**Strongest reading.** The field-induced change between about 2 and 8 T in the parallel orientation is a few µΩ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b inset; Eq. (10); C-007
- **Would settle it:** The fitted value for several fit ranges, with the geometry and centring uncertainty.
- **Summary:** The value is a model extrapolation: the measured zero-field Q lies below the 8 T Q.

### B-02: perpendicular-field resistance increase

**Claim (verbatim).** "constrain the perpendicular field-induced increase to ∆Rs⊥ = 179.84 ± 0.90 µΩ at 8 T" (Results, pp. 8–9)

**Internal evidence.** Inset readings: 0.52 × 10^6 at 0 T and 0.29 × 10^6 at 8 T, so Eq. (10) on the data gives about 160 µΩ (±20 µΩ from reading), against 180 µΩ from the fit above 1 T. The paper states that ±0.90 µΩ is formal fit covariance only.

**Literature.** About 10% is the stated error of this method elsewhere [C-007].

**Alternatives.** None that removes the increase.

**Standard practice.** A fit-range test and a systematic term (P-2, P-15).

**Strongest reading.** ΔRs⊥ at 8 T near 8 GHz is of order 160 to 180 µΩ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b inset; Eq. (10); C-007
- **Would settle it:** Values for several fit ranges with a total uncertainty.
- **Summary:** The increase is clear, but its value depends by about 20 µΩ on the fitted zero-field reference, far more than the quoted 0.90 µΩ.

### B-03: planar pinning suppresses motion

**Check.** The inset shows a nearly flat parallel trace and a falling perpendicular one. Attribution to intrinsic pinning is the usual reading for layered cuprates; its cited source [20] was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b inset
- **Summary:** The parallel orientation shows a much smaller field dependence, as expected from planar pinning.

### B-04: cavity field-induced increase

**Claim (verbatim).** "Thus, the reported 9.06 µΩ rigorously represents the isolated field-induced surface resistance increase between 0 and 8 T" (Methods, p. 16, Eq. (12))

**Internal evidence.** 31.36 − 22.30 = 9.06 µΩ. Propagating the paper's 5% Q uncertainty independently gives σ = (1.57² + 1.12²)^0.5 = 1.9 µΩ (less if calibration errors are common). Fig. 2a shows Q0 = 1.20 × 10^7 on arriving at 8 T while ramping, which would give 37.2 µΩ and ΔRs = 15 µΩ. G = 446.7 Ω is above the 367 Ω of a closed 42 × 90 mm pillbox, and the simulated surfaces and shape are not described.

**Alternatives.** Field history (ramp, hold, remanent flux at 0 T) changes both terms.

**Standard practice.** State the field history, the uncertainty and the geometry model (P-2, P-13, P-14).

**Strongest reading.** The held-field increase from 0 to 8 T is about 9 ± 2 µΩ for the stated G.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. (11)–(12); Fig. 2a
- **Would settle it:** Q0(B) after holds at both ends with uncertainties, and the COMSOL geometry.
- **Summary:** The subtraction is right, but it uses the held 8 T value and carries no uncertainty, about ±2 µΩ from the stated 5% on Q.

### B-05: cavity lies within film bounds

**Check.** Scaling by ν² to 5.4 GHz: 2.3 µΩ (parallel) and 82 µΩ (perpendicular); 9.06 µΩ lies between. The agreement is weak evidence because the range is so wide, and it survives the B-01, B-02 and B-04 caveats.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Summary:** 9 µΩ lies between the two scaled film values, though those are a factor of 35 apart.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04
- Registry changes made in this phase: none
