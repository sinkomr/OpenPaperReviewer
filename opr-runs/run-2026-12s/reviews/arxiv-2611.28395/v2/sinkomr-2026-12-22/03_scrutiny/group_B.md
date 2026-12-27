# Group B scrutiny

### B-01: continuous lattice parameters

**Check.** Fig. 2(c,d) and SM Table I show a(T) and c(T) without a step over 15-375 K, at 5 K spacing. No first-order jump is visible at this resolution.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(c,d)
- **Summary:** No step is visible in either lattice parameter.

### B-02: c-axis anomaly at 200-240 K

**Internal evidence.** Fig. 2(d) has a flat stretch at about 190-215 K of order 0.001 A, comparable with the plotted error bar (about +/-0.0008 A), and similar small wiggles occur near 130-160 K and 250-265 K. At 240 K itself no feature is visible.

**Alternatives.** Refinement noise.

**Strongest reading.** c(T) flattens slightly near 190-215 K, at marginal significance.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d)
- **Would settle it:** Dilatometry or single-crystal diffraction with resolution well below 0.001 A.
- **Summary:** The feature is about the size of the error bar and lies mostly below the stated range.

### B-03: Ir-O-Ir angle drops below 250 K

**Internal evidence.** Fig. 3(a) inset and 3(b) show a change at 235-250 K. SM Table I does not reproduce these values. For I41/acd with O1 at (x, x+1/4, 1/8) the rotation is arctan(4x-1) and Ir-O1 = a*sqrt(x^2+(1/2-x)^2). At 200 K, x=0.296639 and a=5.48907 A give 10.57 deg, Ir-O-Ir=158.9 deg and 1.974 A; Fig. 3 shows 8.94 deg, about 162 deg and 1.9645 A. At 300 K the table gives 9.38 deg and 161.2 deg; Fig. 3(a) shows about 8.3 deg at 250-270 K and the inset about 163.8 deg at 300 K. Refinement goodness of fit is 62-66, Sr Uiso is negative at 15 K, and O1 and O2 Uiso are identical at 100-375 K, none explained.

**Literature.** Neutron diffraction gives a rotation of 11.8(1) deg at 4 K [C-005]; the table's 10.8 deg at 15 K is closer to this than the plotted trend.

**Alternatives.** Oxygen positions from powder X-ray data with heavy Ir and Sr are weakly determined; a change of refinement minimum could give a step.

**Standard practice.** Coordinates with uncertainties at the temperatures plotted (P-28).

**Defence.** Table and figure agree on the direction: the tabulated angle also falls from 300 to 200 K (161.2 to 158.9 deg). The offset and size of the change remain unreconciled.

**Strongest reading.** The refined angle in the plotted series changes by about 1.5 deg near TN; its absolute value and size are not secured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SM Table I; Fig. 3(a,b); C-005
- **Would settle it:** The CIF files and refinement settings for every temperature, or neutron powder data for the oxygen positions.
- **Summary:** The plotted change exists, but the tabulated coordinates give angles and bond lengths that differ from the figure.

### B-04: expansion coefficient minimum at 240 K

**Internal evidence.** The inset minimum at 240 K (about -7e-5 /K) stands above scatter of about +/-2e-5 /K. It is a numerical derivative of the refined values whose reliability B-03 questions. The second dip at 210 K is one point at -3.5e-5 /K.

**Strongest reading.** The plotted bond-length series has its steepest change near 240 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: Fig. 3(b) inset
- **Would settle it:** Derivative with propagated uncertainties.
- **Summary:** The 240 K minimum is visible in the plotted series, which carries no uncertainty.

### B-05: rotation exponent 0.186

**Internal evidence.** The curve in Fig. 3(a) follows the points from 160 to 245 K with residuals up to about 0.08 deg; the two lowest points lie above it. The fit covers reduced temperature up to 0.38 and takes the background (8.3 deg) as constant. The inputs conflict with SM Table I (B-03).

