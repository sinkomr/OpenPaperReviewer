# Phase 3: Group F: Architecture and capability claims

### F-01: Controllable by CMOS

**Claim (verbatim).** "we demonstrate the design, test, and simulation of a proof-of-principle CMOS-controlled superconducting soliton DAC" (Sec. I; abstract "can be controlled by CMOS")

**Internal evidence.** Sec. V says the chip was controlled by an AWG. The 340 µA threshold is within ordinary CMOS output currents, so compatibility is plausible.

**Literature.** No outside source bears on it beyond those cited; none cited.

**Alternatives.** None that changes the verdict beyond what is said above.

**Standard practice.** See checklist items P-7.

**Strongest reading.** The DAC was driven by room-temperature electronics with voltage pulses.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV-V
- **Would settle it:** Drive the DAC from a cryo-CMOS output and report amplitude, noise and dissipation.
- **Summary:** The drive was a room-temperature AWG; no cryo-CMOS or integrated CMOS source was used.

### F-02: Fixed-time gate robust to fabrication variance

**Claim (verbatim).** "allowing the DAC to perform a fixed-time, high-fidelity gate that’s robust to fabrication variance or flux offsets in the quantum circuit." (Abstract)

**Internal evidence.** Sec. IV states the fixed mutual was used ('In design, a DC-controlled tunable coupler would replace the fixed mutual'), the abstract's last sentence speaks of how to incorporate the coupler, and Sec. I calls the architecture a proposal. The third abstract sentence still words it as a capability. Not marked headline: the title and demonstrated results do not rest on it.

**Literature.** No outside source bears on it beyond those cited; none cited.

**Alternatives.** None that changes the verdict beyond what is said above.

**Standard practice.** See checklist items P-4, P-7.

**Strongest reading.** A tunable coupler is a proposed way to trim the phase.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV ("In design, a DC-controlled tunable coupler would replace the fixed mutual")
- **Would settle it:** Build the coupler and show calibrated gates across qubits with a fixed pulse.
- **Summary:** No tunable coupler was built or simulated, and no robustness to variance was tested.

### F-03: Flux set by hold time

**Claim (verbatim).** "The analog flux output by the DAC can be easily controlled by varying the soliton hold time" (Abstract)

**Internal evidence.** Hold time changes the integrated flux (phase), not the flux amplitude.

**Literature.** No outside source bears on it beyond those cited; none cited.

**Alternatives.** None that changes the verdict beyond what is said above.

**Standard practice.** See checklist items P-3, P-6.

**Strongest reading.** Accumulated phase can be adjusted through hold time.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV
- **Would settle it:** Show phase against hold time and amplitude.
- **Summary:** Hold time sets accumulated phase by construction, but no calibration curve is shown and the AWG steps were 200 ps.

### F-04: Scalability of the architecture

**Claim (verbatim).** "This approach can be scaled to large numbers of individually-tunable quantum gates by including a DCbiased tunable coupler" (Sec. I)

**Internal evidence.** A proposal whose coupler, memory and addressing were not demonstrated, with a measured non-local error that the paper says may limit scaling.

**Literature.** No outside source bears on it beyond those cited; [19], [20] not needed for the verdict.

**Alternatives.** None that changes the verdict beyond what is said above.

**Standard practice.** See checklist items P-7.

**Strongest reading.** A possible architecture.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. I, IV
- **Would settle it:** Demonstrate a small addressed array with couplers.
- **Summary:** A proposal whose coupler, memory and addressing were not demonstrated, with a measured non-local error that the paper says may limit scaling.

### F-05: Three-shunt design is better

**Claim (verbatim).** "The three-shunt design had slightly higher gate fidelity" (Sec. IV)

**Internal evidence.** No numbers for the single-shunt design are given.

**Literature.** No outside source bears on it beyond those cited; none cited.

**Alternatives.** None that changes the verdict beyond what is said above.

**Standard practice.** See checklist items P-2.

**Strongest reading.** The authors' choice of design is stated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV
- **Would settle it:** Report both fidelities with uncertainties.
- **Summary:** No numbers for the single-shunt design are given.

### F-06: Noisy input becomes clean output

**Claim (verbatim).** "this demonstrates that the DAC turns a noisy classical control pulse at its input into an analog-tunable, smooth, low-excitation, high signal-to-noise waveform" (Sec. V)

**Internal evidence.** The output waveform and its noise were not measured, and no noisy gate pulse was applied.

**Literature.** No outside source bears on it beyond those cited; none cited.

**Alternatives.** None that changes the verdict beyond what is said above.

**Standard practice.** See checklist items P-7.

**Strongest reading.** Below-threshold noise alone did not destroy Ramsey coherence of the DAC-coupled qubit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. V, Fig. 3
- **Would settle it:** Benchmark gates driven by deliberately noisy pulses.
- **Summary:** The output waveform and its noise were not measured, and no noisy gate pulse was applied.

## Group F summary

- Verdicts: 0 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
