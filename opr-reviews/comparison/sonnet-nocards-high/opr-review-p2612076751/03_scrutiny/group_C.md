# Group C: Angular magnetoresistance

### C-01: Two-fold and four-fold components in the AMR

**Claim (verbatim).** "Angular magnetoresistance measurements revealed occurrence of two-fold and four-fold symmetry components" (Abstract; Sec. III.C; Figs. 3, S4)

**Internal evidence.** Fig. 3 shows dumbbell-shaped (two-fold) polar plots at low field and cross-like (four-fold) plots at high field at both 2 K and 4 K, and Fig. S4 fits give C2 and C4 non-zero at all fields. The observation stands. One caution comes from symmetry: for a cubic F-43m crystal with I along [010] and B rotated in the plane perpendicular to I, the [010] axis is a four-fold improper axis, so rho(theta) must repeat every 90 degrees and a cos 2 theta term is forbidden at every order for a perfectly aligned monodomain sample (own derivation, unverified judgement). The two-fold term is large and present at 4 K above TN (C2 of about -0.11 to -0.18 mOhm cm, 3-4% of rho). It thus points to misalignment of the current or the rotation plane, sample shape, or lower-symmetry contributions, and not necessarily to the intrinsic band anisotropy the paper invokes.

**Literature.** Not needed.

**Alternatives.** Slight misalignment of the current direction or rotation plane mixes in the field-parallel-to-current term, which is large here (TMR -2% versus LMR +27% at 9 T, 2 K), so a few degrees of misalignment gives a two-fold term of the observed order. Demagnetization effects of a plate-like sample give a two-fold term in any magnetic state.

**Standard practice.** AMR papers state the current and rotation-plane directions precisely, give the alignment accuracy, and check the symmetry-allowed harmonics for that geometry before interpreting (P-24).

**Strongest reading.** Two-fold and four-fold harmonics are present in rho(theta) at 2 and 4 K; their origin is not established.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; Fig. S4(a,b)

### C-02: Measurement geometry for the AMR

**Claim (verbatim).** "electric current is applied along the [010] direction while the magnetic field is rotated in the (010) plane. In this measurement configuration, magnetic field remains perpendicular to the direction of current." (Sec. III.C, p. 5; Fig. 3(a) and caption; Figs. S4, S5 captions)

**Internal evidence.** The text puts I along [010] and the rotation in the (010) plane, which is perpendicular to I. The Fig. 3 caption says B rotates in the (001) plane, which contains [010] (so B would pass through B parallel to I). Fig. S4's caption says I along [100] with the (100) plane (perpendicular to I, equivalent by cubic symmetry to the text); Fig. S5 uses I along [100] with the (010) plane, which contains I. The size of the angular variation helps: at 9 T and 2 K, TMR is about -2% and LMR about +27% (Figs. 2b,c), so a rotation through B parallel to I would span about 4.2 to 5.5 mOhm cm, while Fig. S4(a) spans 3.9 to 4.65. So the data are consistent with B perpendicular to I throughout, i.e. with the text and not the caption. The origin of theta (which crystal axis is theta = 0) is not stated.

**Literature.** Not needed.

**Alternatives.** A caption typo is the likeliest explanation. If the rotation plane really contained I, the two-fold term would be the TMR/LMR difference, a different physics.

**Standard practice.** Geometry should be given once, consistently, with the zero of the angle (P-24).

**Strongest reading.** The data support B perpendicular to I; the stated plane and axis labels are inconsistent across text, caption and supplement.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.C; Fig. 3 caption; Fig. S4 and S5 captions
- **Would settle it:** A statement of the rotation plane, the current direction and the origin of theta, with the alignment accuracy.

### C-03: Sign reversal of the four-fold component near 4 T

**Claim (verbatim).** "the coexistence of two-fold and four-fold symmetry components and the sign reversal of the four-fold contribution around 4 T" (Abstract; Sec. III.C; Sec. IV; Fig. S4(c))

