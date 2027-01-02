# Scrutiny, group B: TES electrical characterization

### B-01: Switching currents

**Check.** The same values appear in Secs. 5.1, 7 and 9. No IV curve or uncertainty is given. The factor of 2.0 between them matters greatly for the spectral comparison (see D-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 5.1
- **Summary:** Reported consistently; no curves are shown.

### B-02: Transition temperatures

**Claim (verbatim).** "The superconducting transition temperatures for the W TES were measured to be approximately 29 mK for the AJA detector and 37 mK for the SEGI detector." (Sec. 5.1; Sec. 7)

**Internal evidence.** Tc is inferred from a drop in an AC readout amplitude while warming the mixing-chamber plate. Each thermometer is accurate to 5 mK, so the 8 mK difference has an uncertainty of up to about 7 mK if the errors are independent. No trace, width or repeat count is given.

**Literature.** None needed.

**Alternatives.** Thermometer offsets and thermal gradients between thermometer and chip during warming.

**Standard practice.** R(T) or IV-derived Tc with widths (P-6).

**Strongest reading.** The AJA TES probably has the lower Tc (the lower switching current agrees); the size of the difference is loose.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 5.1
- **Would settle it:** Both TESs measured against one thermometer, or R(T) curves.
- **Summary:** Operational estimates with 5 mK thermometer accuracy and no curves shown.

### B-03: Cause of the Tc shift

**Claim (verbatim).** "We believe that annealing of the tungsten TES during the 150 °C preparation step before aluminum deposition in the AJA system reduced Tc by a few millikelvin." (Sec. 5.1)

**Internal evidence.** No W film was measured with and without the 150 C step. The quoted difference is 8 mK.

**Literature.** None was checked for this point.

**Alternatives.** Wafer-to-wafer W Tc variation, air exposure, or the argon etch.

**Standard practice.** A control W sample (P-5).

**Strongest reading.** The Tc difference accompanies a difference in thermal history.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 5.1
- **Would settle it:** Witness W films with and without the 150 C step.
- **Summary:** A hedged proposal with no heated/unheated control.

### B-04: Operating point on the transition

**Claim (verbatim).** "operating currents of approximately 16.1 µA for the AJA detector and 32 µA for the SEGI detector at the steepest part of the tungsten TES transition." (Sec. 9)

**Internal evidence.** Sec. 5.1: the bias was varied 'to identify the onset of resistive behavior' and pulses were taken at those thresholds. Sec. 9 calls the same settings the steepest part of the transition. No R(T), IV or loop-gain data are shown.

**Literature.** Pulse size per unit energy depends on the operating point [C-002].

**Alternatives.** The two TESs may sit at different fractions of normal resistance, which by itself changes pulse height and decay time.

**Standard practice.** IV curves with the operating resistance fraction for each channel (P-6).

**Strongest reading.** Each channel was biased where it first showed resistance.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 5.1; Sec. 9
- **Would settle it:** IV curves and the operating R/Rn for both channels.
- **Summary:** Sec. 5.1 sets the bias at the onset of resistive behaviour; no measurement locates the steepest part.

### B-05: Lower bias current follows lower Tc

**Check.** Calculation: with tungsten cooled by electron-phonon coupling, P = Sigma V (Tc^5 - Tb^5) [C-002]. For Tb = 15 mK, (37^5 - 15^5)/(29^5 - 15^5) = 3.47. At equal resistance I = sqrt(P/R), so the expected current ratio is 1.86, against 32/16.1 = 1.99. This assumes equal volume, resistance and operating fraction.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 5.1; C-002
- **Summary:** An electron-phonon power law gives a current ratio near the measured one.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
