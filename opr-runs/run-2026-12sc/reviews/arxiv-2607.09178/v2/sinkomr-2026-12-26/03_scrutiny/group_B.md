# Group B: Small-signal theory

### B-01: common feedback denominator

**Check.** Linearising x = x0 + E(x, Pg, Qi^-1) gives Eq. 14; Eqs. 15 and 16 were rederived and match Swenson et al. [C-001]. That source limits them to variations well below the adiabatic cutoff ωr/2Qr, which the paper also states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 13-16; C-001
- **Summary:** Correct linearisation, same as the cited work.

### B-02: where responsivity peaks

**Check.** The denominator of Eq. 18 depends on x through Eq. 15 and vanishes only for x < 0; Fig. 4 shows the peaks at negative detuning.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from Eqs. 15 and 18.

### B-03: zero detuning, large β

**Check.** At x = 0, Qr E = 0.77 at a = a_c, so Eq. 19 gives 1 - 2 × 0.77/20 = 0.92 for β = 20: close to unity, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed from Eq. 19.

### B-04: smaller β said to enhance

**Claim (verbatim).** "Resonators with a larger dissipative response (smaller β), however, will receive enhanced responsivity at this point." (Sec. II D)

**Internal evidence.** Eq. 19 reads Rx/Rx,0 at x = 0 = (1 - 2 Qr E/β)/(1 - E), with E the fractional stored-energy shift, of order 1/Qr, so 1 - E ≈ 1. With x0 = (ωg - ω0)/ω0, added quasiparticles lower ω0 (δx0 > 0) and raise loss (δQi^-1 > 0), so β = δx0/δQi^-1 > 0. A smaller β then makes the ratio smaller than 1: suppression. Example: Qr E = 0.5 gives 0.95 at β = 20 and 0.50 at β = 2. |ratio| exceeds 1 only if β < Qr E, with the sign reversed, which the sentence does not describe.

**Literature.** Swenson et al. measure δx0/δQi^-1 ≈ 10, positive, and describe the added dissipation as lowering the resonator current and pushing the resonance back up, against the reactive shift [C-001].

**Alternatives.** A negative-β convention is excluded by the paper's definitions of x0 and β.

**Standard practice.** A sign check against a limit (P-16).

**Strongest reading.** The x = 0 ratio departs from unity as β falls, and more at higher power; the departure is downward.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 19 with the definitions of x0 and β; C-001
- **Would settle it:** Replace "enhanced" with "reduced", or show the sign convention under which β is negative.
- **Summary:** The paper's own Eq. 19 gives suppression, not enhancement, for smaller positive β.

### B-05: eigenmodes at the critical point

**Check.** Rederived the Jacobian and eigenvalues: λ = 0 and -ω0/Qr at the critical point, slow eigenvector along (√3, K/|K|), tangent to the resonance circle. The statement holds to linear order, as the text says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. B16-B28
- **Summary:** Rederived.

### B-06: Appendix B derivation

**Claim (verbatim).** "A full derivation from the current-dependent inductance is given in Appendix B." (Sec. II E)

**Internal evidence.** The derivation reaches the standard results (B10, B15, B22), which check out. One step does not follow as printed: substituting B7, I = √(2ω0/(Zr Z0 κc)) (Vg - Vout), into B4, whose drive term is (V/2)√(κc ω0/(2 Z0 Zr)), gives a last term -(κc/4) Vout, not the -(κc/2) Vout of B9. With κc/4 the total loss rate κ = κi + κc would not appear. One of the normalisations in B4 or B7 is off by a factor of 2.

**Literature.** The end result is the standard side-coupled Kerr resonator [C-004, C-005].

**Alternatives.** A different voltage-wave convention, not stated.

**Standard practice.** Consistent normalisation between equations (P-16).

**Strongest reading.** The final dynamical equation is right; the printed chain has a normalisation slip.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. B4, B7, B9
- **Would settle it:** Corrected prefactor in B4 or B7.
- **Summary:** Results are right; B9 does not follow from B4 and B7 by a factor of 2.

### B-07: gain and slowing share one cause

**Check.** Both come from the determinant of the linearised system, which vanishes at the fold: the static gain is 1/(1 - L) with L the loop gain, and the slow eigenvalue is proportional to (1 - L). The same trade-off appears as the gain-bandwidth relation of Kerr amplifiers [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 14, 21; C-005
- **Summary:** Standard critical slowing.

## Group B summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03, B-07
- Registry changes made in this phase: none
