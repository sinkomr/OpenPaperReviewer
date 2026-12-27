# Group D: Magnetotransport and critical current

### D-01: No granular anisotropy in the transport of Cu20wt%Nb

**Check.** Figs. 14-15 give the same normal-state resistance (about 1.55-1.6e-4 Ω) and the same 8.2 K onset at theta = 0, 45 and 90 degrees. The field sets differ between panels (0-10 kOe, 0-8 kOe, 0-3 kOe), so no same-field comparison of the transitions is possible, and no tolerance is stated. 'Granular anisotropy' of a random three-dimensional array is not a quantity the text defines.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 14-15 (pp. 20-21)
- **Would settle it:** R(T) at the same fields for the three angles on one plot, with the excitation current stated.

### D-02: Normal-state resistance of 1.56e-4 Ω

**Check.** Fig. 14b and the axes of Figs. 14a, 15 show a saturation near 1.56e-4 Ω at H = 0, theta = 0 (1.6e-4 at 45 degrees; 1.55e-4 at 90 degrees). The text calls these values 'normalized', which they are not, since they are in Ω. The reading is consistent between the panels.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-03: Resistivity of about 1e-24 Ω cm 'found'

**Check.** On p. 21 the value 1e-24 Ω cm is a literature figure for a superconductor at J -> 0 (references [36], [40]) and is the input to Eq. 20, whose output is a resistance of 5e-23 Ω with the stated numbers (paper: 5e-24 Ω) and with length and width swapped. Nothing measured here approaches that value; the noise of Fig. 14b is about 3e-7 Ω. The Conclusion's 'we found values close to 1e-24 Ω cm' (p. 34) is not what Sec. II.III did. The measured normal-state R gives about 7.8e-7 Ω cm (L = 0.4 cm, A = 0.002 cm²) (P-16, P-30).

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 20 and text p. 21; Conclusion p. 34; Figs. 14-15
- **Would settle it:** Remove the claim, or give a measured resistivity with geometry and the voltage resolution.

### D-04: Maxwell effective resistivity of 8.48e-10 Ω cm

**Check.** Setting the resistivity of the Nb to zero and taking p = 0.2 from the weight fraction, the paper linearises the Maxwell expression to rho_Cu*(1 - 3p) = 0.4*2.12e-9 = 8.48e-10 Ω cm. For p = 0.2 the linearisation is poor: the exact form for zero-resistivity inclusions, rho_Cu*(1 - f)/(1 + 2 f), gives 1.2e-9 Ω cm at f = 0.2 (1.19e-9 for the 21 per cent volume fraction). rho_Cu = 2.12e-9 Ω cm comes from a web page [42]. The estimate is compared with the assumed 1e-24 Ω cm, not with the measured normal-state value about 920 times larger (P-30, P-16).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. 21-26 (p. 22)
- **Would settle it:** A comparison of the Maxwell estimate with the measured normal-state resistivity and the geometry used for it.

### D-05: Low-temperature resistivity is cubic (Debye) and not linear (Maxwell)

**Check.** The Maxwell formula is a composition rule at fixed temperature and says nothing about temperature dependence, so the contrast does not explain the mismatch between 1e-24 and 8.48e-10 Ω cm. The cited text [43] is a textbook (not opened). Phonon-limited resistivity of a three-dimensional metal at low temperature follows the Bloch-Grüneisen T⁵ law [C-005], not T³, and below Tc the question does not arise.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 23; C-005
- **Would settle it:** Delete the statement, or show the measured normal-state R(T) and its power-law fit.

### D-06: Jc of 406 A/cm² (2 K) and 152.5 A/cm² (4 K)

**Check.** Using Table 1 (Cu20wt%Nb strip 0.40 x 0.20 x 0.01 cm) and the currents of Fig. 16 (Ic about 0.17 A at 2 K and H = 0) or Fig. 18 (0.16 A at 4 K), Jc = 78-88 A/cm² (cross-section 0.2 x 0.01 cm) or 39-44 A/cm² (0.4 x 0.01 cm). 406 A/cm² needs 0.81 A, beyond the Fig. 16 axis (about 0.18 A). The Cu10wt%Nb value of 152.5 A/cm² would need 0.37 A with the Table 1 cross-section, and no I-V data for that sample are in the PDF. The table gives masses implying densities of 22-26 g/cm³, so the geometry is itself doubtful (P-16, P-15).

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 24; Table 1 (p. 5); Figs. 16, 18 (pp. 23-24)
- **Would settle it:** The Ic, cross-section and field used for each Jc, with the Cu10wt%Nb I-V curves.

