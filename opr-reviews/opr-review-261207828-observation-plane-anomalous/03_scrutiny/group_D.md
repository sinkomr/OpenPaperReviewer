# Group D: hcp cobalt crystals

Re-read for this group: p. 3, Fig. 4 (rendered at 200 dpi), SM II (Eq. S4), SM IV-VI, Figs. S4-S6 (rendered at 100-300 dpi), and Weischenberg et al. with its supplement [C-001]. The reviewer's own estimates referred to here are worked out in `05_methods.md`, Topic 4.

### D-01: High crystal quality confirmed by XRD

**Claim (verbatim).** "High crystal quality is confirmed by XRD (Fig. 4b)." (p. 3)

**Internal evidence.** Fig. 4b is a single symmetric scan with one sharp Co (0002) peak at 2theta of about 44.5 deg (expected for c = 4.07 A with Cu K-alpha, assumed since the wavelength is not stated). That establishes the surface orientation. It does not measure mosaicity (no rocking curve), twinning, or fcc stacking faults common in bulk Co (P-34, P-50).

**Strongest reading.** S1's surface is (0001)-oriented; "high quality" is not quantified.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Would settle it:** a rocking curve and a Laue or pole-figure measurement of each crystal.

### D-02: S2 orientation confirmed by the (01-12) reflection

**Claim (verbatim).** "Its orientation is confirmed via XRD of the adjacent (011̄2) plane (Fig. 4e)." (p. 3)

**Internal evidence.** Recomputed: the (01-12) normal lies 43.1 deg from [0001] (tan phi = (2/sqrt 3)(c/a)/2 with c/a = 1.623), so a 62 deg cut puts it about 19 deg from the surface normal, matching the caption's "20 deg"; its d-spacing of 1.485 A gives 2theta of about 62.5 deg with Cu K-alpha, matching Fig. 4e. This checks the polar tilt. A single reflection does not fix the in-plane azimuth (that y is along [-2110]) or the accuracy of the 62 deg; the tilt geometry used for the scan is not stated (P-34).

**Strongest reading.** S2 has a (01-12) plane about 20 deg from its surface, consistent with the stated cut; the azimuth is supported indirectly by the null for H along y (D-11).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d,e, Fig. 4f (H along y)
- **Would settle it:** a Laue pattern or two asymmetric reflections fixing both tilt and azimuth with their uncertainty.

### D-03: No in-plane H-odd signal in S1

**Check.** Fig. 4c: for H along x and y the curves are even in H to within the line width at a 0.4 microvolt/K scale (H along x: about -0.12 at -9 T and -0.10 at +9 T). An odd intercept at the 0.017 microvolt/K level of S2 would be hard to see at this scale, and no bound is given (P-30). The null is consistent with m_z forbidding IPANE and also with m_z forbidding an in-plane ONE (no odd slope), which makes S1 a useful control.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-04: H-odd signal for H along x in S2

**Check.** Fig. 4f (orange, x10), Fig. S4 and Fig. S5(b) all show an odd S_xy for H along x: a cusp of about 0.022 microvolt/K near 0.7 T and a linear decrease above. The odd part is reproduced in three data sets and flips with the crystal (Fig. S4b).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-05: The S2 signal is IPANE

**Claim (verbatim).** "indicating the presence of the IPANE in cobalt." (p. 3)

**Internal evidence.** The symmetry pattern is as predicted: zero for H along y, first-harmonic angular dependence, sign reversal on flipping, null in S1 (D-03, D-11, D-13, D-14). The tilt control rules out field misalignment as dominant (D-12). In S2 the c axis lies in the xz plane at 28 deg from x, which opens two ordinary routes to the same odd E_y that every one of these controls shares.

