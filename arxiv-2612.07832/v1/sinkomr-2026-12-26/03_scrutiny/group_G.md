# Group G

### G-01: Gain expansion 7 to 11 dB

**Check.** Fig. 6(c): about 10.1 to 21.3 dB at −48.5 dBm and 15.2 to 22.5 dB at −47.5 dBm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Read directly from Fig. 6(c).

### G-02: Distance from pump-depletion limit

**Check.** With the small-signal gains of Fig. 6(c) the arithmetic gives 26–29 dB, and Pp/(4G0) is as in [14] [C-007], which derives it for no loss and perfect phase matching. In this device the gain at the onset of compression is about 22 dB and the internal parametric gain larger still, so the margin is roughly 16–22 dB using the true gain at compression, and about 11–13 dB using the small-signal on-off gain (true gain plus 16.8 dB). A margin remains under these estimates.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007; paper: Fig. 6(c)
- **Would settle it:** A pump-depletion estimate with distributed loss and the gain at the compression point.
- **Summary:** Numbers follow from small-signal true gain, which understates the pump conversion in a lossy, gain-expanding line.

### G-03: TLS model reproduces gain expansion

**Check.** Fig. 6(c) curves follow the data up to −110 dBm with the quoted deviations; TLS parameters come from zero-bias sweeps. Gss is set from the low-power data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A real parameter-transfer test that the data pass.

### G-04: Linear range ends near −120 dBm

**Check.** Fig. 6(c): +1 dB near −120 dBm for all three pump powers. This is a narrow linear range that the abstract does not mention.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Read directly from Fig. 6(c).

## Group G summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: G-03
- Registry changes made in this phase: none
