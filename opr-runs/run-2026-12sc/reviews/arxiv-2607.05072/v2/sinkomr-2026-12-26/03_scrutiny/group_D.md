# Phase 3: Group D: Benchmarking errors and their origin

### D-01: Non-local error of 1.6% per gate

**Claim (verbatim).** "reveal that, when scaling to many qubits, the DAC’s performance may be limited by a non-local, DAC-induced phase error of 1.6% per gate" (Abstract; Sec. IV; Fig. 6b)

**Internal evidence.** Sec. IV: 0.25 ± 0.49% below and 1.6 ± 0.60% above threshold. 1.6% is the above-threshold total; the part that appears on crossing threshold is 1.35%. Adding the two uncertainties in quadrature gives ± 0.77% (1.7 standard errors), but both values share one reference decay, so this probably overstates the uncertainty of the difference; in Fig. 6b the above-threshold decay is visibly faster than the other two. IRB returns an average gate error and does not by itself say it is phase. A fit of the plotted points gives p_ref 0.937, p_below 0.934, p_above 0.919; see D-02 for the conversion.

**Literature.** IRB carries systematic bounds [C-002]; one established way to isolate crosstalk is to compare driven and undriven cases [C-009].

**Alternatives.** The above-threshold runs also use a larger pulse on the shared line: direct flux or capacitive crosstalk, or heating, from the input pulse itself would scale smoothly with amplitude. Two amplitudes (values not stated) cannot separate a step at threshold from a smooth rise. Drift between runs is not addressed.

**Standard practice.** P-13: no amplitude series or line-only control.

**Strongest reading.** With DACs firing, an unconnected ancilla showed a higher idle error than with the drive below threshold.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, Fig. 6b; C-002
- **Would settle it:** Ancilla IRB against drive amplitude on both sides of threshold, and with a line carrying the same pulses but no DACs, with all decay parameters reported.
- **Summary:** An ancilla idle error rises above threshold by about 1.4%; that it is phase error, caused by DAC firing, of 1.6% magnitude, is not isolated.

### D-02: Quoted benchmarking infidelities

**Claim (verbatim).** "Compared to the DAC S-gate IRB infidelity of 1.9±0.4%" (Sec. IV; Fig. 6)

**Internal evidence.** Fit of the digitized points (A p^m): S data p_ref = 0.960, p_int = 0.936. The interleaved formula r = (1 - p_int/p_ref)/2 [C-002] gives 1.2%; 1 - p_int/p_ref gives 2.5%. A weighted fit gives 1.2% and 2.3%. Ancilla: (1 - p/p_ref)/2 gives 0.16% below and 0.96% above, against legends 0.3% and 1.6%. Digitization uncertainty on each ratio is about 0.3%. Character RB can combine several decay parameters [C-003]; only one per condition is plotted, so the quoted values may be right and cannot be checked.

**Literature.** No outside source bears on it beyond those cited; [33], [34] not needed for the verdict.

**Alternatives.** None that changes the verdict beyond what is said above.

**Standard practice.** P-11, P-12.

**Strongest reading.** The errors are of order 1-2%.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; C-002; C-003
- **Would settle it:** State the gate set, character group, every fitted decay and the fidelity formula.
- **Summary:** The estimator is not stated, and the standard single-qubit formula applied to the plotted decays does not return 1.9%.

### D-03: Most DAC-pulsing error is non-local

**Claim (verbatim).** "most of the error associated with pulsing the DACs was observed to come from triggering DACs that are not directly connected to the measured qubit." (Sec. IV)

**Internal evidence.** 1.6 ± 0.6% (ancilla) against 1.9 ± 0.4% (DAC qubit) is compatible with 'most', and also with a local share of up to about 1%. Subtracting the below-threshold 0.25% lowers the ancilla figure further.

**Literature.** No outside source bears on it beyond those cited; none cited.

**Alternatives.** Different qubits can differ in sensitivity to crosstalk; an ancilla is a proxy, not a measurement of the non-local share on the target.

**Standard practice.** See checklist items P-5, P-13.

**Strongest reading.** An error of similar size appears on a qubit with no DAC.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, Fig. 6
- **Would settle it:** Fire the connected DAC alone and the others alone on the same qubit.
- **Summary:** Ancilla and connected-qubit errors are comparable, but they are different qubits and other DACs were never switched off.

### D-04: Gate error independent of hold time

**Claim (verbatim).** "showing that the gate errors were independent of the DAC hold time." (Sec. IV)

**Internal evidence.** If the error were proportional to hold time and T used half the S hold time, T would give about 0.95%. Measured 1.8 ± 0.7% differs from that by 1.2 standard errors. T's hold time is not stated. Two points with these errors allow strong dependence.

**Literature.** No outside source bears on it beyond those cited; none cited.

**Alternatives.** None that changes the verdict beyond what is said above.

**Standard practice.** See checklist items P-2, P-7.

**Strongest reading.** No difference between S and T errors was resolved.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV
- **Would settle it:** Benchmark at several hold times spanning a factor of several, with uncertainties small compared with the differences.
- **Summary:** The S and T values cannot distinguish no dependence from error proportional to hold time.

