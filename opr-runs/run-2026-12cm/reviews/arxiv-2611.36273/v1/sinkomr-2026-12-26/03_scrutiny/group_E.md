# Group E: Reproducibility and I-V

### E-01: Two sweeps reproduce peak positions

**Claim (verbatim).** "The two traces are nearly identical, with peak positions reproducible to within the gate voltage step size of 0.3 mV and a Pearson correlation coefficient of r = 0.92 across all 333 data points." (p. 12, Fig. 5a)

**Internal evidence.** Fig. 5a shows two similar traces. The same section reports an inter-sweep offset of 0.3-0.5 mV, up to 1.7 steps, which does not fit 'within 0.3 mV'. r cannot be recomputed without data.

**Literature.** Not needed.

**Alternatives.** None relevant.

**Standard practice.** Give peak positions for both sweeps.

**Strongest reading.** Two sweeps are similar, with offsets of about one to two steps.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a, 5b; p. 12
- **Would settle it:** The sweep data.
- **Summary:** The sweeps agree, but the paper's own offset exceeds the stated reproducibility.

### E-02: Stationary confinement potential

**Claim (verbatim).** "nanodomes constitute a stationary, time-invariant confinement potential at room temperature" (p. 12; Fig. 5 caption)

**Internal evidence.** Two sweeps 57 minutes apart on an unidentified device. The oscillations have not been shown to be Coulomb peaks (C-01) or to come from nanodomes.

**Literature.** Not needed.

**Alternatives.** Any repeatable gate dependence, including a measurement-chain response, repeats.

**Standard practice.** Many sweeps over longer times, and a tie to a dome.

**Strongest reading.** A gate-dependent pattern repeated once after 57 minutes.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** paper: Fig. 5a
- **Would settle it:** Blockade spectroscopy and long-term repeats.
- **Summary:** One repeat of a trace does not show a time-invariant island potential.

### E-03: I-V curves show blockade and steps

**Claim (verbatim).** "All traces exhibit the hallmark nonlinear I-V response of resonant tunneling through a Coulomb-blockaded Island" (p. 12; Fig. 5c)

**Internal evidence.** Fig. 5c: most traces are straight lines with noise from -3 to +3 mV; no zero-bias suppression, no staircase. One trace (point 6) bends at about 1.3-1.8 mV and flattens; a few show isolated jumps.

**Literature.** Not needed.

**Alternatives.** Ohmic conduction with contact offsets.

**Standard practice.** Differential conductance with noise floor.

**Strongest reading.** Point 6 is nonlinear.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5c
- **Would settle it:** dI/dV data on a calibrated scale.
- **Summary:** The plotted traces are essentially linear.

### E-04: Points 6 and 8 are individual islands

**Claim (verbatim).** "Points 6 and 8 display measurably distinct characteristics attributable to individual nanodomes with differing gate lever arms or charging energies" (p. 12)

**Internal evidence.** The points are not located on any image, and no lever arm or charging energy is extracted. All traces are transport between the same two contacts.

**Literature.** Not needed.

**Alternatives.** Tip-induced offsets, contact variation, drift.

**Standard practice.** Locate the points and repeat them.

**Strongest reading.** Two traces differ from the rest.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5c
- **Would settle it:** Repeat traces with mapped tip positions.
- **Summary:** Nothing ties the differences to particular domes.

## Group E summary

- Verdicts: 0 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
