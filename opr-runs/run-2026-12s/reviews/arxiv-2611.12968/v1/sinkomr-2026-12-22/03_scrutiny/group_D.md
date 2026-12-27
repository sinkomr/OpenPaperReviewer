# Group D: Statistics and benchmarking

### D-01: 45 devices overlap

**Claim (verbatim).** "The devices show significant overlap in their transfer characteristics (Figure 6a), for large-scale array integration." (Results, p17; Fig. 6a)

**Internal evidence.** Fig. 6a,d show tight thresholds (LVT, HVT spreads of a few tenths of a volt), while ON current and current at VG = 0 spread about tenfold or more. The wafer positions and selection of the 45 devices are not given.

**Literature.** None.

**Alternatives.** Selection of working devices.

**Standard practice.** Yield and selection rule needed for an array statement (P-9).

**Strongest reading.** 45 devices show similar curve shapes and thresholds.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a
- **Would settle it:** Yield, sampling across the wafer and the spread of read currents.
- **Summary:** Curve shapes and thresholds are similar; ON current spreads over about a decade.

### D-02: Median maximum ON/OFF 5e5

**Claim (verbatim).** "Distribution of the maximum ON/OFF ratio (ON/OFFMAX ) extracted from the transfer characteristics, with a median value of 5 × 105 ." (Fig. 6b caption, p18)

**Internal evidence.** Bar heights in Fig. 6b sum to 43; the middle device (22nd of 43) falls in the bin at about 2e5. 37 devices lie in bins below about 6e5 and 6 above 1e6, so adding two unplotted devices cannot move the median to 5e5.

**Literature.** None.

**Alternatives.** A binning artefact cannot move a median by more than a bin.

**Standard practice.** P-8.

**Strongest reading.** Median maximum ratio about 2e5; most devices above 1e5 (7 of 43 below).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6b
- **Would settle it:** The per-device ratio list.
- **Summary:** The histogram median is near 2e5.

### D-03: ON/OFF of 1e5

**Claim (verbatim).** "and an ION /IOFF ratio of 105 ." (Abstract; p17; Table 1)

**Internal evidence.** Fig. 6b: median near 2e5, so 'order 1e5' holds for the maximum ratio over the sweep (not the ratio at VG = 0, see D-04). The off current sits near the gate-current trace in Fig. 6a, so ratios are floor-limited.

**Literature.** None needed.

**Alternatives.** Leakage floor would lower, not raise, the apparent ratio.

**Standard practice.** P-9.

**Strongest reading.** Maximum ON/OFF of order 1e5.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Median maximum ratio across 45 devices is about 2e5.

### D-04: Ratio at zero gate bias above 1e3

**Claim (verbatim).** "the ON/OFF ratio at VGS = 0 V remains above 103 (Figure 6c)." (Results, p17; Fig. 6c)

**Internal evidence.** Fig. 6c has bars from about 3.5e2; bins wholly below 1e3 hold 20 counts and the bin straddling 1e3 holds 6 more. The bar heights (4,5,7,4,6,9,12,6,4,3,4,3,3) sum to 70 although the panel says 45 devices, and the count axis starts at 2. Single devices elsewhere give about 2e2 at VG = 0 (Fig. 5d, ±3.8 V after wake-up; Fig. 7a).

**Literature.** None.

**Alternatives.** If the count labels were offset by 2, the bars would sum to 44, near 45. The panel is then mislabelled, and devices below 1e3 remain (the bar positions do not depend on the count axis).

**Standard practice.** The histogram must be rebuilt from per-device values (P-8, P-9).

**Strongest reading.** Typical ratio at VG = 0 of order 1e3, with a substantial fraction below; the counts as plotted cannot be relied on. The abstract, conclusion (p23) and Table 1 quote the maximum ratio over the sweep (Fig. 6b), not this figure, so correcting the sentence leaves those conclusions standing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6c, Fig. 5d, Fig. 7a
- **Would settle it:** The 45 individual values and a corrected histogram.
- **Summary:** Fig. 6c itself has devices down to about 3e2, and its bars exceed 45 devices.

### D-05: Median window 4.4 V across devices

**Claim (verbatim).** "The devices exhibit a median MW of approximately 4.4 V (Figure 6d)." (Results, p17; Fig. 6d)

