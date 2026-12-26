# Group C: Resistive switching

### C-01: Hysteresis at large bias

**Check.** Loops are far wider than cycle-to-cycle spread. Sweep-rate dependence is not given, so the term describes the loop, not a mechanism.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a–c
- **Summary:** All three devices show repeatable hysteresis.

### C-02: Device A sweep sequence

**Check.** Current on sweep 3 lies above sweep 4, continuing the high-conductance branch of sweep 2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** The traces show this sequence, with the return to HRS on sweep 4.

### C-03: Volatile and non-volatile classification

**Claim (verbatim).** "our devices belong to type 1 (HRS → LRS and non-volatile behavior) or type 3 (HRS → LRS and volatile behavior) memristors." (p. 4)

**Internal evidence.** The classification rests on whether the higher-current branch continues across 0 V within a continuous sweep.

**Checks on alternatives, literature and practice.** No read after removing bias is shown; retention of up to 1 h is for other flakes and 'not shown'; the text says retention tests could not be done on these devices. Sweep rate is not stated, so a relaxation time cannot be bounded. Charge trapping with slow release, including in the substrate oxide, would give history-dependent loops of either appearance; Device A's current zero near −2 V indicates stored charge or an offset.

**Reply from the paper.** p. 3 states that retention could not be assessed. The abstract and Conclusions still report non-volatile and volatile switching, so the limitation is not carried through.

**Standard practice.** Checklist P-5, P-12.

**Strongest reading.** On the sweep timescale, Device A carries its higher conductance into the opposite polarity and Device C does not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a–c, p. 3; C-007
- **Would settle it:** Read current against time after SET and RESET pulses on each device.
- **Summary:** The loop shapes differ; volatility is not measured in the time domain.

### C-04: Small device volatile

**Claim (verbatim).** "In contrast to Device A, Device C presents volatile behavior in the negative branch (HRS (3rd sweep) → LRS (4th sweep))." (pp. 3–4, Fig. 4c)

**Internal evidence.** Fig. 4c shows low current on sweep 3 and higher on sweep 4, a repeat of the positive-bias loop. This is compatible with volatile switching and also with ordinary symmetric trapping hysteresis. No relaxation time or threshold switching is shown. The paper defines the term by the sweep order, a common shorthand, but the word asserts a decay that was not observed.

**Standard practice.** Checklist P-12.

**Strongest reading.** Device C's loop is nearly symmetric, with no carry-over of the higher conductance across 0 V.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Would settle it:** Pulse–read measurement of relaxation.
- **Summary:** The loop is set afresh at negative bias, but no decay is measured.

### C-05: Device B current value

**Claim (verbatim).** "During the 3rd sweep the current density reaches approximately 10−4 A/m2 indicating the stabilization of a LRS." (p. 4, Fig. 4b)

**Internal evidence.** Fig. 4b reaches about 1.2e4 A/m² at −15 V; its axis ends at 1e-1. The printed exponent sign is wrong.

**Standard practice.** Checklist P-6.

**Strongest reading.** The current reaches about 10⁴ A/m².

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Would settle it:** Correct the exponent.
- **Summary:** Fig. 4b shows about 10⁴ A/m², not 10⁻⁴.

### C-06: Device B loop crossing

**Check.** The two branches are close from −15 to −5 V, with cycle spread comparable to their gap, and separate clearly between −5 and 0 V.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Summary:** Branches nearly coincide and overlap below about −5 V.

### C-07: Positive branch of B and C

**Check.** Sweep 2 lies above sweep 1 in each panel.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a–c
- **Summary:** All three switch to higher current on the positive up-sweep.

### C-08: Zero-bias current as capacitive

**Claim (verbatim).** "Capacitive effects in the J − VDS curves of Devices A and B are evidenced as a finite current at zero voltage. The effect is more prominent in Device A than in B." (p. 4, Fig. 4a,b)

**Internal evidence.** Current at 0 V is about 20 A/m², and the minimum lies near −2 V (A) and −0.5 V (B), larger for A as stated.

**Checks on alternatives, literature and practice.** Displacement current would scale with sweep rate, which is not given or varied; trapped charge or a remanent field would also shift the zero.

**Standard practice.** Checklist P-3.

**Strongest reading.** Both devices have an offset in the current zero, larger in A.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b
- **Would settle it:** Repeat at several sweep rates.
- **Summary:** The offsets are visible; a capacitive origin is not tested.

### C-09: Loop symmetry

**Check.** C's ratios are 0.75–1, described on p. 5 as about 1 with deviation near 0.3 below 8 V; A reaches about 50 and B about 7–14.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c–e
- **Summary:** Symmetry ratios are near 1 for C and far from 1 for A and B.

### C-10: Trends of the symmetry ratio

**Claim (verbatim).** "For Device A , SR increases monotonically with voltage reaching ≈ 50 for 15V . In contrast, for Device B, SR LRS increases continuously, while SR HRS increases for voltages up to ≈ 8V and decreases slightly" (p. 5, Fig. 4d,e)

