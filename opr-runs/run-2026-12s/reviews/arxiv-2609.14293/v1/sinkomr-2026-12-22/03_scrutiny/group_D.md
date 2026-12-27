# Group D: Calibration and validation

### D-01: Calibration of S and Qpara

**Claim (verbatim).** "Careful calibrations for the sensitivity and parasitic heat loss of the heat flux sensor are carried out with black Actar and tungsten mirror samples" (Sec. 1, p. 3; Sec. 5)

**Internal evidence.** S(T) and Qpara(T) are solved from two reference samples by forcing Eq. 3, so the references match the model by construction. S rises from about 1.15 to 2.75 uV m2/W (Fig. 5a), a factor of 2.4. Eq. 3 contains only exchange with the 80 K coldfinger, although F is 0.52-0.60 and the paper says the tungsten mirror loses less because of less loss "to the surroundings on the sample side". The view factor of the two calibration runs is not stated.

**Literature.** The same calibration method, at d = 2 mm (F = 0.85), gave S = 1.43 to 1.80 uV m2/W over 0-100 C, a factor of about 1.26 (C-001, Fig. S4), against about 1.6 to 2.75, a factor of about 1.7, over the same range here. The sensor model is not stated in this paper, so identity of the sensor is assumed.

**Alternatives.** A real thermopile temperature coefficient could produce part of the slope; the geometry dependence between the two studies argues it is not all. Hypothesis (assumes a 295 K surrounding seen with 1 - F = 0.45): the front face gains heat below room temperature and loses it above, which biases S low at low T and high at high T. For a black face at 100 C this exchange is about 0.95 x 0.45 x 5.67e-8 x (373^4 - 295^4) = 290 W/m2, or about 0.18 W on 6.45 cm2, comparable to the roughly 0.15 W black-to-tungsten difference in Fig. 5b.

**Standard practice.** Sensor sensitivity is normally independent of the sample geometry; the model should include every surface the sample face sees (P-10).

**Strongest reading.** An empirical transfer function, usable for samples in the same geometry whose stray exchange scales like that of the references.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 5; paper: Fig. 5a; C-001
- **Would settle it:** Repeat the two-reference calibration at two spacings, or with a cold shroud at 80 K around the sample; S(T) should not change.
- **Summary:** An empirical two-point calibration exists, but it omits the sample-to-surroundings exchange and appears to absorb it into S(T).

### D-02: Si-wafer validation

**Claim (verbatim).** "the processed experimental data with 5% uncertainty as markers agrees well with the modeling for all three silicon wafers of different emittance values, which undoubtedly verifies the cryothermal tests." (Sec. 5, p. 12; Fig. 5c; abstract; Sec. 7)

**Internal evidence.** Read from Fig. 5c (+/-4 W/m2): HDSi/Al 108 vs 93 at -14 C (+16%), 128 vs 113 at 0 C (+13%), 151 vs 137 at 12 C (+10%); LDSi/Al 35 vs 29 at -24 C (+20%), 59 vs 49 at 7 C (+20%). Above about 35 C the points follow the curves.

**Literature.** None.

**Authors' possible reply.** Three wafers of different emittance follow the curves over most of the range. Against Eq. 3 as printed (rather than the plotted curves, see E-06) the heavily doped wafer is within about 5-10% at both ends, but the lightly doped wafer still exceeds it by about 17-25% below 10 C (35 vs 28 W/m2 at -24 C; 59 vs 50 at 7 C).

**Alternatives.** A surroundings term (D-01) acting differently on intermediate-emittance samples, or emittance error at low T; neither is tested. These samples use the same model family as the calibration, so they test interpolation between the references, not the model's absolute accuracy.

**Standard practice.** State residuals (P-4).

**Strongest reading.** The calibration interpolates static samples to within about 5% above room temperature and 10-20% below.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5c
- **Would settle it:** A residual plot with uncertainty budget for the three wafers, and an independent absolute check.
- **Summary:** Agreement holds at higher temperature; below about 25 C markers exceed the model by about 10-20%, outside the 5% bars.

## Group D summary

- Verdicts: 0 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
