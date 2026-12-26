# Phase 3: Group D, Interpretation and significance

### D-01: Continuous crossover over a decade

**Claim (verbatim).** "Between them, however, the accumulated phase evolves continuously over almost a decade in barrier asymmetry, instead of jumping between the two extremal values" (Abstract)

**Internal evidence.** Three of the intermediate points (0.7, 0.9, 1.2) have G/Gmax ≥ 0.96 (A-06). The point at 0.3 (0.5π as plotted) is the clearest intermediate one; with the high-side drift fit it is 0.35π while the point at 0.7 is 0.09π. Within ±10 mV the values rise gradually from 0.3 to 3 under both fits.

**Literature.** The companion paper on the same device reports an abrupt π shift of the cavity-oscillation phase at the conductance maximum along the asymmetry axis [C-001]; that is a different cut, not discussed here.

**Alternatives.** Ratio scatter across symmetry, averaging of the dot reflection over the Vcav modulation of ΓR, and drift error could each smear a step; none is tested. The fringe amplitude does not follow the expected |t|²|r|: at the centre it is 1.39, 1.91, 1.27, 0.90, 0.57, 0.75 (FFT units) against expected relative values 0.33, 0.38, 0.17, 0.05, 0.09, 0.38.

**Standard practice.** A crossover width needs error bars on both axes (P-2).

**Strongest reading.** Under the stated analysis the accumulated phase takes intermediate values at intermediate quoted ratios.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, Fig. 1f; C-008; C-001
- **Would settle it:** Totals and ratios with uncertainties, including an independent drift calibration and a second determination of the couplings near symmetry.
- **Summary:** Intermediate valley features occur, but their totals and ratios are too uncertain to fix the width of a crossover.

### D-02: Strong dependence on asymmetry

**Check.** The raw maps (Fig. 3a–f) change from nearly straight fringes to distorted ones across the series, and the change within ±10 mV rises from about 0.1–0.3π to 1.3–1.8π under both drift fits. The dependence is established qualitatively; magnitudes are treated under C-03 and C-06.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a-h; C-008
- **Summary:** The valley phase feature grows with asymmetry under either drift choice.

### D-03: Range 0 to π

**Claim (verbatim).** "ranging from 0 to π in the Kondo regime" (p. 1)

**Internal evidence.** 0 to π is the model's mid-valley plateau (p. 3, Fig. 1b); the measured quantity reported elsewhere is the accumulated 0 to 2π.

**Literature.** No outside source needed.

**Alternatives.** Not applicable.

**Standard practice.** One definition throughout (P-6).

**Strongest reading.** 0 to π holds for the model plateau.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Abstract, Fig. 4a
- **Would settle it:** Say whether the range is the mid-valley value or the accumulated total.
- **Summary:** It can only mean the mid-valley plateau; elsewhere the range is 0 to 2π.

### D-04: Separate 50 µeV scale

**Claim (verbatim).** "the phase varies across the edges of the Kondo valley on an energy scale of about 50 µeV, while the conductance varies on the much larger scale" (p. 4, Fig. 4b,c)

**Internal evidence.** The first edge in Fig. 4c is the one-sample jump of C-04 (1 mV ≈ 18.5 µeV), so its width is not resolved and its sense is ambiguous. The second rise (about 0.5π, +7 to +10 mV, or about 55 µeV) is sampled and appears under both drift fits; it lies where the fringe amplitude is about a third of its central value. The conductance (Fig. 4b) is broad.

**Literature.** No outside source needed.

**Alternatives.** Cancellation between two fringe contributions gives sharp phase jumps with no associated energy scale in the dot.

**Standard practice.** A width needs a resolved, unambiguous edge (P-10).

**Strongest reading.** One sampled edge is consistent with about 50 µeV, and phase features at ratio 3 are narrower than the conductance edges.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b,c; C-008
- **Would settle it:** A finely sampled phase edge with its width fitted, in a second configuration or cool-down.
- **Summary:** One edge is consistent with 50 µeV; the other is a one-sample jump at near-zero fringe amplitude, so an energy scale is not established.

### D-05: Model with Γ ≃ 50 µeV

**Claim (verbatim).** "theoretical model with Γ ≃ 50 µeV that reproduces the phase but not the conductance." (Fig. 4 caption)

**Internal evidence.** In the notebook [C-008] the phase curve uses Γ = 40 µeV and ratio 4.17; the conductance curve uses Γ = 51.5 µeV and multiplies by sin(πn), not the sin² of Eq. S5.

**Literature.** No outside source needed.

**Alternatives.** At Γ = 50 µeV, U = 350 µeV, Eq. S1 gives TK ≈ 3 mK, far below the 50 mK base temperature, so this curve is not a Kondo-regime description of the dot.

**Standard practice.** Model parameters stated as used (P-6).

**Strongest reading.** A narrow-level model can be drawn close to the phase curve but not the conductance.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-008; paper: Eqs. S1, S5
- **Would settle it:** Caption values that match the code, and the model evaluated with sin² as in Eq. S5.
- **Summary:** The deposited code uses 40 µeV and ratio 4.17 for the phase curve, and Γ = 40–50 µeV implies TK of millikelvin order.

### D-06: Zero-temperature single-level description incomplete

**Claim (verbatim).** "These discrepancies indicate that a zero-temperature, single-level description of the reflection amplitude is incomplete and calls for finite-temperature numerical renormalization group calculations." (Conclusion)

**Internal evidence.** Both discrepancies rest on extracted values treated under C-01, A-06 and C-04.

**Literature.** The cavity modulates ΓR and TK in this device [C-001].

**Alternatives.** T/TK ≈ 0.05 (50 mK base over 0.9 K, base temperature used in place of the unstated electron temperature), so temperature alone is an unlikely cause unless dephasing or heating is larger. Gate-dependent ΓR, cavity modulation, U/Γ ≈ 1 and drift error are not excluded.

**Standard practice.** Ordinary causes are tested before invoking missing physics (P-5).

**Strongest reading.** The simple model with fixed couplings does not reproduce the values as extracted.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-001
- **Would settle it:** The full model (finite U at the measured Γ, gate-dependent ΓR, cavity modulation, same analysis pipeline) compared with data that carry uncertainties.
- **Summary:** The model as applied misses the extracted values; analysis and cavity effects are not excluded as the cause.

### D-07: Reflection channel non-universal

**Check.** Eq. 1 shows the dependence on ΓR/ΓL for any dot described by this S matrix, and Fig. 3 changes with configuration (D-02).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. 1, Fig. 3; C-005
- **Summary:** Follows from the scattering matrix and is seen qualitatively.

### D-08: Reflection phase largely unexplored

**Check.** Brun et al. measured a fringe-phase shift at a quantum-point-contact zero-bias anomaly with a scanning-gate interferometer [C-006], cited by the paper. One web search found no earlier measurement on a quantum dot; it was not exhaustive.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-006
- **Summary:** No earlier dot measurement was found in one search; [10] is the nearest precedent.

## Group D summary

- Verdicts: 3 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
