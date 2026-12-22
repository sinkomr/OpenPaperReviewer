# Group E

### E-01: No node at large Rabi difference

**Claim (verbatim).** "When |Ω−| is large, corresponding to small and large values of ΩQ1, we observe Rabi oscillations similar to those obtained during single qubit driving. The node and beating pattern are absent" (p. 3, Fig. 4a)

**Internal evidence.** Fig. 4a: the node seen near 6 µs at Ω− ≈ 0 is absent towards Ω− = ±0.3 MHz. Contrast fades at late times on the negative side, where ΩQ1 and total power are larger. Single-drive traces at the same settings are not in the panel.

**Literature.** Not applicable.

**Alternatives.** A change of total drive power with ΩQ1 also changes heating; it would not remove a node at one side and the other symmetrically.

**Standard practice.** The single-drive comparison is Fig. 1b (P-6).

**Strongest reading.** The node is absent at large |Ω−| in Q2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** Visible in the map on both sides.

### E-02: Suppression when the difference exceeds J

**Claim (verbatim).** "these exchange-induced effects are suppressed when the difference in the Rabi frequencies exceeds the exchange coupling" (abstract; Fig. 4)

**Internal evidence.** Fig. 4a at J/h = 0.16 MHz spans |hΩ−/J| up to 1.9. Simulating Eq. (2) here, the Q2 oscillation at τ = h/J has peak-to-peak contrast 0.11 at Ω− = 0, about 0.47 to 0.51 at |hΩ−/J| = 0.25, 0.84 at 0.5 and 0.99 at 1. So suppression of the node is a crossover already well advanced below |Ω−| = J/h.

**Literature.** Dynamical averaging of ZZ under unequal drives is expected for long continuous driving.

**Alternatives.** Decay could hide a node; the simulation reproduces its removal without decay.

**Standard practice.** One J value and one qubit (P-10).

**Strongest reading.** For continuous drive in the weak-coupling regime at J/h = 160 kHz, the beat node in Q2 is removed once |Ω−| is comparable with or above J/h. In the strong-coupling regime |Ω−| ≤ Ω+ < J/h, so the sentence cannot apply there.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, 4b
- **Summary:** Data and model agree for continuous drive at the measured J.

### E-03: Independent rotations

**Claim (verbatim).** "the spins can undergo independent rotations when the Rabi frequency difference exceeds exchange" (p. 1; p. 4 summary)

**Internal evidence.** Only Q2 is measured. Eq. (2) is symmetric between the qubits, so the model implies the same for Q1.

**Literature.** Not applicable.

**Alternatives.** Correlations between the qubits are not measured; absence of a node in one marginal does not show independence.

**Standard practice.** Joint two-qubit readout or tomography (P-10).

**Strongest reading.** Q2 behaves like an isolated qubit in continuous Rabi driving when |Ω−| is large compared with J/h.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Would settle it:** Measure Q1 and the joint populations.
- **Summary:** Independence of the pair is inferred from one qubit.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
