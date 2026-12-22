# Phase 3: Group E: Reconstruction model and interpretation

### E-01: Nonlinear decay in the depletion region

**Claim (verbatim).** "The reconstructed electric field profiles show a pronounced nonlinear decay within the depletion region" (Abstract; Sec. 2.4c; Fig. 6c)

**Internal evidence.** Fig. 6c: the zero-bias field falls from 249 kV/cm at 9 nm to 70 at 22 nm and then slowly to about 5 at 55 nm; the probe-convolved triangle does not follow it. Reviewer calculation: including a 21 nm tilt projection and a 3 nm Gaussian, the best triangle (peak and width free) leaves an rms misfit of 12 kV/cm, against 5.6 for a narrow exponential plus a weak long tail. So the nonlinearity is not explained by broadening.

**Literature.** Field-dependent permittivity in Nb:STO junctions gives nonlinear profiles [C-001], [C-002].

**Alternatives.** Majority-carrier (Debye) smearing, about 5 nm for εr = 300 and ND = 1.6×10^25 m^-3, is classical and omitted; it rounds the edge but is too short to make the whole tail. Non-uniform doping is possible and the paper says so.

**Standard practice.** One lamella, no error bars (P-3, P-19); the shape is large compared with the scatter.

**Strongest reading.** The measured profile is not the linear abrupt-junction profile.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a, 6c; Sec. 4.5
- **Summary:** The tail survives the broadening alternatives tried in this review.

### E-02: Field penetrates into LSMO

**Claim (verbatim).** "an extended penetration into the LSMO." (Abstract; Sec. 2.4c; Fig. 6c, 6e; Conclusion)

**Internal evidence.** The measured profile extends to about -10 nm (Fig. 6c), and the fitted field (Fig. 6e) rises linearly from about -11 nm. The probe-convolved ideal model lacks it. But Sec. 4.5 states a 6-8° tilt 'in the horizonal direction relative to the junction', and the forward model convolves only the probe function. If the interface is inclined, projection over t·tanθ ≈ 18-24 nm (t = 170 nm) spreads it ±9-12 nm, the size of the reported penetration. Reviewer calculation on the digitized Fig. 6c points: a field that is exactly zero in LSMO (two-exponential decay from x = 0, amplitudes and lengths free), convolved with a 21 nm top-hat and a 3 nm Gaussian, fits with rms 5.6 kV/cm (peak 249) and gives 46 and 157 kV/cm at -9.5 and -3 nm against 52 and 148 measured. Without the top-hat the same form gives rms 27 (20 with a 4 nm Gaussian, 10-15 with 5-6 nm). The zero-LSMO-field fit needs about 690 kV/cm at the interface before broadening, 2.8 times the measured peak. The calculation assumes the tilt inclines the interface, a top-hat projection kernel, and x = 0 at the true interface.

**Literature.** A La0.7Sr0.3MnO3 screening length of about 0.3 nm is estimated in ref. 32 [C-003], and the dead layer reported by ref. 45 is at most 8 unit cells, about 3 nm [C-005].

**Alternatives.** (1) Inclined interface (above). (2) The bias-dependent field seen far into LSMO (B-02). (3) Interface position error: x = 0 is not defined in the methods. (4) Probe tails larger than the Gaussian model (Fig. SI7 not supplied). None is excluded.

**Standard practice.** A penetration claim needs an edge-on interface or a measured projection kernel, and a zero-field control in the metal (P-6, P-22).

**Strongest reading.** A bias-dependent CoM signal is seen about 10 nm on the LSMO side; that it is a field inside LSMO is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.5 (6-8° tilt); Fig. 6c-e; C-003
- **Would settle it:** Repeat with the interface edge-on (tilt about the interface normal only) or include the measured projection in the model; show the tail is unchanged with tilt and thickness.
- **Summary:** Specimen tilt and the bias-dependent background can produce the LSMO-side signal; neither is excluded.

### E-03: Dead layer explains penetration

**Claim (verbatim).** "The extended electric field penetration into LSMO may be explained by a reduced (metallic) density of states in the first few unit cells" (Sec. 2.4c, p.12)

**Internal evidence.** Fig. 6e puts the field onset near -11 nm, about 28 unit cells. No estimate of screening with a reduced density of states is given.

**Literature.** Ref. 45 finds a non-metallic layer of about 8 unit cells (3.2 nm) on SrTiO3 [C-005]; refs. 46-47 support that dead layers exist [C-017], [C-018].

**Alternatives.** See E-02.

**Standard practice.** A screening-length estimate would be expected.

**Strongest reading.** A dead layer of a few unit cells could give field penetration of at most that order.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Fig. 6e; C-005
- **Would settle it:** A screening calculation for the dead layer compared with the fitted extent.
- **Summary:** A few unit cells (1-3 nm) cannot account for a fitted 11 nm extent.

