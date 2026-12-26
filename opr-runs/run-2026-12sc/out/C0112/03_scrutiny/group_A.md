# Phase 3: Group A, Architecture, device and circuit model

### A-01: Motivation for reset

**Check.** Established background; the introduction cites leakage and surface-code work. Cited sources were record-checked only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: introduction
- **Summary:** Standard background for error correction.

### A-02: External dissipators expose qubits to noise

**Check.** Ref. [17] (C-006) is an example of an engineered dissipative mode connected through external lines. The body text says "potentially raising", which is the appropriate strength.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: introduction; C-006
- **Summary:** External-port designs exist; noise exposure is a general design concern.

### A-03: Purcell protection and isolation

**Claim (verbatim).** "This architecture provides Purcell protection while isolating the qubits from warmer external circuitry." (Abstract, sentence 4)

**Internal evidence.** Away from resonance T1 becomes nearly frequency independent (p. 3, Fig. 2a, S8), median T1off = 24.6 us. From Eq. (2) with the fitted medians (g/2pi 5.5, kappa_r/2pi 11.0 MHz) at the idle detuning 1.044 GHz, kappa_q = kappa_r (g/D)^2 = 1.9e3 s^-1, a 0.5 ms Purcell limit, far above 24.6 us. So within the model the dissipator does not limit T1. No port connects the terminations to room temperature (Fig. 1c), which is design, not measurement.

**Literature.** The processor design cited for this chip (Ref. [28], C-003) reports an average T1 of 68.8 us on a 72-qubit device, 2.8 times the 24.6 us median here. That is a different chip and study, so it is not a control.

**Alternatives.** 24.6 us could be set by materials and process, by the PdAu deposition and ion milling step, or by the reset line. Nothing in the paper separates these.

**Standard practice.** A comparison without the dissipator, and T2, would show what the added structure costs. That is a different question from the claim, which is about Purcell decay through the dissipator and isolation from external circuitry.

**Strongest reading.** The claim as written: off-resonance suppression of the dissipator's Purcell loss, with on-chip terminations. It does not say that adding the system costs no coherence.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, Fig. 2a, Fig. S8, p. 3; C-003
- **Summary:** Flat off-resonance T1, the model's Purcell limit and on-chip terminations support the claim; the coherence cost of the added structure is not measured.

### A-04: Circuit decay-rate formula

**Check.** Recomputed: 2 (2pi 3.7 GHz)^3 (140 pH)^2 / (pi 50 50) = 6.27e7 s^-1 = 2pi x 9.98 MHz. SM Eqs. (S1)-(S9), including the capacitive form and Cc = M/(Zr R0), are algebraically consistent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (1), SM I
- **Summary:** Derivation and 10.0 MHz design value recompute.

### A-05: Simulation agrees with lumped model

**Check.** 10.0 vs 9.7 MHz at 3.7 GHz; the form kappa = Re Y/C follows Ref. [26] (C-002). Fig. S2 fits M = 132 pH over 1-10 GHz against a design 140 pH, a 6% difference in M (11% in rate).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f, Fig. S2; C-002
- **Summary:** Simulation and model agree at the design point; the Fig. S2 fit uses a slightly smaller M.

### A-06: Tolerance to termination resistance

**Check.** 10 MHz x 50/R0 gives 8.32-12.48 MHz. Recomputing Eq. (S5) over all coupling positions on the 19 mm line gives 8.0-12.4 MHz at 40-60 ohm. R0 at base temperature is not measured; the claim is about the model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (1), Fig. S1
- **Summary:** Recomputes, also for the finite 19 mm line.

### A-07: Termination films

**Check.** PdAu thin-film resistors are used in the cited processes (C-007, C-008). Sheet resistance of this film is not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; C-007; C-008
- **Summary:** Stated fabrication fact; PdAu resistors are established.

### A-08: No extra ports or control

**Check.** The reset is a flux pulse on a tunable transmon and the line ends in on-chip loads. A flux line per qubit and calibration of each reset frequency are still needed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c, Fig. S6
- **Summary:** Reset uses the flux line and a self-terminated line.

## Group A summary

- Verdicts: 8 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
