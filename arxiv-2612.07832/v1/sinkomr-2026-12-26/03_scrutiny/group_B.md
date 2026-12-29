# Group B

### B-01: Filter cutoffs

**Check.** Fig. 3(a,b) shows measured and simulated curves overlaid; the −3 dB marks agree to within the plot reading (±0.2 GHz). Simulated cutoff numbers for the test structures are not printed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Overlay agrees; simulated values for these structures not printed.

### B-02: Mismatch accounts for filter loss

**Check.** A 0.02 dB average difference between |S21| loss and −10 log10(1−|S11|²) is stated but not plotted; a dielectric loss tangent of 1e-3 in a few lumped capacitors would give a loss of that order, so 'mismatch dominates' is consistent. Calibration residuals are not given (P-4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with expectation; the comparison is stated, not plotted.

### B-03: DC block performance

**Check.** Fig. 3(c) shows the cutoff near 0.7 GHz and flat transmission above 4 GHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Read directly from Fig. 3(c).

### B-04: Simulated diplexer performance

**Check.** A stated EM-simulation result (Fig. 3(d)) with parameters validated on the two-port test structures. Return loss 10.7 dB gives 0.39 dB mismatch loss, as quoted. The three-port device was not measured, which the paper says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Correct as a simulation result; not measured on the three-port part.

### B-05: Amplifier with integrated diplexers and bias tees

**Claim (verbatim).** "we demonstrate a three-wave-mixing KI-TWPA based on a dispersion-engineered artificial transmission line with fully integrated on-chip diplexers and bias tees."

**Internal evidence.** Fig. 1(e–g) shows the networks on the 7 × 7 mm chip. App. H and Fig. 12 show pump and dc arriving on separate lines and combined on chip. Fig. 5 shows gain under those conditions, with the unpumped state and a through line as references (P-6).

**Literature.** Earlier 3WM kinetic-inductance TWPAs integrated bias tees and a directional coupler on chip [C-001]; a 4WM Josephson TWPA integrated diplexers [C-002]. Neither affects whether this device was demonstrated.

**Alternatives.** Gain from off-chip parts is excluded by the wiring of Fig. 12.

**Standard practice.** The networks are not characterized as built (three-port, at 10 mK): pump leakage to the signal ports, which the introduction raises, is not measured. That is optional for this claim.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Gain is measured with pump and dc applied through the on-chip networks.

## Group B summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05
- Registry changes made in this phase: none