**Internal evidence.** Fig. S4(c), 2 K: C4 is about -0.07 mOhm cm at 2 T and 3 T, about 0 at 4 T and +0.05, +0.15 and +0.24 at 5, 7 and 9 T; it crosses zero near 4 T, within the 3-5 T field spacing. The contour map (Fig. 3n) shows the pattern change near 4 T. Two limits: the points are plotted at 2.0, 3.0, 4.0, 5.0, 6.7 and 8.5 T, not at the nominal 2, 3, 4, 5, 7, 9 T; and a sign change of C4 in Eq. 2 is equivalent to a pi shift of the phase phi4, so it is meaningful only if the phases are held fixed, which is not stated. The fits also miss structure above 5 T (C-06).

**Literature.** Not needed.

**Alternatives.** Sign of C4 is convention-dependent with free phases; a crossing of the amplitudes of competing orbital and magnetization-driven terms would also give a zero at some field.

**Standard practice.** State whether phases are fixed; give uncertainties on C2, C4.

**Strongest reading.** The four-fold amplitude at 2 K changes from negative to positive between 3 and 5 T in the fit, with a visible change of pattern in Fig. 3.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S4(c); Fig. 3(n)

### C-04: The two-fold component also changes sign near 4 T

**Claim (verbatim).** "In particular, both component changes sign around 4 T, indicating a change in the phase of the different symmetry contributions" (Abstract ('both of which change sign'); Sec. III.C; Fig. S4(c))

**Internal evidence.** Fig. S4(c) plots C2 (right axis, blue) at 2 K: about -0.088 mOhm cm at 2 T, -0.13 at 3 T, -0.12 at 4 T, -0.14 at 5 T, -0.145 at 7 T and -0.142 at 8.5 T. C2 is negative at every field; only C4 (left axis) changes sign. The abstract and the sentence quoted say that both change sign, and Sec. IV says only 'the sign reversal of the four-fold contribution', so the paper is also inconsistent with itself. At 4 K neither component changes sign (Fig. S4d).

**Literature.** Not needed.

**Alternatives.** A sign change of C2 could be hidden in the phase phi2 (a pi shift is a sign change of C2), but phi2 is not reported, and the plotted amplitude has no sign change.

**Standard practice.** Report the amplitude and phase of each component with uncertainties.

**Strongest reading.** Only the four-fold component changes sign near 4 T (C-03); the two-fold component is negative at all fields in Fig. S4(c).

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S4(c)
- **Would settle it:** The fitted phases phi2 and phi4 with uncertainties.

### C-05: No sign change of C4 at 4 K

**Check.** Fig. S4(d): C4 is about +0.06 at 2.4 T, +0.07 at 3.3 T and then rises to +0.31 at 8.6 T, positive throughout; C2 stays between -0.11 and -0.18. As stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-06: Two-harmonic fit reproduces the data

**Check.** Fig. S4(a), 2 K: the fits follow the 2 T and 4 T curves, but for 5, 7 and 9 T the data have extra peaks near 45 and 135 degrees (visible in the cross-shaped polar plots Fig. 3f,g) that the C0 + C2 + C4 form cannot follow, and the fit at 3 T misses the double-peak structure. At 4 K the fits are good. Eq. 2 is written for Delta rho/rho0 (dimensionless) while C2 and C4 in Fig. S4(c,d) are in mOhm cm. So the fit is good at 4 K and at 2 K up to 4 T and incomplete above; C2 and C4 at 2 K above 5 T are projections that do not describe the data (6- and 8-fold terms omitted), without uncertainties.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S4(a)
- **Would settle it:** Fits that include higher harmonics, with the extracted amplitudes and phases and uncertainties.

### C-07: Field-induced modification of electronic structure near an AFM to spin-polarized crossover

