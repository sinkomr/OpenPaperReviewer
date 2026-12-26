# Phase 3: Group B, Setup and analysis method

### B-01: Indium-filled seam

**Check.** A construction statement. Whether the seam removes leakage is not tested; see D-05 on unexplained mode-dependent loss.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II A
- **Summary:** A construction statement; no measurement of seam loss is offered or needed for it.

### B-02: Base temperatures

**Check.** Fig. 10 shows about 70 mK before the ramp, falling to about 30 mK after it. The appendix caption quotes spectra at "around 8.5 mK" (p. 19), which is below the stated cavity base and matches a mixing-chamber value; it should be labelled.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 10, p. 13
- **Summary:** Agrees with Fig. 10 before the ramp; other passages quote 25 mK and 8.5 mK without reconciling them.

### B-03: Coupling formulae

**Claim (verbatim).** "with the reflection coefficients found from the S11 and S22 reflection power spectra off each port" (Sec. III, Eqs. 4-6, p. 5-6)

**Internal evidence.** For two undercoupled ports on resonance |S11| = (1-β1+β2)/D and |S22| = (1+β1-β2)/D with D = 1+β1+β2. Then 1-|S11| = 2β1/D and |S11|+|S22| = 2/D, so β1 = (1-|S11|)/(|S11|+|S22|). The modulus of the complex sum equals this only if S11 and S22 have the same phase at the reference plane, which different cable runs do not ensure.

**Literature.** Probst et al. [C-008] treat complex, phase-rotated reflection and transmission data with a complex coupling factor.

**Alternatives.** A typographical error, with the code using the sum of moduli. The text says linear magnitudes were used, which favours this.

**Standard practice.** P-13: baseline and impedance-mismatch treatment for |S11|, |S22|.

**Strongest reading.** Q0 = QL(1+β1+β2) with magnitude-based couplings.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 4-6
- **Would settle it:** The analysis code line, or Table V recomputed with |S11|+|S22|.
- **Summary:** Eqs. 5-6 are written with |S11+S22| in the denominator; the two-port result needs |S11|+|S22|.

### B-04: Ports undercoupled throughout

**Claim (verbatim).** "here they both remain undercoupled throughout the run as verified by phase fits to the complex data" (Sec. III, p. 6)

**Internal evidence.** Appendix: resonances "remained undercoupled for the majority of fits in each combination ... as the antennas were stationary it is therefore assumed that this reflects consistent undercoupling". Fig. 15 shows one normal-state example, where coupling is smallest.

**Literature.** Not needed.

**Alternatives.** Overcoupling of a port in the high-Q state, where β is largest; the summed β1+β2 reaches about 1.6 for TM012 (Fig. 8), which does not by itself imply either port is overcoupled.

**Standard practice.** P-13.

**Strongest reading.** Undercoupling verified in most fits.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Appendix A 1 a, p. 19
- **Would settle it:** The count of fits that failed, by mode and state.
- **Summary:** The appendix verifies undercoupling for the majority of fits and assumes it for the rest.

### B-05: Uncertainty from fit windows

**Check.** Stated clearly. The quoted Q0 errors therefore exclude coupling-correction, baseline and calibration uncertainty; the point-to-point scatter in Fig. 6 at high Q (of order ±10%) is larger than the quoted ±2.5% on the TM010 mean, which averaging can explain only if the scatter is random.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Appendix A 1
- **Summary:** The procedure is stated; it covers fit-window dependence only, not coupling, baseline or calibration terms.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
