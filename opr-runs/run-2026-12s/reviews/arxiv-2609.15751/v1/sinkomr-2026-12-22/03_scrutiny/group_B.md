# Group B

### B-01: Rabi frequency 1.1 MHz

**Check.** The oscillation period in Fig. 1b and the plotted Fig. 2a traces agree with 1.05 to 1.15 MHz. No uncertainty is quoted (P-3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Consistent with the plotted traces.

### B-02: Beating under simultaneous drive

**Claim (verbatim).** "we observe a beating pattern in P2↑ (τ ), with the first node located at τ ≈ 6 µs" (p. 1, Fig. 1b)

**Internal evidence.** Fig. 1b shows the single-drive trace decaying smoothly and the both-driven trace with an envelope minimum followed by revival, near 5 to 6 µs.

**Literature.** Consistent with the ZZ form of exchange under two resonant drives (Eq. (2), checked here).

**Alternatives.** A beat could come from a drive-induced frequency shift or a second spectral component from crosstalk; the dependence of the node on J in Fig. 2 argues for exchange.

**Standard practice.** A single-drive control is shown (P-6). Averaging is unstated (P-17).

**Strongest reading.** Beating appears when both qubits are driven and not when Q2 is driven alone.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b
- **Summary:** The beat is visible against a single-drive control.

### B-03: Node on the scale h/J

**Check.** h/J = 1/0.160 MHz = 6.25 µs; the node is at about 6 µs (arrow drawn near 5.9 µs). The CZ data giving J are not shown, but the claim is only of scale.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed and consistent.

### B-04: Faster decay attributed to heating

**Claim (verbatim).** "we observe a more rapid decay of the Rabi oscillations due to the increased power of the combined microwave pulses heating the device" (p. 2)

**Internal evidence.** Only the faster decay in Fig. 1b. No thermometry, no power dependence and no off-resonant second tone.

**Literature.** Heating by microwave drive is established as a source of frequency shifts [C-003]; that is not a demonstration of its effect on decay here. The same group's earlier study [C-005] found shifts from off-resonant drive comparable with drift.

**Alternatives.** Fluctuations of J or of detuning that smear the beat; entanglement with the unmeasured Q1; drive-induced noise unrelated to temperature. None is tested.

**Standard practice.** An off-resonant second tone of equal power would separate power from exchange (P-7, P-22).

**Strongest reading.** The oscillations decay faster when both drives are on.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1b
- **Would settle it:** Repeat Fig. 1b with the Q1 tone detuned far from resonance at the same power.
- **Summary:** The cause of the extra decay is not tested.

### B-05: Frequency shifts excluded

**Claim (verbatim).** "Since the Rabi frequency remains unchanged, we can exclude a scenario where heating shifts the qubit resonance frequencies" (p. 2)

**Internal evidence.** The argument is that the Rabi frequency is unchanged. For a shift δ much smaller than Ω the Rabi frequency is sqrt(Ω² + δ²): with Ω = 1.1 MHz, δ = 0.1 MHz changes it by 0.4% and δ = 0.2 MHz by 1.6%. No uncertainty on Ω is given that could resolve this. A shift of 0.1 MHz is comparable with J/h = 0.16 MHz.

**Literature.** Known heating shifts can reach the MHz scale [C-003]; MHz shifts would be excluded by this argument, shifts of order 0.1 MHz would not.

**Alternatives.** A residual shift of one or both qubits remains possible; see A-04 on unequal weights.

**Standard practice.** Ramsey or spectroscopy under the second drive measures the shift directly (P-22).

**Strongest reading.** Shifts large compared with about 0.3 MHz (a change in Ω of a few per cent) are unlikely. That the beat comes from exchange is shown separately by the J dependence in Fig. 2, so the narrower statement leaves that conclusion standing.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1b; C-003
- **Would settle it:** Measure both qubit frequencies by Ramsey with the other drive applied.
- **Summary:** An unchanged Rabi frequency is second-order insensitive to shifts of the size that matter.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
