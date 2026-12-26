# Phase 3: Group B, mechanical subsystem

### B-01: Force sensor is linear

**Check.** Fig. 10b is linear over +/-0.2 N; the reference loads used are not described.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 10b is linear over +/-0.2 N; the reference loads used are not described.

### B-02: LVDT calibration

**Check.** Fig. 10a follows Eq. 3 closely.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 10a follows Eq. 3 closely.

### B-03: Force noise

**Check.** Inset scatter fits; 0.0003 pF x 0.104 N/pF = 31 uN, short term only, drift noted by the paper.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Inset scatter fits; 0.0003 pF x 0.104 N/pF = 31 uN, short term only, drift noted by the paper.

### B-04: Magnetic background force

**Check.** Fig. 10c gives a smooth 0.02-0.065 N curve matching the quoted quadratic at its ends.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 10c gives a smooth 0.02-0.065 N curve matching the quoted quadratic at its ends.

### B-05: Tensile benchmark verifies force and displacement

**Claim (verbatim).** "Mechanical benchmark tests further verify the force and displacement measurements under uniaxial tensile loading." (Abstract, Results)

**Internal evidence.** Fig. 6b plots F/A against the LVDT stretch for 11 samples; 10 lie near sigma = mu (lambda - 1/lambda^2), one lies above. F/A = mu f(lambda) tests the combination of force, area, gauge and mu together, so it verifies the force only if mu and A are known independently. Neither is documented. Sec. 3.1 itself calls it a consistency check.

**Literature.** The paper's own cited sources give mu of about 30 to 35 kPa for this recipe [C-002, C-003, C-001, C-004].

**Alternatives.** A force scale error, a cross-section error or a mu fitted to these or similar data would each give the same plot.

**Standard practice.** A force check normally uses dead weights or an independently characterized standard (P-3).

**Strongest reading.** The LVDT and force-sensor readings give reproducible neo-Hookean-shaped curves with an apparent modulus near 20 kPa in 10 of 11 samples. Fig. 10 supports the sensor calibrations separately.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1, Fig. 6b; C-002; C-003
- **Would settle it:** A description and data of the independent modulus measurement, and sample dimensions.
- **Summary:** Agreement with a mu = 20 kPa line checks consistency only, since how mu was measured is not shown.

### B-06: Independently measured modulus

**Claim (verbatim).** "with the independently measured shear modulus µ = 20 kPa of the gel." (Fig. 6 caption, p. 9)

**Internal evidence.** The value appears in the Fig. 6 caption, Sec. 3.1 and Eq. 8. No measurement is described anywhere.

**Literature.** Ref. [42] reports mu = 35.2 +/- 1.4 kPa for 13.8 % / 2.6 % gel [C-002]; [30] E = 105.6 +/- 4.2 kPa, i.e. 35.2 kPa [C-003]; [34] uses 35 kPa for 13.8 % / 2.67 % gel in a glycerol-water mixture [C-001]; [46] estimates E of about 90 kPa (mu about 30 kPa) for 13.8 % / 2.7 % gel in water [C-004]. 20/35 = 0.57 and 20/30 = 0.67, so 33 to 43 % lower.

**Alternatives.** The gel may really be softer (swelling in the index-matching solvent, the labelled monomer, particles, a preparation change); the solvent is not named. Or the force or area scale is off. The paper's data do not separate these.

**Standard practice.** A modulus entering a derived field is reported with method and uncertainty (P-2, P-4).

**Strongest reading.** mu = 20 kPa describes the Fig. 6b curves; that it is an independent measurement is not shown. The lower value is not thereby wrong.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6 caption; Sec. 3.1; C-002; C-003; C-001; C-004
- **Would settle it:** The independent measurement (method, solvent, samples, uncertainty), or a calibrated dead-weight check of the sensor plus sample dimensions.
- **Summary:** No method, data or uncertainty is given, and cited works report about 30 to 35 kPa for this recipe.

### B-07: Local against average stretch and stress

**Claim (verbatim).** "the second benchmark consists of a comparison of average force and displacement measurements from the mechanical sub-system with the local values of stretch and stress, obtained from particle tracking" (Sec. 3.1, pp. 7-8)

**Internal evidence.** Fig. 6a shows displacement vectors with no extracted stretch. The horizontal axis of Fig. 6b is described as the LVDT stretch (p. 8). No plot or number compares the two, and Sec. 3.1 does not come back to it.

**Literature.** None needed.

**Alternatives.** Without the comparison a scale error in the optical calibration would go unnoticed in this test.

**Standard practice.** A cross-calibration reports local against global stretch over the range tested (P-8).

**Strongest reading.** Particle tracking recovers a displacement field that looks like uniaxial stretch.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 3.1, Fig. 6
- **Would settle it:** A plot of particle-tracked lambda against LVDT lambda for the tensile tests.
- **Summary:** No local stretch from particle tracking is reported or compared with the LVDT stretch.

### B-08: Neo-Hookean description

**Claim (verbatim).** "The experimental response is well described by the incompressible Neo-Hookean material model, with a shear modulus of µ = 20 kPa." (Sec. 3.1, pp. 8-9)

**Internal evidence.** Read from Fig. 6b: one data set reaches 26.4 kPa at lambda = 1.555, where 20 x (1.555 - 1/1.555^2) = 22.8 kPa, a ratio of 1.16. The text does not mention it.

**Literature.** Neo-Hookean behaviour of this gel is assumed in [30] and [34] [C-003, C-001].

**Alternatives.** The outlier could be a sample difference or a gripping or zeroing error.

**Standard practice.** Scatter and any excluded or anomalous test are normally stated (P-11).

**Strongest reading.** Most samples follow a neo-Hookean curve with mu near 20 kPa up to lambda about 1.6.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6b
- **Would settle it:** A fitted mu per sample with its spread.
- **Summary:** Ten of 11 tests follow the line; one lies about 16 % above it at its largest stretch.

## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-06
- Registry changes made in this phase: none
