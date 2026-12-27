# Phase 3: group A, Device and calibration

### A-01: Device and measurement

**Check.** Layer stack, gate stack, geometry and lock-in settings are given in Sec. II.A and SI A, B. One device; excitation current not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Layer stack, gates and measurement are described.

### A-02: Gate-action ratio from reflection symmetry

**Check.** (7.6 - 1.0) V / (-0.012 + 0.185) V = 38.2, as quoted (about 38). Fig. S5 shows the rms asymmetry falling from 0.342 to 0.094 e^2/h.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 38 recomputes from P and Q; the optimisation lowers the asymmetry clearly.

### A-03: P-Q is the equal-density line

**Claim (verbatim).** "we will later identify as the line where the densities at the top and bottom side of the device are equal, while the bulk is unoccupied" (Sec. II.A, p.3)

**Internal evidence.** The conductance map is nearly mirror symmetric about P-Q after the gate axes are scaled (rms residual 0.094 e^2/h, Fig. S5b). The scale and the line are fitted to maximise that symmetry, so the residual, not the existence of an axis, is the test.

**Literature.** Ref. [8] [C-004] also identified a gate voltage with equal surface densities in a 70 nm layer.

**Alternatives.** A symmetry axis could exist with unequal mobilities or a fixed offset between the surfaces; the axis being the diagonal of equal gate action argues for equivalent surfaces. No independent density measurement per surface is given.

**Standard practice.** Per-surface densities from a Fourier analysis of oscillations would be an independent check (optional).

**Strongest reading.** P-Q is the line about which the two gates act equivalently, and reading it as equal density is reasonable.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; Fig. S5b
- **Summary:** The map has a near mirror axis, as top-bottom equivalence predicts.

### A-04: Density calibration

**Claim (verbatim).** "P and Q correspond to a total density nP = (1.06 ± 0.02) × 1011 cm−2 and nQ = (2.92 ± 0.02) × 1011 cm−2" (SI C, p.12)

**Internal evidence.** nP = a(0 - Y_CNP) = 1.86 x 0.57 = 1.060 and nQ = 1.86 x 1.57 = 2.920 (1e11 cm^-2): both agree. Uncorrelated propagation of da = 0.03 and dY_CNP = 0.02 gives dnP = sqrt((0.57x0.03)^2 + (1.86x0.02)^2) = 0.041, against 0.02 quoted. A correlation between a and Y_CNP could reduce it; none is stated.

**Literature.** Not applicable.

**Alternatives.** None needed.

**Standard practice.** The covariance or the propagation formula should be given (P-3).

**Strongest reading.** The central densities are established; the uncertainties are incompletely documented.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI C, Fig. S6
- **Would settle it:** State the covariance of a and Y_CNP.
- **Summary:** Central values recompute; the stated uncertainty on nP looks small.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
