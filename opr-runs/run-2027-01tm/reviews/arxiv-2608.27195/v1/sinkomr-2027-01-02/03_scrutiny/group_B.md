# Group B: Model and analytic results

### B-01: Node-separation formula

**Claim (verbatim).** "If the two nodes are separated in momentum space by a distance Q, it has been shown that the zero-frequency limit of the real part of the Hall conductivity is given by e2 |Q|/(πh).3" (Introduction, p. 1)

**Internal evidence.** The paper's own model integrates to e²Q/(2πh) per node pair per non-degenerate band (numerical check at µ → 0: 738.8 Ω−1cm−1 for three pairs at Q = 0.4 Å−1, against 739.9 analytic).

**Literature.** Burkov and Balents place the nodes where kz = π/d ± k0 and obtain σxy = e²k0/(πh) [C-001]; the separation is 2k0.

**Alternatives.** If Q meant the distance of each node from the zone centre, the formula would hold, but the sentence says the distance between the nodes, and Sec. II quotes 0.4 Å−1 as that distance.

**Standard practice.** P-10. Calculation: σ = (e²/h)(Q/2π) with Q = 4×10⁹ m−1 and e²/h = 3.874×10⁻⁵ S gives 2.47×10⁴ S/m = 247 Ω−1cm−1 per pair, 740 for three.

**Strongest reading.** The zero-frequency Hall conductivity of one non-degenerate pair separated by Q is e²Q/(2πh). The paper's calculations do not use the introductory formula: σxy is integrated from Eq. 5 (Sec. III B, p. 4; Appendix A), so correcting the sentence changes no result. The factor of two in the plotted values is judged under C-03 and D-01.
- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; paper: Eq. 1
- **Would settle it:** Correct the formula to e²Q/(2πh) and recheck the model's degeneracy factor against it.
- **Summary:** Ref. 3 has nodes at ±k0 and σxy = e²k0/(πh), so for separation Q the value is e²Q/(2πh), half of what is written.

### B-02: Node separation of the chosen parameters

**Check.** Recomputed: nodes at kz = ±sqrt(0.12/3)/a = ±0.2 Å−1, separation 0.4 Å−1.
- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 1
- **Summary:** 2·sqrt(b/t2)/a = 0.4 Å−1.

### B-03: Hall response is interband

**Check.** The intraband product is proportional to sin φ cos φ and vanishes on azimuthal integration, as Eq. A14 states.
- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. A14
- **Summary:** The intraband term averages to zero over the azimuth.

### B-04: Interband part of σxx

**Check.** Recomputed with Γinter = 10 meV at 5 K: the interband part is 2.6% of Re σxx at 0.25 THz and 7.6% at 2.5 THz. Small, though not zero.
- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. A12, A13
- **Summary:** Interband terms add 3 to 8% at 0.25 to 2.5 THz.

### B-05: Azimuthal integrals

**Claim (verbatim).** "Using these dipole matrix elements, the polar angle integral can be computed and we get" (Appendix A, Eq. A18, p. 6)

**Internal evidence.** Eqs. A11 and A12 agree with direct diagonalization of Eq. 1 to machine precision (three k points, e = ħ = 1). The direct integral for Eq. A18 is −π times the printed expression.

**Literature.** No outside source needed.

**Alternatives.** A different phase convention can flip the sign but not supply π.

**Standard practice.** P-6. The figures are consistent with the correct factor, so this is a misprint.

**Strongest reading.** The k dependence of Eq. A18 is right; the prefactor is incomplete.
- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Eq. A18
- **Would settle it:** Restore the factor π e²/ħ² (and check the sign convention) in Eq. A18.
- **Summary:** Eqs. A11 and A12 check numerically; A18 as printed lacks a factor −πe²/ħ².

### B-06: µ(T) formula

**Check.** Recomputed: Eq. A19 equals the real root of µ³ + π²(kBT)²µ = µ0³ (41.58 meV at 50 K and 37.36 meV at 100 K for µ0 = 43 meV), and both limits A20 and A21 follow.
- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. A19
- **Summary:** Eq. A19 is the real root of µ³ + π²T²µ = µ0³.

### B-07: Use of the linear-node µ(T)

**Check.** Recomputed by conserving carrier number with the bands of Eq. 1: µ = 40.8 meV at 50 K and 36.8 meV at 100 K, against 41.6 and 37.4 meV from Eq. A19.
- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 1
- **Summary:** Carrier conservation with the model's own bands gives µ(T) within 1 meV of Eq. A19.

### B-08: Node energy from ab initio work

**Check.** Ref. 14 states that the Weyl nodes are "only 60 meV above the charge neutrality point" [C-003].
- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-003
- **Summary:** Ref. 14 gives 60 meV.

### B-09: Separation from earlier work

**Check.** Ref. 21 states a splitting distance of about 0.3 Å−1 between the nodes of a pair [C-004]. Its notice corrects an affiliation only.
- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-004
- **Summary:** Ref. 21 gives about 0.3 Å−1.

## Group B summary

- Verdicts: 7 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
