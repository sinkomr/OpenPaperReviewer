# Phase 3, Group B: Samples, methods and data processing

Passages re-read before judging: Sec. II (Methods, pp. 2-3), Sec. IV.A and IV.A.1 (pp. 3-5), Sec. IV.C (p. 6), Fig. 1(g), Fig. 2(a), Fig. 4(c, d), SM Sec. I, SM Figs. 4, 7, 9 and SM Table I.

### B-01: single crystals and total scattering

**Check.** Methods state that the resonant diffraction and the XPCS used a single crystal, while the high-energy powder and total-scattering data (PDF beamline, 75 keV, 15-375 K) were taken on "finely ground" powder from the same batch, in a different (liquid-helium) cryostat. Only Rietveld-derived lattice parameters, bond lengths and angles are shown; no pair distribution function appears. The abstract phrase "total scattering measurements on single crystals" therefore describes neither the sample nor the analysis exactly, and the structural and magnetic data come from different specimens and cryostats, with no temperature cross-calibration stated (relevant to E-03).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High

### B-02: magnetic Bragg intensity proportional to M squared

**Check.** Integrated magnetic Bragg intensity proportional to the square of the staggered moment is the standard kinematic approximation for resonant magnetic diffraction and is applied consistently in Eq. 3. Near TN a diffuse critical component adds intensity that is not Bragg, a caveat for the tail above T3D (taken up under C-04 and C-07) rather than for the relation itself.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-03: (1 2 0) probes in-plane order, (3 2 -4) probes three-dimensional order

**Claim (verbatim).** "The (1 2 0) magnetic Bragg reflection is predominantly sensitive to in-plane antiferromagnetic (AFM) ordering periodicity [18, 31]. In contrast, the (3 2 4̄) magnetic reflection is sensitive to the three-dimensional antiferromagnetic ordering periodicity" (Sec. IV.A, p. 3)

**Internal evidence.** The broad (1 2 0) component (Pk2) carries weight 0.71 in the Eq. 3 decomposition, dominates the profile at 100 K, and disappears above 225 K, where the (3 2 -4) intensity also vanishes (Fig. 2(a) and inset); this supports reading Pk2 as 3D-like. The narrow component (Pk1) is called in-plane because it persists to about 240 K. No L scan through (1 2 L) is shown to separate rod-like (2D) from point-like (3D) scattering. The paper itself notes a "slight angular offset between the two overlapping profiles" and "possible coexistence of distinct orientational textures", which is also what two differently oriented domain populations would show.

**Literature.** Both cited sources were read, [18] (C-003, neutron diffraction) and [31] (C-041, a theory of electronic order); neither states that (1 2 0) is predominantly in-plane sensitive.

**Alternatives.** Two domain populations with different mosaic and different TN (for example a strained or defect-rich fraction) would also give a narrow and a broad component. Strong absorption at the Ir L3 edge may also make a surface layer count disproportionately (general expectation, untested here).

**Standard practice.** Dimensionality is normally tested with scans along L at fixed in-plane wave vector (P-7, P-11).

**Strongest reading.** (3 2 -4) tracks the 3D order; Pk2 of (1 2 0) behaves like the 3D component; the in-plane character of Pk1 is inferred from persistence above T3D, not measured.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.A, p. 3; Fig. 1(g); Fig. 2(a); C-003
- **Would settle it:** An L scan through (1 2 L) above and below T3D showing whether the narrow component is rod-like (2D) while the broad one is a Bragg point.

### B-04: subtraction of the highest-temperature intensity as reference background

**Claim (verbatim).** "The integrated intensity variation with temperature as plotted in Fig. 2(a) is subtracted from the integrated intensity at the highest measured temperature for each of these magnetic reflections at all temperature points, thereby establishing a clear reference background for the nearly vanished order parameter at the transition temperature." (Sec. IV.A.1, p. 4)

**Internal evidence.** As written, the intensity at the highest temperature is the quantity subtracted from, which reverses the sign of the usual operation; the next sentences say the integrated intensity came from "raw normalized data" with a baseline "of I = 1.0", and Eq. 3 contains a free constant C. The reference temperature is not given (the Methods say 100-300 K, Fig. 2(a) shows 110-243 K, the fit uses 100-250 K). Even after subtraction the points above T3D remain at roughly 0.03-0.11 of the low-temperature value (Fig. 2(a)), so the reported result for the narrow component rests on a tail of that size, where a background error of a few percent matters.

**Literature.** No source is cited for the procedure.

**Alternatives.** Residual critical diffuse scattering above TN, or a temperature-dependent non-magnetic background (fluorescence, thermal diffuse scattering) that differs between the reference temperature and 226-243 K, would leave a tail that mimics an order-parameter component. Nothing in the paper excludes either.

**Standard practice.** Raw rocking curves with fits at each temperature, a stated reference, and a demonstration that TN and the exponents are stable against the reference and the fit window (P-8, P-9, P-10, P-20). SM Fig. 4(a) shows raw curves up to 243 K only.

**Strongest reading.** A high-temperature reference was subtracted and a constant was fitted; whether that isolates the magnetic tail is not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.A.1, p. 4; Fig. 2(a); SM Fig. 4(a)
- **Would settle it:** Raw integrated intensities with the reference temperature, direction of subtraction and fitted constant C stated, and refits with other references and windows showing how TN and the exponents move.

### B-05: asymptotic baseline g-infinity taken as unity

**Claim (verbatim).** "For intensity autocorrelation functions g2 (τ ) that do not reach a well-defined long-time plateau within the experimental time frame, the asymptotic baseline g∞ is taken to be unity for simplicity, in accordance to the expected normalization of the intensity autocorrelation function in the limit of complete decorrelation." (Sec. IV.C, p. 6)

**Internal evidence.** At 100 K the (1 2 0) curves in SM Fig. 7 run from about 1.005 to 1.002 over the window, so about 40 percent of the contrast is still present at the longest delay; the fitted slow times (950-3000 s) exceed the 1800 s record. For the 200-220 K (3 2 -4) curves SM Fig. 9 prints fitted baselines g2(infinity) = 1.0847, 1.0728, 1.003855, 1.002135 with contrast 0.0089, 0.0118, 0.0026, 0.0054: the baseline lies 9.6, 6.2, 1.5 and 0.4 contrasts above 1 (my recomputation under stated assumptions). The main text does not say which curves used which treatment.

**Literature.** Chen et al. [53] (C-006) compute g2 from the full intensity "because unreliable results can occur with background-subtracted intensities"; Shpyrko et al. [48] (C-005) verify stability against a static lattice speckle pattern. Neither forces a baseline of 1.

**Alternatives.** A baseline above 1 can come from slow intensity drift, imperfect background subtraction (SM Sec. I subtracts an averaged image and shifts the intensities by their minimum residual), or static scattering; setting it to 1 then changes amplitude and decay time.

**Standard practice.** Leave the baseline free, or measure a static reference, and show raw g2 with fits (P-9, P-10, P-30).

**Strongest reading.** g-infinity = 1 is the right limit for ergodic, fully decorrelating data; for curves that have not plateaued it is an assumption that fixes the amplitude and slow time.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.C, p. 6; SM Figs. 7 and 9
- **Would settle it:** Fit the baseline as a free parameter for every curve, or add a static reference measurement, and show how amplitude and slow time change.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-03, B-04, B-05
- Registry changes made in this phase: none

