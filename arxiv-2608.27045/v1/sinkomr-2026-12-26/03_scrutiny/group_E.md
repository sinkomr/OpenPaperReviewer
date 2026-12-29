# Phase 3: Group E, Outlook and significance

### E-01: The demonstrated sensor

**Claim (verbatim).** "we demonstrate a superconducting phase-transition radio-frequency single-electron transistor (PTSET), a charge sensor for semiconductor spin qubits whose response is enhanced by a superconducting-to-normal phase transition" (Abstract)

**Internal evidence.** The switching-enhanced response is shown (C-01, C-03). Both charge states are static gate voltages. A sensor must also return: Appendix B gives retrapping at ≈22 nA against switching at 33 nA, so a film switched by a small current change would stay normal unless the current fell 11 nA below the threshold; near threshold the slope of Fig. 3(a) is about 4 nA/mV, so 467 µV changes I_D by about 2 nA. The conclusions state that switching and recovery are unexplored.

**Literature.** None needed.

**Alternatives.** For a small signal the device may latch and need an external reset. Against this, the falling edge of Fig. 3(b) sits near 32 nA, not 22 nA (E-03), so latching is not observed there, though the sweep direction is not stated.

**Reply for the authors.** The claim is that a sensor whose response is enhanced by the transition is demonstrated, and Fig. 3 shows that enhancement. Sec. IV says the charge events are mimicked by gate voltages, and Sec. VI calls the work a proof of concept whose switching and recovery dynamics remain to be explored. The claim does not assert speed, reset or qubit readout.

**Standard practice.** P-13.

**Strongest reading.** The claim as written, read as a proof of concept with static, gate-emulated charge states.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, VI, App. B
- **Summary:** The transition-enhanced response is shown for static gate-emulated events; time-resolved operation and reset are stated as unexplored.

### E-02: Novelty

**Check.** Web searches for current-switching (nanowire or cryotron) readout of quantum-dot sensors found none. The search was not exhaustive.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Abstract
- **Summary:** No counterexample was found in a limited search.

### E-03: Retrapping current

**Check.** Fig. 2(a) is symmetric about zero with one branch and no sweep direction. In Fig. 3(b) both edges sit near 32 nA; if the sweep ran one way, one edge should be near 22 nA.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. B, Fig. 3b
- **Would settle it:** Up and down sweeps of current and gate voltage.
- **Summary:** No trace shows it, and the falling edge of Fig. 3(b) appears near 32 nA.

### E-04: Switching time

**Check.** L/R = 122 nH / 75 kΩ = 1.6 ps (≈11 ps at 800 nH). The SET resistance (order 100 kΩ) charging C + C_C = 278 fF takes about 28 ns (about 12 ns with the normal film in parallel), and the resonator needs many rf periods (3 ns at 334 MHz). Stated as an expectation and as unmeasured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. VI
- **Would settle it:** Circuit transient simulation and a pulsed measurement.
- **Summary:** L/R is a few ps, but the node RC (about 12-28 ns) and resonator ring-up are far longer.

### E-05: Recovery time

**Check.** No calculation is given to carry SNSPD recovery to a 50 µm TiN film under dc bias; refs. [30, 31] could not be opened. The text is hedged and calls the dynamics unexplored.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. VI, App. B
- **Would settle it:** A measured recovery time under bias.
- **Summary:** An analogy with another material and geometry; hysteresis and reset are not considered.

### E-06: Route to ultrasensitive sensors

**Claim (verbatim).** "Our results establish phase-transition sensing as a route towards ultrasensitive, integrated charge sensors for semiconductor quantum computing" (Abstract)

**Internal evidence.** Best PTSET t_min ≈ 0.2 µs (extrapolated, C-11).

**Literature.** The authors' earlier study quotes 625 ps as the prior state of the art and reports zero-field rfSET values of nanoseconds and below with the same capacitors [C-001].

**Alternatives.** The absolute gap may close with a redesigned circuit, which is modelled only (D-05).

**Standard practice.** P-12.

**Strongest reading.** Current-driven switching can enhance a weak rfSET signal; whether it can beat a good rfSET is open.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, V; C-001
- **Would settle it:** A redesigned PTSET with t_min below an optimised rfSET on the same process.
- **Summary:** Relative gain is shown; absolute t_min of about 0.2 µs is far from the best rfSETs and no route to beat them is demonstrated.

### E-07: Broader applications

**Check.** The results contain nothing on photon absorption; it is an outlook remark.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Abstract, Sec. VI
- **Would settle it:** Any photon-response analysis, or removal from the abstract.
- **Summary:** No photon-detection data or analysis is given.

### E-08: Model establishes limits

**Claim (verbatim).** "Analytical modelling and numerical simulations establish the performance limits of the device and predict substantial improvements in signal-to-noise ratio compared with conventional rfSETs" (Sec. VI, p. 6)

**Internal evidence.** See D-02 and D-05.

**Literature.** None further.

**Alternatives.** The limits with film current and field inductance included may be much lower.

**Standard practice.** P-11.

**Strongest reading.** A linear-model estimate of reflection contrast for an idealised two-state circuit.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. V, VI
- **Would settle it:** As for D-02 and D-05.
- **Summary:** The model omits the drive limit of the film and uses the zero-field inductance.

### E-09: Inductance rises with field

**Check.** The cited nanowire study attributes a quadratic resonance shift with field to increased kinetic inductance [C-004]; β ∝ 1/L in this circuit. It does not itself discuss reflectometry coupling.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-004
- **Summary:** The cited work shows the field-induced shift; the coupling consequence follows from the circuit.

## Group E summary

- Verdicts: 3 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
