# Scrutiny, group D: Compression results and comparison

### D-01: Compression of the array mixer

**Claim (verbatim).** "The gain compression for 298 K blackbody radiation at an LO frequency of 225 GHz was estimated to be 1.0±0.5%" (Abstract)

**Internal evidence.** The value is one point of Fig. 9. Its bar is the standard deviation of repeats; the number of repeats is not given. No power-against-temperature data are shown for the four-junction mixer, and the device is not identified. The fit window (C-04, 0.5–2.0 % on the PCTJ example) and the two optical paths (C-01) are not in the bar. A line fitted to loaded data also measures less than the compression relative to the small-signal gain, so the definition matters (see Methods, Topic 2).

**Literature.** C-003 states series-array compression in receiver use as minimal, at about 1 % or less.

**Alternatives.** An offset between the grid path and the direct load would appear as compression in both mixers. A fixed offset could not by itself explain why the Fig. 9 values differ between points and mixers.

**Standard practice.** A systematic budget and a null measurement (P-8).

**Strongest reading.** Under this procedure the 4J mixer's 298 K point falls of order 1 % below the line, less than the PCTJ's; an absolute value with ±0.5 % is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; paper: Fig. 9
- **Would settle it:** Raw 4J data, the device, the fit window, and a systematic uncertainty from a null measurement.
- **Summary:** A deviation of order 1 % is plausible, but ±0.5 % is repeat scatter only and excludes fit-window and path systematics.

### D-02: Agreement with theory

**Claim (verbatim).** "which agrees with theoretical predictions." (Abstract)

**Internal evidence.** Sec. 4.2: "the plots were adjusted along the horizontal axis to best fit the expected calculated curves." A free gain offset largely sets the level of agreement. The offset is not given, nor whether one value serves both mixers. A shift cannot change shape: the PCTJ points rise about in proportion to linear gain, as calculated. After the shift, the mixers differ by a factor of about 2 where the curves differ by 3.0–3.8; all points stay within their bars of a curve or between the curve pairs.

**Literature.** The equation is attributed to Kerr 2002 [C-004, not opened]; it is not written out. C-003 quotes 2.1–2.9 dB gain with 13.7–15.7 % compression for a PCTJ receiver, far from the −5 dB used here; the conditions may differ.

**Alternatives.** The bars are large (±0.5 % on 0.6–1.0 % for two 4J points, about ±1.3 % on the third), so the 4J gain dependence is barely tested. The paper gives a physical reason for an offset (losses ahead of the junction).

**Standard practice.** Compare with an independently calibrated mixer gain, the offset fixed by a measured input loss.

**Strongest reading.** After a fitted offset, the points are compatible, within their bars, with the calculated gain dependence. This narrower statement stands; the predicted level is not tested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.2; paper: Fig. 9
- **Would settle it:** Mixer gain referred to the junction from measured optics and RF losses, plotted without adjustment.
- **Summary:** Points were moved along the gain axis to fit the curves; only the gain dependence, not the predicted level, is tested.

### D-03: 2.5 times lower than the PCTJ

**Claim (verbatim).** "it was confirmed that the gain compression of the new mixer was approximately 2.5 times lower than that of the existing mixer for the same conversion gain, consistent with calculations." (Sec. 4.2, p. 7)

**Internal evidence.** 2.5 ± 0.5 over 1.0 ± 0.5 is 2.5 ± 1.35 (independent errors). Across the plotted points, compression divided by linear gain is about 7.1–7.7 % (PCTJ) and 3.1–4.1 % (4J), a ratio near 2. The paper's own curves at equal gain give about 3.8 (both 100 %) and 3.0 (62 % and 81 %), so "consistent with calculations" holds only within the error bars.

**Literature.** N² scaling [C-001]; for N of the PCTJ see A-02.

**Alternatives.** Different offsets for the two mixers change the ratio freely.

**Standard practice.** Gains on a common measured scale.

**Strongest reading.** The four-junction mixer compresses less than the PCTJ in this set-up, by a factor of roughly two, not well determined.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 9
- **Would settle it:** Both mixers' unshifted gains from the same calibration.
- **Summary:** Lower compression is seen; the factor is loosely fixed and depends on the unstated gain offsets.

### D-04: Maximum gain of −5 dB

**Claim (verbatim).** "the gain compressions at 298 K of the new and existing mixers are 1.0±0.5% and 2.5 ±0.5%, respectively, at a maximum conversion gain of −5 dB." (Sec. 6, p. 8)

**Internal evidence.** Sec. 4.2 says estimated gains were offset by losses ahead of the junction and then shifted, so the gain axis is set by the fit. Sec. 4.2 gives the two values "at around the maximum gain of −5 dB": −5 dB is the highest 4J point; the compared PCTJ point is at −4.7 dB (another lies at −3.9 dB).

**Literature.** C-003 gives 2.1–2.9 dB for a PCTJ receiver in use.

**Alternatives.** The true mixer gain may differ, with compression to match; then −5 dB misdescribes the operating point.

**Standard practice.** Quote measured gain with its loss correction.

**Strongest reading.** The two mixers show about 1.0 % and 2.5 % near the same position on the adjusted axis; the gain at that position is not a measured value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.2; paper: Fig. 9
- **Would settle it:** The measured gain and the applied shift for each point.
- **Summary:** The values are read at nearly the same adjusted position, but −5 dB is a coordinate after fitting, not a measured gain.

### D-05: Expected factor of four

**Check.** Read from Fig. 9 at 0 dB: solid curves 9.9 and 2.86 % (ratio 3.5, near 4 at low compression); dashed 7.3 and about 2.65 % (about 2.8–3.1). The premise N = 2 is judged in A-02.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9
- **Would settle it:** As A-02.
- **Summary:** Follows for N = 2 against 4 with ideal bandwidth; the paper's own non-ideal curves give about one-third.

### D-06: Bandwidth cases from coupling

**Check.** Over 180–270 GHz the plotted 4J coupling averages well above 90 %, not 81 %. Read from the curves, the dashed-to-solid amplitude ratio is about 0.70 for "62%" and 0.91 for "81%". The equation is not written out, so this cannot be reconciled.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9; paper: Fig. 3(c)
- **Would settle it:** The compression equation and the definition of the two percentages.
- **Summary:** How 62 % and 81 % come from Fig. 3(c) is not said, and the curves do not scale in proportion to them.

### D-07: Relative values unaffected

**Check.** A single shift per mixer keeps gain differences within that mixer. Sec. 4.2 names losses in the measurement system's optics, common to both mixers, but also the RF circuit, which differs between the designs (Fig. 3(c)). Whether one shift was applied to both is not said.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.2
- **Would settle it:** The shift applied to each mixer.
- **Summary:** True within a mixer for one common shift; between mixers it needs equal offsets, which are not shown.

## Group D summary

- Verdicts: 0 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
