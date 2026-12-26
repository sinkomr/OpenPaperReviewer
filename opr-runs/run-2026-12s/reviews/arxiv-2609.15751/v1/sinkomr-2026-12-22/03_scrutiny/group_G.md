# Group G

### G-01: Fast gates make entangling effects negligible

**Claim (verbatim).** "As long as gate operations are carried out much faster than h/J, the influence of entangling dynamics on gate performance is negligible." (p. 4, conclusions)

**Internal evidence.** No gate is measured. From Eq. (2), for simultaneous square pulses at J/h = 0.16 MHz, Ω = 1.1 MHz, the average gate infidelity is 1.8e-3 for π/2 and 5.2e-3 for π, and falls about as (J t)². A π pulse 14 times shorter than h/J therefore still has an error that matters against a 99.99% target.

**Literature.** Residual-exchange gate errors and timing mitigation are analysed in [C-006, C-007].

**Alternatives.** Not applicable.

**Standard practice.** An error estimate against a target (P-23).

**Strongest reading.** The sentence states the limit "much faster than h/J", which Eq. (2) confirms. It gives no error budget, so how much faster is left open; this is a caveat on use, not a fault in the statement.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: conclusions; paper: Eq. (2)
- **Would settle it:** Quote the gate error against J t_gate, or measure simultaneous benchmarking against J.
- **Summary:** Holds as a limit in the model; no gate is measured and no scale is given.

### G-02: Unequal Rabi frequencies protect parallel gates

**Claim (verbatim).** "With |Ω−| > J/h, unwanted exchange-induced dynamics that degrade parallel gate operations can be suppressed even when the qubits have appreciable coupling strength." (p. 4, conclusions)

**Internal evidence.** Fig. 4 shows long continuous driving; no gate is measured. From Eq. (2), computed here at J/h = 0.16 MHz with ΩQ2 = 1.1 MHz, square pulses: π-pulse infidelity is 5.2e-3 for ΩQ1 = 1.1, 9.5e-3 for 0.8 and 5.1e-3 for 1.4 MHz (|Ω−| = 0.3 MHz > J/h in both). Raising ΩQ1 to 3.3 MHz with the other fixed gives 4.5e-3, while raising both to 3.3 MHz gives 5.8e-4. Pulse alignment and virtual Z corrections did not change the result. In continuous drive for 12 µs the same model does show suppression (infidelity 0.08 against 0.80 for equal Rabi frequencies).

**Literature.** The cited literature does not test it; theory of simultaneous-gate crosstalk uses synchronization conditions [C-006].

**Alternatives.** Not applicable.

**Standard practice.** Simultaneous randomized benchmarking or an error calculation (P-23).

**Strongest reading.** The authors say the effects "can be suppressed" where gate speed is limited, and call for further two-qubit studies. That holds for long continuous drives (E-02). For isolated π and π/2 pulses no suppression of practical size is found in the model.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; paper: Eq. (2)
- **Would settle it:** Simultaneous randomized benchmarking against |Ω−| at fixed J.
- **Summary:** Removal of a beat in continuous driving does not carry over to short gates.

## Group G summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
