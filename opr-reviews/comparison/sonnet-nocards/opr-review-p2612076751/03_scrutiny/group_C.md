# Group C: Angular magnetoresistance and the 4 T field scale

### C-01: Two- and four-fold AMR components exist

**Claim (verbatim).** "Angular magnetoresistance measurements revealed occurrence of two-fold and four-fold symmetry components" (Abstract; Sec. III.C, p. 5-6; Fig. 3; Fig. S4)

**Internal evidence.** The polar plots (Fig. 3b-m) and Cartesian curves (Fig. S4a, b) show a dominant two-fold dependence at low field and additional higher harmonics at high field; the 2 K curves at 5-9 T have sharp structure that is more complex than a pure cos 4 theta (see C-02). The data themselves are clear and large (AMR of -4.5 to +9.5 % in Fig. 3n). The phrase 'four-fold' is the lowest-order description; the structure at 7-9 T suggests further harmonics. Raw data and the dimensions of the sample and contacts are not given.

**Literature.** Not applicable.

**Alternatives.** Misalignment of the rotation axis, a small tilt of the sample out of the plane, and the geometric difference between TMR and LMR in this rotation geometry (C-06) can produce harmonics; not discussed.

**Standard practice.** AMR studies normally report the geometry (rotation plane, current direction), misalignment checks and a harmonic decomposition with residuals (P-9, P-10).

**Strongest reading.** The resistivity is angle dependent with a two-fold part at low field and higher harmonics at high field; the exact harmonic content is not established beyond 2 and 4.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. S4

### C-02: Eq. (2) fits reproduce the data over the entire field range

**Claim (verbatim).** "this expression reproduces the experimental data reasonably well over the entire field range." (Sec. III.C, p. 5; Fig. S4(a), (b))

**Internal evidence.** In Fig. S4(a) (2 K) the black fit lines follow the 2, 3, 4 and 5 T data, but at 7 T and 9 T the data show sharp peaks and a dip structure that the two-harmonic curve misses; for 9 T the data peak near 4.65 mOhm cm at 90 deg and show extra maxima near 30 and 150 deg that the fit does not reproduce, and the fit underestimates the peak height by about 0.2 mOhm cm. At 4 K (Fig. S4b) the fit is closer, with visible misses at the highest fields. No residuals, goodness-of-fit or parameter uncertainties are given, and the fitted phases phi2 and phi4 are not reported.

**Literature.** Not applicable.

**Alternatives.** Higher harmonics (6 theta and above), which a cubic crystal with a field-induced change of the magnetic state would produce, cause the misfit and propagate into the fitted C2 and C4.

**Standard practice.** A harmonic analysis should include enough harmonics to describe the data and report residuals; if the fit is poor at the fields where the conclusions are drawn, the fitted amplitudes are not reliable there (P-8, P-22).

**Strongest reading.** Eq. (2) describes the low-field (up to about 5 T) and 4 K data reasonably; it does not describe the 2 K data at 7 and 9 T, which is where the sign change claim (C-03, C-04) lives.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S4(a)
- **Would settle it:** Fits with harmonics up to 8 theta, residual plots and fitted phases at every field.

### C-03: Both two- and four-fold components change sign near 4 T

**Claim (verbatim).** "both of which change sign near magnetic field of 4 T at 2 K" (Abstract; Sec. III.C, p. 5 ('both component changes sign around 4 T'); Fig. S4(c))

**Internal evidence.** Fig. S4(c) (2 K) plots C4 against the left axis (red stars: -0.07 at 2 T, -0.075 at 3 T, about 0 at 4 T, +0.05, +0.15, +0.24 at 5, 7, 8.5 T) and C2 against the right axis (blue circles: -0.085 at 2 T, then -0.125, -0.12, -0.14, -0.145, -0.143 at 3, 4, 5, 7, 8.5 T). C2 is negative at every measured field and does not cross zero. Only C4 changes sign. The main-text statement and the abstract that 'both' change sign are therefore not what the paper's own supplementary figure shows. The axis units are also given as mOhm cm although Eq. (2) defines C0, C2, C4 as dimensionless fractions of rho_0. The abstract sentence concerns both components; it is judged here for the two-fold component C2 (the part that fails). The four-fold component is judged separately as C-04, so that a part that holds is not lost in one verdict.

**Literature.** Not applicable.

**Alternatives.** Not applicable: this is a reading of the paper's own data.

**Standard practice.** Quantities named in the abstract should be traceable to a figure that shows them (P-15, P-17).

**Strongest reading.** C4 changes sign between 3 and 4 T at 2 K; C2 stays negative.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S4(c)
- **Would settle it:** State which of the two components changes sign; if C2 is defined differently from the plotted quantity, give the plotted values and the phases.

### C-04: The four-fold component changes sign around 4 T

**Claim (verbatim).** "the sign reversal of the four-fold contribution around 4 T" (Sec. IV, p. 9; Sec. III.C, p. 5; Fig. S4(c))

**Internal evidence.** C4 at 2 K goes from -0.07 (3 T) to about 0 (4 T) to +0.05 (5 T) in Fig. S4(c), i.e. it crosses zero between 3 and 4 T, from six fields (2, 3, 4, 5, 7, 8.5 T). Because Eq. (2) has free phases phi2 and phi4, a negative C4 with phase phi4 is the same function as a positive C4 with phase phi4 + pi, so a 'sign change' of C4 is a statement about the fitted phase and is only meaningful if the phases are reported or constrained; they are not. The fits are poor at the high fields where C4 is largest (C-02). At 4 K the fitted C4 is positive at all fields (Fig. S4d), and the crossover from two- to four-fold dominance there occurs near 4 T as well.

