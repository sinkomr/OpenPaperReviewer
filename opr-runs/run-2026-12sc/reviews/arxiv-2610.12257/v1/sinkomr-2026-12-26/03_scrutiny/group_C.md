# Scrutiny, group C: Wide pressure range, field dependence, phase diagram

### C-01: Minimum of 0.98 K at 12.3 GPa

**Check.** T_c90 recomputed from the vector traces matches Fig. 4 to 0.02 K. Two points need disclosure but do not change this claim. (i) Fig. 4 has a point at 6.3 GPa (about 1.52 K) with no trace in Fig. 3(a) and no mention in the text. (ii) Data up to 5.1 GPa come from a silicone-oil cell and data from 5.5 GPa from what the text implies is a KBr cell; T_c falls 0.57 K between 4.16 and 5.1 GPa but drops 0.65 K over the 0.4 GPa from 5.1 to 5.5 GPa, a step consistent with an offset between runs.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3(a) traces give 1.64, 1.42, 1.21, 0.98 K at 5.5, 7.0, 10.2, 12.3 GPa.

### C-02: Re-increase to 4.46 K at 47.7 GPa

**Check.** Recomputed from the vector traces (normal-state value taken at the highest temperature), T_c at 90 / 50 / 10 % is: 12.3 GPa 0.98/0.93/0.91 K; 15.8 GPa 1.42/1.19/1.06; 21.5 GPa 1.70/1.29/1.12; 31.5 GPa 2.28/1.48/1.22; 40.5 GPa 3.83/3.45/2.97; 47.7 GPa 4.37/3.88/3.38. The upturn is robust. Between 12.3 and 31.5 GPa, however, T_c90 rises 1.30 K while T_c10 rises 0.31 K, because the transitions are broad and, at 15.8–31.5 GPa, sit below a resistance hump. At 47.7 GPa the recomputation gives 4.37 K against the quoted 4.46 K; the difference depends on where the normal-state value is taken and is within the 0.2 K point spacing of that trace.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The rise above 12.3 GPa holds under 90, 50 and 10 % criteria, though its shape depends on the criterion.

### C-03: Cause of the broadening

**Check.** Pressure gradients in a solid medium are a likely contributor, but no ruby readings at several positions, no line width and no comparison run are reported. The shoulder at 5.5 GPa and the resistance humps at 15.8–31.5 GPa point to inhomogeneity of some kind.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** Ruby R1 readings at several positions in the chamber at the higher pressures.
- **Summary:** No gradient measurement is reported; inhomogeneity, deviatoric stress in solid KBr or mixed phases are not separated.

### C-04: Field suppression confirms superconductivity

**Check.** At 5.5 and 47.7 GPa the zero-field trace reaches zero and moves down with field. Other pressures show zero resistance in Fig. 3(a).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both pressures show zero resistance and a systematic field suppression.

### C-05: Upper critical fields

**Check.** The points cover T/T_c ≈ 0.72–1 (5.5 GPa) and 0.69–1 (47.7 GPa). For h(t) = (1-t²)/(1+t²) the slope dh/dt at t = 1 is -1, so H_c2(0) equals T_c times the slope at T_c. The orbital WHH estimate for the same slope is 0.693 of that (factor recalled, not checked against a source in this run): about 0.22 T and 4.6 T. The text gives 5.49 GPa where the figure says 5.5 GPa.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b,c) insets
- **Would settle it:** Data to lower T/Tc, or quote a range covering the usual models.
- **Summary:** The formula fits the measured range, but data stop near 0.7 Tc, so Hc2(0) is model-dependent and has no uncertainty.

### C-06: No Pauli pair-breaking

**Check.** 1.84 × 1.64 = 3.02 T and 1.84 × 4.37 = 8.04 T are correct; the second uses 4.37 K, not the 4.46 K quoted elsewhere (which would give 8.21 T). H_c2 below H_p means the paramagnetic limit is not reached [C-019]. At 47.7 GPa the ratio is 0.82; a Maki parameter estimate √2 × 4.6/8.04 ≈ 0.8 (using the WHH orbital value of C-05) is not negligible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III; C-019
- **Would settle it:** A WHH fit with the Maki parameter free, using lower-temperature data.
- **Summary:** Both fits lie below the weak-coupling limit; that does not show paramagnetic effects are absent, especially at 6.61 of 8.04 T.

### C-07: Two superconducting domes

**Check.** Fig. 4 shows a maximum near 0.6 GPa, a minimum at 12.3 GPa and then T_c rising at every step to the last point, 47.7 GPa. A dome needs a maximum and a fall; neither is observed. The shaded SC-II region in Fig. 4 is itself drawn rising to 50 GPa; its edge is a guide that does not pass through the data (above the 31.5 GPa point, below the 40.5 GPa one). In the parent, later work finds the second-phase maximum at about 45 GPa (5.8 K) [C-002] or 53.6 GPa (5.2 K) [C-005] and a decline beyond; a dome of that kind is a fair expectation here but it is not a measurement on this compound. Alternatives for the rise (continued increase, saturation, a structural change) are not excluded. The supportable statement is: a low-pressure dome followed by re-strengthening of superconductivity up to 47.7 GPa.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4; C-002; C-005
- **Would settle it:** Data above 48 GPa until Tc passes a maximum and falls.
- **Summary:** A first dome and a re-increase are shown, but Tc is still rising at the highest pressure, so no second dome is established.

### C-08: Resemblance to the parent over a wide range

**Check.** CsV3Sb5 shows T_c falling to below 0.3 K at 11.4 GPa [C-004] or about 1 K near 14 GPa [C-002], then re-emerging. The resemblance claimed is in this overall shape. It does not extend to the low-pressure structure (which the paper itself contrasts) or to a second-phase maximum, which this data set does not reach (C-07).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002; C-004; C-005
- **Summary:** Suppression to a minimum near 12 GPa followed by a rise matches published CsV3Sb5 diagrams over 0–48 GPa at the qualitative level.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-07
- Registry changes made in this phase: none
