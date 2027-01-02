# Group A: Method, strain state and calibration

### A-01: Single-sample Montgomery measurement

**Check.** Measuring ρxx and ρyy on one crystal removes the unequal strain transmission between two bars, the problem Liu et al. describe for the differential method [C-003]. The geometrical conversion of Montgomery data is not shown, which matters for absolute values more than for this claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c); C-003
- **Summary:** One crystal under one strain state gives both components.

### A-02: Zero-force point

**Check.** Fig. 1(g) shows a flat force of zero above about +130 V on a 10 K sweep. It fixes the zero of force, which is what is claimed; it does not fix the zero of strain when the stack shows hysteresis.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III, p. 3, Fig. 1(g)
- **Summary:** The force plateau is visible in Fig. 1(g).

### A-03: c-axis Young modulus

**Claim (verbatim).** "we estimate the c-axis Young’s modulus of CsV3 Sb5 to be Yc ≈ 35 ± 3 GPa, consistent with theoretical calculations of the elastic constants" (Sec. III, p. 3, Fig. 1(h))

**Internal evidence.** The straight line in Fig. 1(h) has a slope near 26 GPa (read, ±2), so the quoted 35 GPa includes a correction of about +35%. The correction is said to be in the Supplemental Material. The panel is labelled T = 70 K and the caption says T = 100 K. Loading and unloading branches differ by up to about 0.2% strain at fixed stress. The sentence is printed twice.

**Literature.** Frachet et al. give DFT constants c11 = 108, c33 = 32, c12 = 52, c13 = 16 GPa and call them crude estimates [C-001]. From these, Ec = 1/s33 = c33 - 2c13^2/(c11+c12) = 32 - 512/160 = 28.8 GPa: 18% below 35 GPa, which is agreement only at the level of a crude calculation.

**Alternatives.** The difference between 26 and 35 GPa depends on the assumed glue thickness and modulus, neither given in the main text.

**Standard practice.** A compliance correction is normally given with its numbers and a blank or a second sample thickness.

**Strongest reading.** The mounted stack has an apparent modulus near 26 GPa, of the same order as the DFT value for the crystal.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(h); C-001
- **Would settle it:** The glue thickness and modulus used, or stress-strain curves for two sample thicknesses.
- **Summary:** The epoxy correction that turns the raw slope into 35 GPa is in the missing supplement.

### A-04: Strain state on the titanium platform

**Claim (verbatim).** "the out-of-plane strain is governed by the sample’s intrinsic Poisson response, εzz = −ν13 εxx . Based on the elastic stiffness constants derived from DFT calculations [21], ν13 ≈ 0.28" (Sec. III, p. 4, used in Eqs. (1), (2))

**Internal evidence.** The paper states that εyy = -0.32 εxx is imposed by the platform. A crystal with a free top face then has σzz = 0, so c13(εxx + εyy) + c33 εzz = 0 and εzz = -(c13/c33)(1 - 0.32) εxx. With c13/c33 = 16/32 = 0.50 this is εzz = -0.34 εxx. The value 0.28 is -s13/s11, the Poisson ratio for free uniaxial stress, where εyy = -0.44 εxx: -(0.50)(1 - 0.44) = -0.28. The two conditions cannot both hold.

**Literature.** The constants are those of Frachet et al. [C-001], whose supplement gives -s13/s11 ≈ -0.28 as the sample ratio and itself uses it with a piezo-stack whose in-plane ratio is 0.43, close to the sample value of 0.44, so the error is negligible there. Liu et al. define the ratio in Eq. (1) as -εzz/εxx of the glued, constrained sample [C-003].

**Alternatives.** Partial strain transfer or a curved platform would change both strains; neither is measured or mentioned.

**Standard practice.** The strain tensor of a bonded crystal is derived from the imposed in-plane strains and σzz = 0, with the constants and their uncertainty stated.

**Strongest reading.** εzz has the opposite sign to εxx and a magnitude of roughly 0.3 εxx.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III, Eq. (2); C-001; C-003
- **Would settle it:** A direct measurement of εzz on the platform-mounted crystal, or the decomposition redone with εzz = -(c13/c33)(εxx + εyy) and a stated uncertainty on c13/c33.
- **Summary:** With εyy fixed by the platform, the same constants give εzz = -0.34 εxx, not -0.28 εxx.

### A-05: Unambiguous disentanglement of the two A1g channels

**Claim (verbatim).** "This approach allows us to unambiguously disentangle the symmetric elastoresistivity contributions that are inherently mixed in standard experimental geometries" (Sec. IV, pp. 5-6; also Abstract and Conclusions)

**Internal evidence.** In-plane strain and c-axis compression mix εA1g,1 and εzz in different proportions (ratios εzz/εA1g,1 of about -1 and -10), so the 2 × 2 system is well conditioned. Its coefficients are not measured: ν13 and ν31 come from DFT, the sample-platform strain relation is inconsistent (A-04), no εzz or in-plane strain of the crystal is measured in the in-plane geometry, the in-plane Tc and TCDW slopes are not printed, and no coefficient in Table I or Fig. 4(e,f) carries an uncertainty in the main text. The paper says the statistical and systematic uncertainties of Table I are in the Supplemental Material [26] (Sec. III, p. 4), which was not available; that does not remove the inconsistent strain relation, which is in the main text. The elastoresistivity coefficients are less sensitive to it than a1: m11+m12 and m13 at 80 K move by 10% or less.

**Literature.** Frachet et al. describe their DFT constants as crude estimates [C-001].

**Alternatives.** The two geometries also use different crystals, thicknesses and mountings, so differences in strain transfer enter the solved coefficients directly.

**Standard practice.** An uncertainty propagated from the constants and slopes to each separated coefficient.

**Strongest reading.** Within linear response and assumed elastic constants, the two data sets allow estimates of m11+m12, m13, a1 and a2. The estimates of a2 and m13 are fairly stable; a1 for Tc is not (C-07).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III-IV; C-001
- **Would settle it:** Measured strain components in both geometries, and error propagation over a stated range of c13/c33 and c13/(c11+c12).
- **Summary:** Two geometries give two combinations, but separating them rests on crude DFT constants with no stated uncertainty.

### A-06: Earlier in-plane result

**Check.** The abstract of Ref. [22] reports almost identical slopes along [100] and [110] and infers that c-axis strain dominates [C-004]. Full text was not reached.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-004
- **Summary:** The abstract of the cited paper reports nearly identical slopes for the two directions.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-04, A-05
- Registry changes made in this phase: none
