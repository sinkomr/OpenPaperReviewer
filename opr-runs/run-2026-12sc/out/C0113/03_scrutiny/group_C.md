# Group C: Jumps at Hm and the Clapeyron analysis

### C-01: Jumps decrease with angle

**Claim (verbatim).** "the absolute values of the amplitudes of the steps ∆M in the magnetization and ∆(∆Lb /Lb ) in the relative length at the first-order transition at Hm decrease with increasing field angle θ" (p. 2)

**Internal evidence.** Fig. 4a: ΔM along H 0.54 → 0.29 µB/U and Δ(ΔL/L) 3.33 → 2.62×10⁻⁴. The strain values are flat within about 0.1×10⁻⁴ from 24° to 37°.

**Literature.** Agrees with [C-001].

**Alternatives.** Geometric projection explains part of the fall in ΔM (C-05) but not the fall in the strain step.

**Standard practice.** Single crystal per technique (P-8); scatter between up and down sweeps gives the spread.

**Strongest reading.** As written, for the measured component and the overall trend.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2, 4a, S1, S2
- **Summary:** Visible in both techniques between 0° and 42°.

### C-02: ΔM values

**Check.** Read 0.54 and 0.29 µB/U from Fig. 4a, within the stated errors. The errors have no stated origin and do not include calibration (see B-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. S1, 4a
- **Summary:** Agrees with Figs. S1 and 4a; absolute scale carries the caveat of B-01.

### C-03: Magnetostriction step values

**Check.** Read 3.33 and 2.62×10⁻⁴ from Fig. 4a.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. S2, 4a
- **Summary:** Agrees with Figs. S2 and 4a.

### C-04: Uniaxial pressure derivative

**Claim (verbatim).** "we extract ∂Hm /∂pb = −6.0 T/GPa, which indicates that a uniaxial pressure applied along the direction b leads to a decrease of Hm" (p. 3)

**Internal evidence.** 5.38×10⁻⁵ m³/mol × (−3.35×10⁻⁴) / (0.54 × 5.585 J T⁻¹ mol⁻¹ = 3.016) = −5.98×10⁻⁹ T/Pa = −6.0 T/GPa. With the printed −3.35×10⁻³ the result would be −60 T/GPa. The relation is applied to a uniaxial stress with the sign convention of compression positive.

**Literature.** [C-009] applies the same relation and reports about −11 T/GPa for hydrostatic pressure; the two are different derivatives.

**Alternatives.** Scale error in M would rescale the result.

**Standard practice.** Propagated uncertainty (P-2).

**Strongest reading.** Hm falls under b-axis compression at about −6 T/GPa, subject to the M calibration.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; C-009
- **Would settle it:** Fix the exponent, give an uncertainty, calibrate M.
- **Summary:** Arithmetic holds with 10⁻⁴, not the printed 10⁻³; no uncertainty, and the M scale is uncalibrated.

### C-05: Jumps vary alike with Hm

**Claim (verbatim).** "Figure 4(b) shows that the variations of ∆M and ∆(∆Lb /Lb ) as a function of Hm are quite similar, indicating that the tuning of Hm may be the main effect in play." (p. 3)

**Internal evidence.** From Fig. 4a: Δ(ΔL/L)/ΔM (10⁻⁴ per µB/U) = 6.2, 6.7, 7.0, 7.9, 9.0 at 0, 21, 31, 37, 41.5°. Fig. 4b, at equal Hm (46.5 T, ΔM interpolated): the strain step keeps 0.79 of its 0° value and ΔM about 0.63, so the two are not proportional. Dividing ΔM by cos θ gives ΔMb = 0.54, 0.49, 0.50, 0.47, 0.39 µB/U, and Δ(ΔL/L)/ΔMb = 6.2, 6.2, 6.0, 6.3, 6.8: constant to 4 % up to 37° and 11 % at 41.5°.

**Literature.** [C-001] finds that in the b–c plane only the b component of magnetization jumps at Hm and that Hm follows 1/cos θ. Then ΔM along H is ΔMb cos θ and ∂Hm/∂pb grows as 1/cos θ.

**Alternatives.** That M is the b component, not the component along H: excluded by Fig. 2a, where the low-field slope is 1.33 times larger at 41.5° than at 0°, as the tensor mix of χ predicts (1.32) and a b-axis pick-up (0.75) would not.

**Standard practice.** Separate projection from physics (P-10).

**Strongest reading.** Both jumps fall as Hm rises; their remaining difference is largely the factor cos θ between ΔM along H and ΔM along b. With that factor removed, the paper's inference that tuning of Hm is the main effect is if anything stronger.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 4; C-001
- **Would settle it:** Replot ΔM/cos θ, or measure the b component.
- **Summary:** Both jumps fall with Hm but not in proportion; most of the difference is the projection of ΔM onto H.

### C-06: Faster ΔM fall blamed on a tilt

**Claim (verbatim).** "The faster variation of ∆M versus θ, in comparison with that of ∆(∆Lb /Lb ) versus θ, may be - at least partly - due to a small additional tilt of the magnetic field toward the direction a" (p. 3–4)

**Internal evidence.** cos 41.5° = 0.749. ΔM fraction left = 0.29/0.54 = 0.54; divided by cos θ, 0.72, against 0.79 for the strain step at the same angle. So cos θ covers most of the difference (about three quarters at 41.5°, nearly all at 37°). The paper reports higher Hm in the magnetization run (p. 2), a sign of some a tilt.

**Literature.** [C-001] as in C-05.

**Alternatives.** An a tilt probably exists (B-04) and may explain the remaining 7 points.

**Standard practice.** The known geometric factor comes first (P-10).

**Strongest reading.** An a tilt may contribute to the residual left after the projection cos θ, which the sentence omits.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2; Figs. 2a, 4a; C-001
- **Would settle it:** Same as C-05.
- **Summary:** An a tilt may add a little, but the unmentioned projection cos θ accounts for most of the difference.

### C-07: Continuous decrease of three quantities

**Claim (verbatim).** "These three quantities decrease continuously with increasing θ" (p. 3)

**Internal evidence.** Δ(ΔL/L) = 3.18, 3.0, 3.01, 3.0, 2.93×10⁻⁴ at 17, 24, 31, 36, 37°. The other two quantities do fall steadily beyond 6°.

**Literature.** —

**Alternatives.** Scatter of ±0.1×10⁻⁴.

**Standard practice.** —

**Strongest reading.** All three are smaller at 42° than at 0°.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Would settle it:** Say "decrease overall".
- **Summary:** The strain step is flat and non-monotonic within scatter up to 37°.

### C-08: Fractional reductions

**Check.** Recomputed: 46 % and 21 %. ΔM is the component along H.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** 0.29/0.54 and 2.62/3.33 give 46 % and 21 %.

## Group C summary

- Verdicts: 4 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