**Literature.** Not applicable.

**Alternatives.** Parameter-trading between harmonics when fitting with free phases; a continuous growth of a real four-fold term from a different sign convention.

**Standard practice.** Sign changes of harmonic amplitudes should be reported with fixed or reported phases and uncertainties (P-3, P-21).

**Strongest reading.** The fitted four-fold amplitude passes through zero between 3 and 4 T at 2 K, subject to the fitted-phase convention and to the poor fit at high field; this is a change in the angular structure near 4 T, not a demonstrated sign reversal of a physical quantity.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S4(c), (d); Eq. (2)
- **Would settle it:** Report phi2, phi4 and fit uncertainties at each field, or fix the phases from the crystal symmetry.

### C-05: 4 T coincides with the MR upturn

**Check.** The MR minimum at 2 K is at about 3 T (LMR) and 4 T (TMR) in Fig. 2(b), (c); the C4 zero crossing is between 3 and 4 T, found from only six field values, so a coincidence within about plus or minus 1 T is established. No comparison with the AFM-suppression field (about 3 T, A-09) or the M(B) behaviour is given; all three fields lie in the same 3-4 T window.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b), 2(c), Fig. S4(c)

### C-06: B stays perpendicular to the current

**Claim (verbatim).** "In this measurement configuration, magnetic field remains perpendicular to the direction of current." (Sec. III.C, p. 5; Fig. 3(a), caption; SI Sec. S4, Fig. S4, S5)

**Internal evidence.** The geometry is described four ways: the text says I along [010] with B 'rotated in the (010) plane' (that plane is perpendicular to [010], so B stays perpendicular to I); the Fig. 3 caption says B rotates 'in the (001) plane' with I along [010] (that plane contains [010], so B would be parallel to I at 90 and 270 degrees); the SI contents list says Fig. S4 has 'I parallel [100] and B rotates in (100) plane'; and Fig. S5 shows I parallel [100] with B in the (010) plane. Fig. 3(a) draws B tilting out of a drawn horizontal plane and the angle origin is not defined. The 2 K amplitude of about 10 % at 9 T in Fig. 3(n) is smaller than the LMR of +27 % in Fig. 2(c), which is more consistent with B staying perpendicular to I (TMR), as the text says.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** The sample geometry, rotation plane, current direction and angle origin must be unambiguous for an AMR study (P-15, P-17).

**Strongest reading.** The text's version (B perpendicular to I) is more consistent with the magnitudes in Fig. 3 than the caption's; the paper contradicts itself and the geometry cannot be fixed from the paper.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.C text vs Fig. 3 caption; SI S4
- **Would settle it:** A single, correct geometry statement (crystal axes, plane of rotation, angle origin).

### C-07: Common 4 T field scale implies an intimate connection

**Claim (verbatim).** "The recurrence of the same characteristic field scale in both the magnetoresistance and angular magnetoresistance measurements points to an intimate connection between the anisotropic transport properties and the field-dependent evolution of the electronic state." (Sec. III.C, p. 5; Sec. V, p. 10)

**Internal evidence.** The MR and AMR data are not independent: both are the same resistivity of the same sample measured in the same rotator at the same fields; the angle-dependent curves at fixed field are just MR at different angles, and the fixed-angle MR(B) is the AMR evaluated at two angles. The 'recurrence' is therefore one observation seen two ways. At 4 K (above T_N) the same crossover from two- to four-fold dominance near 4 T appears (Fig. S4d, Fig. 3o), so the 4 T scale is not specific to the AFM state. The AFM state is suppressed at about 3 T (A-09) and the magnetization is still rising at 7 T (A-06), so the field scale coincides with the magnetic polarization crossover and no feature in the data requires an electronic-structure change.

**Literature.** Not applicable.

**Alternatives.** (1) Magnetic polarization crossover changing spin-disorder scattering with its own angular dependence; (2) competition of negative magnetic and positive orbital MR with different angular dependence; (3) Fermi-surface change. Only (3) is argued; (1) and (2) predict a similar field scale, and the 4 K data (paramagnetic) show it too.

**Standard practice.** An electronic-structure change is normally shown by a measurement sensitive to the Fermi surface; the calculations do not follow the Fermi surface with field (the paper says so in Sec. IV).

**Strongest reading.** The resistivity and its angular structure change character in a 3-4 T window that matches the field at which the AFM state is suppressed; a connection to the magnetic crossover is shown, an electronic-structure change is not.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S4(d) (4 K, above T_N); Fig. 1(d) inset; Fig. 1(c)
- **Would settle it:** AMR with the magnetization direction fixed against the crystal axes at fields spanning 2-6 T, and a Fermi-surface probe (quantum oscillations) across the field.

### C-08: At 4 K two-fold dominates below 4 T, higher order above

**Check.** In Fig. S4(d) |C2| is about 0.17 and C4 about 0.16 at 4 T, with C4 larger above that (0.31 against 0.155 at 9 T), matching the text; the polar plots in Fig. 3(h)-(m) show the same trend.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S4(d), Fig. 3(h)-(m)

## Group C summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-07
- Registry changes made in this phase: C-03 and C-04 were split from one abstract sentence into two claims (two-fold and four-fold components) before judging