**Internal evidence.** Fig. 6d: LVT near -3.0 V, HVT near +1.3 V, each with 45 counts; difference 4.3 ± 0.15 V. Constant-current level 1e-8 A, VDS = 2 V, DC sweep.

**Literature.** At or slightly above the ideal ferroelectric-only value near 4.0-4.1 V [C-001]; this bears on interpretation (C-03), not on the measured number.

**Alternatives.** Not applicable to the value itself.

**Standard practice.** No uncertainty given (P-2).

**Strongest reading.** A median constant-current hysteresis of about 4.4 V at VDS = 2 V.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6d
- **Summary:** Fig. 6d threshold distributions are about 4.3 to 4.4 V apart.

### D-06: Highest-class normalized window

**Claim (verbatim).** "our MoS2 p-FeFETs demonstrate among the highest MW and ON-state conductivity values compared with previously reported 2D-channel FeFETs." (Results, p17; Fig. 6f)

**Internal evidence.** Covers the window half of the sentence; conductivity is D-07. This work: 4.4/20 = 0.22 V/nm. Ref 16 in Table 1: 3.6 V at about 11 nm = 0.33 V/nm, and ref 16 is not among the plotted references.

**Literature.** Lee et al. [C-002] report 3.6 V under ±3.5 V, about 90 % of the theoretical maximum.

**Alternatives.** Different extraction criteria and drain bias make ranking approximate.

**Standard practice.** Include all tabulated works (P-8).

**Strongest reading.** Among the larger thickness-normalized windows for MoS2 FeFETs, not the largest.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1, Fig. 6f; C-002
- **Would settle it:** Add ref 16 to Fig. 6f and state extraction conditions.
- **Summary:** Normalized window is high but below a result the paper itself tabulates and leaves off the plot.

### D-07: Highest-class ON conductivity

**Claim (verbatim).** "our MoS2 p-FeFETs demonstrate among the highest MW and ON-state conductivity values compared with previously reported 2D-channel FeFETs." (Results, p17; Fig. 6f)

**Internal evidence.** Conductivity half; the window half is D-06. Fig. 6f plots this work near 2.2e4 S/m. σ = (ID/W)·L/(VDS·t), with L = 5 µm, VDS = 2 V and t = 3 × 0.65 nm (assumed spacing). The highest current in Fig. 6a is about 4 µA/µm = 4 A/m: σ = 4 × 5e-6 / (2 × 1.95e-9) = 5.1e3 S/m. 2.2e4 S/m needs 17 A/m. A bilayer thickness gives 7.7e3, a monolayer 1.5e4. A typical device (about 1 µA/µm) gives about 1.3e3.

**Literature.** None; other points are taken as plotted.

**Alternatives.** A different current, device or thickness definition; the text says only width/length and drain voltage.

**Standard practice.** State the formula and inputs (P-5, P-7).

**Strongest reading.** On the paper's data the best device would rank third of the 12 plotted points and a typical device mid-range. The plotted position is about four times too high, and 'among the highest' holds at most for the best device.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a, Fig. 6f, p17
- **Would settle it:** The current, thickness and formula behind the plotted point.
- **Summary:** The plotted 2e4 S/m does not follow from the paper's currents and dimensions; a typical device would rank mid-range.

### D-08: Table comparison

**Claim (verbatim).** "Compared with previously reported devices, our MoS2 /HZO FeFETs offer a combination of low-voltage operation, a large memory window, high endurance and multibit memory functionality." (Results, p21; Table 1)

**Internal evidence.** The table gives ref 16 an ON/OFF of 1e5; that paper's conclusions report 1e7 [C-002]. Table 1 entries for this work rest on E-01, E-02 and E-04. Other listed devices exceed it on single metrics (ref 57 endurance 1e12; ref 15 window 7.8 V).

**Literature.** Ref 58 [C-003] is listed with 0.1 V at ±3 V; its text also reports more than 4 V at ±6.5 V.

**Alternatives.** Metrics are taken under different conditions.

**Standard practice.** P-13.

**Strongest reading.** A competitive combination on the tabulated metrics, on limited endurance and retention evidence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1; C-002; C-003
- **Would settle it:** Like-for-like conditions in the table.
- **Summary:** The combination is competitive, but endurance and retention entries carry limits set out in E-02 and E-04.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