**Literature.** (1) Magnetocrystalline anisotropy (K_u1 = 4.1 x 10^5 J/m^3 at 300 K [C-007]) pulls M toward c and so out of the plane. My estimate gives tilts of 3.0-4.5 deg at 3 T and 1.4-1.7 deg at 9 T, and with the S2 conventional ANE (about 0.22 microvolt/K) a fitted intercept of 0.014-0.021 microvolt/K (Topic 4). (2) Resistivity anisotropy of hcp Co (10.32 vs 5.55 microohm cm [C-001]) implies, through Wiedemann-Franz, a tilted thermal-conductivity tensor. With adiabatic top and bottom faces, that gives grad T_z of about 0.21 grad T_x, and hence a conventional ANE M_x x grad T_z of order 0.05 microvolt/K. Kurumaji warns of exactly this out-of-plane-transport contamination in three-dimensional crystals [C-004]. Both routes flip with the crystal and vanish for H along y.

**Alternatives.** As above; neither is measured or modelled in the paper. The low-field excess of the cusp (about 0.009 microvolt/K above the extrapolated line at 0.7 T, Fig. S4b) is what a field-dependent canting would produce.

**Standard practice.** P-26, P-31, P-48, P-49 depart.

**Strongest reading.** S2 shows a symmetry-allowed, M-odd transverse thermopower for in-plane field. How much of it comes from Q_zx with M in the plane, rather than from canting or an internal grad T_z, is not established.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d,f, Fig. S4, Eq. (S4); C-007; C-001; C-004
- **Would settle it:** measure M_z(H_x) (torque or vector magnetometry) and grad T_z in S2, or repeat on a thin plate cut so that grad T_z cannot develop, and subtract the modelled canting term.

### D-06: S_IPANE of about 0.017 microvolt/K from the intercept

**Claim (verbatim).** "we fit the odd-symmetrized Sxy in the saturated regime (above 3 T) and obtain SIPANE ≈ 0.017 µV/K from the zero-field intercept" (p. 3)

**Internal evidence.** Reading Fig. S4(b): the original curve's line through 2-6 T extrapolates to about +0.021 microvolt/K and the flipped one to about -0.019; Fig. S5(c) gives about 0.013-0.015 at 0/360 deg; Fig. S6(b) gives 0.006 at 285 K and 0.016 at 310 K. The value is reproducible to roughly +/-30 %, depends steeply on temperature near 300 K (sign change near 250 K), and has no stated uncertainty (P-21, P-42). The fit model aH + bM(H) with M = Ms assumes a fixed M direction, which D-05 questions (P-39, P-41).

**Strongest reading.** The fitted intercept is 0.015-0.021 microvolt/K near 300 K.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4f, Fig. S4, Fig. S5(c), Fig. S6(b)
- **Would settle it:** the intercept with its fit uncertainty for several fit ranges, and the sample temperature and Delta T used.

### D-07: About ten times smaller than the conventional ANE in S2

**Check.** Fig. 4f (H along z): the high-field line through about 0.21 at 2 T and 0.05 at 9 T extrapolates to about 0.26 microvolt/K; 0.26/0.017 = 15. "Approximately one order of magnitude" holds.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-08: Consistent with the Q-anisotropy estimate

**Claim (verbatim).** "and consistent with an estimate based on the anisotropy of Qij (Supplemental Material, Sec. V)." (p. 3)

**Internal evidence.** Recomputed Eq. (S6): (0.28 - 0.96) x 10^-11 x sin 62 cos 62 = -0.282 x 10^-11 V/(K G); times 17857 G gives 0.0503 microvolt/K, as stated, about three times the measured 0.017. The input values match the 300 K Co entries of Weischenberg et al.'s supplementary Table I [C-001]. The same tensor predicts the conventional ANE: 0.171 microvolt/K for S1 (measured intercept about 0.51 from Fig. 4c) and 0.077 for S2 (measured about 0.26). So theory underestimates the conventional responses about threefold and overestimates the in-plane one about threefold; the predicted ratio IPANE/ANE in S2 (0.65) is about ten times the measured one (0.065). Weischenberg et al. themselves find calculated Co values about half the experimental ones [C-001].

**Strongest reading.** Measured and estimated IPANE agree within a factor of about three in absolute terms, but the anisotropy ratio, which is what the estimate is about, differs by about ten.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (S6), Fig. 4c,f; C-001
- **Would settle it:** compare ratios (IPANE to conventional ANE in the same crystal) rather than absolute values, with the canting and grad T_z terms of D-05 included.

