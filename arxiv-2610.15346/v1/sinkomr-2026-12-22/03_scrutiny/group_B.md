# Group B: Feedback-selected order and domain walls

### B-01: Experimental order selection

**Claim (verbatim).** "show that signed feedback between units selects uniform or staggered pseudospin order." (Abstract, of the experiments)

**Internal evidence.** Fig. 2d,f are schematics and Fig. 2e,g are integrations of Eq. 3 (Sec. II B). The only experimental statement is one sentence (B-02) that points to the supplement. The number of units coupled in hardware is not stated.

**Literature.** Dowling and Pershin report ferromagnetic and antiferromagnetic ordering in simulated memristor circuits [C-002]; that does not stand in for a measurement on this board.

**Alternatives.** Order between a pair of coupled stages can also be set by wiring offsets or initial conditions; only data for both polarities, repeated, would exclude this.

**Standard practice.** P-9: the headline experimental claim has no displayed measurement.

**Strongest reading.** The circuit is designed so that the two polarities should select the two patterns, and numerics of its model do so.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2d-g; Sec. II B; Ref. [46]
- **Would settle it:** Show measured waveforms of coupled units for both feedback polarities, with the number of units and trials.
- **Summary:** No measured coupled-unit data appear in the main text; Fig. 2e,g are numerical integrations.

### B-02: Coupled-unit measurements

**Claim (verbatim).** "Coupled-unit measurements confirm these local ordering rules: inverter-assisted feedback produces identical neighboring readout states, whereas direct feedback produces alternating low and high states." (Sec. II B)

**Internal evidence.** Sec. VII D describes the wiring of one unit's output to a neighbour's input; no result is shown.

**Literature.** Not a literature question.

**Alternatives.** Cannot be assessed.

**Standard practice.** P-13: number of trials not stated.

**Strongest reading.** Nothing can be concluded from the main text.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II B; Sec. VII D; Ref. [46]
- **Would settle it:** Supply the coupled-unit waveforms.
- **Summary:** Waveforms are only in the unsupplied supplement.

### B-03: Linear mode selection

**Check.** Substituting e^{iqi} into the linearised Eq. 3 gives γ = -μ + 2λξ cos q, as stated. The maxima are at q = 0 and q = π. Growth needs μ < 2λ = 0.25; μ is not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 5, 21-23
- **Summary:** Eq. 5 follows from Eq. 3 by Fourier analysis.

### B-04: Numerical ordering

**Check.** Fig. 2e,g show the behaviour required by Eq. 5. Only λ = 0.125 is given (= 1 kΩ / 8 kΩ, checked); μ, ν, C_f and initial conditions are missing, so the time axis cannot be reproduced.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e,g
- **Summary:** Traces show the expected saturation; μ, ν, C_f and initial values are not given.

### B-05: Bond pinning

**Check.** A boundary unit feels couplings λ (same domain) and λ/r_pin (opposite), a net holding term λ(1 - 1/r_pin) that is positive for r_pin > 1. See B-06 for the quantitative check.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2i,k; Eq. 6
- **Summary:** A two-neighbour balance reproduces the pinning boundary.

### B-06: Depinning diagram

**Claim (verbatim).** "Thus, increasing gU promotes depinning and annihilation, whereas increasing rpin favors pinning." (Sec. II C; abstract 'controllable domain-wall motion')

**Internal evidence.** Fig. 2i shows a sharp boundary. Estimate made here: with 28 units up and 12 down, the collective field on a minority boundary unit is g_U·λ·(28 - 11)/40 = 0.425 g_U λ. Depinning when this exceeds λ(1 - 1/r_pin) gives g_U* = (1 - 1/r_pin)/0.425 = 0.78, 1.18 and 1.76 for r_pin = 1.5, 2 and 4. Read from Fig. 2i: about 0.75, 1.17 and 1.75 (±0.08). They agree.

**Literature.** Standard domain-wall pinning; no outside source needed.

**Alternatives.** The near-binary probabilities show the added noise plays little part; 'probability' here is close to a deterministic boundary.

**Standard practice.** Noise amplitude, saturation and integration settings are not in the main text; optional for this qualitative claim.

**Strongest reading.** In the model, the annihilation boundary is set by g_U and r_pin as claimed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2i; Eq. 6
- **Summary:** The simulated boundary agrees with an independent threshold estimate.

## Group B summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
