# Group E: Pressure consistency

### E-01: Tungsten and ruby pressures agree to 0.72 GPa

**Claim (verbatim).** "the diffraction-derived pressure agreed with the independent ruby measurement to a median absolute difference of 0.72 GPa over the 1036 frames below 20 GPa." (Sec. 3.4, p. 7)

**Internal evidence.** Gasket tungsten was fitted with no pressure prior over a 0–100 GPa search, using the Birch–Murnaghan EOS of Dewaele et al. [8]. Only a median is reported: no plot of the difference against pressure, no spread (interquartile range or a percentile), no number of frames per pressure, and no statement of the ruby scale or the ruby uncertainty. The reference EOS paper recalibrated the ruby scale upward ("confirming recent suggestions of an underestimation of pressure", [C-001]), so which ruby scale the recorded pressures use affects the agreement and its growth with pressure. Gasket and chamber pressures may differ by design (E-02). "1036 frames below 20 GPa" cannot be checked against Fig. 4b, which shows no frame counts. The EOS parameters used are not given.

**Literature.** [8] measured compression of tungsten to 153 GPa ([C-001], abstract). The title says "above 94 GPa", whereas the abstract gives 94 GPa as the upper limit for Ta, Au and Pt and 153 GPa for Al, Cu and W; the abstract does not say how these fit together, and the tungsten data range was not otherwise checked. Use of the EOS below 20 GPa is within the range of validity of an EOS anchored at the ambient volume, but the accuracy of that EOS below 20 GPa is not stated in the abstract, which is all that could be read.

**Alternatives.** The agreement may be driven by EOS and ruby-scale choices that partly cancel; a median of 0.72 GPa at pressures below 20 GPa is also not small compared with the 3–5% ruby-gauge uncertainty typically quoted at these pressures (judgement, no source opened).

**Standard practice.** A scale-to-scale comparison reports scale names, the difference against pressure, its spread and the uncertainty of each scale (P-3, P-4, P-22, P-23, P-24; C-002).

**Strongest reading.** For frames below 20 GPa, the tungsten-derived pressure and the ruby pressure differ by a median of 0.72 GPa; the meaning of that figure depends on scale choices and a spread that are not given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.4 p. 7; C-001
- **Would settle it:** A plot of tungsten minus ruby pressure against ruby pressure, with the scale names and spread.
- **Summary:** One median is given with no spread, scale names or plot.

### E-02: Divergence at high pressure

**Claim (verbatim).** "At higher pressures the two scales diverged, where both ruby uncertainty under nonhydrostatic conditions and the spatial separation between tungsten in the gasket and ruby in the sample chamber become relevant." (Sec. 3.4, p. 7)

**Internal evidence.** The size of the divergence is not given. Fig. 4b allows an estimate. At 50.7 GPa the ten assigned tungsten lines lie at q = 2.90, 4.11, 5.03, 5.80, 6.50, 7.11, 7.68, 8.21, 8.70, 9.17 Å⁻¹ (±0.03), each 1.0 ± 0.1% below the value expected at 50.7 GPa from a third-order Birch–Murnaghan EOS for tungsten (2.93, 4.15, 5.08, 5.86, 6.56, 7.18, 7.76, 8.29, 8.79, 9.27; a0 = 3.165 Å, K0 = 295 GPa, K0' = 4.3, recalled and not verified in this run; changing to K0 = 310, K0' = 4.0 moves q by under 0.01 Å⁻¹). A 1.0% increase in lattice parameter is a 3% increase in volume; with a bulk modulus near 470–500 GPa at 40–50 GPa this corresponds to a pressure lower by about 14 GPa, so the tungsten pressure is about 36 GPa where ruby gives 50.7 GPa (calculation; ±3 GPa from the reading and ±2 GPa from the EOS parameters). The two explanations offered are plausible and are listed as "relevant", not tested.

**Literature.** [C-001] abstract mentions ruby recalibration and measurements to 153 GPa for tungsten; it does not give EOS parameters.

**Alternatives.** Gasket tungsten under nonhydrostatic stress, a pressure gradient across the cell, or the ruby scale choice. A 14 GPa offset is large for scale differences alone (judgement).

**Standard practice.** A divergence is quantified before it is explained (P-4, P-22).

**Strongest reading.** The two pressures differ increasingly at high pressure; the paper offers two untested reasons and does not give the size, which by this estimate is about 30% of the ruby pressure at 50.7 GPa.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. 3.4 p. 7; Fig. 4b p. 8 (measured)
- **Would settle it:** The tungsten-minus-ruby difference versus pressure above 20 GPa, with ruby scale and gasket-versus-chamber positions.
- **Summary:** A divergence is stated without size; Fig. 4b implies about 14 GPa at 50.7 GPa on a recalled EOS.

### E-03: The pressure prior as a rejection criterion

**Claim (verbatim).** "Without the constraint, 18% of tungsten fits differed from the recorded pressure by more than 5 GPa, and neon was assigned in more than ten times as many frames, often at pressures far from the measurement conditions. The pressure prior therefore acts as a physical rejection criterion against otherwise plausible positional coincidences." (Sec. 3.4, p. 8)

**Internal evidence.** Two percentages and a ratio with no counts, figure or table: "18% of tungsten fits" (of how many) and "more than ten times as many frames" (from how many to how many). The inference "therefore acts as a physical rejection criterion" needs that the extra neon frames and the >5 GPa tungsten fits are wrong assignments. For neon this is plausible (neon is in the sample chamber, and "pressures far from the measurement conditions" are shown as the criterion). For tungsten it is not shown: by E-02, gasket tungsten legitimately sits up to about 14 GPa from the ruby value at the top of the series, so a >5 GPa difference does not make a fit wrong; at high pressure the constrained run must also have allowed offsets this large, which means the prior's allowed interval is wide there (the interval is not stated). The paper admits the constraint "can also reject a real assignment if the pressure metadata ... is wrong" (Sec. 4).

**Literature.** Not applicable.

**Alternatives.** The 18% may be mostly real gasket offsets; the neon excess may include true neon at the measured pressures.

**Standard practice.** A with/without comparison reports counts and some ground truth for the changed assignments (P-6, P-8, P-21).

**Strongest reading.** Removing the pressure prior changes assignments substantially (18% of tungsten fits shifted by more than 5 GPa; ten-fold more neon frames), which is consistent with the prior excluding spurious matches; that the changed assignments are the spurious ones is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.4 p. 8 (no counts); Sec. 4 p. 9; Fig. 4b p. 8
- **Would settle it:** The counts behind both numbers and, for a sample of the changed assignments, whether the unconstrained pressure was the better physical description.
- **Summary:** The with/without effect is large; its reading as spurious matches rests on no counts or ground truth.

## Group E summary

- Verdicts: 0 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
