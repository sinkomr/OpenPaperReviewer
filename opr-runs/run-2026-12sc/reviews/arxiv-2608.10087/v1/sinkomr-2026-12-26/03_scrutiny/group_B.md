# Group B: Hysteresis observations

### B-01: Sweep-direction differences show memory

**Claim (verbatim).** "we observe significant differences between Pe,↑ and Pe,↓ (clearly visible for Vg ≲ 0V in Fig. 1 (c)), indicating memory effects in the defect environment [22]." (p. 2, Fig. 1c)

**Internal evidence.** Fig. 1c and the difference map of Fig. 2c show paired positive and negative bands for TLS-1 and TLS-2. In Fig. 2d the dip moves by about 0.75 V (-0.6 V up, +0.15 V down).

**Literature.** Meißner et al. reported hysteresis of individual defect energies caused by slow fluctuators, under strain tuning [C-001]; Lisenfeld et al. state that such hysteresis may appear in electric-field sweeps [C-003].

**Alternatives.** A timing offset between the voltage ramp and the readout, or an RC lag of the gate line, would shift every resonance, by opposite amounts in the two directions. In Fig. 2d,e other dips in the same window coincide, so this is excluded for the shifted resonances. Slow drift is excluded because directions alternate within each cycle.

**Standard practice.** The paper does not describe the check on the gate-voltage offset beyond using the periodicity of Pe (P-8); the unshifted neighbouring dips serve as the control.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1c, 2c-e
- **Summary:** Large direction-dependent shifts appear for two resonances while neighbouring resonances coincide, which excludes a global timing or voltage lag.

### B-02: All strongly coupled TLS show history dependence

**Claim (verbatim).** "Strongly coupled TLS defects reproducibly exhibit history-dependent resonance voltages" (Introduction, p. 1)

**Internal evidence.** Fig. 2c shows clear hysteresis for two defects. Fig. 2d,e show neighbouring dips that coincide in the two directions, and Fig. 2a,b contain other dark traces with little or no contrast in Fig. 2c.

**Literature.** No outside source bears on this statement about the present device.

**Alternatives.** A defect with no nearby charge fluctuator would show no hysteresis, which the proposed mechanism itself predicts.

**Standard practice.** A count of resonances examined and of those with a resolved shift, with the detection threshold, would be expected (P-6).

**Strongest reading.** At least two strongly coupled defects on this device show reproducible history-dependent resonance voltages.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Would settle it:** A table of all resolved resonances with their up-down voltage difference and its uncertainty.
- **Summary:** Shown for TLS-1 and TLS-2; other strong resonances in the same maps show no resolved shift and no count is given.

### B-03: Hysteresis persists for hours

**Check.** Fig. 2c shows the paired bands of TLS-1 and TLS-2 across tens of hours in both records.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Summary:** Fig. 2c shows paired bands over both the 60 h and the 50 h records.

### B-04: Same TLS crosses twice in one direction

**Claim (verbatim).** "the same TLS crosses the qubit resonance twice in one sweep direction but only once in the opposite direction, producing three dips in Pe." (Reappearance hysteresis, p. 2; Figs. 2e, 3)

**Internal evidence.** Fig. 2e shows two dips in the up sweep and one in the down sweep. Fig. 3 shows the double trace in the down sweep before 35 h and in the up sweep after 35 h, with correlated slow wander.

**Literature.** No outside source is needed for the observation.

**Alternatives.** Two different defects, one visible only in one direction, would not be expected to share the slow wander. The lower trace at 24-31 h is flatter than the upper one, which the paper explains as a dip cut off at a switching threshold.

**Standard practice.** A correlation coefficient between the two traces would make the identification quantitative; it is optional.

**Strongest reading.** The claim as written, for TLS-1.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2e, 3
- **Summary:** Three dips are resolved, and the two traces in Fig. 3a above 35 h wander together, as one defect would.

### B-05: Probabilistic switching depends on sweep rate

**Claim (verbatim).** "These events are absent from the faster-sweep data at Te < 60 h and appear in the slower-sweep data at Te > 80 h. This indicates sweep-rate-dependent switching" (Probabilistic hysteresis, p. 3)

**Internal evidence.** Fig. 2f shows the events in one hour of 10 V/s data. No 50 V/s panel or event count is given.

**Literature.** No outside source bears on it.

**Alternatives.** The 50 V/s and 10 V/s records are 20 h or more apart, in which TLS-1 and TLS-2 jumped several times, so a change of the fluctuator could produce the same contrast. Fig. 4 interleaves six rates and removes this confound.

**Standard practice.** Event counts per sweep for both rates would be the normal report.

**Strongest reading.** Sweep-rate-dependent switching, carried mainly by Fig. 4 rather than by the comparison quoted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2f, 4b,d
- **Summary:** The two-epoch comparison is confounded with time and gives no counts, but the interleaved data of Fig. 4 establish the rate dependence.

### B-06: Similar behaviour in TLS-2 and others

**Claim (verbatim).** "similar behaviour is seen for TLS-2 as well as other TLS." (Phenomenological mechanism, p. 4)

**Internal evidence.** Only TLS-1 is analysed in Figs. 3 and 4. Fig. 2c shows conventional hysteresis for TLS-2. No data are shown for other defects. The paper says (p. 2) that hysteresis is visible for other, more weakly coupled defects but is harder to resolve.

**Literature.** No outside source bears on it.

**Alternatives.** Not applicable.

**Standard practice.** The examples of the other behaviours, or a supplement, would be expected (P-6).

**Strongest reading.** TLS-2 shows conventional hysteresis.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2-4
- **Would settle it:** Maps and rate-dependent probabilities for TLS-2 and the other defects referred to.
- **Summary:** Conventional hysteresis is shown for TLS-2; reappearance and rate dependence are not shown for TLS-2 or any other defect.

### B-07: Joint jumps of TLS-1 and TLS-2

**Check.** Coincident jumps of both traces are visible near 24, 35, 41 and 118 h, with other lines unbroken, which argues against a gate-voltage offset. Some jumps are not shared (near 8.5 h and 84 h). "Consistent with" is the right strength.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b
- **Summary:** Jumps coincide near 24, 35, 41 and 118 h while narrow neighbouring lines continue; not every jump is shared.

## Group B summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-04
- Registry changes made in this phase: none
