# Group A: Model framework

### A-01: Eq. (2) and three spectra

**Claim (verbatim).** "the S11 parameters can be expressed as follows" (Sec. 2.1, Eqs. (1)-(2))

**Check.** Setting the numerator or denominator of Eq. (2) to zero gives det(H(s) - w) = 0 with s = -1 or +1; s = 0 is the uncoupled-port matrix. The algebra is consistent; the S1 derivation and the sign convention for w + i kappa were not needed for this check.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (1)-(2)
- **Summary:** Zeros and poles of Eq. (2) are the eigenvalues of H(-1) and H(+1).

### A-02: EP thresholds

**Claim (verbatim).** "External probing channel shifts the EP conditions of the reflection-zero and scattering-pole spectra away from that of the intrinsic eigenmodes" (Sec. 2.1, Fig. 1)

**Check.** From Eq. (1) at wm = wp the eigenvalues coalesce when g = |kp + s*gamma/2 - km|/2, so a non-zero gamma moves the s = -1 and +1 thresholds and leaves s = 0 at |km - kp|/2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (1); Fig. 1
- **Summary:** Follows from Eq. (1): thresholds are |kp + s gamma/2 - km|/2.

## Group A summary

- Verdicts: 2 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
