# Phase 3: Group A

### A-01: LiCl freezing point lowest of all salts

**Check.** The paper compares LiCl only with KCl, LiOAc, KNO3, NH4NO3 and Li2SO4 and cites [23], which was not opened [C-010]. A universal statement over all inorganic salts cannot be judged from that. LiCl–water staying liquid to about −74 °C at the eutectic is reported [C-003], which supports the choice of LiCl whether or not it is the lowest.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p5
- **Would settle it:** A tabulation of binary salt–water eutectic temperatures.
- **Summary:** The source for the universal statement was not reached

### A-02: Freezing below −60 °C above 5 M

**Check.** Fig. 1a plots about −44 °C at 4.7 M and −60 °C at 5.49 M, so linear interpolation gives about −50 °C at 5.0 M, and at 5.49 M the point is −60 °C, not below it. The electrolyte used is still liquid at −40 °C on these values.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1a
- **Would settle it:** The source data of Fig. 1a.
- **Summary:** The paper's own Fig. 1a gives about −50 °C at 5 M

### A-03: Freezing point falls sharply with molarity

**Check.** Fig. 1a shows a fall from about −2 °C at 0.5 M to −60 °C at 5.49 M. The data source and whether they were measured are not stated (Topic 4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown in Fig. 1a and consistent with a deep LiCl eutectic

### A-04: 5.49 M LiCl liquid at −40 °C

**Check.** A still photograph of an upright vial shows little by itself, and the −40 °C vial looks opaque, possibly from frost. Read with Fig. 1a and the reported −74 °C eutectic of LiCl–water [C-003], liquid at −40 °C is established. A tilted or inverted vial would show it directly.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Literature eutectic and Fig. 1a support a liquid at −40 °C

### A-05: Electrode operable from 233 to 353 K

**Claim (verbatim).** "we have developed and validated an Ag/AgCl reference electrode with a 5.49M LiCl liquid electrolyte capable of operating across a wide temperature range from 233 K to 353 K" (Introduction, p4)

**Internal evidence.** Voltammograms with a well-formed ferri/ferrocyanide wave were recorded at eight temperatures from −40 to 80 °C (Fig. 2), and peak positions repeat over 500 cycles (Table S3). The reference potential itself was measured only at 25 °C (p5, Fig. 5). The methods describe two electrode bodies: RREF0021 used for OCP and a low-profile AFREF003093 'silver pseudo-reference electrode' used for temperature CV, while p5 calls the CV reference the custom-built Ag/AgCl electrode. So the electrode calibrated is not clearly the one tested over temperature.

**Literature.** Low-temperature LiCl has been reported as an electrolyte with a stable Ag/AgCl reference at −50 °C [C-004], so operation at −40 °C is plausible.

**Alternatives.** Repeatable CVs within one run would also come from a pseudo-reference whose potential is offset from, or changes with temperature in an unknown way relative to, the 25 °C value. Nothing excludes this.

**Standard practice.** A reference electrode's working range is normally shown by its potential against an independent standard at several temperatures, with more than one electrode and after thermal cycling (P-12, P-14). None of these is shown.

**Strongest reading.** An Ag/AgCl wire in 5.49 M LiCl gave usable, repeatable voltammograms from −40 to 80 °C. Its potential is calibrated only at 25 °C.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p4-5, Fig. 2, Fig. 5
- **Would settle it:** Measure the same electrodes' potential against an independent standard at −40 to 80 °C, before and after thermal cycling.
- **Summary:** Voltammetry works across the range; calibration exists only at 25 °C

### A-06: Conventional fill solutions freeze below 0 °C

**Check.** The KCl–water eutectic is −10.7 °C [C-002], so a saturated or concentrated KCl fill does not freeze at all temperatures below 0 °C. The motivation holds for −40 °C.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002
- **Would settle it:** The freezing temperature of the specific fill solutions meant.
- **Summary:** KCl solutions stay liquid to about −10.7 °C

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-04, A-05
- Registry changes made in this phase: none
