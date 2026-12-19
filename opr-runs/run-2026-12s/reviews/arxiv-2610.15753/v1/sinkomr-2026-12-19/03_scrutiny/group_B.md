# Group B: Finite-size convergence and network design

All formulas in this group were recomputed in this run: the ring ladder of Fig. 2a by direct nodal analysis (pseudo-inverse of the Laplacian, L = 2 to 8) and by the sum in Eq. S11; Eq. S12 by the lattice sum; Eq. S15 by direct nodal analysis for three parameter sets; Table S1 and Eq. S14 by truncating the continued fraction of Fig. 3a. All agree with the paper to machine precision (see 07_verification.md for the numbers).

### B-01: Exponentially small error for the Fig. 2a configuration

**Check.** Eq. S11 gives R_L = √3R0[1 + 2/((2+√3)^L − 1)]. Recomputed: L = 4 gives 1.75 R0 by the sum, by the closed form and by direct nodal analysis; L = 8 gives 1.732143. The error 2√3R0(2+√3)^(−L) follows, and the straight red line in Fig. 2c matches a slope of ln(2+√3) = 1.317 per unit L.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Closed form and exponential error reproduced numerically.

### B-02: Same elements, different measurement configuration, power-law versus exponential

**Check.** Eq. S12 for Fig. 2b reproduced (L = 2 to 6), including the −R0/L term that comes from the k = 0 pseudo-inverse. The 1/L error versus the exponential error of Fig. 2a is shown in Fig. 2c and follows from the formulas. The point that the k = 0 treatment sets the rate is correct in the cases computed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Eq. S12 reproduced; convergence behaviour as stated.

### B-03: The Fig. 3a pattern converges faster (Eq. S14, Table S1)

**Check.** The continued fraction on Fig. 3a, [1; 1, 2, 1, 2, …], equals √3. Truncating it after 2L+2 terms gives relative errors 1.04×10⁻², 7.4×10⁻⁴, 5.3×10⁻⁵, 3.8×10⁻⁶, 2.7×10⁻⁷ for L = 1 to 5, identical to Eq. S14 and Table S1. The ratio between successive entries is (2+√3)² = 13.93. The paper does not derive Eq. S14 ("recursive analysis shown in Fig. 3a") nor define L for this pattern in terms of sections; the check here assumes L counts as the table implies.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Table S1 and Eq. S14 reproduced from the continued fraction; the definition of L for the pattern is implicit.

### B-04: A planar network converging to √3

**Claim (verbatim).** "we identify a planar network whose normalized resistance converges to the irrational value √3" (Abstract)

**Internal evidence.** Fig. 3a (continued fraction), Eq. S11 (ring ladder), Eq. S14 (half ladder). Recomputed: truncations of [1; 1, 2, 1, 2, …] converge to 1.7320508 (error 5×10⁻⁹ at 15 terms), and the drawn semi-infinite ladder of R0 elements (rungs R0, rail pairs 2R0, one extra series R0 at the input) has input resistance R0[1 + (√3 − 1)] = √3R0 by solving W = (2 + W)/(3 + W).

**Literature.** Infinite resistor ladders giving quadratic irrationals are classical, and the lattice-Green's-function method is established (C-002, C-004).

**Alternatives.** None needed for a mathematical statement.

**Standard practice.** Closed forms plus numerical check, as done (P-17).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The network and its √3 limit are correct as mathematics; recomputed.

### B-05: Finite-size error of about 4×10⁻⁶ at L = 4

**Check.** Table S1 gives 3.8×10⁻⁶; the text rounds to "approximately 4×10⁻⁶". Recomputed from Eq. S14: 3.82×10⁻⁶ (ideal L = 4 resistance 362/209 = 1.7320574 in units of R0). The statement is about the ideal network of that pattern; whether the fabricated device is that pattern is C-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Arithmetic from Eq. S14 reproduced.

### B-06: Square roots of any rational number can be designed

**Check.** Eq. S15 for rails R0/a and rungs R0/b gives R∞ = R0/√(b(b+2a)). Recomputed by direct nodal analysis for (a, b) = (1/4, 1/2), (1/3, 1/3), (2, 0.7) and L = 3 to 8: matches Eq. S15, with limits √2, √3 and 0.5513. Any positive rational q can be written as b(b+2a) with positive rational a, b (choose b small), so R0/√q is reachable; this needs resistor values R0/a, R0/b that are rational multiples of R0.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Eq. S15 reproduced numerically; the √rational statement follows.

### B-07: A rational limit can be reached exactly at finite size

**Check.** No example is given. For the families in this paper (Eqs. S11, S14, S15) the finite-size error 2R∞/(q^L − 1) never vanishes, even when the limit is rational. A trivial counter-example (a single resistor) shows the statement can be true, but "a well-designed network" is not defined and no periodic family reaching its limit exactly is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle:** An explicit periodic network family whose finite-L resistance equals its rational infinite limit.
- **Summary:** Stated without an example or derivation; the families analysed never converge exactly.

### B-08: Higher dimension may widen the set of accessible irrational limits

**Check.** Hedged ("may"); asserted without evidence. All networks analysed are one-dimensional ladders (Figs. 2, 3, Eq. S15). Eq. 1 is general in d, and the square-lattice value 2R0/π (Eq. S6) is an irrational in the (a + b/π) family and so is a different set from √rational, which hints at the idea but is not shown as a design.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle:** A designed two-dimensional finite network with a rapidly convergent limit outside the √rational family.
- **Summary:** A hedged extrapolation with no analysis of higher dimension.

### B-09: Rational at every finite size, irrational in the limit

**Check.** For ideal resistors with rational values, Kirchhoff's laws give a rational resistance at every finite L: 7/4 for L = 4 of Fig. 2a, 362/209 for L = 4 of Fig. 3a (recomputed with exact fractions). The limit is √3. The statement is correct and is the paper's own caveat on what its experiment can test (see F-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** True for ideal rational networks; exact fractions recomputed.

## Group B summary

- Verdicts: 7 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-05, B-09
- Registry changes made in this phase: none
