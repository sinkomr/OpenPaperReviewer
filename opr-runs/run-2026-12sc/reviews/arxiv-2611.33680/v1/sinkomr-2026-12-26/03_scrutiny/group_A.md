# Group A: Cavity measurement relations

### A-01: Dependence of couplings in a two-port system

**Claim (verbatim).** "when both ports are present, i.e., in a two-port system, the coupling coefficients used to estimate 𝑄0 from Equation (1) are no longer independent" (Sec. 2, p. 2)

**Internal evidence.** Eq. 1 follows from 1/QL = 1/Q0 + 1/Qin + 1/Qout and Eq. 2 with no independence assumption. The β obtained from reflection at one port with the other port loaded, β*, does depend on the other port: β*_in = β_in/(1+β_out).

**Literature.** Frolov [C-006] and Ko [C-007] give the relations between port reflections and the true couplings; Ko words the point the way the paper does [C-007].

**Alternatives.** Not applicable (algebraic statement).

**Standard practice.** State which quantity is measured (β*) and which enters Eq. 1 (β).

**Strongest reading.** Single-port reflection formulas applied to a two-port cavity give β*, which must be converted before use in Eq. 1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2, p. 2
- **Would settle it:** Reword to say that the measured β*, not β, depend on the other port.
- **Summary:** What becomes interdependent is the reflection-inferred β*, not the true β_i = P_i/P0 entering Eq. 1.

### A-02: Two-port conversion formulas

**Check.** Re-derivation: a(1+y) = x and b(1+x) = y give y(1−ab) = b(1+a), so x = a(1+b)/(1−ab), which is Eq. 3. Frolov's Eq. 14 reduces to the same for matched test ports [C-006]; Ko's Eqs. 4.1 are identical [C-007].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 3; C-006; C-007
- **Summary:** Re-derived: with a = β_in/(1+β_out) and b = β_out/(1+β_in), solving gives a(1+b)/(1−ab).

### A-03: Validity condition of Eq. 3

**Check.** With β*_in = x/(1+y) and β*_out = y/(1+x), the product is xy/((1+x)(1+y)) < 1 for any x, y ≥ 0, so the condition is never restrictive for physical values. It can be violated only by measurement error or by choosing the wrong branch in Eq. 7.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 3; C-007
- **Summary:** The condition holds; in fact it holds for any non-negative physical couplings.

### A-04: Gradient from port power and port Q

**Check.** P0Q0 = ω0U = PiQi by the definition of each Q, so Eq. 4 follows. Whether Rsh is the accelerator or circuit definition is not stated; the factor is √2 in Eacc if confused. This is a note, not a finding against the identity.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from Q_k = ω0U/P_k; the Rsh convention is not stated.

### A-05: Gradient is taken from transmitted power

**Check.** Powers describes computing gradient from the transmitted (field probe) power once the probe Q has been calibrated by a decay measurement, and Ozelis the same [C-001, C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001; C-002
- **Summary:** Matches established vertical-test practice.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
