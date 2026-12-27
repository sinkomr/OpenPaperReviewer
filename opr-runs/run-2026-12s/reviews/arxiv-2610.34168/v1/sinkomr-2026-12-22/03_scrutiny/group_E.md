# Group E

### E-01: anisotropy well captured by the model

**Claim (verbatim).** "The observed anisotropic in-plane magnetoresistance can be well captured by our geometric model considering the field misalignment effect." (Abstract)

**Internal evidence.** Quantitative fits are shown for one mounting of one film (sample 4, 10-25 K). Samples 1-3 and the Corbino film are not fitted. Fig. 3 reproduces single- and double-dip forms qualitatively with an assumed quadratic R(theta), although the measured R(theta) is V-shaped. The fit inputs are inconsistent with Fig. S4(a) (D-06).

**Literature.** Li et al. explained a similar FeSe/STO pattern with a one-angle projection [C-001].

**Alternatives.** A flexible R(theta) input plus a twofold term can match the shapes without fixing the geometry.

**Standard practice.** Fits to more than one mounting with a parameter table (P-9, P-15).

**Strongest reading.** Eq. (1) accounts qualitatively for the observed line-shape families and their symmetry.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4, S4(a)
- **Would settle it:** Forward prediction for both mountings of one film from R(theta) measured in the same cooldown.
- **Summary:** Qualitative capture is shown; the quantitative fit covers one mounting and rests on inputs that do not match the supplementary data.

### E-02: quantitative reproduction of single and double dips

**Claim (verbatim).** "our model quantitatively reproduces the observed single-dip and double-dip R(φ) line shapes and identifies the corresponding misalignment conditions." (III, p. 10)

**Internal evidence.** The only quantitative curves (Fig. 4a) are sample 4, and all of them have two dips. No single-dip data set (sample 2, sample 3 before remounting) is fitted, and no angles are given for any of them. The single-dip case appears only as the schematic simulation of Fig. 3(d-f) without data.

**Literature.** No outside source involved.

**Alternatives.** Not applicable beyond those of E-01.

**Standard practice.** Fit the single-dip sets and report their angles (P-9, P-15). Sample 3 before and after remounting is the natural test.

**Strongest reading.** The model produces both line-shape types, and one double-dip set is fitted.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2(c),(d), 3, 4
- **Would settle it:** Fits of the sample 3 curves of Fig. 2(d),(e) with one th_f and two sets of th_s and phi0.
- **Summary:** No single-dip data are fitted; only double-dip data from one film are reproduced quantitatively.

### E-03: framework to quantify and disentangle misalignment

**Claim (verbatim).** "Our study provides a practical framework for quantitatively assessing and disentangling the field misalignment effect in angular-dependent measurements on 2D or layered superconductors." (IV, p. 10; also abstract)

**Internal evidence.** What is demonstrated: a remount diagnostic (B-03) and a correct geometric formula (D-01). Quantitative separation is shown only through the sample 4 fit, which has the input inconsistency of D-06, unreported parameters and no independent check of the angles or of the twofold remainder.

**Literature.** Li et al. already used a rotated remount and a misalignment-angle fit on FeSe/STO [C-001]. The addition here is a second angle for the field tilt and the use of R(theta). Two-axis mapping removes the tilt directly [C-008], and current switching tests the remainder [C-009].

**Alternatives.** The remainder after fitting can contain current-direction effects (D-05).

**Standard practice.** Validation on a case with known tilt, or against two-axis data (P-18).

**Strongest reading.** A useful qualitative check: if a remount changes the line shape, the feature is not intrinsic; Eq. (1) gives the allowed geometry.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2-4, S4; C-001; C-008
- **Would settle it:** Blind recovery of a deliberately introduced tilt, compared with two-axis mapping.
- **Summary:** Qualitative diagnosis is shown; quantitative disentangling is not validated.

### E-04: applies to other device geometries

**Claim (verbatim).** "This model is also broadly applicable to in-plane magnetoresistance measurements with different device geometries." (III, p. 10)

**Internal evidence.** Eq. (1) contains no device property, so theta(phi) holds for any contact layout. The resistance part (R(theta) and a current-dependent term) is tested only on four-probe data; the Corbino data of Fig. S5 are not modelled.

**Literature.** None.

**Alternatives.** In a Corbino disk the current direction is averaged, so the in-plane term may differ.

**Standard practice.** Fit at least one Corbino data set.

**Strongest reading.** The angle formula applies to any geometry; resistance modelling is demonstrated for four-probe only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10; Fig. S5
- **Would settle it:** A model fit to Fig. S5(c).
- **Summary:** The geometry is general; the resistance model is not shown for Corbino data.

### E-05: how earlier work treated misalignment

**Check.** Xiang et al. and Zhang et al. estimate the tilt that would be needed and find it implausibly large [C-005, C-006]; Hamill et al. model a precessing normal and estimate about 2.4 deg against tenths of a degree realistic [C-007]; Wan et al. null it by two-axis mapping [C-008]. Li et al., cited elsewhere in the paper, also fitted a remounted FeSe/STO pattern [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The cited examples used estimates or projection arguments.

### E-06: two-axis method takes 30 times longer

**Claim (verbatim).** "it requires repeated scans and is very time consuming, taking approximately 30 times as long as single-axis rotation measurements." (III, pp. 9-10)

**Internal evidence.** No timing, step count or source is given. The sentence sits after a citation of Wan et al. for the procedure.

**Literature.** I saw no such factor in a search of the text of Wan et al. [C-008].

**Alternatives.** The factor depends on the number of polar steps and settling time.

**Standard practice.** State the sweep parameters behind the estimate.

**Strongest reading.** A two-axis procedure needs more scans than a single sweep.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 9-10; C-008
- **Would settle it:** Measurement times for both procedures on one setup.
- **Summary:** The factor is asserted without data or source.

## Group E summary

- Verdicts: 1 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02
- Registry changes made in this phase: none
