# Group E: Elastodynamic model

### E-01: Step radiates, flat plate does not

**Check.** Standard elasticity, and the matched flat and stepped runs differ as described (Fig. 5C; energy-closure error ≤ 0.30 %).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5A,C
- **Summary:** Within the model, the step launches guided waves and a flat plate does not.

### E-02: Model reproduces the Q collapse

**Claim (verbatim).** "elastodynamic modeling shows that unbalanced cross-plane Poisson stress at the step converts trapped vertical modes across an avoided crossing into guided waves, closely reproducing the quality-factor collapse." (Abstract)

**Internal evidence.** The comparison is of fractional drops between a lossless model (baseline 'Q' ≈ 470) and data (baseline 69.5). Losses add as rates, so the test is the added decay rate Γ = πf/Q at f = 43.25 GHz. Measured: 7.59 ns⁻¹ (Table 1). Model, from the smoothed values 474–479 → 49–56: πf/49 − πf/474 = 2.49 ns⁻¹ and πf/56 − πf/479 = 2.14 ns⁻¹; from the damped-cosine values (> 4000 → 25.5–66.7): about 2.0–5.3 ns⁻¹. Adding these to the measured interior rate (1.96 ns⁻¹) predicts near-step Q of 31–33 (a 52–56 % drop), or 19–34 (51–73 %), against the measured 14 (80 %). The paper's explanation that intrinsic damping accounts for the model's larger fractional drop runs the other way: adding it lowers the predicted drop. The model also recovers by 300–400 nm and shows almost no loss at 300 nm, where the primary 59L scan still has Q ≈ 35 (Figs. 2D, 5D). The flat lossless plate returns 6944 by one estimator and ≈ 471 by the plotted 'RMS proxy', so Fig. 5D is not the measured quantity.

**Literature.** Aversa et al. attribute suspended-flake losses to surface roughness as well as Lamb-wave conversion [C-005].

**Alternatives.** Additional step-localized dissipation or dephasing would supply the missing rate.

**Standard practice.** Model and measurement should be passed through the same estimator and compared as rates with intrinsic damping included (P-13).

**Strongest reading.** Radiation from the step gives a localized loss of the right sign that accounts for roughly a quarter to 70 % of the measured near-step excess rate in this 2D model.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5D, section S5, Table 1
- **Would settle it:** Run the measurement pipeline on simulated frames with the measured interior damping added, and compare Γ(d⊥).
- **Summary:** The paper's numbers give about a third of the measured excess decay rate with the plotted estimator.

### E-03: Radiation, not friction, drives the loss

**Claim (verbatim).** "broken-symmetry radiative S1 → S0 conversion drives the local vacuum Q collapse without requiring hysteretic internal friction (Fig. 5D)" (Discussion, p15)

**Internal evidence.** The model shows that radiation must contribute. With the shortfall of E-02 it cannot show that no other loss is needed. Measured radiated power is not converted to a loss rate.

**Alternatives.** Friction at the slipping interface that the paper itself proposes, contamination at the riser and dephasing by the frequency gradient.

**Standard practice.** A mechanism claim needs a step-height or coupling control (P-4).

**Strongest reading.** Guided-wave radiation is one plausible contributor to the near-step loss.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Fig. 5D, Table 1
- **Would settle it:** A measured loss budget: radiated flux from the [0001] data against cavity energy loss.
- **Summary:** Radiation contributes in the model; it is not shown to be the whole or the dominant cause.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03
- Registry changes made in this phase: none
