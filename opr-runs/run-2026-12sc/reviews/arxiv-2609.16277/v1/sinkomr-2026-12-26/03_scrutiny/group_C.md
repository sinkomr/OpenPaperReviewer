# 03 Scrutiny, group C: Field dependence, flux creep and Hall signal

### C-01: Fig. 4 shows the resistance near zero up to about 3 T at 4.2 K and 4.5

**Check.** Fig. 4: R is below about 1 Ω up to 3 T (4.2 K) and 4.5 T (1.7 K). The onset criterion and noise floor are not stated (P-21), a note given the 0.5 T grid.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2b, 4
- **Summary:** Fig. 4 shows the resistance near zero up to about 3 T at 4.2 K and 4.5 T at 1.7 K at all currents.

### C-02: Uy is at best an indirect probe of c-directed motion, and no alternative is excluded

**Claim (verbatim).** "The emergence of a resistive state at B > Bc indicates the onset of motion of the vortex lattice (flux-creep or flux-flow regimes) under the action of the Lorentz force" (Sec. 4, p. 8)

**Internal evidence.** Fig. 1: j ∥ x (in plane), B ∥ z (in plane), c ∥ y, voltage Uy along y. Josephson vortices crossing the planes have v ∥ y, and E = B × v is then along x, the current direction. The paper's Sec. 2 says the same: motion along the Lorentz force gives E ∥ j. A voltage along y needs a velocity component along x. Depinned vortices can acquire one through the Hall angle, or Uy can pick up Ux through misalignment (A-06); both are indirect, with unknown size. Motion along the planes, which meets no intrinsic barrier, also gives Uy.

**Literature.** The group's earlier paper reads the odd-in-B signal of this orientation as a Hall effect across the planes arising from Josephson-vortex flux flow, with sign changes attributed to an anomalous vortex contribution [C-003].

**Alternatives.** Field-induced loss of superconductivity or of phase coherence along c, mixing in of another resistivity component, pancake vortices from a tilted field (A-02). None is tested.

**Standard practice.** Measure Ux, the longitudinal voltage, and its angle dependence (P-24, P-26).

**Strongest reading.** A voltage appears on the transverse contacts above 3-5 T.

**Objection tested.** "A mixed-state Hall voltage accompanies depinning (Sec. 4, p. 9; [C-003])." It can, as a secondary component. It cannot by itself tell depinning across the planes from a resistive transition with another cause, and the longitudinal voltage that would show the motion directly is not reported.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 1, Sec. 2; C-003; C-001; C-002
- **Would settle it:** Ux(j,B,angle) on the same Hall bar.
- **Summary:** Motion along c gives E mainly along the current; Uy along c senses it only indirectly, and no alternative origin of the resistive signal is excluded.

### C-03: Fig. 4 shows this shape

**Check.** Confirmed in Fig. 4. At 4.2 K the saturation value depends on current (about 15 Ω at 19 µA to 37 Ω at 500 µA), which the paper does not discuss.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Fig. 4 shows this shape.

### C-04: Ref. [15] is a torque-magnetometry study

**Claim (verbatim).** "The relationships of such kind have been repeatedly observed at T < Tc for HTSC systems … for Abrikosov vortices (AV) at B||c and/or Josephson vortices (JV) at B||ab (see [21], [22], [23] and also [15] with references therein)." (Sec. 4, p. 10)

**Internal evidence.** Citation only.

**Literature.** Ref. [21] [C-013] concerns magnetization relaxation by flux creep. The open preprint of ref. [15] [C-007] reports torque peaks from intrinsic pinning and contains no mention of flux flow or creep. Refs. [22], [23] are book chapters not opened.

**Alternatives.** Not applicable.

**Standard practice.** Cite transport data for a statement about R(B) shape.

**Strongest reading.** Knees in R(T) and R(B) are known in cuprates for Abrikosov vortices.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007; C-013
- **Would settle it:** A transport reference for Josephson vortices.
- **Summary:** Ref. [15] is a torque-magnetometry study; its preprint reports no creep-to-flux-flow resistance knee.

### C-05: The R fit follows 4.5-6.5 T

**Claim (verbatim).** "Fig. 6, we see an adequate description of our experimental data by the expression (7) for the flux creep mode up to crossover magnetic field B = Bf" (Sec. 4, p. 11)

**Internal evidence.** With p = 4.5, R0 = 149 Ω, A/kT = 1.08e4, Eq. (7) gives 4.9, 16.9 and 33.0 Ω at 5.5, 6 and 6.5 T against 5.3, 17.7 and 33.7 measured. For RH (p = 2.4, 91 Ω, 444) it gives 3.1 Ω at 6.5 T against 9.5 measured. Three free parameters act on about four informative points; no uncertainties or fit range. The model is not applied to 4.2 K data.

**Literature.** The form comes from ref. [22], not opened.

**Alternatives.** Any smooth sigmoidal resistive transition can be fitted by three parameters with free p.

**Standard practice.** Test the temperature dependence of U at fixed field (Arrhenius plot), which distinguishes activation from other causes (P-9).

