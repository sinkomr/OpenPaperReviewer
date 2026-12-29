# Group A: Device, data presentation and availability

### A-01: Non-hysteretic I-V, overdamped

**Check.** The deposit holds one current sweep direction per field for the dV/dI maps, so reversibility cannot be checked. The smooth, rounded dV/dI peaks are what an overdamped or thermally smeared junction would give.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2; C-007
- **Would settle it:** Up and down current sweeps at a few fields.
- **Summary:** Reversibility is asserted; no forward and backward sweeps are shown or deposited.

### A-02: Fig. 2 shows measured dV/dI

**Claim (verbatim).** "we measure the differential resistance of an overdamped full-shell Josephson junction as a function of applied bias current I and an axial magnetic field B" (p. 1; Fig. 2 caption)

**Internal evidence.** The measurement is real and the raw files are deposited [C-007]. The plotting code applies, to both panels of Fig. 2, a Savitzky-Golay filter of order 3 with a 49-point window along the second data axis, and then plots the absolute value. In Fig. 2a that axis is current with a 1.5 nA step (window 73 nA, wider than the peaks); in Fig. 2b it is field with a 2 mT step (window 98 mT, against a lobe width of 160 mT). Neither step is mentioned in the paper. The bottom row of the published Fig. 2b matches the filtered data (rms difference 16 Ω) and not the unfiltered data (63 Ω).

**Literature.** No outside source needed.

**Alternatives.** None needed.

**Standard practice.** P-9 departs. At B = 0 the filter lowers the resistance peak from about 2.4 to 1.35 kΩ and moves it from 99 to 105 nA, with undershoots below zero that abs() folds upward. The 2a data also carry a current offset of about -12 nA (peaks at +99 and -124 nA at B = 0) that is not mentioned.

**Strongest reading.** The measurement was made as described; the maps shown are heavily smoothed versions of it. The 1L skew is present without smoothing.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2; C-007
- **Would settle it:** Replot Fig. 2 without filtering, or state the filter and window.
- **Summary:** Measured as described, but Fig. 2 shows undisclosed 49-point smoothed data with absolute values taken.

### A-03: Fig. 3c is a zoom of Fig. 2a

**Claim (verbatim).** "In Fig. 3(c) we show a blow-up of Fig. 2(a) for small current bias, to highlight the behavior of the measured Ic" (p. 3)

**Internal evidence.** The deposited plotting script builds Fig. 2a from files 250mK_DEV13_277_18 (±898 nA, 1.5 nA step) and Fig. 3 from 250mK_DEV13_275_16 (±128 nA, 0.217 nA step) [C-007].

**Literature.** Not applicable.

**Alternatives.** A different file could be a relabelled copy; the step, range and current offset differ, so it is a separate sweep.

**Standard practice.** P-19: separately presented data should be labelled as what they are.

**Strongest reading.** Fig. 3c shows a second, finer-resolution measurement of the same quantity.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3; C-007
- **Would settle it:** Correct the sentence or plot the zoom from the Fig. 2a file.
- **Summary:** The deposited code draws Figs. 2a and 3c from different measurement runs.

### A-04: Series resistance correction

**Claim (verbatim).** "Consistently, the corrected zero-bias resistance in the superconducting state at B = 0 is reduced to approximately zero, as expected for a Josephson junction." (SM S-I.A, p. 1)

**Internal evidence.** With Rs = 5490 Ω the deposited data give R0 within ±30 Ω of zero for B below 0.06 T, reproduced in this review. The code also multiplies the nominal 5 nA excitation by an unexplained 0.95 [C-007]. Without that factor the same subtraction would give about -270 Ω at B = 0.

**Literature.** Not applicable.

**Alternatives.** The zero at B = 0 is therefore fixed by the pair (Rs, 0.95), not by Rs alone. Because R0 and RN scale together, R0/RN changes little if both are recalibrated consistently.

**Standard practice.** P-5: the excitation calibration should be stated.

**Strongest reading.** The corrected data do go to zero with the two constants used.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM S-I.A; C-007
- **Would settle it:** State the 0.95 excitation factor and how it was obtained.
- **Summary:** Zero is obtained only with an undisclosed 0.95 factor on the AC excitation.

### A-05: Data openly available

**Check.** The deposit [C-007] holds code, saved calculations and raw files for the main device (DEV13) and gate runs (files labelled DEV19). I found no files identifiable as Devices B, C or D of Figs. S4-S6, on which the reproducibility claim rests. The DEV13/DEV19 labels are not explained.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5; C-007
- **Would settle it:** Add the Device B, C and D data and map file labels to device names.
- **Summary:** Main-device data and code are deposited; Devices B to D are not identifiable in the deposit.

### A-06: Lead parameters from Joule spectroscopy

**Check.** Table S1 gives R_LP = 64 and 63.5 nm and θ = 8° and 5° for the two leads, while the main text gives one value of each (θ = 8°) and footnote 37 says only ξ differs. The deposited model uses θ = 8° and 5° and one radius [C-007]. The method is as in [C-006]. No uncertainties are given; the differences are small.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3; paper: Table S1; C-006; C-007
- **Would settle it:** Make the main text and footnote agree with Table S1.
- **Summary:** Main text and footnote give single lead values where Table S1 and the code differ between leads.

## Group A summary

- Verdicts: 0 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
