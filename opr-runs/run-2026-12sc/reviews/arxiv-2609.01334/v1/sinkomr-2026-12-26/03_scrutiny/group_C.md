### C-01: Preparation is the reciprocal of readout, so 10 ns

**Claim (verbatim).** "Preparation of the |1⟩ state was essentially the reciprocal operation to readout in this scheme and thus could be performed in only 10 ns." (Sec. I, p. 1)

**Internal evidence.** Fig. 2A shows four legs: anneal, Δ pulse, unanneal, Δ return. Only the unanneal is the reverse of readout. Fig. 2C gives no separate preparation-duration sweep.

**Literature.** Not applicable.

**Alternatives.** The paper says 'could be performed', and Fig. 2C's caption gives about 10 ns for both operations. The Δ steps might be fast or overlapped, or the first anneal done in advance; none of this is stated or timed.

**Standard practice.** Total sequence time is the usual quantity (P-13).

**Strongest reading.** The swap leg of preparation can be about as fast as the readout ramp.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2A, Fig. 2C
- **Would settle it:** The measured total duration and error against each leg's duration.
- **Summary:** Reciprocity covers one leg; the sequence is longer than 10 ns unless legs are shown to overlap.

### C-02: |1⟩ prepared and read with high fidelity

**Check.** Fig. 2B shows the |1⟩ signal near 0.99 over a window and near the |0⟩ curve's complement, and the time-dependent simulation follows it, with the prep-to-measure delay as the only free parameter.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2B
- **Summary:** Measured and simulated curves agree and show high |1⟩ SPAM fidelity.

### C-03: Wide margins in all pulse parameters

**Check.** Only the Δ amplitude (Fig. 2B) and the anneal duration (Fig. 2C) are swept. No data on pulse timing offset or on CQ frequency (P-4).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2B, Fig. 2C
- **Would settle it:** Sweeps of the other pulse parameters and of CQ frequency.
- **Summary:** Margins are shown for amplitude and duration, not for 'all' parameters or CQ frequency.

### C-04: Higher excited states

**Check.** Fig. S2C shows a CQ prepared mostly in |2⟩ (about 0.9) and decaying through |1⟩. |3⟩ appears only as a small population (about 10^-2); its preparation is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S2B, C
- **Would settle it:** A |3⟩ preparation trace.
- **Summary:** |2⟩ preparation is shown; |3⟩ and above are not.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: splits or merges, or none: none