**Strongest reading.** Eq. (7) can reproduce the R(B) rise at 1.7 K, 0.75 µA.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Would settle it:** Arrhenius plots of R(T) at several fields.
- **Summary:** The R fit follows 4.5-6.5 T; the RH fit misses 6.5 T by a factor of about 3; only one temperature and current are shown.

### C-06: The fields are knees read by eye; the 9 T value marks no knee

**Claim (verbatim).** "Bf = 6.5 Т for R (B) at 1.7 K. From Figures 4 and 5 it can be seen that Bf = 4.5 Т at 4.2 K for R (B), and that Bf = 5 Т at 4.2 K and Bf = 9 Т at 1.7 K for RH(B)." (Sec. 4, p. 11)

**Internal evidence.** The paper defines Bf by an activation energy "of the order of kT", U/kT ≈ 1. R fit: U/kT = 1.08e4/B^4.5 = 2.37 at 6.5 T; equals 1 at B = (1.08e4)^(1/4.5) = 7.9 T. RH fit: 444/9^2.4 = 2.3 at 9 T; equals 1 at 12.7 T. A factor of 2.4 is still of order one, so the fit does not contradict 6.5 T; but it does not fix it either (U/kT is between 5 and 1 from 5.5 to 7.9 T). The values are where curves visibly bend (Figs. 4, 5: 6.5, 4.5 and 5 T). For RH at 1.7 K, Fig. 5 is still falling at 9 T, the last field measured, so no knee is seen there. The model R itself peaks at 7.9 T and then falls.

**Literature.** Not needed.

**Alternatives.** Read strictly, U/kT = 1 gives 7.9 T (R) and 12.7 T (RH).

**Standard practice.** Compute Bf from the fit and give its uncertainty (P-4).

**Strongest reading.** R(B) bends near 6.5 T (1.7 K) and 4.5 T (4.2 K), and |RH| slows near 5 T (4.2 K).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 5, 6, Eq. (6)
- **Would settle it:** Bf computed from the fitted parameters by the stated definition.
- **Summary:** The values are knees read by eye, only loosely tied to U/kT of order one; RH at 1.7 K shows no knee at 9 T, the last field measured.

### C-07: "Extrapolation to zero" has no defined meaning for an exponential

**Claim (verbatim).** "an extrapolation of exponential dependence of jc (B) to zero (see Fig. 3b) corresponds well to the crossover at B = Bf on the free flow of vortices" (Sec. 4, p. 11)

**Internal evidence.** jc = A·exp(-B/B0) > 0 for all B. In Fig. 3b the lines run into the bottom of the logarithmic axis at about 6.2 T (1.7 K) and 5.2 T (4.2 K), a position set by the chosen axis range. The measured points above those fields stay near 18-20 µA. Read charitably, as the field where the fit falls to that floor (19.3 µA), it gives 6.1 T (1.7 K) and 5.0 T (4.2 K), within 0.5 T of the quoted Bf for R.

**Literature.** Not needed.

**Alternatives.** A different current floor would give a different field.

**Standard practice.** Use a criterion independent of plotting range.

**Strongest reading.** The extracted current scale reaches its floor near the field of the knee. This is a side remark ("Let us note", p. 11); Bf is taken from Figs. 4-6.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Would settle it:** A criterion-based determination of the field at which jc vanishes.
- **Summary:** An exponential never reaches zero, so the stated criterion is undefined; the agreement with Bf depends on an unstated current floor.

### C-08: A steep rise and knee in R(B) is seen

**Claim (verbatim).** "With increasing external magnetic field after the depinning by a magnetic field at B=Bc, the onset of the vortex creep regime, which evolves into the flux-flow regime at crossover field B=Bf, is observed." (Abstract; Conclusions)

**Internal evidence.** The assignment rests on the shape of R(B) and one fit (C-05) whose crossover does not follow its own definition (C-06). No temperature dependence of an activation energy and no current-voltage test of flux flow. The measured channel senses c-directed vortex motion only indirectly (C-02).

**Literature.** Ref. [22] is a chapter not opened.

**Alternatives.** Field-driven resistive transition with a broad fluctuation region; mixing of resistivity components.

**Standard practice.** Arrhenius analysis and linear E-j response with ρ ∝ B (P-9, P-11).

**Strongest reading.** R(B) rises steeply above Bc and bends over at higher field.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-02
- **Basis:** paper: Figs. 4, 6, Fig. 1
- **Would settle it:** R(T) at fixed fields with Ux contacts.
- **Summary:** A steep rise and knee in R(B) is seen; that it is creep turning into flux flow of Josephson vortices is not shown.

### C-09: The values reproduce the curves, but no uncertainty, fit range or para

**Claim (verbatim).** "The best fit of the experimental dependences under the conditions of Fig. 6 was obtained at p = 4.5 for R (B) and at p = 2.4 for RH(B)." (Sec. 4, p. 11)

**Internal evidence.** The curves in Fig. 6 are reproduced by the printed parameters (checked at 5.5-9 T). p, R0 and A/kT are strongly correlated and fitted to few points.

**Literature.** Literature exponents of 0.5-1.33 quoted by the paper are far smaller; ref. [26] gives 1.33 for MgB2 [C-008].