### D-09: Co IPANE originates from tensor anisotropy and geometric projection

**Claim (verbatim).** "supporting the interpretation that Co IPANE originates from tensor anisotropy and geometric projection." (SM V)

**Internal evidence.** The support offered is D-08. Neither of the two D-05 routes needs any anisotropy of Q: an isotropic Q combined with canting or with an internal grad T_z also produces the S2 signal. The factor-of-ten ratio discrepancy (D-08) does not favour the Q-anisotropy picture over these.

**Strongest reading.** The S2 signal is compatible with Q anisotropy, among other sources.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM V; C-001; C-004; C-007
- **Would settle it:** as D-05.

### D-10: In-plane ordinary Nernst effect

**Check.** The odd slope for H along x is about -0.011 to -0.013 microvolt/(K T) (Figs. 4f, S4b), about half the S2 conventional ONE slope (about -0.023). Field misalignment would need about 30 deg, and the +/-2 deg tilt data have similar slopes (Fig. S4a), so misalignment is excluded. Canting adds only about -0.001 per tesla in my estimate (Topic 4). The S1 null for in-plane H shows no odd slope, as symmetry requires. Symmetry permits the response [C-004].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-11: No signal for H along y

**Check.** Fig. 4f (purple) and Fig. S5(b) at 90 and 270 deg are flat to within the noise, as C2 along y = [-2110] requires (A-03).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-12: Tilt control shows misalignment ANE not dominant

**Claim (verbatim).** "Nevertheless, the measured transverse H-odd signal retains the same IPANE polarity for both tilt directions [Fig. S4(a)], demonstrating that the conventional ANE from out-of-plane magnetization is not the dominant source of the signal." (SM IV)

**Internal evidence.** Intercepts of +0.099, +0.091 and +0.068 microvolt for -2, 0 and +2 deg (Fig. S4a): the change is about 0.008 microvolt per degree, so a misalignment of about 11 deg would be needed to produce the whole signal. Field-tilt-induced M_z is therefore not dominant. Out-of-plane M produced by magnetocrystalline anisotropy (D-05) does not change sign with a +/-2 deg field tilt and is not tested by this control; the claim's wording covers it.

**Strongest reading.** M_z produced by field misalignment is not dominant.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S4(a); C-007
- **Would settle it:** as D-05 (measure M_z in S2 at 3-9 T for H along x).

### D-13: Flip control excludes heat-leakage ANE

**Claim (verbatim).** "The sign reversal observed after flipping the crystal [Fig. S4(b)] therefore follows the transformation of the intrinsic IPANE term, indicating that the measured H-odd signal is dominated by IPANE rather than by a conventional ANE induced by out-of-plane heat leakage." (SM IV)

**Internal evidence.** Fig. S4(b): the odd curve inverts after flipping (intercepts about +0.021 and -0.019). The argument via Eq. (S5) is correct for a grad T_z fixed in the laboratory by the mounting, which keeps its sign. It does not apply to a grad T_z produced inside the crystal by its tilted thermal-conductivity tensor, which flips with the crystal (D-05, [C-004]).

**Strongest reading.** Mounting-related out-of-plane heat leakage is not the dominant source; "dominated by IPANE" does not follow.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S4(b), Eq. (S5); C-004; C-001
- **Would settle it:** a thermocouple pair across the thickness of S2, or a geometry with no internal grad T_z.

### D-14: 360 deg angular dependence supports a dipolar origin

**Check.** Fig. S5(c): S_IPANE(theta) and the IPONE slope follow single first harmonics with zeros near 90 and 270 deg. The angular form is dipolar, as claimed; it is the same for the D-05 routes, which the claim does not address.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-15: Sign reversal near 250 K, decrease below 100 K

**Check.** Fig. S6(b): positive above about 240 K, zero near 235-250 K, minimum of about -0.045 microvolt/K at 110 K, about -0.005 at 70 K. As described.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group D summary

- Verdicts: 7 Supported, 6 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05 (E-01)
- Registry changes made in this phase: none
