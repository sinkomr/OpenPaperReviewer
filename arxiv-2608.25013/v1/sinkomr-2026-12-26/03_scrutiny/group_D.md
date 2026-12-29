# Phase 3: Group D, Crosstalk

### D-01: Crosstalk measurement design

**Claim (verbatim).** "We measure time-forward crosstalk in the mux21 readout module by shorting the TES input coil of one row in a given chip." (Sec. 2.2, p. 4)

**Internal evidence.** Open rows carry no input current. Fig. 3 ratio 0.0012/3.0 µA = 0.040 %, matching the 1.78 µs point of Fig. 4 (0.038 %). The neighbour signal is opposite in sign to the target.

**Literature.** The BICEP3 paper describes inductive and settling-time crosstalk mechanisms [C-001].

**Alternatives.** Time-forward signal can contain inductive coupling between physically adjacent SQUIDs as well as settling residue; an open victim input coil also removes coupling paths through the victim's input circuit (hypothesis).

**Standard practice.** The physical adjacency of time neighbours and the number of chips would be stated (P-10).

**Strongest reading.** A time-forward response of the bare readout module to a driven row.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.2, Fig. 3
- **Summary:** The design gives open rows as built-in nulls and Fig. 3 shows a detectable response.

### D-02: Crosstalk at long row times

**Check.** Fig. 4 nearest-neighbour points are 0.020 % (2.18 µs) and 0.0135 % (2.38 µs), mean 0.017 %, consistent with '∼0.02 %'.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Fig. 4 points above 2 µs are 0.020 % and 0.014 %.

### D-03: Crosstalk at 1.24 µs

**Claim (verbatim).** "We interpolate the crosstalk percent amplitude at the minimal trow of 1.24 µs" (Sec. 2.2, p. 5 (value 0.14 %))

**Internal evidence.** 0.175·(0.085/0.175)^0.3 = 0.141 %; linear interpolation gives 0.148 %. The 16th–84th percentile range at the bracketing points implies roughly 0.05–0.24 %. The interpolation rule is not stated.

**Literature.** Not applicable.

**Alternatives.** None beyond the spread among channels.

**Standard practice.** State the rule and the spread.

**Strongest reading.** 0.14 % as a median, with a broad channel-to-channel range.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Log-linear interpolation between 1.18 and 1.38 µs gives 0.141 %; the spread is wide.

### D-04: Minimal row dwell

**Claim (verbatim).** "The minimal trow shown by the vertical black dashed line is determined by the median settling time from Fig. 2, with 0.2 µs added" (Fig. 4 caption, p. 5)

**Internal evidence.** t_row,min = 1.04 + 0.2 = 1.24 µs. Fig. 2 has points up to 1.41 µs and 84th percentiles up to 1.26 µs, which would give 1.46 µs.

**Literature.** None.

**Alternatives.** A row time is in practice set for the whole array.

**Standard practice.** An operating row time is usually chosen so that most channels are settled.

**Strongest reading.** 1.24 µs is an optimistic bound on the usable dwell time.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, Fig. 4
- **Would settle it:** Crosstalk and noise at a t_row based on a high percentile of t_sett.
- **Summary:** A median leaves about half of the components unsettled at that dwell time.

### D-05: Order of magnitude less crosstalk

**Claim (verbatim).** "We measure an order of magnitude reduction in the percent amplitude crosstalk for equivalent BICEP3 trow." (Sec. 2.2, p. 5; Sec. 3)

**Internal evidence.** The paper gives neither BICEP3's row time nor its method. BICEP3 used 90 samples at 50 MHz = 1.8 µs [C-001]. Fig. 4 at 1.78 µs: 0.038 % (0.021–0.058 %). BICEP3 text: ∼0.3 %, ratio 7.9. BICEP3 Fig. 20 medians: 0.237 % upstream, 0.227 % downstream; downstream ratio 6.0 (3.9–11 over the Fig. 4 percentile range). A smooth curve through the neighbouring points would give about 0.03 % and a ratio nearer 8–10. At 1.24 µs the factor against 0.3 % is only about 2.

**Literature.** BICEP3 measured on sky with cosmic-ray hits in detectors and found inductive crosstalk dominant [C-001]. The mux21 number is a square-wave test on a module without detectors, with victim inputs open.

**Alternatives.** The difference in method and in the input circuit could account for part of the ratio (hypothesis; not tested). The authors could reply that Fig. 4 at 1.98 µs (0.022 %) is 14 times below 0.3 %, and that a bare module isolates the readout (Sec. 2). Neither makes the benchmark like for like: Sec. 2.2 calls its own test a measurement of settling time crosstalk, while BICEP3 argues its 0.3 % is mainly inductive.

**Standard practice.** Like-for-like comparison: same row time, same stimulus, same statistic (P-9).

**Strongest reading.** Time-forward crosstalk of the bare mux21 module at 1.8 µs is several times (about 6–8) below BICEP3's on-sky median.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-001
- **Would settle it:** Run the same square-wave test (or the same cosmic-ray analysis) on a current-generation chip and a mux21 chip with detectors, at 1.8 µs.
- **Summary:** At BICEP3’s 1.8 µs the factor is about 6–8, and the two numbers come from different measurements on different systems.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