### D-05: Error originates at the pulse edges

**Claim (verbatim).** "the data indicates that they are generated from the rising and falling edges of the DAC." (Sec. IV)

**Internal evidence.** It follows from hold-time independence, which is not established. Sec. IV also cites agreement, within error bars, with the ancilla idle error; that is another qubit at one hold time, so it does not test hold-time dependence either.

**Literature.** No outside source bears on it beyond those cited; none cited.

**Alternatives.** Hold-time-dependent sources (flux noise, amplitude or timing jitter) and constant calibration error are not separated.

**Standard practice.** See checklist items P-5, P-7.

**Strongest reading.** Some error is present that appears when the DACs fire.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV
- **Would settle it:** Vary hold time at fixed edges, and edge rate at fixed hold time.
- **Summary:** It follows only from hold-time independence, which is not established.

### D-06: Phase noise dominates gate errors

**Claim (verbatim).** "we determined that phase noise dominated our gate errors." (Sec. V)

**Internal evidence.** The remainder after subtracting excitation is assigned to phase by elimination. Sec. IV itself lists constant 'tune-up' imprecision as a source, which is not phase noise. The T-gate Ramsey of Sec. IV would bear on phase error directly, but its data are not shown.

**Literature.** No outside source bears on it beyond those cited; none cited.

**Alternatives.** None that changes the verdict beyond what is said above.

**Standard practice.** See checklist items P-5, P-7, P-14.

**Strongest reading.** Ground-state excitation is a small fraction of the measured gate error.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV-V
- **Would settle it:** An error budget from purity benchmarking and leakage benchmarking.
- **Summary:** Excitation is small, but relaxation data are not shown, leakage is not measured and coherent angle error is not separated from noise.

### D-07: T gate infidelity

**Claim (verbatim).** "we measured a DAC T-gate infidelity of 1.8±0.7%" (Sec. IV)

**Internal evidence.** Sec. IV describes a Ramsey experiment with a variable number of T gates, and says the T fidelity 'was estimated from analysis of the Ramsey and DAC-induced excitation/relaxation experiments'. No decay, fit or error propagation is shown, and it is not an interleaved benchmark like the S value.

**Literature.** No outside source bears on it beyond those cited; none cited.

**Alternatives.** None that changes the verdict beyond what is said above.

**Standard practice.** See checklist items P-2, P-6.

**Strongest reading.** An estimate of order 2% was obtained.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV
- **Would settle it:** Give the analysis, data and error propagation.
- **Summary:** The value is estimated from Ramsey and excitation/relaxation experiments; neither the data nor the analysis is shown.

### D-08: Simulation identifies the culprit

**Claim (verbatim).** "In simulation, we identified the likely culprit of this noise as JJ superconducting phase oscillations within the middle of the DACs." (Sec. V)

**Internal evidence.** Sec. IV says 'Simulations indicate that the phase noise may originate' in the middle junctions and 'we hypothesize'; the conclusion says 'identified the likely culprit'. Fig. 2 shows plasma resonances of those junctions in the drive-to-load transfer function, not their coupling to a qubit. The same section says modelling how 1-300 GHz EMI crosses the chip 'was beyond the scope of our initial demonstration'.

**Literature.** No outside source bears on it beyond those cited; none cited.

**Alternatives.** Drive-line crosstalk, ground-plane currents, heating or quasiparticles would also give an above-threshold or amplitude-dependent ancilla error.

**Standard practice.** See checklist items P-5, P-7.

**Strongest reading.** Mid-DAC plasma modes exist in simulation and are a hypothesis for the source.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV-V, Fig. 2
- **Would settle it:** Show the time-domain oscillations, their coupling to a qubit and the resulting error, or build the shunted chip.
- **Summary:** No simulation couples mid-DAC oscillations to a qubit, and Sec. IV says modelling the EMI was beyond scope.

### D-10: Fidelity will approach single-DAC value

**Claim (verbatim).** "As these non-local EMI are mitigated, the gate fidelity is expected to approach the simulated single-DAC fidelity." (Sec. V)

**Internal evidence.** The model includes one resistor's Johnson noise and leakage; it gives 4e-6 against a measured 1-2%, a factor of several thousand, and omits qubit decoherence (about 0.07% per 5.6 ns from T1 = 8 µs). The paper states some conditions: Sec. IV says reaching the simulated fidelity also needs 20 ps timing or a tunable coupler, and Sec. V sets intrinsic qubit noise aside. It does not address that the model already misses the measured excitation about tenfold, or that the non-local origin is untested.

**Literature.** No outside source bears on it beyond those cited; none cited.

**Alternatives.** None that changes the verdict beyond what is said above.

**Standard practice.** See checklist items P-15.

**Strongest reading.** Removing non-local error would lower the total error by some amount not measured here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 5, 6, 8
- **Would settle it:** Measure a single-DAC chip.
- **Summary:** The single-DAC model underestimates measured excitation and leaves out most error sources, so agreement after mitigation is not shown.

## Group D summary

- Verdicts: 0 Supported, 3 Partially Supported, 5 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
