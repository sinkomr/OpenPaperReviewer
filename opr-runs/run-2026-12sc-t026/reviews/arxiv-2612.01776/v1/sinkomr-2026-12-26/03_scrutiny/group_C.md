# Group C: efficiency at the main bias points

### C-01: dark-count occupancy below 1 %

**Check.** 10^4 Hz × 1 µs = 1 %, and pulses in Fig. 4 are well under 1 µs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** arithmetic holds

### C-02: dark counts negligible

**Check.** With the Table 2 DCR (at most 5.1×10^3 Hz) and the widest window (7.7 ns) the accidental probability is about 4×10^-5, far below the efficiencies. The 1 % off-pixel floor in Fig. 7 is therefore not from dark counts; see E-05 (P-7, P-25).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** rate times window is ~4×10^-5

### C-03: fiducial region removes resolution effect

**Check.** The ±30 µm half-width leaves 32 µm to each pixel edge, about 2.2 times the 14.5 µm resolution, so smearing changes the average by about 1 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** margin of about 2σ to the pixel edge

### C-04: uniformity across pixels

**Claim (verbatim).** "We observed good uniformity across pixels from the same sensor." (Fig. 6 caption)

**Internal evidence.** 0.41 µm and 10 nm pixels agree within a few per cent. For 1 µm at the Table 2 biases, Fig. 8 gives 0.139 ± 0.006 (pixel 5) and 0.170 ± 0.006 (pixel 8): 3.5 σ apart, a 20 % spread, which is as large as the difference between widths that D-04 discusses.

**Literature.** None needed.

**Alternatives.** Different bias relative to switching current per pixel could explain it; switching currents are not given.

**Standard practice.** No uniformity figure of merit is stated (P-18, P-20).

**Strongest reading.** Pixels of one sensor agree to roughly 20 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8, Table 2
- **Would settle it:** Tabulate efficiency per pixel with uncertainties.
- **Summary:** 1 µm pixels differ by 3.5σ at their operating points

### C-05: 10 nm value at the map biases

**Claim (verbatim).** "the sensor with 10 nm-thick microwires achieves the highest detection efficiency, 23.6 ± 0.8% (59.1 ± 2.1% fill-factor-normalized)." (§4.2 p. 9)

**Internal evidence.** Markers extracted from the vector Fig. 8 at the Table 2 currents are 0.232 (pixel 2), 0.222 (pixel 3) and 0.227 (pixel 5), each ±0.008; none is 0.236. Fig. 7 (pixel 5, |d| < 30 µm) averages 0.237. The ordering against 5 nm (at most 0.185) is clear.

**Literature.** None needed.

**Alternatives.** Fig. 8 and the text may use different fiducial regions or analysis versions.

**Standard practice.** The pixel meant is not named (P-19).

**Strongest reading.** The 10 nm sensor is the most efficient at these biases, at 22–24 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8, Fig. 7
- **Would settle it:** Name the pixel and region and make text and Fig. 8 agree.
- **Summary:** ranking holds; the value differs by about 1 point from Fig. 8

### C-06: range of 5 nm efficiencies

**Claim (verbatim).** "For all pixels with a 5 nm-thick microwires, efficiencies in the range of 15.1 ± 0.7% to 19.5 ± 0.8% … are measured." (§4.2 pp. 9–10)

**Internal evidence.** Fig. 8 at the Table 2 currents gives, for the nine 5 nm pixels: 0.166, 0.185 (0.41 µm); 0.153, 0.160, 0.164 (0.72); 0.160, 0.139, 0.152, 0.170 (1 µm). The range is 13.9 ± 0.6 % to 18.5 ± 0.6 %, so at least one pixel lies below the stated lower limit, and both limits are about 1 point high.

**Literature.** None needed.

**Alternatives.** A different fiducial region or analysis version would shift all values; the paper does not say the figures differ from the text.

**Standard practice.** Same quantity should have one value (P-3, P-5).

**Strongest reading.** The 5 nm pixels lie at about 14–19 %.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8, Table 2
- **Would settle it:** Regenerate text and Fig. 8 from one analysis.
- **Summary:** Fig. 8 gives 13.9–18.5 %, not 15.1–19.5 %

### C-07: 5 nm sensors comparable at these biases

**Check.** Fig. 7 core values are 0.161, 0.159 and 0.170, and Table 2 DCRs are 0.3–2.7×10^3 Hz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** agrees with Figs. 7 and 8

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
