# Group D: CZ gate and error analysis

### D-01: CZ IRB estimate 99.23(15)%

**Claim (verbatim).** "A 45 ns nonadiabatic controlled-Z (CZ) gate achieves an interleaved randomized benchmarking fidelity estimate of 99.23(15)%." (Abstract)

**Internal evidence.** Fig. 3(e) shows reference and interleaved decays with a clear separation. Recomputed: p_int/p_ref = 0.9472/0.9570 = 0.9898, r = 0.75 × (1 - 0.9898) = 0.77%, and the errors on p combine to 0.15%. The statistical error is all that is quoted. The reference decay is fast (p_ref = 0.957, about 3.2% error per two-qubit Clifford), and both curves level off near 0.19-0.20, below 1/4, which suggests (but does not show) population leaving the computational subspace or a readout asymmetry.

**Literature.** The IRB paper gives a systematic bound, Eq. (5) there, min of two expressions [C-001]; its first branch evaluates to about 6% here, so the data alone do not exclude a CZ error well away from 0.77% for unfavourable noise. With leakage, the simple exponential estimator is not sufficient [C-002].

**Alternatives.** Coherent errors or leakage can bias the interleaved ratio either way; nothing in the paper bounds them.

**Standard practice.** State sequences and shots, the IRB bound, and leakage (P-16, P-20, P-21); often an independent cross-check.

**Strongest reading.** As written: it is worded as an IRB estimate, and the fit gives it.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The estimate follows from the fitted decays; systematic bounds and leakage are not addressed.

### D-02: Calibration scans

**Claim (verbatim).** "Population-return and conditional-phase scans identify an operating region that combines return to the computational subspace with a phase near π." (Sec. IV B)

**Internal evidence.** The scans are not shown, and no conditional phase, return probability, coupler flux or qubit flux amplitude is given. The IRB result (D-01) indirectly shows that the pulse acts close to a CZ, since a wrong phase or large leakage would give a much larger interleaved error.

**Alternatives.** None beyond those in D-01.

**Standard practice.** Show the two scans (P-8).

**Strongest reading.** The calibrated pulse behaves as a CZ to about the accuracy IRB reports.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Scans not shown, but IRB indirectly confirms a CZ-like operation.

### D-03: Simulated fidelity against coupler T1

**Claim (verbatim).** "Increasing T1,c from 0.5 µs to 5 µs raises the simulated fidelity from 99.5131(43)% to 99.7984(17)%." (Sec. IV C)

**Internal evidence.** Fig. 3(f) and its legend give these values; model, levels and fitting are stated. The pulse shape and amplitudes are not. Sanity check by this review: for data qubits alone, average CZ infidelity ≈ (2/5) × 45 ns × (1/17.50 µs + 1/25.17 µs) = 0.17%, consistent with the 0.20% left at T1c = 5 µs.

**Literature.** Relaxation-limited fidelity formulae are established.

**Alternatives.** Not applicable to a simulation.

**Standard practice.** P-2: give the pulse.

**Strongest reading.** As written, for the undisclosed pulse.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Values are consistent with a simple relaxation estimate; pulse not given.

### D-04: Coupler relaxation an important limitation

**Claim (verbatim).** "Numerical simulations identify coupler energy relaxation as an important limitation on CZ-gate fidelity and indicate that extending the coupler lifetime can improve gate performance." (Abstract)

**Internal evidence.** Simulated error is 0.318% at T1c = 1.074 µs and 0.202% at 5 µs, so coupler relaxation accounts for roughly 0.12-0.15 percentage points of the measured 0.77 ± 0.15 (about one sixth to one fifth), similar to the data-qubit share. The paper states the 0.45 point gap and attributes it to other errors. The T1c input is not tied to the gate bias, and no measurement varies T1c.

**Literature.** Coupler T1 limiting fast gates is a known mechanism.

**Alternatives.** Dephasing of the flux-sensitive coupler (no T2 given), leakage and calibration error could each be larger (P-7, P-22).

**Standard practice.** An error budget with measured T2 at idle and gate bias.

**Strongest reading.** As written: "an important limitation" in a relaxation-only model, not shown to be the largest.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Model supports a material, not dominant, coupler-T1 contribution.

## Group D summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