**Claim (verbatim).** "suggesting a field-induced modification of the electronic structure near the crossover from the antiferromagnetic to the spin-polarized regime" (Abstract; Secs. III.C, IV, V)

**Internal evidence.** What is shown: a field scale near 4 T at 2 K in the TMR/LMR upturn (B-04) and in the sign of C4 (C-03); heat capacity says AFM order is suppressed above about 3 T (A-09). What is not shown: (i) a spin-polarized state at 4 T (M is about 5.7 muB at 7 T, unsaturated, and has no feature at 4 T); (ii) any probe of the electronic structure in field. The calculations are for ferromagnetic and non-magnetic phases at zero field, with imposed magnetization directions, and no Fermi surface is computed ('beyond the scope', Sec. IV). (iii) At 4 K, above TN, the AMR crossover from two-fold to four-fold also lies near 4 T (Fig. 3o), where there is no AFM order to cross over from, and the MR has no upturn at that temperature. (iv) The Discussion calls MR and AMR 'two independent transport measurements', but MR(B) at a fixed angle is a cut through the same rho(B, theta) data set on one crystal.

**Literature.** Refs. [33, 43, 44] are cited as precedent for field-induced changes in other compounds; the full text of [43, 44] was not obtained (see 04_references/ref_not_read.md). Precedent in other materials does not test DyPtSb.

**Alternatives.** (a) Classical anisotropic orbital MR: harmonics of rho(theta) grow with (mu B)^n and sign changes occur where competing terms cross, with no change of the Fermi surface; the paper's own mobilities (S3) give mu B of order 1 to 4. (b) Reorientation of the anisotropic Dy moments relative to B and the cubic axes in the field range 1-4 T. (c) Misalignment, shape and demagnetization (C-01). (d) A change of AFM domain state. None is tested.

**Standard practice.** A claim of field-induced electronic-structure change normally rests on a direct probe (quantum oscillations, ARPES, magneto-optics) or on a calculation in the actual magnetic state at the relevant field.

**Strongest reading.** At 2 K the magnetotransport changes character near 4 T, where heat capacity indicates AFM order is largely suppressed; a Fermi-surface change is one candidate and is not demonstrated.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b,c); Fig. 1(c,d); Fig. S4(c); Sec. IV
- **Would settle it:** Quantum oscillations or Hall data across 4 T; a calculation in the AFM and spin-flop states; AMR on a non-magnetic analogue and with a quantified alignment.

### C-08: Same field scale in MR and AMR

**Claim (verbatim).** "Remarkably, this field coincides with the field above which the magnetoresistance starts to follow and upward trend from its maximum magnitude." (Sec. III.C, p. 5; Figs. 2(b,c), S4(c))

**Internal evidence.** At 2 K the C4 zero crossing is near 4 T (S4c), the TMR minimum near 4 T (Fig. 2b) and the LMR minimum near 3 T (Fig. 2c): a coincidence within the field spacing (1-2 T). At 4 K the AMR crossover is again near 4 T but the TMR has no upturn (monotonic after 2 T, Fig. 2b), so the correspondence holds at 2 K only. And the two measurements are not independent (same sample, same rho(B, theta) surface).

**Literature.** Not needed.

**Alternatives.** Chance coincidence within coarse field steps; a single physical origin is not implied by a coincident scale.

**Standard practice.** Locate the scale in each measurement with its uncertainty, on a finer field grid.

**Strongest reading.** At 2 K the MR minimum and the C4 zero are both near 4 T, within about 1 T; at 4 K the AMR crossover has no MR counterpart.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S4(c); Fig. 2(b,c)
- **Would settle it:** MR and AMR on a finer field grid with stated uncertainties of the field scale.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-07, C-08 (used by E-06, F-01, F-04)
- Registry changes made in this phase: the abstract sentence "both of which change sign" is covered by C-03 (four-fold, Supported) and C-04 (two-fold, Contradicted), which were split at registry time

