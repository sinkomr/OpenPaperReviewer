## Group D: Logic operation

### D-01: AND and NAND gates

**Claim (verbatim).** "We demonstrate the room-temperature field-free, low-power AND and NAND logic gate operations utilizing the left and right crosses of the Fe3GaTe2/Pt device" (p. 4; Fig. 3a,b)

**Internal evidence.** Fig. 3a,b: each input combination is followed by five identical readings at normalized RH = ±1, in one device. The loop amplitudes behind the normalization are those of Fig. 1g, a few percent of the full Hall step (B-01). No ohm values, read margin, error rate or number of repeated cycles is given. Current margins are consistent: 4.3 mA (both inputs) exceeds the ≈3-3.5 mA loop edges and 2.15 mA does not.

**Literature.** None needed.

**Alternatives.** Partial domain switching read with offset subtraction; margin could vary between cycles.

**Standard practice.** P-7, P-8, P-13, P-15.

**Strongest reading.** Proof of principle: two summed 2.15 mA pulses toggle a small Hall signal and one does not, giving AND and NAND truth tables at room temperature without field.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1f,g, 3a,b
- **Would settle it:** Raw RH in ohms over many random input cycles with error rate.
- **Summary:** Truth tables are shown for a few-percent partial-switching signal on one device.

### D-02: initialization currents

**Check.** Fig. 3b arrows and data: positive current takes "1" to "0" and negative current takes "0" to "1" in the right cross. The NAND idle state "1" therefore needs -4 mA, not +4 mA as written.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b; p. 4
- **Would settle it:** Correct the sign.
- **Summary:** NAND initialization sign disagrees with Fig. 3b.

## Group D summary

- Verdicts: 0 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
