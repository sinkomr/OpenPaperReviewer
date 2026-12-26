### C-01: BRAM binds

**Check.** Table 3 percentages recompute (1008/1080 = 93.3 %); BRAM and DSP ratios 5.9 and 7.3 recompute (P-7).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Table 3 is self-consistent.

### C-02: 82 W, 20 mW per tone

**Check.** 82 W / 4096 = 20.0 mW; a single wall-meter reading without uncertainty, including idle draw (P-2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Arithmetic follows from Table 4.

### C-03: Power rise as expected

**Claim (verbatim).** "Gen2’s roughly two-fold increase in power is consistent with expectation: relative to Gen1, it doubles the instantaneous bandwidth and datapath width" (Sec. 4, p.9)

**Internal evidence.** 82 W against under 40 W is 2.05 times. Tone capacity exercised also rose little or none per watt: about 20 mW per tone now against under 10 mW for Gen1.

**Literature.** The Gen1 figure is a measured 37.8 W for 4 x 1000 tones on a prototype [C-005]; the reference list gives it the arXiv identifier of another paper (ref. 19).

**Alternatives.** Higher power may come from the synthesizer rather than bandwidth; no breakdown is given.

**Standard practice.** P-7: no expectation is calculated.

**Strongest reading.** Gen2 draws about twice Gen1 power at a similar number of loaded tones.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 4; C-005
- **Would settle it:** A power estimate per block for both builds.
- **Summary:** Per-tone power doubled; no quantitative expectation is given.

### C-04: Faults at full load

**Check.** A direct report of the authors own observation, with the cause stated as unknown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Reported as a limitation.

### C-05: 16 MB/s payload

**Check.** 4096 tones x 488.28 Hz x 8 bytes = 16 MB/s, assuming 32-bit I and Q; at the stated capacity of 8192 tones it is 32 MB/s (P-7).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2, Table 1
- **Would settle it:** State the tone count and word size.
- **Summary:** Figure corresponds to 1024 tones per chain, not the 2048 capacity.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
