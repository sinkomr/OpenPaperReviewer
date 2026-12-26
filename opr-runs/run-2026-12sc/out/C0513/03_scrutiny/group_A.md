# Group A: Sample, geometry and parameters

### A-01: Sample description

**Check.** One film, x = 0.145, Tc = 15.7 K, c axis in the substrate plane. Stated, not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3
- **Summary:** Routine sample description; no R(T) or diffraction for this film is shown.

### A-02: Measurement geometry

**Check.** Fig. 2 and Fig. A1 show the same axes: j along x, c along y, B along z.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** Geometry is consistent between Fig. 2, the text and Appendix 1.

### A-03: Direction of vortex motion

**Claim (verbatim).** "With this configuration of the external magnetic field and current in the flux - flow regime (see below), the vortices moved perpendicular to the current and magnetic field along the c axis" (Sec. 3, p.7)

**Internal evidence.** No measurement of vortex velocity is shown. A transport current j along x with B along z does push a vortex along y, which is c. But the flux-flow field is E = B x v: with B along z and v along y it points along -x. It contributes to the longitudinal voltage, not to Uy between the Hall contacts.

**Literature.** The Fiske-step theory the paper uses has fluxons moving along the layers, driven by c-axis current, with dc voltage across the layers V = uBs [C-001].

**Alternatives.** A voltage across the layers needs vortex motion along x, driven by the leakage current j_y of Appendix 1. Motion along c is also against intrinsic pinning. A small Hall angle or misalignment could also give a y voltage.

**Standard practice.** The paper does not separate these.

**Strongest reading.** The applied current exerts a force on the vortices along c. That this motion occurs and produces the analysed structure is not shown. The Fiske argument does not rest on this sentence: Appendix 1 (p.18) and Sec. 4.2 (p.13) invoke a leakage current j_y across the layers, which would drive vortices along x. So the finding calls for a correction of the description, not a change to a conclusion.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3, Fig. 2; C-001
- **Would settle it:** Show which vortex velocity component produces the y voltage, or measure the x voltage on the same sweep.
- **Summary:** Motion along c by itself gives an electric field along x, not along the measured y direction.

### A-04: Josephson penetration depth

**Claim (verbatim).** "the Josephson penetration depth." (Table 1 and text, p.7 (value 100 ± 5 um in Table 1))

**Internal evidence.** Table 1: gamma = 18, s = 0.6 nm. For intrinsic junctions lambda_J = gamma*s = 18 x 0.6 nm = 10.8 nm. The table gives 100 ± 5 um, a factor 100e-6 / 10.8e-9 = 9.3e3 larger. No formula or source is given for the value.

**Literature.** lambda_J = gamma*s is the length used for this compound in [C-006].

**Alternatives.** lambda_J = sqrt(Phi0 / 2 pi mu0 jc d) with a low measured film critical current density (about 50 A/cm^2 for d = 50.6 nm) would give 100 um. The paper states no formula and no jc, so which definition was meant is not known.

**Standard practice.** An uncertainty of 5 um is quoted with no derivation (P-2).

**Strongest reading.** L = 4.3 mm far exceeds lambda_J for either value, so the long-junction statement stands.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1; C-006
- **Would settle it:** Recompute lambda_J = gamma*s from Table 1.
- **Summary:** Table 1 gives 100 um; gamma*s from the same table is 11 nm, about 9000 times smaller.

### A-05: In-plane penetration depth

**Claim (verbatim).** "Table 1: Parameters of investigated Nd2-xCexCuO4 film." (Table 1, p.7 (lambda_ab = 25 nm), used on p.10)

**Internal evidence.** The claim judged is the lambda_ab = 25 nm entry of this table, repeated as 250 Å on p.10. No source is given. lambda_c = 450 nm is also given without source.

**Literature.** A microwave study of Nd2-xCexCuO4 crystals reports lambda(0) = 2725 Å from an s-wave fit that its authors say the data do not follow well [C-004]. A preprint on an x = 0.145 film uses about 300 nm [C-005].

**Alternatives.** Film disorder lengthens lambda_ab rather than shortening it by ten times (general expectation, not checked against a source). A typing slip of one digit (250 nm) would explain it.

**Standard practice.** c0 scales as 1/lambda_ab. With 250 nm: c0 = 1.6e5 m/s, cN = 1.1e5 m/s, and Eq. (12) then gives Neff about 2.4e4 instead of 2.4e3.

**Strongest reading.** The value is used consistently in the calculation; it is the value itself that is in doubt.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1; C-004; C-005
- **Would settle it:** Measure or cite lambda_ab for this film and redo Eqs. (9) and (12).
- **Summary:** lambda_ab = 25 nm is about ten times below measured values for this material family, and it sets c0, cN and Neff.

## Group A summary

- Verdicts: 2 Supported, 0 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-05
- Registry changes made in this phase: none
