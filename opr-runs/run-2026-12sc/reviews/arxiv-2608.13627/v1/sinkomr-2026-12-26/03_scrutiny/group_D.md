# Phase 3: Group D: Dissipation mode and reset

### D-01: Reset channel

**Claim (verbatim).** "an intrinsic dissipation mode of the filter offers a qubit-reset channel." (Abstract; Fig. 4a,c)

**Internal evidence.** Fig. 4a shows a narrow T1 dip at 5.76 GHz and Fig. 4c shows depletion on resonance, with swap fringes at short times. Only the LPF is shown.

**Literature.** The same mechanism, a standing-wave mode between two filters used for reset, is reported in Ref. [39] [C-001].

**Alternatives.** A two-level defect would give a narrow dip too; agreement with the simulated mode frequency (Fig. 3g, 5.85 GHz) and Fig. 1h argues for the mode.

**Standard practice.** P-9: the fitted 'T1' inside the dip comes from oscillating data and is not a decay time.

**Strongest reading.** As written, for the LPF. A channel exists; its speed and residual are judged in D-03.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Population of an LPF qubit is depleted when tuned to the mode at about 5.76 GHz.

### D-02: Resonator reset

**Check.** Fig. 4b shows the population near zero from about 0.15-0.25 us at the chosen Z amplitude. No residual population or error is quoted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The map shows depletion within roughly 0.2 us; the residual value is not given.

### D-03: Dissipation-mode reset time

**Claim (verbatim).** "the dissipation mode required a longer swap time of about 8.5 µs to reach a comparable residual population." (p. 6; Fig. 4c)

**Internal evidence.** Both maps reach the dark end of a 0-0.8 colour scale at the starred points. No number, line cut or uncertainty is given.

**Literature.** Ref. [39] reports 100 ns and 2.7% residual with a broader mode of the same kind [C-001].

**Alternatives.** Passive decay: with T1 about 30 us, waiting 8.5 us leaves exp(-8.5/30) = 0.75, so the depletion is due to the mode.

**Standard practice.** P-3: not met.

**Strongest reading.** The mode empties the qubit on a several-microsecond scale.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Would settle it:** Residual population against time for both channels, with assignment error.
- **Summary:** Depletion near 8.5 us is visible; no residual population is stated for either method.

### D-04: Two dips

**Check.** The dips are at about 4.57 GHz (resonator, designed 4.5-4.7) and 5.76 GHz (filter peak of Fig. 1h).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Dips at about 4.57 and 5.76 GHz match the resonator band and the filter peak.

### D-05: Linewidth and order

**Check.** The simulated peaks in Figs. 3d,e broaden visibly at lower order. Lower order also reduces stopband rejection, so this trades reset speed against protection. Not measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Simulated peaks broaden at lower order; the protection lost by lowering the order is the trade-off.

### D-06: Cause of timescale

**Claim (verbatim).** "The difference in timescale reflects the linewidths of the two modes" (p. 6)

**Internal evidence.** Resonator kappa values are given (3-12.6 MHz for the LPF); the dissipation-mode linewidth and coupling g are not.

**Literature.** Standard two-mode swap-and-decay physics [C-001] allows either linewidth or coupling to set the time.

**Alternatives.** Weak qubit coupling to the mode, depending on position on the feedline (Fig. S2e), also slows reset.

**Standard practice.** P-7: not tested.

**Strongest reading.** The explanation is physically plausible.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6
- **Would settle it:** Fit of Fig. 4c for g and kappa of the mode.
- **Summary:** Neither a measured dissipation-mode linewidth nor the two couplings are given.

## Group D summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other claims depend on: D-01
- Registry changes made in this phase: none
