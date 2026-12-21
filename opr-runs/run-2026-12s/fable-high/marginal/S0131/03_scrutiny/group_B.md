# Group B: Network theory and finite-size convergence

Every closed form in this group was checked by this review in two independent ways: by the algebra of the admittance matrix, and by building the network as an explicit graph and solving for the two-point resistance from the pseudoinverse of its Laplacian. "Recomputed" below refers to those checks.

### B-01: Square-lattice resistances have the form (a + b/π)R0

**Check.** The paper derives one case, Eq. S6: R∞ = (2/π)R0 between (0,0) and (1,1). The general statement is the known result for the square lattice: [C-003] gives R(1,0) = R/2 and R(1,1) = 2R/π and recurrence formulas with rational coefficients that generate every other pair ("We have seen that R(1, 0) = R/2 and R(1, 1) = 2R/π"), so every two-point resistance is a rational combination of 1 and 1/π. Eq. S6 recomputed numerically: 0.63662 = 2/π (P-21 complies). The caption gives no source for the general form.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Known result; the worked case 2/π was recomputed and the general form follows from the recurrences in Cserti (2000).

### B-02: The Brillouin-zone integral need not be rational

**Check.** Shown by example in the paper's own formulas: rational elements give 2/π (Eq. S6) and √3 (Eqs. S11, S12 in the limit L → ∞), both recomputed here. The statement is one of possibility ("need not be") and the examples establish it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Established by the paper's own examples (2/π and √3 from rational elements), both recomputed.

### B-03: Exponential finite-size error for the two-ring configuration of Fig. 2a

**Claim (verbatim).** "Therefore, the leading finite-size error is exponentially small, E_L ∼ 2√3R0(2 + √3)^−L." (p. 5)

**Internal evidence.** Derived in Eqs. S8–S11. Recomputed: with ring and radial links of 3R0 the antisymmetric mode of Y(k) gives p†Y⁻¹p = 3R0/(2 − cos k); the sum over k = 2πm/L is √3R0[1 + 2/((2+√3)^L − 1)], Eq. S11; expanding gives E_L → 2√3R0(2+√3)^−L. Explicit graphs with L = 3, 4, 5, 8, 12 give 1.8, 1.75, 1.736842, 1.732143, 1.7320513 R0, equal to Eq. S11 to machine precision. Fig. 2c is consistent: its Fig. 2a curve reads about 4×10⁻² at L = 3 and about 3×10⁻¹¹ at L = 19, against 3.9×10⁻² and 2.7×10⁻¹¹ from the formula (P-15, P-16 comply).

**Literature.** Standard finite-lattice sum; nothing outside the paper is needed.

**Alternatives.** None: a mathematical statement.

**Standard practice.** A derivation that can be repeated; it can.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. S8–S11, Fig. 2c
- **Summary:** Eq. S11 and its exponential error were reproduced algebraically and on explicit graphs for five sizes.

### B-04: Why the error is exponential in Fig. 2a

**Check.** The paper's explanation is that for this pair of nodes the pseudoinverse term at k = 0 equals the continuation of the k ≠ 0 expression, so the finite sum has no missing or extra term. Recomputed: with Eq. S10, p†Y⁺p at k = 0 is (1, −1)·(3R0/4)[[1, −1], [−1, 1]]·(1, −1)ᵀ = 3R0, and 3R0/(2 − cos k) at k = 0 is also 3R0. The sum is then a uniform sampling of a function analytic and periodic in k, whose error is exponential in L. The explanation is correct for this configuration.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The k = 0 pseudoinverse term equals the continued k ≠ 0 value (both 3R0), which is what makes the error exponential.

### B-05: Power-law error for the single ring of Fig. 2b

**Claim (verbatim).** "Therefore, the asymptotic form of the error is E_L ∼ −R0/L." (p. 5)

**Internal evidence.** Eq. S12. Recomputed: Y(k) = (1/3R0)[3 − 2cos k − cos 2k] = (2/3R0)(1 − cos k)(2 + cos k) and |p|² = 2(1 − cos k) give 3R0/(2 + cos k) for k ≠ 0 and 0 at k = 0, so the sum is short by one term, −R0/L. Explicit graphs (nearest-neighbour links 3R0, next-nearest 6R0) with L = 5, 6, 7, 8, 12, 19 reproduce Eq. S12 to machine precision; the relative error at L = 19 is 3.04×10⁻², as the Fig. 2b curve of Fig. 2c shows. The assignment "R_a = 6R0, R_b = 3R0" in the Fig. 2 caption agrees with Y(k) in the supplementary material and with the Fig. 3 caption (P-15, P-16 comply).

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** As B-03.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. S12, Fig. 2c
- **Summary:** Eq. S12 and its −R0/L term were reproduced algebraically and on explicit graphs for six sizes.

### B-06: Same-ring measurement on Fig. 2a gives a power law

**Check.** Eq. S13 recomputed: (Y⁻¹)₁₁|p|² = 3R0(3 − 2cos k)/(4 − 2cos k), which is 3R0/2 as k → 0 while the true k = 0 term is zero, giving the −3R0/(2L) term. Explicit graphs with L = 3, 4, 5, 8, 12 give 1.6, 1.75, 1.831579, 1.946429, 2.008974 R0, equal to the closed form. The limit is (3 − √3/2)R0.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Eq. S13 reproduced algebraically and on explicit graphs for five sizes.

### B-07: Power-law decay is generally expected

**Claim (verbatim).** "Power-law decay is generally expected in general networks, particularly under periodic boundary conditions where … multiplied by an additional constant factor serves as the primary decay component" (p. 5–6; the elided symbol is 1/L^d)

