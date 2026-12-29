# Group H

### H-01: KI-TWPAs are broadband and near quantum limited

**Check.** [20] reports a 3WM kinetic-inductance TWPA with broadband gain and near-quantum-limited added noise [C-009].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-009
- **Summary:** Established; checked against [20].

### H-02: Off-chip bias networks limit performance

**Check.** [21] states that external bias tees, couplers and diplexers add footprint, loss and reflections [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** Stated in the cited work.

### H-03: First 3WM gain with on-chip diplexers and bias tees

**Claim (verbatim).** "what is, to our knowledge, the first demonstration of three-wave-mixing (3WM) gain in a KI-TWPA with on-chip diplexers and bias tees."

**Internal evidence.** The device is shown (B-05).

**Literature.** [21] (cited) demonstrated a 3WM kinetic-inductance TWPA with on-chip bias tees and a directional coupler, stating it needs no external rf components [C-001]. [29] integrated diplexers in a 4WM Josephson TWPA [C-002]. Two web searches (this review) found no earlier 3WM KI-TWPA with on-chip diplexers; this is not an exhaustive search.

**Alternatives.** Not applicable.

**Standard practice.** A priority statement should say what the closest precedent did. The introduction cites [21] only as an example of interest in integration.

**Strongest reading.** As written, with the difference from [21] being the diplexer in place of a directional coupler.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001, C-002
- **Summary:** No earlier 3WM kinetic-inductance TWPA with on-chip diplexers was found; bias tees with a coupler came earlier.

### H-04: Practical basis for design

**Check.** A hedged outlook resting on the 4 K characterization and tuned simulations (C-05, D-04); the text states the adjustments.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Hedged and consistent with what is shown.

### H-05: Lower-loss dielectric route

**Check.** F-05 makes loss the target. [49] reports a-Si at 3.7e-5 and [50] a-Si:H at 7e-6 to 1.2e-5 [C-013, C-014], so 'approaching 1e-5' is fair. Compatibility with this stack is not tested.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-013, C-014
- **Summary:** Follows from the loss attribution; cited values check out in abstracts.

### H-06: Higher sheet inductance allows wider lines

**Check.** No calculation is given. Widening raises I* and so the pump current needed, and changing L□ changes impedance, length and yield together; the trade-off may work but is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. V, p. 10
- **Would settle it:** A design calculation at fixed gain and pump power for wider lines at higher sheet inductance.
- **Summary:** Design suggestion without an analysis of the pump-power trade-off.

## Group H summary

- Verdicts: 5 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: H-03
- Registry changes made in this phase: none
