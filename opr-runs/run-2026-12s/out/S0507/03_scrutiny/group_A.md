# Group A: Calibration and probes

### A-01: Linear scaling at 2 eV

**Check.** Fig. 1c shows both proxies on an E^2 line over about 0.5-1.9 MV/cm, which is what one-photon absorption gives. This is a calibration at one above-gap energy.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both probes follow E^2 over 0.5-2 MV/cm.

### A-02: Phonon assignment

**Check.** Fig. 1b shows a 27 GHz oscillation with a near-cosine phase (SI Sec. 4). Refs. [25, 26] were not opened; the frequency and launch phase are consistent with an acoustic strain pulse.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 27 GHz damped cosine, consistent with a strain wave; cited assignments not opened.

### A-03: Two proxies used interchangeably

**Claim (verbatim).** "relative probes of n, and use them interchangeably throughout this work." (p. 2)

**Check.** Figs. 1c and 2c,d show the two agreeing at 2, 0.97 and 0.71 eV. They are two features of one reflectivity trace, so they are not independent measurements. Fig. 3d-i uses A_phonon only, because time zero was not sampled finely in the MIR (SI Figs. S10, S11). The SBE and deformation-potential arguments (SI Sec. 3) are calculations, not a MIR cross-check. Strongest reading: the two track each other where both were measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Figs. S10, S11
- **Would settle it:** Both proxies at 0.38 and 0.42 eV versus field.
- **Summary:** Agreement shown only for NIR and 2 eV; the two come from the same trace, and in the MIR only one is used.

### A-04: Pump pulse duration

**Claim (verbatim).** "Both near-infrared and mid-infrared pulses have ∼100 fs pulse duration at the sample position (Supplementary Text S2)." (p. 7, Methods)

**Check.** SI p. 13 deconvolves the probe from the 100 fs (NIR) and 140 fs (MIR) cross-correlations to 75 fs and 125 fs pumps. The 100 fs in the methods is the NIR cross-correlation width. At fixed fluence E scales as 1/sqrt(duration), so using 100 fs instead of 75 or 125 fs changes E by sqrt(75/100) = 0.87 or sqrt(125/100) = 1.12 (calculation; which value entered E is not stated). The simulations also use 100 fs.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Sec. 2, p. 13
- **Would settle it:** State which duration enters E at each photon energy.
- **Summary:** The cited SI section gives 75 fs (NIR) and 125 fs (MIR).

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