**Literature.** 0.186 lies inside the 2D window 0.1-0.25 [C-006]; that window contains several classes, so the value does not identify XYh4.

**Strongest reading.** The plotted rotation data are compatible with a power law with 2 beta about 0.37.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: Fig. 3(a), Table II, SM Table I; C-006
- **Would settle it:** Refit with per-point uncertainties and coordinates consistent with the tables.
- **Summary:** The fit describes the plotted points; the class assignment and input values are not secured.

### B-06: quadratic coupling to the order parameter

**Internal evidence.** The form (TN-T)^(2 beta) is imposed with beta free, so the fit alone cannot show M^2 scaling. That needs the structural beta to equal the magnetic beta. With M ~ t^beta_m and distortion ~ t^(2 beta_s), distortion ~ M^n with n=2 beta_s/beta_m. Using beta_s=0.186+/-0.022: n=1.49+/-0.40 against the 2D beta1=0.25+/-0.06, 1.03+/-0.26 against beta2=0.36+/-0.08, and 1.11+/-0.13 against the (3 2 -4) value 0.334. The 2D value is therefore still compatible with n=2 (1.3 standard errors); the other two are not. Against literature values 0.18-0.195 [C-002, C-005], n would be about 2. The c-axis route fails separately (B-07).

**Alternatives.** Linear locking of rotation to staggered order, or a structural change with its own exponent.

**Standard practice.** Plot the distortion against the measured intensity at the same temperatures (P-15).

**Strongest reading.** The refined rotation and bond length change on entering the ordered state; on the paper's own exponents the central values of the power of M are about 1 to 1.5, and the 2D one does not exclude 2.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I, Table II, Fig. 3; C-002; C-005
- **Would settle it:** Distortion plotted directly against magnetic intensity on one sample and temperature scale.
- **Summary:** The quadratic form is assumed; the paper's magnetic exponents give powers of about 1 to 1.5, with only the 2D one allowing 2.

### B-07: c-axis magnetostrictive strain

**Internal evidence.** The inset of Fig. 3(c) shows c below the line fitted above 340 K at every temperature up to about 330 K: by about 0.006 A at 200 K and still about 0.0035 A at 250 K (read +/-0.0005 A). So the difference the text defines as Delta c_mag does not develop near TN. The main panel plots instead a derivative, labelled A/K with values 0.84-1.33 around a baseline of 1.0, whereas c changes by only about 1e-5 to 1e-4 A/K. The fitted form is that of Delta c, not of its derivative (which for 2 beta<1 would diverge at TN). Table II gives beta=0.258+/-0.11.

**Alternatives.** Ordinary non-linear phonon thermal expansion accounts for a deviation from a high-temperature line.

**Defence.** The derivative series does rise below about 240 K, so the text may use Delta c_mag loosely for it. The claim, the text's definition and the inset still disagree, and a derivative is not the strain.

**Strongest reading.** The plotted derivative series rises below about 240 K; its meaning is unclear.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(c) and inset; Table II
- **Would settle it:** Plot Delta c itself with a phonon (Debye-Gruneisen) baseline and correct units.
- **Summary:** The paper's inset shows the defined strain large well above TN; the fitted quantity and units are inconsistent.

### B-08: lattice inherits 2D XY criticality

**Internal evidence.** Rests on beta=0.186+/-0.022 (rotation) and 0.258+/-0.11 (c strain). The second spans 0.15-0.37 and so also covers 3D values; it comes from the fit questioned in B-07. The rotation value is inside the 2D window [C-006] but is 1.0 standard errors of the difference below beta1=0.25+/-0.06 and relies on coordinates that conflict with SM Table I.

**Strongest reading.** The rotation-angle exponent is compatible with 2D-window values.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table II, Table I, Fig. 3(c); C-006
- **Would settle it:** Exponents for distortion and magnetisation measured on a common grid near TN.
- **Summary:** Compatible for one structural quantity; not discriminating for the other.

## Group B summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-06 (D-02, D-05)
- Registry changes made in this phase: none
