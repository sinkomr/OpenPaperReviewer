# Group C

### C-01: frequencies shift with loading

**Check.** Fig. 6 shows monotonic downward shifts for all four resonators.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. 6.

### C-02: comparable depths, linewidths and fit quality

**Claim (verbatim).** "Analysis shows comparable resonance depths, linewidths, and fit quality across each of the designs" (Sec. 4.2)

**Internal evidence.** Fig. 6 itself shows otherwise for depth. Zero-load dips are about 5.2, 10, 11 and 6.7 dB (±0.3 dB). Near 47.5 pW they are about 2.0, 3.5 (non-shorted) and 1.3, 0.8 dB (shorted), a range of about four in dB, or about 21%, 33%, 14% and 9% of the transmission amplitude removed. No linewidth values or fits are given.

**Literature.** None needed; the figure is the evidence.

**Alternatives.** Depth differences may be ordinary scatter in Qc, for which the companion paper reports a systematic alternating-row pattern [C-001]. That explains them but does not make them comparable.

**Standard practice.** Fitted Qr, Qc and Qi per design with their spread over many resonators (P-11).

**Strongest reading.** All four resonators stay identifiable and become shallower and broader with load.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Would settle it:** A histogram of fitted depth and linewidth for each design at matched loading.
- **Summary:** Fig. 6 shows dip depths differing by factors of two to four.

### C-03: fractional frequency shifts agree

**Claim (verbatim).** "measurements of the fractional frequency shift of the sampled portion of the array, which showed minimal deviations between the detectors" (Sec. 4.2)

**Internal evidence.** No data for the sampled portion are shown. From Fig. 6 the four resonators shift by about 1.1e-3, 1.1e-3, 1.0e-3 and 1.1e-3 between 0 and 47.5 pW (±0.1e-3, this review's reading).

**Literature.** Not applicable.

**Alternatives.** Agreement of four chosen resonators need not hold for the sample.

**Standard practice.** Distribution of responsivity by design with N (P-2, P-11).

**Strongest reading.** The four plotted resonators have responsivities within about 10%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Would settle it:** Responsivity distribution for all illuminated resonators, split by design.
- **Summary:** Holds for the four plotted resonators; the wider sample is not shown.

### C-04: same Qi trend, within normal variation

**Claim (verbatim).** "the four MKIDs follow essentially the same trend with loading, with the remaining differences being at a level comparable to typical detector-to-detector variations" (Sec. 4.2)

**Internal evidence.** All four Qi curves fall with load. At 47.5 pW they are 1.48e4, 1.27e4, 1.06e4 and 7.4e3, a factor of 2. No 'typical variation' is measured: there is one resonator per design. Fig. 8 does not say which design each is. Since only Res 3 reaches 86.8 pW and Res 4 stops at 47.5 pW, matching Fig. 6's maxima, Res 3 and 4 appear to be the shorted panels (this review's inference). If so, both shorted resonators have lower Qi than both non-shorted ones at 47.5 pW and above.

**Literature.** Refs. 28 and 29 are cited as models; no model curve is drawn.

**Alternatives.** A systematic Qi penalty for shorted designs, or scatter. With two of each type the data cannot separate these.

**Standard practice.** Several resonators per design, or a stated variance (P-11).

**Strongest reading.** Qi falls with load for all four designs, with a factor-of-two spread.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 6, 8
- **Would settle it:** Qi against power for tens of resonators of each design.
- **Summary:** No detector-to-detector variation is measured to compare with.

### C-05: Qi converges at expected loading

**Claim (verbatim).** "Fits show values for Qi converge within expected detector-to-detector variations under expected loading" (Fig. 8 caption)

**Internal evidence.** Fig. 8 shows straight segments joining points, not fits. In the shaded expected-loading band there is one point from one resonator (Res 3, 86.8 pW), so convergence there is not observed. At 47.5 pW the spread is still a factor of 2. The spread is larger at zero load, mainly because of Res 3.

**Literature.** Not applicable.

**Alternatives.** Extrapolating the curves does not show them meeting.

**Standard practice.** Data or fitted curves inside the loading band for all designs.

**Strongest reading.** The absolute spread in Qi shrinks as all values fall.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8
- **Would settle it:** Measurements to at least 110 pW on several resonators per design, with fits.
- **Summary:** Only one resonator has data at expected loading.

### C-06: Qi below 15,000 before 70 pW

**Check.** Fig. 8: Res 1 is 1.48e4 at 47.5 pW and 1.22e4 at 66.9 pW; the others are lower.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Read directly from Fig. 8.

### C-07: Qc 1.5 times higher than expected

**Check.** No Qc values, expected value or sample size are given. The paper presents it as an early result and a shortfall.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 5
- **Would settle it:** Qc distribution against the design value.
- **Summary:** No data shown for the factor.

### C-08: shallow resonators raise amplifier-noise sensitivity

**Check.** Standard behaviour of a phase or frequency readout; shallow dips are visible in Fig. 6. Its size is not measured. A related study by the collaboration models this term [C-009].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard physics consistent with Fig. 6.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-04
- Registry changes made in this phase: none
