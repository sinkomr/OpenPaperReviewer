# Group D: Modelling

### D-01: Plastic strain reaches 70%

**Claim (verbatim).** "the local strain in the impact zone reached 70%" (abstract; Fig. A2d)

**Check.** Fig. A2d's scale ends at 0.70 and the face is saturated, so 0.70 is a plot ceiling and the peak may be higher; most of the specimen is far lower. The value is computed, not measured, and the fit that underlies it reports no dimensional comparison (D-04). Narrower statement: in the authors' simulation, plastic strain near the face reaches at least about 0.7 at 245 m/s. A measured face diameter change would test it. Defence pass: p.17 and p.20 say the figure comes from the simulation, and Fig. A2a,c show the rod shapes beside the model; but p.18 says 'both experimental and modeling results' give 70%, no strain measurement or dimensional comparison is reported, so the narrowing stands.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. A2, Table A1, p.18
- **Would settle it:** Measured and simulated final length and diameter profile for each velocity.
- **Summary:** A simulated value at the top of the plot scale, from a fit with no reported agreement measure.

### D-02: Temperature stays below 200°C

**Claim (verbatim).** "The temperature increase of the sample during impact at 245 m/s did not exceed 200°C" (abstract; p.23, Fig. A5b)

**Check.** Fig. A5b: scale 295.1-500.0 K, with the top (red) band, 482.9-500 K, over the contact face. From 295.1 K that band is a rise of 188-205 K (210-227°C), and values above the scale top, if any, are drawn in it. So the map agrees with a rise of about 200 K but cannot show that it 'did not exceed' 200°C. The abstract says 'increase', p.17 says the temperature does not exceed 200°C and p.23 'rises to ~200°C'. An independent estimate, ΔT = 0.9∫σ dε/(ρc) with σ ≈ 1 GPa (assumed), ε = 0.7, ρ = 7900 kg/m³ (assumed), c = 472 J/(kg K), gives 0.9×7e8/3.73e6 = 169 K, the same order. With the paper's own constants and a reference rate of 1/s (assumed; not stated) the flow stress, and so the heating, would be several times larger. Narrower statement: the simulation gives a heating of about 200 K at the face, with no upper limit shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. A5b
- **Would settle it:** Unclipped temperature maximum from the simulation and the stated reference rate and melting point.
- **Summary:** The simulated rise is about 200 K, but the map is clipped at 500 K, so no upper bound is shown.

### D-03: Strain rates

**Claim (verbatim).** "At the initial moment of impact at 120 m/s, the strain rate in the impact zone reaches 4·104 s–1, while at 245 m/s, the strain rate reaches 2·105 s–1." (p.21, Fig. A4)

**Check.** Fig. A4 scales are per ms: first-frame maxima 61 /ms (6e4 /s) and 482 /ms (5e5 /s). The quoted 4e4 and 2e5 /s lie within them. These are simulated values; the order of magnitude is what v/L and the plastic front width allow (245 m/s over 1 mm is 2.5e5 /s).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. A4
- **Summary:** Matches the simulation maps to within their local peaks.

### D-04: Johnson-Cook parameters

**Claim (verbatim).** "The parameters of the Johnson-Cook (JC) constitutive model were determined using a combined experimental and computational approach." (abstract; Table A1)

**Check.** Table A1 gives five strength constants from 'over 300 combinations' matched to final geometry. No residual, tolerance, simulated-against-measured dimensions, sensitivity, reference strain rate or melting temperature is given, and the failure constants have no stated source although no fracture occurred. Five parameters against a shape are generally not unique. C = 0.2 is about 24 times the 8.18e-3 listed for comparison (Table A1 gives it as published data, attributed to [98] in the text; the value was not checked in that source, whose abstract alone was read [C-004]). With ε̇0 = 1 /s (assumed) and ε̇ = 1e4 /s the rate factor is 1 + 0.2 ln(1e4) = 2.84, and at ε = 0.7 the flow stress (300 + 1700×0.7^0.88)×2.84 ≈ 4.4 GPa before softening, against roughly HV/3 ≈ 1.3 GPa (Tabor) from the measured 3800 MPa. A much larger ε̇0 would remove the discrepancy, so it cannot be judged without it. Eq. A1 as printed also raises the strain rate to the power n. Narrower statement: a parameter set was found that the authors report as reproducing the deformed shapes.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Appendix A, Table A1; C-004
- **Would settle it:** ε̇0, Tm, a table of measured and simulated dimensions for all velocities, and a check against an independent test such as Hopkinson-bar curves.
- **Summary:** A parameter set is given, but its fit quality, uniqueness and reference rate are not.

### D-05: Calculated yield strength follows hardness

**Claim (verbatim).** "the calculated dependence of the yield strength (YS) on the distance from the impact plane of the sample also exhibits a linear trend (Fig. A3) and qualitatively corresponds to the experimental dependence HV(x)" (p.20)

**Check.** Fig. A3 declines roughly linearly (R² = 0.98) as HV does at 120 m/s. The stated 245 m/s result is not plotted. The wording is qualitative and is supported as such.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. A3, Fig. 7
- **Summary:** A qualitative match, shown at 120 m/s.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
