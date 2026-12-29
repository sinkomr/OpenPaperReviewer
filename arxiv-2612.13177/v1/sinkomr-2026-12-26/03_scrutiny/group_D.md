# Group D: Origin of the strain

### D-01: Strain exceeds elastic response

**Claim (verbatim).** "The measured strains far exceed those expected from a linear elastic response to the weak twist" (Abstract; p. 8; Sup. 7, 9)

**Internal evidence.** Omega = 1.75e-3 rad/um, R = 0.4 um: Omega R = 7.0e-4, (Omega R)^2/2 = 2.4e-7, against measured strains of 1e-3 to 3e-3. The finite-element control reaches 1e-5 to 1e-4 %.

**Literature.** Consistent with standard elasticity of twisted prisms.

**Alternatives.** A much softer anisotropic modulus changes prefactors but cannot bridge four orders for a metric source of order (Omega R)^2.

**Standard practice.** Adequate. Checklist: P-14.

**Strongest reading.** Claim holds as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sup. Secs. 7, 9
- **Summary:** Recomputed: half (Omega R)^2 is 2.4e-7 at 400 nm, four orders below 0.1 %.

### D-02: Size of the longitudinal estimate

**Claim (verbatim).** "this yields an expected longitudinal strain in the order of 10⁻⁶–10⁻⁷, roughly three orders of magnitude below the in-plane strains resolved by BCDI" (p. 8)

**Internal evidence.** 3e-3 / 2.4e-7 = 1.2e4.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Supplement says 'three to four'. Checklist: P-8.

**Strongest reading.** The gap is at least three orders.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p. 8; Sup. 7.3
- **Would settle it:** Write 'three to four orders'.
- **Summary:** Against 1e-3 to 3e-3 the gap is three to four orders, nearer four for the 2.4e-7 estimate.

### D-03: Liquid-crystal and quadratic couplings too weak

**Check.** Frank terms of order 1e-5 and below, quadratic coupling about 1e-7, against strains of 1e-3. Evidence: Sup. Eqs. 37-43, Figs. 18, 19. Checklist: P-14.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sup. Sec. 10; C-003
- **Summary:** Frank terms of order 1e-5 and below, quadratic coupling about 1e-7, against strains of 1e-3.

### D-04: Orientation-dependent coupling suggested

**Claim (verbatim).** "suggesting an orientation-dependent elastic coupling instead" (Abstract; p. 8)

**Internal evidence.** All controls in Sup. 7-10 are responses to the imposed twist. The step that the strain 'cannot arise directly from twist-induced longitudinal extension', so that another field is needed, is sound; that the field is the tilt is not shown.

**Literature.** No source.

