# Group D: Gates and flux pulses

### D-01: Single-qubit gate error

**Claim (verbatim).** "achieve single-qubit gate errors of 6 × 10⁻⁴" (Abstract; Sec. IV, Fig. 5a)

**Internal evidence.** 6.7e-4 per Clifford / 1.125 = 5.96e-4. Fig. 5a shows the decay to 2000 Cliffords. Sequence and shot numbers are not stated.

**Literature.** None needed.

**Alternatives.** Leakage is not reported separately; at 48 ns with DRAG it is normally small, unverified here.

**Standard practice.** One qubit, one bias point, isolated gates (P-11); the abstract does not say so.

**Strongest reading.** 6e-4 on QB2 at its lower flux-insensitive point.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a; App. E
- **Summary:** RB on QB2 at 4.30 GHz gives 6.0(4)e-4.

### D-02: Gate error against reference device

**Check.** C-001 reports 5.0(2)e-4 and 7.4(1)e-4. Those were benchmarked simultaneously on two qubits; the value here is for one qubit, which is a small mismatch in conditions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. IV; C-001
- **Summary:** Ref. 45 reports exactly these values.

### D-03: Decoherence limit

**Check.** t/(6 T1) + t/(3 T2e) = 1.73e-4 + 2.63e-4 = 4.36e-4 for t = 48 ns.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: App. E
- **Summary:** Recomputes to 4.36e-4.

### D-04: Flux-pulse fidelity

**Claim (verbatim).** "This is comparable to the 0.1 % reported for a conventional flux line [60], so the XYZ line is compatible with these flux pulses." (Sec. IV; App. E)

**Internal evidence.** Point-wise rms 2.3 MHz (0.36 %) with 1.4 MHz mean point uncertainty; largest 10 ns average 0.13 %; one 100 ns pulse, excluding the first 6 and last 4 ns.

**Literature.** C-006: deviation below 0.1 % from about 15 ns after the edge, tested with a -738 MHz pulse and long time scales.

**Alternatives.** Residual long-time tails (microseconds) are not tested here.

**Standard practice.** Same metric and time span (P-13).

**Strongest reading.** Residuals of order 0.1 to 0.4 % on a 100 ns pulse; two-qubit gate performance is not tested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. E; C-006
- **Would settle it:** Cryoscope over tens of microseconds with the Ref. 60 metric, or a two-qubit gate.
- **Summary:** The 0.1 % of Ref. 60 is a bound on deviations after 15 ns; here it is met only after 10 ns averaging and by eight of nine windows.

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
