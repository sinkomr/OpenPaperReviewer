# Phase 3: Group B: Sample and measurement

### B-01: Measurements performed

**Check.** Fig. 2 shows the data. One device, one temperature, one gate voltage and one current; linear response at 50 nA is assumed rather than shown (P-12), which is a note and not a reason to lower this claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Abstract
- **Summary:** Fig. 2 shows nine Hall, longitudinal and non-local configurations with both field sweeps.

### B-02: Device composition

**Check.** Sb62 and Sb54 are evidently Sb0.62 and Sb0.54. No structural characterisation is shown, which is acceptable for a transport study on a previously grown film. Total thickness is 6 QL.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. II
- **Would settle it:** Correct the subscripts.
- **Summary:** The 4+1+1 QL structure is stated, but the subscripts Sb62 and Sb54 cannot be as printed.

### B-03: DC versus lock-in accuracy

**Check.** No lock-in data, accuracy budget or comparison is given. The statement may well hold for this setup, but nothing shows it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II
- **Would settle it:** Show both on a calibrated resistor network or on the device.
- **Summary:** No comparison data between DC and lock-in measurements are shown.

### B-04: Lock-in data violate symmetry

**Check.** Nothing in the paper shows these measurements, so neither their existence nor their size can be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. II
- **Would settle it:** Show the lock-in data with their frequency dependence.
- **Summary:** The lock-in data are not shown.

### B-05: Origin of the lock-in discrepancy

**Check.** Ordinary causes (phase setting, cable capacitance with high contact or device resistance, common-mode rejection, excitation amplitude) are not distinguished. The authors flag it for future investigation, so severity is Minor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II
- **Would settle it:** Frequency sweep of lock-in data against DC.
- **Summary:** No frequency dependence or circuit analysis is given; the paper itself calls it a topic for future work.

### B-06: Definition of resistance

**Check.** Eq. 1 reads R = I_ij/(V_k - V_l), which has units of conductance. Fig. 2 plots R/RK, so voltage over current is meant.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. II, Eq. 1
- **Would settle it:** Invert Eq. 1.
- **Summary:** Eq. 1 prints current divided by voltage, the reciprocal of a resistance; the figures plot voltage over current.

### B-07: Uncertainty relation

**Check.** Three resistor values spanning 100 ohm to 25 kohm bracket most of the measured range. This is an instrument uncertainty; whether it is the total uncertainty is B-08.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.1
- **Summary:** A plausible instrument-error relation from calibrated resistors (dR = 0.003R + 1.7 ohm), although the calibration data are not shown.

### B-08: dR taken as total uncertainty

**Claim (verbatim).** "We find a discrepancy that is within the range of the ∆R specified above, and therefore use ∆R as our measurement of total uncertainty." (Sec. IV.1)

**Internal evidence.** From Fig. 2, the three self-equivalent pairs agree: (8,1;5,4) +M - (-M) = 0.00020 RK (dR combined 0.00011), Hall sum -0.0025 +- 0.0038, longitudinal difference -0.0014 +- 0.0015. So the sentence holds for those pairs. Linearity and symmetry require more relations (methods Topic 2), for example R(8,1;5,4)+ + R(8,1;4,2)+ - R(8,5;1,2)+ = 0, measured 0.0020 +- 0.0003 RK (about 50 ohm). Up and down sweeps of (8,5;2,4) at +M differ by 0.0055 RK (140 ohm) against dR of 22 ohm.

**Alternatives.** Drift between sweeps or cooldown states, non-ideal geometry, or non-linearity at 50 nA; none is separated.

**Strongest reading.** The nominally equivalent pairs agree within dR; dR is a lower bound on the total uncertainty. The misfit in E-01 is much larger than these violations, so no conclusion changes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Would settle it:** Tabulate all values and test every linear identity; add the observed scatter to dR.
- **Summary:** The three self-equivalent pairs agree, but other exact identities among the data are violated by up to about six combined dR.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
