# Scrutiny, group B: Receiver noise temperature

### B-01: Trx below 50 K in the target band

**Claim (verbatim).** "The measured receiver noise temperature in the double-sideband mode, with an intermediate frequency range of 4–12 GHz, was below ∼50 K for the target local oscillator (LO) frequency range of 192—238 GHz" (Abstract)

**Internal evidence.** Read from Fig. 7 (±3 K): mixer 1.6#02 is about 72 K at 192 GHz, 55 K at 206–213 GHz, 66 K at 228 and 234 GHz; 1.7#05 is about 61 K at 190 GHz. Mixers 1.6#06 and 1.7#04 are at or below about 50 K across 192–238 GHz, and 1.6#03 (measured 219–243 GHz only) is below 50 K.

**Literature.** Not needed.

**Alternatives.** #02 may be a defective or out-of-specification chip; the paper does not say so or give an exclusion rule.

**Standard practice.** State whether a figure is for the best, typical or every device (P-7).

**Strongest reading.** The best devices (#06, #04, and #03 where measured) reach about 50 K or lower across 192–238 GHz; not every measured device does.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Would settle it:** A statement of which devices meet the specification, with the yield, and the Trx values as a table.
- **Summary:** Holds for the better mixers only; one plotted mixer is 55–72 K over most of the band.

### B-02: Trx below 100 K over WR-4

**Claim (verbatim).** "and below ∼100 K for the standard WR-4 waveguide range of 170–260 GHz." (Abstract)

**Internal evidence.** The highest values in 170–260 GHz are about 92 K (#02 at 255 GHz) and 85 K (#05 at 180 GHz). Coverage differs by device: #05 stops at 220 GHz.

**Literature.** Not needed.

**Alternatives.** Y-factor temperature conventions shift values by a few kelvin, not enough to matter here.

**Standard practice.** No uncertainty is quoted (P-8); the margin is large enough for this bound.

**Strongest reading.** As written, for the devices plotted.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Summary:** All plotted 4J points from 170 to 260 GHz are below about 92 K.

### B-03: Minimum Trx

**Claim (verbatim).** "The minimum noise temperature was approximately 25 K at around 225 GHz" (Abstract)

**Internal evidence.** 1.7#04 reads about 25 K at 219, 220, 224 and 228 GHz and 22 K at 222 GHz (±3 K).

**Literature.** C-002 reports below 50 K over 213–234 GHz for PCTJ mixers, so 25 K is not implausible; it is about 2.3 hν/k.

**Alternatives.** The load-temperature convention (Rayleigh–Jeans or Callen–Welton) moves Trx by about hν/2k ≈ 5 K at 225 GHz and is not stated (P-10).

**Standard practice.** An uncertainty and the load temperatures would be given.

**Strongest reading.** As written, as the best single device, to within a few kelvin.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7
- **Summary:** The best device reads 22–26 K between 219 and 228 GHz.

### B-04: 3–5 times the quantum limit

**Claim (verbatim).** "These values were within 3–5 times the quantum noise limit in the target frequency range of 192–238 GHz." (Sec. 6, p. 8; also Sec. 4.1)

**Internal evidence.** hν/k is 9.2 K at 192 GHz and 10.9 K at 228 GHz. #02: 72 K at 192 GHz is 7.8×, and 66 K at 228 GHz is 6.1×. #04: 22 K at 222 GHz is 2.1×. Sec. 4.1 says "generally"; the conclusion drops that word.

**Literature.** Not needed.

**Alternatives.** #02 as an outlier, not declared as such.

**Standard practice.** Quote a median or the range per device.

**Strongest reading.** The better devices are at or below about 5 hν/k across 192–238 GHz, some points below 3.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Would settle it:** Per-device Trx/(hν/k) over the band, with the selection rule.
- **Summary:** Values range from about 2 to about 8 times hν/k across devices.

### B-05: Below 50 K, 200–239 GHz

**Claim (verbatim).** "The noise temperature remained below 50 K in the 200–239 GHz range" (Sec. 6, p. 8; Sec. 4.1)

**Internal evidence.** #02 reads about 55 K at 206 and 213 GHz, 66 K at 228 and 234 GHz and 61 K at 231 and 239 GHz. #06 and #04 stay below about 46 K.

**Literature.** Not needed.

**Alternatives.** As B-01.

**Standard practice.** Say that the bound is for selected devices.

**Strongest reading.** Holds for #03, #04, #06 (and #05 at its two points, about 50 and 41 K).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Would settle it:** As B-01.
- **Summary:** #02 is above 50 K at most of its points in this range.

### B-06: Below 75 K, 165–250 GHz

**Claim (verbatim).** "and below 75 K in the 165–250 GHz range." (Sec. 6, p. 8; Sec. 4.1)

**Internal evidence.** 1.7#05 is about 72 K at 170 GHz and 85 K at 180 GHz. The other devices stay at or below about 72 K in 165–250 GHz.

**Literature.** Not needed.

**Alternatives.** As B-01.

**Standard practice.** Say which devices the bound covers.

**Strongest reading.** Holds for #02, #03, #04 and #06.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Would settle it:** As B-01.
- **Summary:** Mixer #05 reads about 85 K at 180 GHz.

### B-07: Minimum comparable to PCTJ

**Check.** Near 225 GHz the PCTJ average is about 38 K; the 4J devices range from 25 K to about 45 K or more. "Comparable" is fair.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The best 4J value is at or below the PCTJ average and band near 225 GHz.

### B-08: Wideband mixer achieved

**Claim (verbatim).** "A wideband and wide dynamic range heterodyne mixer receiver operating in the 200 GHz band was developed using a series-connected array of superconductor-insulator-superconductor (SIS) junctions" (Abstract)

**Internal evidence.** Fig. 7 shows low noise over a far wider band than the PCTJ. Fig. 9 shows lower measured compression for the 4J than the PCTJ (see D-03 for the size).

**Literature.** C-001 shows the same design route at 100 GHz.

**Alternatives.** None that would reverse the bandwidth result.

**Standard practice.** Meets it for bandwidth; the dynamic-range part is qualitative.

**Strongest reading.** As written, read qualitatively.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; paper: Fig. 9
- **Summary:** Band is clearly wider than the PCTJ's, and compression is lower than the PCTJ's in the same set-up.

### B-09: Measured above simulated

**Check.** The simulation is about 16–18 K over 200–260 GHz; measured values there are 22–92 K, with the gap growing above 240 GHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible directly in Fig. 7.

### B-10: Frequency shift as the explanation

**Claim (verbatim).** "A possible explanation for this discrepancy is a frequency shift toward lower frequencies relative to the circuit design, likely caused by an inaccurate estimation of the effective length extension and/or the interconnecting line effect" (Sec. 4.1, p. 6)

**Internal evidence.** The simulated Trx is nearly constant from 200 to 270 GHz. A shift of that curve to lower frequency leaves values near 250 GHz almost unchanged unless the shift is tens of GHz. It would, however, fit the gentle rise at low frequency.

**Literature.** Not needed.

**Alternatives.** Optics and window loss, IF noise against conversion gain, junction Rn and Cj spread between devices; none is separated.

**Standard practice.** Re-run the simulation with fitted line extensions or measured junction parameters and overlay it (P-4).

**Strongest reading.** A shift could explain the low-frequency side; it is not shown to explain the high side. The paper words it as possible and says further experiments are needed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7
- **Would settle it:** SISMA runs with the line lengths shifted, compared with Fig. 7.
- **Summary:** The simulated curve is flat up to 270 GHz, so a modest downward shift would not raise the high-frequency noise.

### B-11: Six mixers plotted

**Check.** The legend lists 1.6#02, #03, #06 and 1.7#04, #05, and the alt text says "another five lines". Either one device is missing from the plot or the count is wrong.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Would settle it:** The sixth data set, or a corrected count.
- **Summary:** The legend, the plot and the alt text show five.

## Group B summary

- Verdicts: 5 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
