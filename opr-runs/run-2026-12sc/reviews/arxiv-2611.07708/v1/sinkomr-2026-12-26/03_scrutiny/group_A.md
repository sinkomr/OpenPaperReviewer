# Group A: Devices and setup

### A-01: Tunneling measured at the twisted interface only

**Check.** ED Fig. 1c shows a single switching branch at 10 K (Ic ≈ 65 µA). The overlap area is smaller than either flake, so the intrinsic junctions have larger critical currents; [22] makes the same argument (C-005).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Single low-critical-current branch consistent with the interface being the weakest link.

### A-02: 45° twist confirmed by TEM

**Check.** ED Fig. 1b shows [110] above and [010] below the interface for A1. TEM is shown for A1 only, and does not fix the angle to better than the zone-axis identification.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Cross-section shows the two zone axes expected for a nominal 45° stack.

### A-03: Tc about 10 K below "optimal Tc of 88 K in device B"

**Claim (verbatim).** "exhibit superconducting transition temperatures Tc of about 10 K lower than the optimal Tc of 88 K in device B (Inset of Fig. 1e)" (p. 6)

**Internal evidence.** Fig. 1e marks Tc = 85 K (p = 0.134) for device B, as do ED Tables 1 and 2. Fig. 1e has no inset. The differences are 85 - 77 = 8 K and 85 - 78 = 7 K. Separately, ED Fig. 2b gives p = 0.11 for A2, while the paper's formula with Tc = 78 K gives p = 0.16 - sqrt((1 - 78/91)/82.6) = 0.118.

**Strongest reading.** A1 and A2 have Tc 7-8 K below device B.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1e, ED Table 1
- **Would settle it:** corrected values and the criterion used to read Tc from the two-step R(T).
- **Summary:** Device B is 85 K in the figure and tables, not 88 K; the difference is 7-8 K.

### A-04: Oxygen out-diffusion forms these junctions

**Internal evidence.** The only support is the lower Tc of A1 and A2. No composition, TEM or annealing test is reported. ED Table 2 devices with Tc 80-82 K show ordinary steps.

**Alternatives.** Device-to-device disorder, strain, or a poorly coupled interface (A1 and A2 also have far lower Jc, F-06).

**Strongest reading.** A1 and A2 have somewhat depressed Tc, which oxygen loss could produce. The paper words this as "seems".

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, ED Table 2
- **Would settle it:** a controlled oxygen-loss series showing the hf/3e unit appear.
- **Summary:** No measurement ties the step unit to oxygen content.

### A-05: Instrumental origin ruled out

**Claim (verbatim).** "Instrumental uncertainty, such as inaccurate microwave frequency, can be ruled out as the origin" (p. 6)

**Internal evidence.** Device B gives hf/2e (Fig. 1c), which argues against a frequency error and against a fixed 2/3 voltage-scale error. B was measured at 70 K with 38-44 dBm (which needs the power amplifier), A1 at 10 K with 1-6 dBm. The dc circuit, voltmeter gain and offsets are not described anywhere (P-4). The only precise voltage readings, ED Fig. 4d,e, give 1.02 hf/3e: 14.8 GHz × h/3e = 20.40 µV against ≈ 20.81 µV, a 2% excess, several times the histogram width. A 2% error does not touch the 3:2 ratio but shows the absolute scale is not verified at that level.

**Alternatives.** Wrong frequency: excluded by linear scaling and B. Voltage gain: largely excluded if B and A1 shared the dc chain and range, which is stated only as "same measurement setup".

**Standard practice.** A description of the voltage chain and a calibration check in the same session would be normal for a claim that is a voltage value.

**Strongest reading.** A gross instrumental error is unlikely.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, ED Fig. 4d,e, Methods p. 16
- **Would settle it:** a known 2e junction measured on A1's lines, range and settings, and the source of the 2% offset.
- **Summary:** Control B makes a gross error unlikely, but the dc chain is undescribed and reads 2% high.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
