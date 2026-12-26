# Phase 3: Group D

### D-01: Theoretical potential 0.155 V

**Claim (verbatim).** "the theoretical potential of the Ag/AgCl | 5.49 M LiCl RE was determined to be Etheoretical = 0.155V vs RHE at pH = 0." (p10, Eq. 6)

**Internal evidence.** Eq. 6 is E = E0 − (RT/F) log[a_Cl], with E0 defined (p10) as the potential of the Ag/AgCl electrode with saturated 4 M KCl, +0.199 V. That E0 already contains the chloride activity of saturated KCl, so subtracting the full LiCl term counts chloride twice. With RT/F = 25.69 mV: using log10(5.49) as printed gives 0.180 V; using ln(5.49) gives 0.199 − 0.0437 = 0.155 V, so the number was evidently computed with ln. From the paper's own premises the ideal result is 0.199 − 25.69 mV × ln(5.49/4) = 0.191 V.

**Literature.** Recalled, unverified: the AgCl/Ag standard potential is about 0.222 V [C-013], giving 0.179 V ideal; the LiCl mean activity coefficient near 6 mol/kg is large (about 2.7) [C-012], giving about 0.150 V. If so, the true value may be close to 0.155 V, but not by the calculation shown.

**Alternatives.** Agreement can arise from the two departures (wrong E0, unit activity coefficient) offsetting.

**Standard practice.** A theoretical potential needs the standard potential and an activity model stated (P-9, P-10).

**Strongest reading.** The potential may lie near 0.15 V; the paper's calculation does not show it.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p10, Eq. 6
- **Would settle it:** Recompute from the AgCl/Ag standard potential with a stated chloride activity for 5.49 M LiCl.
- **Summary:** Eq. 6 as defined does not give 0.155 V as a valid Nernst value

### D-02: Corrected experimental potential 0.152 V

**Claim (verbatim).** "the corrected reference potential is" (p11, Eq. 7)

**Internal evidence.** E_obs = 0.175 V at pH 0 and E_LJP = −23.62 mV give 0.1514 V, which rounds to 0.151, not 0.152 (unrounded E_obs near 0.176 would explain it). The sign of the correction is right: Henderson places the LiCl side about 23.6 mV above the HCl side. One electrode and one solution are used, with no uncertainty. The same correction at pH 1 (0.256 V, junction −27.54 mV, RHE 59 mV lower per pH unit) gives about 0.169 V if the nominal pH is used, 18 mV higher; the two points should agree.

**Literature.** The Henderson form with limiting conductivities is approximate at 5.49 M; [40] calls it less accurate than Nernst-Planck [C-001].

**Alternatives.** Errors in the HCl concentration, junction model or RHE would shift the value.

**Standard practice.** A calibration value needs replicates and an uncertainty budget (P-2, P-12).

**Strongest reading.** The electrode sits about 0.15-0.17 V above SHE at 25 °C, on one measurement.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p11, Fig. 5a
- **Would settle it:** Replicate electrodes, several solutions, a second reference, and a stated uncertainty.
- **Summary:** A single uncorroborated point; the pH 1 data give a value 18 mV higher

### D-03: Agreement validates behaviour and calibration

**Claim (verbatim).** "This value closely matches the theoretical potential of 0.155 V, validating both the Nernstian behavior and the experimental calibration" (p11)

**Internal evidence.** The comparison is between 0.152 V and the 0.155 V of D-01. The latter does not follow from Eq. 6 as defined, and the former has no uncertainty and differs by 18 mV from what the pH 1 data give. A 3 mV difference between these two cannot validate either. It also cannot validate Nernstian behaviour, which needs a concentration dependence.

**Literature.** Recalled activity data [C-012] suggest an activity-based prediction near 0.150 V, which would agree with the measurement; this is unverified and is not in the paper.

**Alternatives.** Offsetting errors.

**Standard practice.** Agreement claims need both values with uncertainties (P-2).

**Strongest reading.** A measured value near 0.15 V exists; its agreement with a correct prediction is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: p10-11, Eqs. 6-7
- **Would settle it:** A correct activity-based prediction compared with replicated measurements with uncertainties.
- **Summary:** The theoretical side is mis-derived, so the agreement validates nothing

### D-04: Henderson especially advantageous at high ionic strength

