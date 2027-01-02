# Group D: Coherence

### D-01: Coherence to room temperature, up to 50 us

**Claim (verbatim).** "Coherent transport persists to room temperature, with coherence times up to 50 µs." (Abstract, p. 1)

**Internal evidence.** The only time-domain plot is Fig. 4. Its envelope falls from about 0.33 to 0.09 peak-to-peak between 3 and 51 us and to about 0.03 at 99 us: a 1/e time near 35-40 us (this review's reading). The text gives 18 us at low drive frequency and 7 us at 20 MHz; the caption speaks of '50 us in optimized devices' and of coherence exceeding 70 us. No data, device or fit for 50 us is shown. No temperature series supports 'persists to'.

**Literature.** Charge qubits in GaAs double dots at millikelvin show coherence of about 1 ns to 7 ns (C-006, C-007). The claim exceeds these by some 1e4 with a 300 K bath.

**Alternatives.** A decaying oscillation from circuit ringing, a slow instrumental beat or processed/synthesized trace; none excluded.

**Standard practice.** Ramsey or echo, fits with uncertainties, repeats across devices, instrument-only control.

**Strongest reading.** A damped oscillation is plotted out to 100 us.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4; p. 10; C-006; C-007
- **Would settle it:** Raw pulsed data with the pulse sequence, a device-removed control and fitted decay times.
- **Summary:** No data show 50 us; the text, caption and figure disagree, and the value is orders beyond known charge coherence.

### D-02: Oscillation period 66 ns at 15 MHz

**Claim (verbatim).** "with a characteristic period of approximately 66 ns at 15 MHz" (p. 10)

**Internal evidence.** Every 5 us inset of Fig. 4 holds about 6.5-7 periods, a period near 0.75 us. A 66 ns period would give about 76 periods per inset. 66 ns is 1/(15 MHz), the drive period, not a Rabi period. The figure does not state its drive frequency.

**Literature.** A Rabi period is set by drive amplitude, not equal to the drive period.

**Alternatives.** The figure could be at another, unstated drive; no 15 MHz data are shown. The text places the drives at 5-20 MHz, and a 0.75 us period matches the drive period of none of them.

**Standard practice.** Show the trace the number comes from.

**Strongest reading.** The plotted trace has a period of about 0.75 us.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4 insets
- **Would settle it:** The trace at 15 MHz.
- **Summary:** The plotted oscillation period is about 0.75 us, over ten times the stated 66 ns.

### D-03: Oscillations persist beyond 70 us

**Claim (verbatim).** "Clear sinusoidal oscillations persist up to pulse durations exceeding 70 μs" (p. 10, Fig. 4)

**Internal evidence.** The 70-75 us inset shows an oscillation of peak-to-peak about 0.04-0.05 in the plotted units. This is a statement about the trace; its meaning is judged in D-05 and its noise and provenance are not documented.

**Literature.** Not needed.

**Alternatives.** Judged in D-05.

**Standard practice.** Noise level and raw data would be good to have.

**Strongest reading.** As written, for the plotted trace.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** The plotted trace oscillates past 70 us.

### D-04: T2 exponential in drive frequency

**Claim (verbatim).** "T2 decreases from ~18 μs at lower drive frequencies to ~7 μs at 20 MHz, following an exponential dependence consistent with T2 ∝ exp(-f/f0) where f0~15MHz" (p. 10)

**Internal evidence.** The text refers to a 'coherent time T2 panel' that is not in the paper. No points, fit or uncertainties are given.

**Literature.** Not needed.

**Alternatives.** Cannot be assessed.

**Standard practice.** Show T2 against f with errors.

**Strongest reading.** None.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 10; no such panel in Fig. 4
- **Would settle it:** The T2(f) data and fit.
- **Summary:** The panel the text describes is missing.

### D-05: Rabi oscillations of two-level systems

**Claim (verbatim).** "Coherent control of these quantum islands is demonstrated in the time domain. Rabi oscillations are observed as a function of microwave pulse duration τ at drive frequencies between 5 and 20 MHz." (p. 10; Fig. 4; Conclusion)

**Internal evidence.** One trace (drive frequency unstated). No pulse sequence, readout method, power dependence, detuning dependence, chevron, level splitting or instrument control. A 5-20 MHz drive is far below kT/h = 6 THz, so level populations of any splitting near the drive are thermally equal without a stated initialization.

**Literature.** The cited charge-qubit experiments show oscillations in GaAs double dots at about 80-100 mK electron temperature, with pulse amplitude and detuning studies and ns coherence (C-006, C-007). They do not support transfer to this system.

**Alternatives.** Ringing or beating in the pulse/RF chain, lock-in or sampling artefacts.

**Standard practice.** Rabi frequency proportional to drive amplitude; detuning dependence; the same pulses without the device (P-15).

**Strongest reading.** A damped periodic trace is plotted against pulse duration.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4; C-006; C-007
- **Would settle it:** Power and detuning dependence plus a device-removed control.
- **Summary:** None of the tests that identify Rabi oscillations is shown.

### D-06: Phase-coherent single-channel transport

**Claim (verbatim).** "discrete ~1 fF single-channel capacitance steps resolved by SGM, confirm phase-coherent single-channel transport" (p. 3)

**Internal evidence.** Rests on C-04 and C-05, neither of which has data.

**Literature.** See C-008, C-009.

**Alternatives.** Ordinary diffusive conduction (Fig. 5c is linear and highly conducting).

**Standard practice.** Conductance quantization or interference with temperature dependence.

**Strongest reading.** None.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-04, C-05
- **Basis:** paper: p. 3; Fig. 5c
- **Would settle it:** The data for C-04 and C-05.
- **Summary:** Both inputs are unmeasured.

## Group D summary

- Verdicts: 1 Supported, 0 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