**Internal evidence.** Two one-dimensional examples (B-05, B-06) and an argument: when p†Y⁻¹p tends to a finite non-zero value as k → 0 while the true k = 0 term is zero, the finite sum is short by that value divided by the number of cells, L^d. The argument is correct where that limit exists. For d ≥ 2 no example is worked: the paper's only two-dimensional case, Eq. S6, has an integrand whose limit at k → 0 depends on direction, and its finite-size error is not computed. The supplementary text calls the general statement a conjecture: "We conjecture that the latter may be a universal phenomenon" (p. 13). The analysis is also tied to periodic boundary conditions, adopted "for convenience" (p. 12), whereas the device is an open ladder treated separately by Eq. S14.

**Literature.** None opened on finite-size corrections in d ≥ 2.

**Alternatives.** Not applicable.

**Standard practice.** A general statement needs a derivation or a range of cases; here it has two cases in one dimension.

**Strongest reading.** In one-dimensional periodic networks whose integrand has a finite non-zero limit at k = 0, the leading error is that limit divided by L. The extension to "general networks" and to 1/L^d is argued, and labelled a conjecture in the supplementary material.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. S12, S13; paper: SM p. 13 ("We conjecture")
- **Would settle it:** a worked finite-size calculation for a two-dimensional case, such as the torus version of Eq. S6.
- **Summary:** Shown for two one-dimensional rings; the general 1/L^d statement is an argument that the supplementary text itself calls a conjecture.

### B-08: A planar network whose normalised resistance converges to √3

**Claim (verbatim).** "we identify a planar network whose normalized resistance converges to the irrational value √3" (Abstract; Fig. 3a; Eq. S14)

**Internal evidence.** Fig. 3a maps the ladder onto the continued fraction √3 = [1; 1, 2, 1, 2, …]: one lead segment (1), each rung (1), each pair of rail segments (2), all elements equal to R0. Recomputed: the semi-infinite part obeys Z = 2 + Z/(1 + Z), so Z = 1 + √3, and the input resistance is 1 + Z/(1 + Z) = √3 in units of R0. Truncating after L cells gives the convergents 2, 7/4, 26/15, 97/56, 362/209, 1351/780 for L = 0…5, each equal to Eq. S14 to machine precision; an explicit 11-node, 14-element graph for L = 4 gives 1.7320574 = 362/209. The network is planar (a ladder). "Converges" is exact: the sequence of finite, rational values tends to √3 (P-15 complies).

**Literature.** Continued-fraction ladders are an elementary construction; [C-001] approximates real resistance ratios with quantum Hall elements by Stern–Brocot rationals, which include the continued-fraction convergents. Neither affects the mathematics.

**Alternatives.** None.

**Standard practice.** A reproducible derivation: present.

**Strongest reading.** The claim as written. Each finite member of the sequence has a rational resistance; only the limit is √3. The paper says so itself (p. 9).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a, Eq. S14, Table S1
- **Summary:** The ladder is the continued fraction of √3; its convergents and Eq. S14 were reproduced exactly.

### B-09: The L = 4 network differs from the limit by about 4 × 10⁻⁶

**Claim (verbatim).** "The calculated resistance of this finite network differs from the infinite-network limit by only approximately 4 × 10−6 in relative terms" (p. 6–7; Table S1)

**Internal evidence.** Recomputed: the L = 4 ladder is exactly 362/209 = 1.7320574 R0; (362/209 − √3)/√3 = 3.82×10⁻⁶. All five entries of Table S1 are reproduced: 1.04×10⁻², 7.40×10⁻⁴, 5.31×10⁻⁵, 3.82×10⁻⁶, 2.74×10⁻⁷. The device drawn in the Fig. 4b inset has five rungs, eight rail segments and one lead segment, which is the L = 4 network of Eq. S14 (P-15, P-24 comply as to the number). The paper gives the relative error but never states the value itself, 362/209, a rational number (P-24: the rational value is not stated).

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** Present.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. S14, Table S1, Fig. 4b inset
- **Summary:** Recomputed exactly: the L = 4 ladder is 362/209 R0, 3.8×10⁻⁶ above √3; Table S1 is reproduced in full.

### B-10: The square root of any rational number can be obtained

**Check.** Eq. S15 recomputed: with ring conductance a/R0 and radial conductance b/R0 the antisymmetric mode gives R0/(a + b − a cos k), whose integral is R0/√(b(b + 2a)); explicit graphs with (a, b) = (1/4, 1/2) and (1/3, 1/3) reproduce the finite-L closed form (1.416667 and 1.414216 for L = 4 and 8; 1.75 and 1.732143). For any positive rational q, choosing a rational b with b² < 1/q and a = (1/(qb) − b)/2 gives R∞ = √q·R0, so the statement holds as mathematics. Building arbitrary rational a and b from quantum Hall elements would need series and parallel composites, which the paper does not discuss.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Eq. S15 reproduced; rational a and b exist for the square root of every positive rational.

### B-11: A rational limit can be reached exactly at finite size

**Check.** Asserted without an example. It is an elementary fact: a finite network of rational resistors has a rational two-point resistance, and any positive rational multiple of the element value can be built from finitely many equal elements, which is the design problem that [C-001] solves for quantum Hall arrays ("ρ = R/RH = p/q (a rational number)").

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Elementary: any rational multiple of the element resistance is realised exactly by a finite network.

## Group B summary

- Verdicts: 10 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-08 and B-09 (C-07, E-01, E-02)
- Registry changes made in this phase: none
