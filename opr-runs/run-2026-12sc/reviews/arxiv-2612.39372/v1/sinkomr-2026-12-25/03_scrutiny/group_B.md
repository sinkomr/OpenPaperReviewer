# Phase 3: Group B, Operation and margins

### B-01: Two chips operational

**Claim (verbatim).** "Two chips were tested, and both were fully operational." (Sec. IV.A)

**Internal evidence.** The paper says the data presented are from the first chip.

**Literature.** None.

**Alternatives.** None testable.

**Standard practice.** Margins of each tested chip would normally be listed (P-11, P-13).

**Strongest reading.** One chip is documented as operational.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.A
- **Would settle it:** Margins per tap for the second chip.
- **Summary:** No data from the second chip are shown.

### B-02: Data propagation with expected delay

**Check.** 2×90 792 = 181 584; the first edges in Fig. 5 scale with cell number and each trace swings about 250 µV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** Fig. 5 shows the delays and a swing near 250 µV at all seven outputs.

### B-03: Full-register margins

**Claim (verbatim).** "The full register operated with clock margins of about ±35%." (Abstract; Sec. IV.B; Fig. 6)

**Internal evidence.** (3.96−1.92)/(3.96+1.92) = 0.347. Read from Fig. 6 to ±0.02 mA.

**Literature.** The margin method follows [1] [C-001].

**Alternatives.** An output that looks correct by chance is unlikely with a patterned input and a fixed delay.

**Standard practice.** Conditions are stated in the body (4.2 K, 100 kHz, symmetric clock, per-tap converter bias); the test pattern, amplitude step and uncertainty are not, and only one chip is shown (P-2, P-13). These limit how far the figure generalises, not what was measured.

**Strongest reading.** As written, for one chip at 100 kHz. Figs. 7–8 show that the upper end moves between cooldowns (C-04).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6; C-001
- **Summary:** Fig. 6 gives 1.92–3.96 mA, which is ±35%.

### B-04: All junctions functional

**Check.** Every bit passes through all cells with the exact delay (Fig. 5), for the chip shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** A serial register transmits correctly only if every stage does.

### B-05: Lower margin independent of length

**Claim (verbatim).** "The lower margin did not depend on the bit length of the register" (Abstract; Sec. IV.B; Sec. V)

**Internal evidence.** Lower ends 1.90–1.92 mA, within reading error.

**Literature.** None needed.

**Alternatives.** A common limit set by the input end of the register would also give this; the statement is only about length dependence.

**Standard practice.** One chip; amplitude step not stated (P-13).

**Strongest reading.** As written, for this chip.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Summary:** All seven lower ends lie at 1.90–1.92 mA.

### B-06: Upper margin falls with length

**Claim (verbatim).** "the upper margin decreased by about 10% between 936 and 90 792 bits." (Abstract; Sec. IV.B; Sec. V)

**Internal evidence.** 4.42 mA at cell 936 and 3.96 mA at cell 90 792.

**Literature.** A decrease with length is what [1] reports for long registers [C-001].

**Alternatives.** A cooldown-to-cooldown change could shift any single sweep (C-04); the sweep is described as one measurement of nested sections, so the ordering holds within it.

**Standard practice.** Which cooldown Fig. 6 belongs to is not stated (P-13).

**Strongest reading.** As written, for the sweep shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Summary:** (4.42−3.96)/4.42 = 10.4%.

### B-07: Last-tap decrease matches added cells

**Claim (verbatim).** "The larger decrease at the last tap corresponds to the largest number of cells added between two consecutive taps, 36 972, and is roughly consistent with the increase in the number of cells." (Sec. IV.B)

**Internal evidence.** From Fig. 6, adding 2 340 cells (936→3276) lowers the upper end by about 0.18 mA, adding 22 932 cells (30 888→53 820) by none, and adding 36 972 by 0.23 mA. No expected size is calculated.

**Literature.** A weakest-cell limit [1] predicts a non-increasing margin, not a given step size [C-001].

**Alternatives.** A single weak cell in the last section explains the step; so could converter bias, set separately per tap.

**Standard practice.** An extreme-value estimate or cell-resolved thresholds would test it (P-5).

**Strongest reading.** The margin does not rise with length, as a weakest-cell picture allows.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Would settle it:** Thresholds of individual cells near the weakest one.
- **Summary:** No relation between cells added and margin lost is seen or modelled.

## Group B summary

- Verdicts: 5 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none (the abstract's ratio sentence is split as A-03 and A-04 in the registry)
