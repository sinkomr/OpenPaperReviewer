# Phase 3: Group B, Surface channel and band model

### B-01: Density collapse marks a surface channel

**Check.** A2's Hall signal departs strongly from the reference at 2 V (Fig. 3e). Tunnelling to a screening surface layer is reported in refs 29 and 30 [C-013] [C-014].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3e shows parallel conduction in A2 at higher gate voltage, and the behaviour matches published surface-tunnelling work.

### B-02: Thicker cap, earlier surface accumulation

**Claim (verbatim).** "a thicker residual Si-rich cap region promotes earlier formation of the surface accumulation layer." (p. 6; Abstract; Conclusions)

**Internal evidence.** Fig. 2a: no collapse in A1 up to 0.8 V; collapse near 0.50 V (A2) and 0.21 V (A3). Fig. 2b: the surface well deepens with cap thickness.

**Literature.** Si has the lower conduction band against strained SiGe at the interface; surface accumulation by tunnelling is reported [C-013] [C-014].

**Alternatives.** Device-to-device scatter in trap charge could shift onsets; with one device per wafer it is not measured, but a 0.3 V difference with the expected sign is large.

**Standard practice.** Repeat devices per wafer (P-15) would be normal; optional for the sign of the trend. (P-8, P-15)

**Strongest reading.** As written, for these three devices.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a-b
- **Summary:** Onset falls from none (A1) to about 0.50 V (A2) to 0.21 V (A3), in the direction the band model gives.

### B-03: Simulations reproduce the onset trend

**Check.** Fig. 2b shows deeper surface wells for thicker caps at unstated gate voltage. No simulated onset voltage appears anywhere, so 'systematically underestimate its magnitude' cannot be checked.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6-8, Fig. 2b
- **Would settle it:** A table of simulated against measured onset voltages with the boundary conditions.
- **Summary:** Band profiles show the ordering qualitatively; no simulated onset voltages or boundary conditions are given.

### B-04: Trap charging suppresses A1 surface well

**Claim (verbatim).** "This discrepancy may be explained by the progressive charging of interface trap states, which screens the gate field and limits further band bending" (p. 6; p. 10, Fig. 4d, 4f)

**Internal evidence.** Fig. 4d: threshold shift rises to 0.21 V as the density saturates; Fig. 4f: slow decay of n in saturation.

**Literature.** Saturation by tunnelling to the interface is reported [C-016]; gate-induced trap filling and hysteresis are reported for Ge/SiGe [C-017].

**Alternatives.** Localised, non-conducting electrons in the surface well would give the same threshold shift and saturation; nothing separates them.

**Standard practice.** Capacitance or C-V measurement, or relaxation versus temperature. (P-6, P-20)

**Strongest reading.** Charge accumulates between gate and quantum well in A1 once the density saturates.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d, 4f; C-017
- **Would settle it:** Gate capacitance through the saturation region.
- **Summary:** Threshold drift shows charge accumulation in A1, but not whether it sits in traps or in a non-conducting surface layer.

### B-05: No parallel channel in A1

**Claim (verbatim).** "indicating no appreciable traces of a parallel conduction channel even at high gate voltages." (p. 8, Fig. 3a-b; Abstract)

**Internal evidence.** Fig. 3a, 3b: rho_xx at B = 0 is 23-24 ohm in both; rho_xy overlaps to about 3 T and departs slightly above, upward. A parallel channel like that in A2 (Fig. 3e) would be far larger.

**Literature.** Saturation without surface conduction matches the ref 28 picture of tunnelling-limited density [C-016].

**Alternatives.** A non-conducting surface population is not excluded, but the claim is about conduction.

**Standard practice.** A second device would be normal; optional. (P-5, P-15)

**Strongest reading.** No detectable parallel conduction in this A1 device up to about 3 V.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a-b
- **Summary:** QHE traces at about 0.65 V and 3 V are nearly equal up to 3 T, unlike A2.

### B-06: Parallel conduction in A2 at high bias

**Check.** At 5 T rho_xy is about 7.5 kohm against about 12.5 kohm for the reference.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3e shows a strongly reduced, curved Hall resistance.

### B-07: Surface layer improves buried mobility

**Check.** Fig. 2c stops before the surface channel forms and no mu(n) is given after the collapse. Fig. 3c (before) and 3d (after) are at nearly the same Hall slope, so the same density (about 2.5e11 cm-2), and the zero-field rho_xx falls from about 61 to 54 ohm per square, a mobility gain of about 10%. Screening by a surface layer is reported elsewhere [C-013] [C-014]; no measurement here isolates it as the cause.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8, Fig. 3c-d; C-013; C-014
- **Would settle it:** mu(n) before and after the collapse on several A2 devices.
- **Summary:** Fig. 3c-d show about 10% lower resistance at equal density after the collapse in one device; screening as the cause is plausible but not tested.

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: splits or merges, or none: none
