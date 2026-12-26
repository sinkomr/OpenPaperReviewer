# Phase 3: Scrutiny, Group A: Sample, magnetism and thermodynamics

### A-01: EDS composition

**Check.** Fig. S1(c) gives one composition with no uncertainty, number of points or standards. Dy is 2.0 at.% below and Pt 1.7 at.% above one third, which is within the usual accuracy of standardless EDS, so "close to the nominal stoichiometry" is a fair description of what was measured (checklist P-3, P-45). No lattice parameter or phase-purity diffraction is given (P-44); that is a gap for the transport interpretation, not for this claim.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-02: Antiferromagnetic order at 2.2 K

**Check.** Fig. 1(a) shows the susceptibility anomaly at 2.2 K, Fig. 1(d) a lambda-type heat-capacity anomaly at the same temperature (bulk order), and theta_P = -14 K points to predominantly antiferromagnetic exchange. The magnetic structure is not determined, but the claim does not state one. The metamagnetic anomaly at 0.8 T (A-05) and the field-dependent T_N (A-07) fit the same picture.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-03: Curie-Weiss moment and temperature

**Check.** The fit range 100-300 K is stated and the paper notes CEF deviations below 100 K. No uncertainties are given (P-3). The values are routine and consistent with Dy3+ (a free-ion g*sqrt(J(J+1)) with g = 4/3, J = 15/2 gives 10.65 mu_B; see 07_verification).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-04: Magnetisation of 6 mu_B and the CEF explanation

**Claim (verbatim).** "With increasing magnetic field, the magnetization gradually approaches saturation, reaching approximately 6 µB in 7 T. This value is considerably smaller than 10.48 µB free-ion moment of Dy3+, indicating a strong influence of CEF on the magnetic ground state." (Sec. III.A, p. 3; Fig. 1(c))

**Internal evidence.** Fig. 1(c) shows M(2 K) rising gradually to about 6 mu_B at 7 T, not saturated, so "approaches saturation" overstates the curve. The comparison value of 10.48 mu_B is an effective paramagnetic moment; the saturation moment of Dy3+ is g*J = 10 mu_B (P-41), so the shortfall is smaller than stated (6 of 10 mu_B), and the same quantity (10.48) is called a "free-ion moment" and used as a saturation benchmark.

**Literature.** No cited source. Reduced saturation moments in rare-earth half-Heuslers with a CEF-split ground state are commonly reported, but no CEF scheme is given here.

**Alternatives.** A reduced moment at 7 T also follows from the field direction relative to an easy axis (only B along [001] was measured), from incomplete polarisation of an antiferromagnet with a metamagnetic structure, or from a CEF doublet ground state with a reduced effective g; the paper does not separate these.

**Standard practice.** A careful statement would compare with g*J, show M(B) along several axes, and give a CEF scheme or entropy (P-42). None is shown; they are optional for a tier-1 statement.

**Strongest reading.** M(2 K, 7 T) is about 6 mu_B, well below g*J = 10 mu_B, so a reduced moment is shown; "CEF" is a plausible but untested reason.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c); paper: Sec. III.A, p. 3
- **Would settle it:** M(B) along [001], [011], [111] to high field together with a CEF fit.

### A-05: Metamagnetic anomaly at 0.8 T

**Check.** The dM/dB inset of Fig. 1(c) shows a weak feature at 0.8 T at 2 K. A weak dM/dB anomaly at low field is the usual signature of a metamagnetic or spin-reorientation step in an antiferromagnet, and the sister compound DyPtBi shows field-induced transitions [C-014]. The paper itself calls it weak.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-06: Schottky hump near 8 K

**Check.** Fig. 1(d) shows a broad hump at 8 K. Attribution to a CEF Schottky anomaly is routine; no lattice subtraction or magnetic entropy is shown (P-42), which is optional here. The cited HoPdBi paper reports a similar Schottky-type shoulder in C(T) and fits it [C-011].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-07: AFM suppressed near 3 T

**Check.** The inset of Fig. 1(d) shows C(T) in several fields with the transition moving down and disappearing near 3 T, as the text says. This is the paper's only thermodynamic field scale for the end of the AFM state and is used in F-02.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group A summary

- Verdicts: 6 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-07
- Registry changes made in this phase: none