### E-04: Reconstructed field from forward model

**Claim (verbatim).** "the corresponding original field distribution can be reliably fitted using eq. 4." (Sec. 2.4c, p.13; Fig. 6d-e)

**Internal evidence.** Fig. 6d follows the data closely for x > -10 nm; at -1.6 and -2.0 V it falls to zero in LSMO while data do not. The fit uses a 5th-order polynomial, interface widths and W(V) free within EBIC errors; no parameter values or uncertainties are given. The paper itself says the solution may not be unique.

**Literature.** Forward modelling is a normal approach.

**Alternatives.** The sharp cusp at +6 nm and the linear LSMO ramp are properties of the assumed form; the triangle-plus-ramp is built in by Eq. 4. A kernel including projection would give a different, one-sided profile (E-02).

**Standard practice.** Report parameters, covariance, residuals and sensitivity to kernel (P-10).

**Strongest reading.** A probe-convolved polynomial profile can reproduce the measured profiles near the junction; it is one of many.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6d-e; Sec. 4.7
- **Would settle it:** Fits with alternative forms and kernels, with parameter uncertainties.
- **Summary:** The model reproduces the data near the junction but omits tilt, misses the LSMO tail at high bias and has no uncertainties.

### E-05: Direct evidence of non-classical electrostatics

**Claim (verbatim).** "These results directly reveal the deviations of oxides Schottky junction from the ideal conventional Schottky depletion model, providing experimental signatures of non-classical interfacial electrostatics." (Abstract)

**Internal evidence.** The nonlinear decay stands (E-01); the LSMO penetration does not (E-02).

**Literature.** Field-dependent permittivity [C-001], [C-002] and interface low-permittivity layers [C-019] are known departures within classical electrostatics, and have been inferred for Nb:STO junctions before (the paper says so, p.13).

**Alternatives.** Non-uniform doping, Debye smearing and field-dependent permittivity are all classical Poisson electrostatics.

**Standard practice.** A claim of non-classical behaviour needs a classical model with the known material nonlinearity to fail.

**Strongest reading.** The profile differs from the textbook constant-permittivity, uniform-doping, abrupt-junction profile.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6c; C-001
- **Would settle it:** Solve Poisson with literature εr(E) and Debye tails, apply the full kernel, and show what remains unexplained.
- **Summary:** A deviation from the constant-permittivity abrupt model is shown; "non-classical" is not, and the LSMO part is unsupported.

### E-06: Doping variation not excluded

**Check.** E(x) fixes only the derivative of εE, so permittivity and space charge cannot be separated without further data. The caveat is correct.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.13
- **Summary:** A correct caveat; nothing in the data separates permittivity from charge density.

### E-07: Permittivity and interfacial layer describe the junction

**Claim (verbatim).** "These results demonstrate that a field dependent permittivity and a finite interfacial region can well describe the current oxide Schottky heterojunction" (Sec. 2.4c, p.13)

**Internal evidence.** Eqs. 4 and 12 are a polynomial in W - x plus linear ramps. No εr, ND or εr(E) appears, and no εr(E) is extracted or compared. A fit of a free polynomial cannot show that a particular mechanism describes the junction.

**Literature.** Using the Nb:STO permittivity form and constants quoted in ref. 4 (εr ≈ 277 at zero field at 300 K) [C-001] with ND = 1.6×10^25 m^-3 gives E(x) = √a·sinh[qN_D(W−x)/(bε0)]: at 0.65 V, W ≈ 35 nm and peak ≈ 390 kV/cm; the slope changes by only 1.26× across the depletion region (2.0× at 2.65 V). Reviewer fit of this form, broadened, to Fig. 6c gives rms 19-28 kV/cm. Assumes uniform doping and that those constants apply. Ref. 48 reports a tenfold fall of εr over 0.1-10 MV/cm [C-002].

**Alternatives.** Non-uniform donor density or compensation near the interface could give the long tail; the paper acknowledges this.

**Standard practice.** A mechanism claim needs a physics-based forward model with that mechanism and a comparison with alternatives (P-28).

**Strongest reading.** A flexible empirical profile with a finite interfacial region reproduces the data; field-dependent permittivity is a candidate contributor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. 4 and 12; C-001; C-002
- **Would settle it:** Fit the data with Poisson plus εr(E) and ND(x) models and compare residuals.
- **Summary:** The fit contains no permittivity; literature ε(E) gives only mild curvature.

### E-08: Consistency with indirect studies

**Check.** Refs. 48 and 51 report field-dependent permittivity in Nb:STO junctions [C-002], [C-014] (abstracts only). The agreement claimed is qualitative.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002; C-014; C-001
- **Summary:** Cited and other studies report field-dependent permittivity in Nb:STO junctions.

## Group E summary

- Verdicts: 3 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
