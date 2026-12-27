# Group D: Demagnetization tests

### D-01: Yb minimum temperature

**Claim (verbatim).** "K3 Yb(PO4 )2 reaches a minimum temperature of 29.8 mK from an initial state of 2 K and 6 T" (Abstract; Fig. 4(a))

**Internal evidence.** Fig. 4(a,b) show a smooth cooling curve reaching a flat minimum labelled 29.8 mK, and 4 T and 2 T runs order as expected (35.1, 58.0 mK). The sensor is described only as a "field-calibrated RuO2 thermometer"; the calibration range, how it reaches 30 mK, sensor self-heating and an uncertainty are not given. One run per condition is shown.

**Literature.** Comparable work states that its RuO2 sensor is calibrated to 22 mK and flags extrapolated values below that [C-003]. Reported minima for Yb oxides of 22-45 mK [C-003, C-004, C-005] make the value plausible.

**Alternatives.** Calibration extrapolation, magnetoresistance correction, or a sensor warmer or colder than the pellet.

**Standard practice.** P-3, P-5, P-9, P-17. The calibration is needed for a number quoted to 0.1 mK; an empty-setup control (P-6) would be useful but optional.

**Strongest reading.** The pellet thermometer read about 30 mK after demagnetization from 2 K and 6 T.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II, Fig. 4(a)
- **Would settle it:** Calibration of the sensor against a primary or reference thermometer down to 25 mK, with the uncertainty.
- **Summary:** No calibration range or uncertainty is given for a 30 mK reading.

### D-02: Yb hold below 40 mK

**Check.** The 6 T curve in Fig. 4(a) is below 40 mK from about 21 min to its end at 88 min (maximum about 37 mK). The thermometry caveat of D-01 applies.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a)
- **Summary:** The plotted record shows about 67 min below 40 mK.

### D-03: Gd minimum and hold

**Check.** Fig. 4(c) shows 135.5 mK and a curve below about 141 mK from about 20 to 115 min.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c)
- **Summary:** The plotted record shows over 1.5 h below 150 mK.

### D-04: Gd extended hold from entropy

**Claim (verbatim).** "whereas K3 Gd(PO4 )2 exhibits extended hold times below 150 mK associated with its larger magnetic entropy reservoir." (Abstract)

**Internal evidence.** The Gd 6 T record stays below 150 mK for about 95 min. The Yb 6 T record is below 40 mK, far under 150 mK, for its whole span after cooling and stops at 88 min, so no measured Yb hold time to 150 mK exists to compare against; in that record Yb warmed only from 29.8 to about 37 mK. The abstract's "whereas" and Sec. III D ("substantially larger magnetic entropy reservoir and enhanced thermal stability") make the statement comparative. Heat leak (20-400 nW, sample- and run-dependent), and the GGG shield, are not separated from the sample.

**Literature.** Hold-time comparisons in comparable work are made on warm-up records run to a common end temperature under matched conditions [C-004].

**Alternatives.** Record length, different parasitic heat loads, and GGG buffering.

**Standard practice.** P-18, P-6.

**Strongest reading.** Gd holds below 150 mK for more than 1.5 h; its larger heat capacity near 0.15 K (Fig. 3c against 3a) makes slow warming expected.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(a,c)
- **Would settle it:** Warm both pills from their minima to the same end temperature, with matched heat leak, and integrate C dT.
- **Summary:** No common-threshold comparison shows Gd holding longer than Yb.

### D-05: Field dependence of Tmin

**Check.** Minima fall monotonically with 2, 4, 6 T for both compounds in Fig. 4.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** All six curves follow the stated order.

### D-06: Heat leak

**Check.** The analysis is not shown. A check made here for the Gd 6 T record (about 6.5 mmol, C near 5 J/(mol K), 5 mK rise in 95 min) gives about 30 nW, inside the stated range.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Sec. II, Figs. 3(c), 4(c)
- **Summary:** The order of magnitude is consistent with the warming record.

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
