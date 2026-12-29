# Phase 3: Group B, Circuit and noise model

### B-01: Three-loop model and noise spectrum

**Check.** Solving Eq. (30) reproduces Eqs. (34)-(36), and referring thermal, voltage and current noise to strain reproduces Eqs. (41)-(44) (checked algebraically and numerically). The drive itself is judged in A-02.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Circuit algebra and noise referral are correct.

### B-02: Detector thermal floor independent of turns

**Check.** Substituting Ld = µ0 N^2 A/ℓ into Eq. (41) gives 4µ0 kB T ω0/(Q ω^2 F^2 B^2 V), as in Eq. (54). The paper states the idealization.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed; N cancels in the ideal lumped model.

### B-03: Balanced noise impedance

**Claim (verbatim).** "At the target frequency, the value that balances the backaction and additive-noise contributions is" (Sec. III, Eq. (49))

**Internal evidence.** Eqs. (49)-(50) set Zn, defined in Eq. (48) as the real sqrt(Svv/Sii), equal to D3/A2, which is complex.

**Literature.** Not needed: an algebraic point.

**Alternatives.** Notation only: the reproduced 5 kHz value Zn = 0.53 Ω follows from |D3/A2|.

**Standard practice.** P-15.

**Strongest reading.** Balance occurs at Zn = |D3/A2|.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. (48)-(50)
- **Would settle it:** Write the modulus.
- **Summary:** Modulus signs are missing; the numbers use them.

### B-04: AURIGA three-mode benchmark

**Check.** The abstract and text of the cited paper report strain noise better than 10^-20 Hz^-1/2 over 110 Hz [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-005
- **Summary:** Matches the source.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
