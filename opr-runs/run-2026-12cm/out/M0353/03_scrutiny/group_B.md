# Phase 3: Group B, Unipolar cycling

### B-01: UW-UR: states converge

**Check.** Fig. 4c shows LVT rising from about -0.1 to 1.2 V and HVT falling from about 1.5 to 0.65 V. The two branches come from separate program-only and erase-only cycling.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Summary:** Fig. 4c shows both shifts clearly.

### B-02: State order reverses

**Check.** In Fig. 4c the curves cross near 10^7 cycles and are reversed at 10^8. The comparison is between two cycling runs, which the figure insets make visible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Summary:** At 10^8 cycles the program-branch VT is above the erase-branch VT.

### B-03: Opposite-polarity read pulse hides unipolar shifts

**Claim (verbatim).** "the shifts in Figure 4f,i are small because the bipolar readout begins with a pulse of opposite polarity to the cycling pulse, which promotes detrapping before the transfer characteristics are measured." (Sec. 2.2, p.9, Fig. 4d-i)

**Internal evidence.** The four read-order combinations form a good control: with an opposite first pulse the shifts are small (f, i); with a same-polarity first pulse the first-read state shifts strongly (l, o). This is one of the best designed tests in the paper.

**Alternatives.** Device variation between the five runs could contribute, but the paired pattern across program and erase cycling is hard to explain that way.

**Strongest reading.** The first read pulse controls how much of the trapped-charge shift is seen.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4f,i,l,o
- **Summary:** Reversing the first read-pulse polarity brings the shifts back, which isolates the cause.

### B-04: SS values under positive-pulse cycling

**Claim (verbatim).** "the SS of the curve used for LVT extraction increases from 160 to 220 mV/dec between 10 and 108 cycles, while that of the HVT curve increases from 140 to 235 mV/dec." (Sec. 2.2, p.9, Fig. 4d,e)

**Internal evidence.** Re-extracted from the vector curves over about 10^-8 to 10^-6 A: LVT-branch curves 140-166 mV/dec early and 199 for the latest curve captured; HVT-branch 138-147 early and about 210 late. The latest curve could not be isolated, so agreement is within about 20 %.

**Standard practice.** SS against cycle number is not plotted; a single pair of values carries no uncertainty.

**Strongest reading.** SS rises by tens of mV/dec under positive-pulse cycling.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d,e
- **Summary:** Re-extraction from the plotted curves gives the same trend within about 20 %.

### B-05: First-read state carries the charge

**Check.** In Fig. 4l HVT (read first) falls from 1.4 to 0.9 V while LVT stays flat; in Fig. 4o LVT (read first) rises to 0.8 V while HVT moves little.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4l,o
- **Summary:** Fig. 4l and 4o show the shift in the first-read state only.

## Group B summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