**Internal evidence.** A's LRS ratio rises monotonically to about 50; its HRS ratio first falls from about 0.5 to near zero around 2–3 V. B's HRS ratio falls from about 13.6 to 7, roughly half, not slightly.

**Standard practice.** Checklist P-6.

**Strongest reading.** The end values and overall trends are as stated, apart from these two.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 4d,e
- **Would settle it:** Reword.
- **Summary:** Two qualifiers do not match the plots.

### C-11: Cycle-to-cycle reproducibility

**Check.** Spread is small compared with the loop width, apart from C's first cycle and isolated spikes in B. This is cycling of one device each.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a–c
- **Summary:** Overlaid traces repeat closely on the log scale.

### C-12: Switching window size

**Check.** Ratios at +2 V read from Fig. 4f agree with the statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4f
- **Summary:** Fig. 4f shows about 17–29, 7–9 and 1–2.

### C-13: Switching window stability

**Claim (verbatim).** "for all devices, the SW is quite stable as a function of the number of cycles. The deviation of SW is around 12%, 7% and 15% for devices A, B and C respectively" (p. 5, Fig. 4f)

**Internal evidence.** Read from Fig. 4f, A falls from about 25–29 (cycles 5–20) to 17–21 (cycles 32–49); C from about 1.9 to 1.4. B is flat. A single percentage about the mean hides a trend; how it was computed is not stated.

**Standard practice.** Checklist P-2, P-4.

**Strongest reading.** B is stable over 49 plotted cycles; A and C drift.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4f
- **Would settle it:** Report the drift and define the percentage.
- **Summary:** A drifts downward by about a third; 'deviation' is undefined.

### C-14: No thermal or time effects

**Claim (verbatim).** "Therefore, it seems that thermal and/or time dependent effects do not play an important role in the electrical response." (p. 5)

**Internal evidence.** No sweep-rate, pulse-width or temperature study at ±15 V is shown. Effects that repeat every cycle would give the same stability. The drift of A is a history dependence.

**Standard practice.** Checklist P-3.

**Strongest reading.** The loops of B repeat from cycle to cycle.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4f
- **Would settle it:** Sweeps at several rates and temperatures.
- **Summary:** Cycle repeatability does not test time or heating effects, and A drifts.

### C-15: Device D endurance

**Claim (verbatim).** "Endurance tests in this device shows a good reproducibility of HRS and LRS up to 500 cycles (see Fig. S9)." (p. 3)

**Internal evidence.** The data are for a different device (D) and are in the supplement.

**Standard practice.** Checklist P-12.

**Strongest reading.** Not evaluable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3
- **Would settle it:** Fig. S9 with the read protocol.
- **Summary:** Fig. S9 was not supplied.

### C-16: Retention on other flakes

**Claim (verbatim).** "have shown retention up to 1 h (not shown)." (pp. 3–4)

**Internal evidence.** No data, device count or protocol are given.

**Standard practice.** Checklist P-12.

**Strongest reading.** Not evaluable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** Show the retention traces.
- **Summary:** The data are not shown.

### C-17: Non-volatility confirmed by endurance

**Claim (verbatim).** "non-crossing J −VDS in larger devices indicate non-volatility confirmed by endurance cycles of at least 500 SET/RESET pulses." (p. 5, Conclusions)

**Internal evidence.** Endurance counts how often states can be re-written; retention measures how long they persist. Both are reported separately in the field [C-008]. The paper says retention could not be assessed.

**Checks on alternatives, literature and practice.** The 500 cycles are for Device D ('up to'), in the supplement. Device B's branches overlap or cross below about −5 V (p. 4).

**Standard practice.** Checklist P-5, P-12.

**Strongest reading.** Larger devices show loops whose higher-current branch persists across 0 V during a sweep.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3, p. 4, Fig. 4b; C-008
- **Would settle it:** Retention measurements on the larger devices.
- **Summary:** Endurance cycling does not measure non-volatility.

### C-18: No influence of neighbours

**Claim (verbatim).** "no clear influence of neighboring devices in memristive properties can be assessed. This is supported by SPCM experiments" (p. 4; Conclusions)

**Internal evidence.** The argument uses Device D, other flakes and SPCM maps, none shown. Photocurrent localisation at one bias would not by itself test switching.

**Standard practice.** Checklist P-3, P-7.

**Strongest reading.** Not evaluable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Would settle it:** Figs. S7, S9, S11.
- **Summary:** The evidence is in missing figures.

### C-19: Comparison with literature

**Claim (verbatim).** "The memristive characteristics of our devices are in line with other M oS2 devices from the literature, with some reported devices performing better and others worse (see Table S2 in SI)." (p. 5)

**Internal evidence.** No comparison values appear in the main text.

**Standard practice.** Checklist P-6.

**Strongest reading.** Not evaluable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5
- **Would settle it:** Table S2.
- **Summary:** Table S2 was not supplied.

## Group C summary

- Verdicts: 7 Supported, 6 Partially Supported, 1 Unsupported, 1 Contradicted, 4 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