**Alternatives.** Other p with different R0 may fit as well.

**Standard practice.** Uncertainties and fit range (P-22).

**Strongest reading.** p ≈ 4.5 and 2.4 give one acceptable description.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Would settle it:** Parameter uncertainties and correlation matrix.
- **Summary:** The values reproduce the curves, but no uncertainty, fit range or parameter correlation is given.

### C-10: Bc2 and Rn are read off the same 9 T point, three points are matched, 

**Claim (verbatim).** "The behavior of R (B) at B > Bf = 6.5 T, for 1.7 K, can be described by the simplest form of the Bardeen-Stephen flux flow resistivity [27]: … with the second critical field Bc2 = 9T" (Sec. 4, p. 12)

**Internal evidence.** Rn B/Bc2 with Rn ≈ 50 Ω and Bc2 = 9 T gives 36, 39 and 50 Ω at 6.5, 7 and 9 T against 33.7, 38.7 and 49.5. Rn = 50 Ω is the measured 9 T value, so the 9 T agreement is by construction. Other currents reach 64.5 Ω at 9 T.

**Literature.** Parallel Hc2(0) exceeds 58 T in optimally doped Pr2-xCexCuO4 films [C-001] and is estimated as about 87 T in a Nd1.85Ce0.15CuO4 crystal (c-axis 11.6 T) [C-002]. The film here has x = 0.145 and, per ref. [28], Tc = 10.7 K [C-003], so its parallel Hc2 should be lower than these, but no measurement of it is given.

**Alternatives.** A linear R(B) over three points has many causes.

**Standard practice.** Determine Hc2 independently (P-13).

**Strongest reading.** R at 0.75 µA is roughly proportional to B between 6.5 and 9 T.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-001; C-002; C-003
- **Would settle it:** An independent Hc2 for B ∥ ab on this film.
- **Summary:** Bc2 and Rn are read off the same 9 T point, three points are matched, and 9 T is far below parallel critical fields reported for electron-doped cuprates.

### C-11: Fig. 5 shows negative odd-in-B signal above the onset

**Check.** Fig. 5 is negative above onset at both temperatures, apart from values within about 0.3 Ω of zero near the 1.7 K onset.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** Fig. 5 shows negative odd-in-B signal above the onset.

### C-12: The odd signal is about 1000 times larger than B/(ne d) from the group

**Claim (verbatim).** "in accordance with the sign of the carriers in the electron-doped NdCeCuO system." (Sec. 4, p. 12)

**Internal evidence.** With n = 6.25e21 cm^-3 for x = 0.145 [C-003] and d = 520 nm, a Hall resistance at 9 T is B/(n e d) = 9/(6.25e27 × 1.6e-19 × 5.2e-7) = 0.017 Ω. Fig. 5 shows 16-32 Ω at 9 T.

**Literature.** Ref. [28] [C-003] reports for this composition and orientation an interlayer Hall resistivity of at most about 0.02 mΩ·cm with sign changes; 31.5 Ω × 520 nm = 1.6 mΩ·cm here, about 80 times larger.

The same paper treats the mixed-state sign as set partly by an anomalous vortex contribution that depends on band structure, so agreement of sign does not by itself identify the carriers.

**Alternatives.** Mixing of a large field-odd component of another origin, non-uniform current, or a calibration or units error. Incoherent c-axis transport could change the simple estimate, hence Medium confidence.

**Standard practice.** Check the magnitude against carrier density (P-28).

**Strongest reading.** The odd-in-B part is negative, the sign expected for electrons (C-11); the objection is to reading a signal of this size as a carrier Hall effect.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; C-003
- **Would settle it:** The same film's Hall resistance above Tc and a reconciliation with ref. [28].
- **Summary:** The odd signal is about 1000 times larger than B/(ne d) from the group's own carrier density, so its sign cannot simply be read as the carrier sign.

### C-13: At 1.7 K |RH| rises to 6.5 T, falls at 7 T and rises again to 9 T

**Claim (verbatim).** "In a narrow range of magnetic fields, Bc < B < Bf (thermally activated flux creep mode), the value of |RH| increases sharply. These are the regions B ≅ (3 − 5)Т for 4.2 K and B ≅ (5 − 7)Т for 1.7 K." (Sec. 4, p. 12)

**Internal evidence.** 4.2 K: 0.1 to 16.5 Ω over 3-5 T, as stated. 1.7 K: about 0 at 5 T, 1.9 at 6 T, 9.5 at 6.5 T, 5 at 7 T, 16-22 at 9 T.

**Literature.** Not needed.

**Alternatives.** The regime label in parentheses is judged in C-08.

**Standard practice.** Describe non-monotonic points (P-3).

**Strongest reading.** |RH| rises steeply over 3-5 T (4.2 K) and 5.5-6.5 T (1.7 K).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Would settle it:** Finer field steps between 6 and 9 T.
- **Summary:** At 1.7 K |RH| rises to 6.5 T, falls at 7 T and rises again to 9 T; the sharp rise is not over 5-7 T.

## Group C summary

- Verdicts: 3 Supported, 5 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
