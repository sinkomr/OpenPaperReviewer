# Group C: Magnetostriction and critical fields

### C-01: Strain gauge probes in-plane deformation directly

**Claim (verbatim).** "This configuration allows the in-plane lattice deformation to be probed directly." (p. 6)

**Internal evidence.** No gauge type, reference gauge, temperature or field compensation, crystal size, in-plane axis or repeat is given. Isothermal steps in Fig. 3a are sharp, field-linked and far larger than the scatter, so they reflect a real change. The temperature sweeps in Fig. 4a are harder to reconcile with Fig. 3a: at 350 K the 0 and 40 kOe curves differ by about 370 ppm, whereas λ at 40 kOe is about -32 ppm at 320 K; at 320 K the curves differ by about -110 ppm. Since λ(H,T) - λ(H,100 K) is what that difference should measure, and λ at 100 K and 40 kOe should be small (the transition field is above 40 kOe there, by extrapolation of Fig. 3c), the above-TSR difference is unexplained (reading ±30 ppm).

**Literature.** No opened source bears on this particular setup.

**Alternatives.** Gauge or wiring background that differs between runs, low-field domain alignment above TSR (not seen as a low-field step in the 320 K isotherm), remounting between sweeps, cooling-history (domain) differences, or a thermal-hysteresis offset. Nothing in the paper excludes them.

**Bearing on conclusions.** The step, its temperature dependence and its tie to the reorientation rest on single isotherms (Fig. 3a) and on step fields seen independently in Figs. 2b and 3b; the thermal-strain claim rests on step temperatures (Fig. 4a). None uses the difference between sweeps, so this calls for a caveat and a validation run.

**Standard practice.** A compensated gauge, a blank or reference run, and closure between isothermal and isofield paths (P-4, P-11).

**Strongest reading.** The gauge detects field-induced in-plane strain changes; the absolute accuracy of the strain scale and of differences between separate sweeps is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 3-4, 6; Figs. 3a, 4a
- **Would settle it:** A reference-gauge or dilatometer measurement, with λ(H) and ΔL/L(T) from one mounting shown to close
- **Summary:** No gauge validation is reported, and temperature sweeps differ from isotherms by several hundred ppm above TSR

### C-02: Linear negative response above TSR

**Check.** Fig. 3a has only two temperatures at or above TSR. At 320 K λ falls roughly linearly to -32 ppm at 40 kOe without saturating. At 310 K, the quoted TSR, it reaches only about -8 ppm and is not clearly linear. Only one sweep is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Would settle it:** λ(H) at 330-350 K, as measured for MR
- **Summary:** Established at 320 K up to 40 kOe only

### C-03: Abrupt increase below TSR

**Claim (verbatim).** "an in-plane magnetic field induces an abrupt increase in magnetostriction" (Abstract; Fig. 3a)

**Internal evidence.** Fig. 3a shows steps of 59 to 118 ppm from 300 to 250 K and a rise to 130 ppm at 240 K, much larger than the few-ppm scatter. Step fields follow the M(H) and MR steps.

**Literature.** Field-induced reorientation at these fields is reported independently [C-002].

**Alternatives.** A gauge artefact or crystal rotation under torque could give a step; the systematic temperature dependence and agreement with M and MR make a lattice response the simpler reading.

**Standard practice.** Reversibility and repeat runs are not shown (P-12); not needed for the existence of the step.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a-c
- **Summary:** Large systematic steps at fields tracking the magnetization transition

### C-04: Exceeds 120 ppm at 240 K

**Check.** The 240 K curve reaches about 130 ppm at 40 kOe, the last point, and is still rising, so 120 ppm is exceeded near 39.5 kOe. One crystal, no uncertainty or gauge-factor information (P-3, P-8); the strain-scale question of C-01 applies.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 3a reaches about 130 ppm at 40 kOe

### C-05: Critical field and saturated value increase on cooling

**Check.** Step fields rise monotonically from 300 to 240 K, and plateaus rise 59, 70, 81, 93, 101, 118 ppm from 300 to 250 K. At 240 K there is no saturation within 40 kOe, so its saturated value is not measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Would settle it:** λ(H) at 240 K to higher field
- **Summary:** Monotonic from 300 to 250 K; 240 K does not saturate

### C-06: Comparable to Fe-based alloys

**Check.** About 120 ppm is within the range of Fe-Ga polycrystals (39-188 ppm in [C-004]; 188 ppm for the directionally solidified sample). The cited [7] is a first-principles study [C-008] and [25] concerns volume magnetostriction of a high-entropy alloy [C-009], so neither gives a like-for-like measured value. The fields needed here (up to 4 T) are far larger than for Fe-Ga.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; C-008; C-009; paper: p. 7
- **Would settle it:** Compare measured λ at stated fields with matched geometry
- **Summary:** Magnitude is comparable to polycrystalline Fe-Ga, at much higher field; cited references are not like-for-like

### C-07: Peak field agrees with magnetization and transport anomalies

**Claim (verbatim).** "The field position of this peak agrees with the anomalies in magnetization and magnetotransport" (Abstract)

**Internal evidence.** All three fields rise together on cooling. The values do not agree closely at low temperature. Step midpoints read from Figs. 2b and 3b and peak positions from Fig. 3d (±0.5 kOe) are, as dλ/dH peak / M / MR in kOe: 300 K 3.0/2.5/2; 280 K 10/9.5/9; 260 K 22/20.3/19.3; 250 K 29.5/26.8/25.5; 240 K 38.5/34.5/32.5. The peak exceeds the MR field by 6 kOe (18 %) at 240 K. Fig. 3c plots H_λFlip = 34.1 kOe at 240 K, which is not the 38.5 kOe of the main peak in Fig. 3d; at that field λ has only just begun to rise. The definition of H_λFlip is not given. The authors can point to Fig. 3c, where their three fields (H_SR, H_λFlip, H_MRFlip) agree within about 3 kOe (33, 34.1 and 31 kOe at 240 K; 25.3, 27.3 and 24.5 at 250 K); but 34.1 kOe is near the onset of the 240 K strain step, not the "field position of this peak".

**Literature.** No opened source bears on the comparison.

**Alternatives.** Different crystals or shapes (demagnetization), thermometer offsets between MPMS and PPMS, or sweep direction (hysteresis) could each shift the fields; none is discussed (P-14).

**Standard practice.** One stated definition of the critical field applied to all three, on one crystal and sweep direction.

**Strongest reading.** The three anomalies move together with temperature and agree to within about 1-3 kOe from 250 to 300 K; the offset grows on cooling and reaches 4-6 kOe at 240 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 3b, 3c, 3d
- **Would settle it:** M, R and strain at the same temperature on the same crystal in one orientation, both sweep directions, with one extraction rule
- **Summary:** Common trend holds, but the peak sits up to 6 kOe above the transport field and Fig. 3c does not plot the peak positions

### C-08: Response tied to spin reorientation

**Check.** The strain step appears only below TSR for H∥ab, in the same field range as the M(H) step, and both vanish above TSR (Figs. 2b, 3a). The offsets noted in C-07 are small compared with the 3-38 kOe range over which all move. [C-002] reports the field-induced reorientation.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Strain step and magnetization step move together across 240-300 K

## Group C summary

- Verdicts: 3 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03
- Registry changes made in this phase: none