### D-07: Ic(0) = 156 mA at 4 K used to normalize the Ic(H) curve

**Claim (verbatim).** "we show the curve describing the oscillatory behavior of the critical current that was normalized in I c ( 0 ) =156 mA" (Sec. III, p. 30; Fig. 18 (4 K))

**Internal evidence.** Fig. 18 (Cu20wt%Nb, 4 K) supports the value: with the 1e-7 V criterion the H = 0 and 2 Oe curves cross at about 0.16 A, and Ic falls to about 0.09 A at 16 Oe, with a steep fall between 4 and 6 Oe. Fig. 17 shows the same sample and temperature, at 1.9-20 Oe and 66-86 Oe, as curves that overlap for all fields and rise from about 30-40 mA (about 10 µV at 97 mA); with the same criterion this would give Ic of about 0.03 A and no field dependence over 1.9-20 Oe. Both cannot describe one measurement. Fig. 18's left and right panels also appear to show the same 4 K data on different scales, and the left panel's current axis is labelled mA with values 0.00-0.25. The baseline of Fig. 18 wanders by 0.02-0.03 µV, a quarter of the 0.1 µV criterion, and the 22-42 Oe curves have no sharp Ic.

**Literature.** No outside source is needed for the comparison of two figures of the paper.

**Alternatives.** Fig. 17 could be a different current range, a different run or contact configuration, or mislabelled; the paper does not say.

**Standard practice.** Ic(H) should come from one documented data set with criterion, baseline handling and error bars (P-8, P-9, P-18, P-26).

**Strongest reading.** Fig. 18 alone supports a 4 K Ic near 0.16 A at low field, falling with field up to 16 Oe. The paper's own Fig. 17 does not agree with it.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 16-18 (pp. 23-24)
- **Would settle it:** Which of Figs. 17 and 18 the Ic(H) curve was built from, with the raw I-V files for all fields.

### D-08: Micro-Hall sensor calibrates the field actually applied

**Claim (verbatim).** "A micro-Hall sensor with ten transverse voltage bridges (5.0 × 0.2 × 0.01 mm³) was used to calibrate the magnetic field actually applied to the sample." (Abstract (p. 1); Sec. II.II-II.III, pp. 20, 24-25; Conclusion (p. 33))

**Internal evidence.** Sec. II.III (p. 20) describes two calibrations of the residual field of the PPMS magnet with the Hall sensor (0.19 and 0.23 Oe, mean 0.21 Oe, subtracted). The sensor is described as in series with the sample on the puck. The calibration data are said to be 'elsewhere or at the supplementary material' and none was supplied. It is not said whether the same correction applies to the SQUID (MPMS) loops and M(T) curves, which carry Hc1J, Hc2J and the dc double transition, how large the remanent field of that magnet is, or where the sensor sits relative to the strip. The Conclusion says the sensor gave 'the best accuracy at the real external applied magnetic field'; no accuracy is shown. The fields of interest are 1-5 Oe for the ac data and about 24 Oe for the oscillations, so 0.2 Oe is small for the latter but large against 3.6 Oe (claim C-05).

**Literature.** No outside source was used.

**Alternatives.** Not an interpretation; the question is the size of the field error.

**Standard practice.** A field calibration should state method, uncertainty, field range, and apply to each magnet used (P-5, P-28).

**Strongest reading.** The PPMS residual field was measured twice by a Hall sensor (0.19 and 0.23 Oe) and subtracted. A calibration of the applied field over the range used, its uncertainty, and any treatment of the SQUID magnet are not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II.III pp. 20, 24-25; Conclusion p. 33
- **Would settle it:** The calibration data (Hall reading against set field for both magnets) with an uncertainty.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
