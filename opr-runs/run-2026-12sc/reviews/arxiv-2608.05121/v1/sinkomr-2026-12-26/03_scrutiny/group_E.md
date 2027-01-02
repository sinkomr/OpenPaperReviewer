# Group E: Cryogenic validation

### E-01: Cooldown time

**Check.** Pulse-tube stages start falling late on 05-11; the focal plane reaches about 4.5 K early on 05-15; condensing late on 05-15 reaches base within a couple of hours.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 9
- **Summary:** Fig. 9 shows the focal plane reaching about 4.5 K roughly 3.5 days after the pulse tubes start.

### E-02: Cooldown compared with 280 GHz

**Check.** [C-002] reports 3 days to 4 K after the pulse tubes start and base temperature about 1 h after condensing begins.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002
- **Summary:** The cited paper reports 3 days to 4 K and about 1 h condensing.

### E-03: 80 mK base temperature

**Claim (verbatim).** "the module achieved stable 80 mK focal plane base temperatures in Mod-Cam with only moderate levels of DR still power optimization" (Sec. 3.1, p. 10)

**Internal evidence.** On the log axis of Fig. 9 the 100 mK focal-plane trace settles at about 88 mK (±3 mK, pixel reading) for a few hours late on 05-15, then at about 102 mK. No shown datum reaches 80 mK.

**Literature.** None.

**Alternatives.** 80 mK may have been reached in another period or on another thermometer; the paper shows neither.

**Standard practice.** Show or tabulate the value (P-5).

**Strongest reading.** The focal plane reached below 90 mK, enough margin to regulate at 100 mK.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9, p. 9
- **Would settle it:** The thermometer record showing the 80 mK period and the thermometer's calibration.
- **Summary:** The only record shown holds about 88 mK before the servo is set to 100 mK.

### E-04: Stable 100 mK operation

**Claim (verbatim).** "achieving stable cryogenic performance with a 100 mK focal plane" (Abstract; Sec. 4)

**Internal evidence.** Fig. 9: the focal plane is regulated near 100 mK after 05-16, and an 8 h record on 05-18 stays within 97.74-97.94 mK. The caption attributes the 2 mK offset from the setpoint to a gradient.

**Literature.** The 280 GHz module in the same receiver behaves alike [C-002].

**Alternatives.** Thermometer offset would change the absolute value slightly, not the stability.

**Standard practice.** Adequate for this claim; the record shows slow drifts only.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 9
- **Summary:** Cooldown to about 100 mK and a flat 8 h record are shown.

### E-05: Week-long stability

**Check.** Reported; Fig. 9 shows the start of the run and 8 h two days later. A full-period trace would let a reader check it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 9
- **Summary:** Records from 05-16 and 05-18 are consistent with it; the full week is not plotted.

### E-06: RMS temperature variation

**Check.** Fig. 9 bottom: points scatter by about ±0.04 mK about 97.82 mK, consistent. The sampling of about one point per 5 minutes means the figure describes slow fluctuations only, not the 0.1-100 Hz band of detector signals.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 9
- **Summary:** The scatter in Fig. 9 matches about 4×10⁻⁵ K.

### E-07: Within 20 percent of 280 GHz

**Claim (verbatim).** "This result is within 20% of the variations seen in the 280 GHz module focal plane over similar timescales" (Sec. 3.1, p. 10)

**Internal evidence.** The 280 GHz value is not quoted.

**Literature.** [C-002] gives 3.2×10⁻⁵ K over 8 h in a cold-load configuration.

**Alternatives.** 3.9/3.2 = 1.22; taken relative to the 350 GHz value the difference is 18%.

**Standard practice.** State both numbers.

**Strongest reading.** Similar, about 20% higher.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** Quote both values.
- **Summary:** The cited 280 GHz value is 3.2×10⁻⁵ K, so 3.9×10⁻⁵ K is 22% higher.

### E-08: Thermal fluctuations negligible

**Check.** [C-002] converts 3.2×10⁻⁵ K into a negligible equivalent power for 280 GHz detectors; a 22% larger RMS does not change the order of magnitude. It relies on the same slow thermometry and on 280 GHz responsivities.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** The cited analysis finds thermal fluctuations of this size equivalent to 0.0040% of the 280 GHz loading-equivalent power.

### E-09: Prime-Cam cooling margin

**Claim (verbatim).** "additional cooling power in Prime-Cam has been shown sufficient to fully cool these stages to their expected base temperatures" (Sec. 3.1, p. 9)

**Internal evidence.** No Prime-Cam data here; in Mod-Cam the LNA heatsink sits near 10 K and Lens 1 near 8 K (Fig. 9).

**Literature.** Ref. [25] is unpublished; not accessible.

**Alternatives.** Not assessable.

**Standard practice.** Cite an available source or show the temperatures (P-1). The amplifier noise temperature depends on this stage.

**Strongest reading.** Elevated stages are attributed to Mod-Cam.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: ref. [25]
- **Would settle it:** The Prime-Cam stage temperatures with modules installed.
- **Summary:** The only support is a manuscript in preparation.

## Group E summary

- Verdicts: 6 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
