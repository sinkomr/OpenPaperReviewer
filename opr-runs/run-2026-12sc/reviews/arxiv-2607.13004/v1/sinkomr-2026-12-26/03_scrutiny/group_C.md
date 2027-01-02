# Group C: Timing and power

### C-01: Task timings fit under 1 us

**Claim (verbatim).** "The system achieves the desired timing metrics (sub µs row dwell time) while reducing cost, complexity, and power consumption over a comparable FPGA solution." (Abstract)

**Check.** This block judges the timing part of the sentence. Fig. 3 reports 450 ns (SQ1 serial), 400 ns (feedback) and 150 ns (filter), and Sec. 4.1 gives a bound of about 600 ns. These support that the serial digital work fits in under 1 us. No figure or number gives a row dwell at which the system was actually run, with row select switching, settling and ADC sampling; the noise data use a single row and the number of rows in the tuning sweep is not given. The authors can reply that the analog design follows the MCE (Sec. 4), so that only the digital budget is new; this makes analog settling likely to be adequate but is not a measurement of this system. Demonstrations of TDM timing normally show settling or crosstalk against row dwell (P-9), for example about 1.2 us minimum dwell on mux21 through the MCE (C-005), which indicates that the analog chain, not only computation, can set the limit. Alternative: the digital budget fits but settling or DMA contention prevents clean operation below 1 us; nothing in the paper excludes this. (Checklist: P-9, P-12.)

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.1, Fig. 3; C-005
- **Would settle it:** Closed-loop operation with several rows at a stated dwell below 1 us, with a row-switching waveform and nearest-neighbour crosstalk.
- **Summary:** Task timings fit under 1 us; operation with rows switching at that dwell is not shown. Cost and complexity are judged in E-01 and E-02.

### C-02: Consistent with the 400 + 150 ns task timings

**Claim (verbatim).** "The feedback computation run on the processor core is the limiting factor for row dwell, setting a bound of around 600 ns." (Sec. 4.1, p. 6)

**Check.** 400 + 150 = 550 ns, consistent with 'around 600 ns' once overhead is allowed. How the times were measured, and whether they are typical or worst case, is not stated; this is a note. (Checklist: P-2, P-12.)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.1, Fig. 3
- **Summary:** Consistent with the 400 + 150 ns task timings.

### C-03: Published TDM systems with this warm chain class run at 1-2 us dwell o

**Claim (verbatim).** "since the obtained switching time is well within the bounds of typical applications set by the analog bandwidth of the SQUID amplifier chain, such optimizations were not pursued." (Sec. 4.1, p. 6)

**Check.** AdvACT needed dwell of at least 2 us (C-003); a 2026 study gives 1.24 us minimum for mux21 through the MCE (C-005). A digital bound of 600 ns lies below these. X-ray TDM runs at 160 ns (C-007), so 'typical applications' must be read as bolometric. (Checklist: P-9.)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003; C-005
- **Summary:** Published TDM systems with this warm chain class run at 1-2 us dwell or longer.

### C-04: A reported value of plausible size

**Claim (verbatim).** "The main processor of the column module, the RP2350, consumes 50 mW to drive the FLLs for a single TDM column." (Sec. 4.1, p. 6)

**Check.** No measurement method, clock frequency or supply point is given. The size is plausible for a microcontroller (unverified judgement). Stating whether it is measured or from the datasheet would help. (Checklist: P-2.)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.1
- **Summary:** A reported value of plausible size; method and operating conditions are not given.

### C-05: The cited calculator could not be reached

**Claim (verbatim).** "the digital section of the MCE system requires roughly ≈500 mW per column for the FPGA to achieve the same goals." (Sec. 4.1, p. 6)

**Check.** Reference [8] (C-011) is a web calculator on a host this session could not reach. For scale, 500 mW x 32 columns = 16 W, 19 % of the 85 W crate figure in C-001, which is not implausible. Which crate configuration and cards were assigned to 'digital' is not stated. (Checklist: P-11.)

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. 4.1
- **Would settle it:** The per-card values and the column normalisation used.
- **Summary:** The cited calculator could not be reached.

### C-06: The paper's own numbers give about 86 W for its 192-column example

**Claim (verbatim).** "While keeping all analog components identical, switching from the traditional FPGA based digital architecture system to the architecture proposed by picoMUX can save full-scale deployments hundreds of watts." (Sec. 4.1, p. 6)

**Check.** With analog components identical, only the digital difference applies: (500 - 50) mW = 450 mW per column; x 192 columns (the paper's full-scale example) = 86 W. Reaching 200 W would need at least 445 columns. The larger gap between 200 W and 500 W totals includes the analog-chain changes, which this sentence excludes. A far larger array (445 columns or more) would reach the figure, but the next sentences tie 'such power savings' to Taurus and then call Taurus, at 192 columns, a full-scale deployment. Severity is Minor: the same section's totals (under 200 W against about 500 W, C-07 and C-08) still give a system saving of hundreds of watts, and no conclusion uses the digital-only figure. (Checklist: P-6, P-11.)

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 4.1
- **Would settle it:** State the column count meant, or quote about 90 W for Taurus.
- **Summary:** The paper's own numbers give about 86 W for its 192-column example.

### C-07: An independent MCE figure of 85 W per 32 columns gives 2.7 W per colum

**Claim (verbatim).** "The picoMUX system consumes roughly 1 W per readout column, saving around a factor of 2 over the MCE" (Sec. 4.1, p. 6)

**Check.** C-001 gives 85 W for a 32-column MCE crate, 2.7 W per column, so 'around a factor of 2' is met with margin: it would fail only if picoMUX exceeded about 1.3 W per column. The 1 W has no stated budget or method (address card, bias DACs, aggregating processor, supply losses), which limits precision but not the direction. (Checklist: P-2, P-11.)

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.1; C-001
- **Summary:** An independent MCE figure of 85 W per 32 columns gives 2.7 W per column.

### C-08: About 190 W follows only if 'roughly 1 W' holds with nothing added

**Claim (verbatim).** "A full scale deployment such as Taurus, composed of 192 columns, will consume under 200 W as compared to the ≈500 W required by the MCE" (Sec. 4.1, p. 6)

**Check.** 192 x 1 W = 192 W, so 'under 200 W' leaves 8 W for a quantity given as 'roughly 1 W', address cards and supply losses, none of which are itemised. About 200 W is what the inputs support. The MCE figure agrees: 192/32 x 85 W = 510 W (C-001). C-004 gives more than 10,000 detectors and 64 channels per column, consistent with the column count. (Checklist: P-2, P-6.)

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.1; C-001; C-004
- **Would settle it:** A per-card power budget including the address card and supply efficiency.
- **Summary:** About 190 W follows only if 'roughly 1 W' holds with nothing added; the margin is 4 %.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Registry changes made in this phase: none