**Check.** The cited preprint [40] says its Nernst-Planck program is an advantage over software using 'the less accurate Henderson's equation', can include non-ideal activities, which matter when concentrations are not low, and finds Henderson somewhat underestimates the junction potential in its example [C-001]. It does not say Henderson is advantageous at high ionic strength; it indicates the reverse.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; paper: p10
- **Would settle it:** A Nernst-Planck calculation with activities for this junction.
- **Summary:** The cited source calls Henderson the less accurate method

### D-05: Henderson junction potential −23.62 mV

**Check.** Recomputed with the standard Henderson equation, the S-table conductivities and 5.49 M for both Li and Cl: −23.63 mV. The printed Eq. S1 has a sum in the denominator (which would give about −4.6 mV) and Table S1 prints 5.29 M Cl (−23.18 mV); both look like typesetting errors (Topic 3). The claim is about the Henderson value, which holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced from the stated inputs

### D-06: Junction potentials stay bounded

**Check.** Table S2 values run from −22.9 to −42.9 mV over 0.01-5 M HCl; recomputation agrees. This is for HCl only, in the ideal model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed values match Table S2

### D-07: Difference from a KCl-filled electrode

**Check.** Table S2 gives 9.56 mV at 1 M, 5.41 mV at 3 M and 39.9 mV at 0.01 M; recomputed values agree within 0.05 mV. These are calculated, ideal-model values, as the paper says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed values match

### D-08: Temperature dependence of the junction potential

**Claim (verbatim).** "These corrected ionic conductivities were subsequently incorporated into the Henderson equation to evaluate the temperature dependence of the liquid junction potential" (p12, Fig. 4b)

**Internal evidence.** Table S5 reproduces from its inputs (−13.33 to −27.53 mV). But (i) the partner solution is 1 M HCl, which freezes a few kelvin below 0 °C (ideal cryoscopy, 2 × 1.86 K kg/mol × 1 mol/kg ≈ 4 K), so no liquid junction exists at −10 to −40 °C in that system. (ii) λ0(H+) is extrapolated linearly to 10 % of its 25 °C value at −40 °C, and the H+/Li+ ratio falls from 9.0 to 2.9; this produces most of the trend. With ratios held at 25 °C the −40 °C value is −18.5 mV, not −13.3. (iii) α for Li+ and Cl− below 25 °C was derived relative to 4 °C but applied about 25 °C. (iv) α measured on 5.49 M LiCl is applied to limiting conductivities.

**Literature.** The temperature relation is cited to handbooks [41], [42], not opened.

**Alternatives.** A different temperature law for λ0 changes the result by several mV.

**Standard practice.** Junction potentials at temperature need measured mobilities or an independent electrochemical check (P-16).

**Effect.** The conclusions and the calibrated value (Eq. 7, p11; p13) use only the 25 °C junction potential, so none of them changes.

**Strongest reading.** The ideal junction potential against 1 M HCl near and above 0 °C is of order −20 to −28 mV.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p12, p24-27, Table S5
- **Would settle it:** Junction potentials for solutions that are liquid at temperature, checked by measurement.
- **Summary:** Modelled solution is frozen below about −4 °C and the extrapolation is uncontrolled

### D-09: Conductivity values of 5.49 M LiCl

**Claim (verbatim).** "The calculated conductivity and molar conductivity values at each temperature are reported in Table S4." (SI p23)

**Internal evidence.** Resistances from three readings give Table S4; arithmetic is consistent with a cell constant of 1.418 cm-1, against 2 cm / 1.4 cm2 = 1.429. No calibration with a conductivity standard is described. κ falls only from 0.115 S/cm at 25 °C to 0.050 at −40 °C.

**Literature.** A LiCl solution at the eutectic composition is reported at 1.83 mS/cm at −70 °C [C-003]. That is another concentration and temperature, so it does not contradict 50 mS/cm at −40 °C, but the implied fall over 30 K would be steep compared with the slow fall measured here.

**Alternatives.** Parallel plates in an open geometry have an effective cell constant that differs from d/A; a series resistance would flatten the temperature dependence.

**Standard practice.** Conductivity cells are calibrated with KCl standards (P-18, unverified judgement).

**Strongest reading.** Relative trends of resistance with temperature were measured; absolute conductivities are uncalibrated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p23, Table S4
- **Would settle it:** Repeat with a calibrated cell.
- **Summary:** Cell constant is geometric and uncalibrated

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03, D-05
- Registry changes made in this phase: none