**Alternatives.** Eigenstrain from drying, silica condensation or composition gradients, interface stress with the glass, or growth-sector differences need no twist. The model predicts strain proportional to Omega R; measured rms falls by about 1.7 (0.12 to 0.07 %) while sqrt(area) falls by about 1.2 at constant twist (Fig. 3, this review's reading), larger than Omega R alone predicts. Shape also changes: the paper's own model (Fig. 4d,f, digitised) gives hexagonal/triangular rms ratios of 0.6-0.7 for xx, yy, xy (measured 0.3-0.5 for those two sections), so this does not decide between sources.

**Standard practice.** A test of the dependence on twist (sign, rate, zero) is needed. Checklist: P-3, P-4.

**Strongest reading.** A tilt coupling is a candidate that can reach the right order with a large enough coefficient.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 8; Sup. Secs. 7-10
- **Would settle it:** Correlate strain amplitude and sign with twist rate and handedness across spicules and species.
- **Summary:** Excluding elastic responses to twist leaves coupling as one candidate; sources unrelated to twist were not tested.

### D-05: Linear coupling allowed by chirality

**Claim (verbatim).** "Such a coupling, breaking the symmetry between right and left twist, is forbidden in achiral structures, but permitted here by the chirality of the P3121 space group" (p. 9)

**Internal evidence.** Asserted without a tensor analysis.

**Literature.** Representation theory (computed here): under a threefold axis the in-plane tilt couples linearly to the deviatoric strain, not to the trace (two constants); 321 leaves one. The achiral classes 3m and -3m allow the same one-constant law, so the statement that such a coupling is forbidden in achiral structures does not hold for trigonal ones.

**Alternatives.** Not applicable.

**Standard practice.** State the allowed tensor. Checklist: P-14.

**Strongest reading.** A linear tilt coupling is allowed by 321; chirality is not what allows it in tensorial form.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9
- **Would settle it:** Write the coupling tensor allowed by 321.
- **Summary:** 321 allows a linear tilt-strain coupling, only deviatoric and tied to crystal axes; achiral trigonal classes allow it too, so it is not forbidden in achiral structures.

### D-06: Radial/azimuthal form of the coupling

**Claim (verbatim).** "it may couple asymmetrically to the radial and azimuthal strain components, with closest agreement obtained for coupling coefficients of order unity and of opposite sign, leading to azimuthal contraction and radial extension" (p. 9; Sup. Eq. 44)

**Internal evidence.** Eq. 44: eps* = Omega r (A_perp e_r e_r + A_par e_theta e_theta). With tilt t = Omega r e_theta, the preferred (1,-1) set is eps* = -(2 t t^T - |t|^2 I)/|t|: a quadratic form in t divided by |t|, unchanged under t -> -t, with the sign supplied by Omega and the position relative to the axis. A local linear law eps*_ij = M_ijk t_k in point group 321 has one constant beta: eps_xx = -eps_yy = beta t_y, eps_xy = beta t_x in crystal axes (computed numerically here). For azimuthal tilt, eps_rr - eps_tt = beta Omega r cos 3 theta, which averages to zero around the axis: it cannot give the uniform radial extension and azimuthal contraction of Eq. 44. The target metric also has curvature 3 Omega/r, singular on the axis (Sup. Eq. 48).

**Literature.** Grason's quadratic coupling [C-003] is the analytic t t^T form; Eq. 44 is its chiral analogue with one power of |t| removed, not a linear coupling.

**Alternatives.** A camming mechanism between neighbouring proteins would also have to be expressed in the crystal frame.

**Standard practice.** A constitutive law should transform correctly under the material symmetry (P-14). Checklist: P-14.

**Strongest reading.** Eq. 44 is a phenomenological axisymmetric target (p. 9 says 'may'; Sup. Sec. 11 says the values are not optimized) that, with chosen signs, gives patterns like the hexagonal section. It is not established as the coupling of this crystal.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sup. Eq. 44; p. 9
- **Would settle it:** Re-run the model with the 321-allowed coupling tensor and compare.
- **Summary:** Eq. 44 is defined around the twist axis and is not a linear function of the local tilt that the stated 321 symmetry permits.

### D-07: Close pattern agreement

**Claim (verbatim).** "the linear tilt-stretch coupling yields a remarkably close agreement with the measured strain in qualitative strain pattern and within one order of magnitude" (p. 9; Fig. 4c-f)

**Internal evidence.** This review digitised Fig. 4 (colormap inversion, bounding-box alignment, 80 x 80 grid). Hexagon: Pearson r = 0.91, 0.86, 0.83, 0.93 for xx, yy, xy, trace; rms ratio measured/model 6.7-7.4. Triangle: r = 0.38, 0.34, 0.45, 0.49; ratio 7-12; central trace +0.044 % measured, -0.029 % model. Saturated colors and the differing model outline add an uncertainty of perhaps 0.1 in r.

**Literature.** None.

**Alternatives.** A threefold, edge-positive, centre-negative pattern is generic for a centre-edge difference, so agreement for the hexagon does not single out this coupling.

**Standard practice.** Quantitative comparison per component and against alternatives (P-15). Checklist: P-15.

**Strongest reading.** The hexagonal-section pattern agrees well; the triangular one partly.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c-f
- **Would settle it:** Publish per-component residuals against this and alternative source terms, on the measured outlines.
- **Summary:** Close for the hexagonal section (r 0.83-0.93), weak for the triangular one (r 0.34-0.49, central trace of opposite sign); amplitude 7-12 times low.

### D-08: Magnitude and organisation reproduced

**Claim (verbatim).** "The model reproduces the magnitude and spatial organization of the measured strain" (Conclusions)

**Internal evidence.** Fig. 4: measured +-0.3 %, model +-0.03 %; p. 9 says 'within one order of magnitude' and 'absolute scaling was not enforced'.

**Literature.** None.

**Alternatives.** The model is linear in A, so matching would need |A| of about 7-12, which is no longer 'order unity' and would change the growth-model numbers.

**Standard practice.** Conclusions should match results (P-7). Checklist: P-7, P-15.

**Strongest reading.** Order-unity coefficients give strains about an order of magnitude below the data, with the hexagonal pattern reproduced.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c-f; p. 9
- **Would settle it:** State the coefficient that matches the amplitude and rerun Sup. Sec. 13 with it.
- **Summary:** Model color range is ten times smaller than the data's; the paper itself says scaling was not enforced. Organisation is reproduced mainly for the hexagon.

### D-09: Camming origin

**Claim (verbatim).** "A plausible microscopic origin for such a coupling is a "camming" effect arising from the finite size of the interacting proteins and the longitudinal offset between adjacent proteins" (p. 9)

**Internal evidence.** Offered as plausible.

**Literature.** None.

**Alternatives.** Other origins not discussed.

**Standard practice.** An estimate of the coefficient would test it. Checklist: P-4.

**Strongest reading.** A conjecture.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9
- **Would settle it:** Estimate the coupling coefficient from the protein contacts in the solved structure.
- **Summary:** No estimate, simulation or measurement of the camming effect is given.

## Group D summary

- Verdicts: 2 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-06
- Registry changes made in this phase: none
