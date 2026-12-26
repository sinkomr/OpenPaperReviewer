# Phase 3: Group C, Single-mode theory and simulation

### C-01: Effective KPO

**Check.** Substituting âj → αj in Eq. (4) gives Δeff = Δ̄ - 4K(|α1|²+|α2|²) and Geff/2 = 2Kα1α2, as printed. This review's exact single-mode calculation agrees closely with this reduction (05_methods.md).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (4), (5); C-001
- **Summary:** Eq. (5) follows from Eq. (4) by replacing the pump operators with amplitudes.

### C-02: Mean-field phase diagram

**Check.** The structure follows from Eq. (5): instability for |Δeff| < sqrt(G²-κ²/4) and coexistence on one side of it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(a)
- **Summary:** Standard mean-field structure of a detuned parametric Kerr oscillator.

### C-03: Quantum single-mode boundaries

**Claim (verbatim).** "This precisely matches the analytical dissipative phase transition boundary evaluated at (∆eff,Geff) [40, 55]." (p.3, Fig. 3(b))

**Internal evidence.** Fig. 3(b) shows the photon number falling near the dash-dotted line. No quantitative comparison is given.

**Literature.** [55] derives the boundary for a two-photon-driven Kerr oscillator with single-photon loss, in a large-photon-number limit [C-004].

**Alternatives.** The collapse position also depends on the added two-photon loss (A-03).

**Standard practice.** "Precisely" needs a numerical comparison.

**Strongest reading.** The collapse in the simulation lies close to the analytic line.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b); C-004
- **Would settle it:** Plot the two boundaries numerically for the stated dissipators.
- **Summary:** The overlay agrees by eye, but the simulation includes two-photon loss that the analytic boundary's model does not.

### C-04: Simulated spectrum agrees

**Claim (verbatim).** "The numerical results show excellent agreement with the experiment (albeit at reduced detuning)" (p.4, Fig. 3(c))

**Internal evidence.** Fig. 3(c) has its unbroken resonance near -3.5 MHz and its features between about -9 and -3 MHz; the data have the resonance near -7.3 MHz and the parametric window between -9.1 and -6.7 MHz.

**Literature.** None needed.

**Alternatives.** The offset may come from a wrong drive amplitude (D-01).

**Standard practice.** Agreement should be stated with a metric and with the same parameters.

**Strongest reading.** The model reproduces the types of spectral features, not their positions. The paper says so itself ("albeit at reduced detuning"; p.4: the single-mode KPO captures the qualitative features but underestimates the shift), and its later argument builds on that offset rather than ignoring it, so only the word "excellent" needs correcting.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(c); paper: Fig. 3(c)
- **Would settle it:** Recompute with an independently calibrated F and overlay on the data.
- **Summary:** The agreement is qualitative: the resonance baseline and the window are displaced by about 4 MHz, some 12 linewidths.

### C-05: Origin of the central feature

**Check.** The argument is physically reasonable, but the calculation that would test it is in [40], which is not available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.4
- **Would settle it:** The supplement's linear-response derivation.
- **Summary:** The derivation and checks are in the missing supplement.

### C-06: Predicted 3 MHz shift

**Check.** |α|² ≈ (175/200)² = 0.766 each; 4 × 0.523 × 1.53 = 3.2 MHz. This review's exact calculation puts the linear resonance at -3.0 to -3.5 MHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (5), p.3
- **Summary:** 4|K|(|α1|²+|α2|²) with |α| ≈ 175/200 is 3.2 MHz.

### C-07: No classical back-action

**Check.** In Fig. 4(b) and the stored arrays the three-mode and single-mode mean-field photon numbers overlap.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(b); C-008
- **Summary:** The two mean-field curves coincide.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-06
- Registry changes made in this phase: none
