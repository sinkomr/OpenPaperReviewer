### C-01: Same angular dependence

**Check.** Karimeddiny et al. derive sin2φ cosφ for spin-pumping and resonant-heating voltages in the longitudinal channel [C-001]; Mosendz et al. treat spin pumping plus AMR angle dependence [C-005]; Avci et al. treat thermal voltages in harmonic Hall, not ST-FMR, measurements [C-006].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001; C-005; C-006
- **Summary:** Standard symmetry result.

### C-02: Self-torque excluded

**Check.** The only evidence is SI3, not supplied (P-1, P-5). A CoFeB self-torque is a torque, not one of the non-torque voltages, so it would not be removed by Eq. 7.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8
- **Would settle it:** SI3 data with fits.
- **Summary:** Evidence is in a supplement that was not supplied.

### C-03: A_AHE is artifact free

**Check.** In the model of Karimeddiny et al. (their Eq. 13), artifact voltages enter only symmetric amplitudes, and A_AHE contains the damping-like torque alone [C-001]. This holds within that artifact model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** Follows from the cited model.

### C-04: Equation 7

**Claim (verbatim).** "All fitting parameters S and A associated with the AMR, PHE, and AHE can be used to calculate the non-torque voltage Vnt from the following two equations" (p. 6)

**Internal evidence.** The review re-fitted Eqs. 3 to 6 to the points in Fig. 2 (vector data; table in 00_extraction) and solved Eq. 7 (05_methods, Topic 2).
- AMR line, signs as plotted: no real Vnt (5 nm: 0.6 ± 31i µV; 15 nm: −9.1 ± 11i µV).
- AMR line with the overall Hall-channel sign reversed: reproduces Fig. 3a (0.086, 0.091; printed 0.085, 0.090) and Fig. 3b.
- PHE line (that sign does not change its ξ): no real root at 5 nm; at 15 nm ξ = 0.29 or 0.48.

**Literature.** Karimeddiny et al. write the same ratios with W·E/2 in the Hall terms and L·E/2 in the AMR term, and state that the two solutions must agree [C-001]. One common Vnt therefore needs L = W; the paper gives no device size.

**Alternatives.** A misread or misfit: the fits reproduce the paper's conventional and AMR-corrected values. A phase offset of up to 6° in φ does not restore a real PHE root at 5 nm, and fitting the drawn fit curves gives the same outcome. Fig. 2 may be plotted with a different sign convention, which explains the AMR line only. Reversing the artifact sign in the PHE numerator alone would give ξ = 0.11 and 0.13, near the plotted PHE points; that is neither the printed equation nor the form of [C-001], and needs a Vnt about a third as large as the AMR route's.

**Standard practice.** State signs, geometry factors, root choice, and show both solutions (P-12, P-13).

**Strongest reading.** The AHE-AMR relation gives a solution, given a Hall sign opposite to Fig. 2 and L = W. The AHE-PHE relation does not work on the data shown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 7, Fig. 2, Fig. 3; C-001
- **Would settle it:** Publish the eight fitted coefficients per thickness, device L and W, sign convention and both roots.
- **Summary:** Solving Eq. 7 with the paper's own Fig. 2 data fails for the PHE line.

### C-05: Separation achieved

**Claim (verbatim).** "By combining complementary measurement geometries and analysis approaches, we separate the torque-induced signal from additional voltage contributions that share the same angular dependence." (Abstract)

**Internal evidence.** The AHE-AMR correction gives positive values at all seven thicknesses (Fig. 3a), and DC modulation gives positive values (Fig. 4c). The AHE-PHE check, which is meant to show the separation is right, gives values 1.5 to 1.9 times higher at four thicknesses and none at three (D-02). On the Fig. 2 data the two routes need incompatible Vnt (at 15 nm, with the Hall sign reversed, −10 µV from AMR against +9 or +6 µV from PHE; C-04).

**Literature.** This is the method of [41] and [42]. In ZrTe3/Py, Cham et al. report that the two routes agree within uncertainty (one root of the PHE route being unphysical) [C-002].

**Alternatives.** Weak planar Hall signal in CoFeB makes S_PHE small and fragile; Karimeddiny et al. note that CoFeB has weak planar magnetoresistances [C-001]. This would explain a poor PHE route, but the paper does not say so.

**Standard practice.** Two routes agreeing is the validity test of the method (P-13).

**Strongest reading.** One route (AHE-AMR) yields a separation that is consistent in sign with DC modulation. The size of the separated torque signal is not confirmed.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3a, 4c; C-001; C-002
- **Would settle it:** Show the PHE-route solutions for all thicknesses and explain the disagreement.
- **Summary:** Separation by one route only; its built-in cross-check does not agree.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-04, C-05
- Registry changes made in this phase: none
