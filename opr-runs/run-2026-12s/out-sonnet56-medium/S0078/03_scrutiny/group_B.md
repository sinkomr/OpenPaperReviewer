# Group B: yields and process sensitivity

### B-01: three dominant variables

**Check.** Fig. 9 gives mean maximum yield changes of about 15, 6 and 5.6 points for r_wafer, t and P against 2 points or less for the rest. The ranking is over the sampled ranges, which differ between variables.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 9 ranks these three first; bars are spread across classes, not uncertainties.

### B-02: variability at identical settings

**Check.** Every panel of Fig. 5 has all seven classes at each radius, and Fig. S2a and S2c (both 125 W, 50 s) differ strongly.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Figs. 5 and S2 show mixed classes at fixed settings.

### B-03: resistive fraction falls with time

**Check.** Pixel readings of the resistive band at r=50 mm give 29, 27, 23 % (125 W) and 19, 17, 15 % (200 W) for 50, 75, 100 s; near the center changes are about 1-2 points, within reading error.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Holds within reading error.

### B-04: power-induced inversion

**Claim (verbatim).** "increasing deposition time shifts device populations toward capacitive regimes at 125 W, but toward memristive regimes at 200 W, revealing a power induced inversion of dominant switching pathways." (II B, p. 8-9)

**Internal evidence.** 125 W: capacitive rises from 28 to 45 % at the center and 6 to 13 % at r=50. 200 W: at r=30 mm the hysteretic-leakage, switching and hysteretic-resistive sum rises from about 45 to 56 % (50 to 100 s), but at r=50 mm it falls from about 62 to 58 % while capacitive rises from 7 to 21 %.

**Literature.** None.

**Alternatives.** KDE smoothing over unevenly sampled conditions may shape small differences; no counts are given.

**Standard practice.** Uncertainty on yields is needed to call a reversal.

**Strongest reading.** At 125 W longer deposition favors capacitive behavior; at 200 W it favors memristive classes only inside about 35 mm (at the center 23 to 29 % from 50 to 100 s, capacitive flat at 51-52 %).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5 (read from pixel colors)
- **Would settle it:** Tabulate yields with sample counts and intervals for all six conditions.
- **Summary:** At 200 W the capacitive fraction also rises with time at the edge; the inversion fails at the outer radii.

### B-05: probabilistic, not deterministic

**Claim (verbatim).** "we show that device behavior does not emerge from deterministic process-to-performance mappings, but from a probabilistic cascade spanning defect formation, defect-state evolution, and functional-regime emergence." (Abstract; II B; III; IV)

**Internal evidence.** Mixed yields at fixed settings are shown. The defect-formation and defect-evolution stages are not measured on any device.

**Literature.** Stochastic switching in oxides is widely reported; the paper cites reviews for it.

**Alternatives.** Unrecorded variables (chamber drift over three years, run-to-run Cu thickness, probe contact, off-center placement) would give the same spread under a deterministic mapping; the data cannot separate them.

**Standard practice.** Replication with controlled variables (P-13).

**Strongest reading.** Recorded process settings predict class frequencies, not the class of a single device.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; Fig. S2; Sec. V B
- **Would settle it:** Replicate wafers at one setting with all measurement variables fixed, and measure a defect-state proxy on the same devices.
- **Summary:** Spread of classes at fixed recorded settings is shown; a cascade through defect states is not observed.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02
- Registry changes made in this phase: none
