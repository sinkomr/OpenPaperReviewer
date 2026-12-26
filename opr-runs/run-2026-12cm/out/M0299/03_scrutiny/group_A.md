# Phase 3: Group A, Foundations and calibration

### A-01: Mean-field functional and critical coupling

**Check.** Recomputed from g11 n1²/2 + g22 n2²/2 + g12 n1 n2 with n1,2 = n(1±Z)/2: the Z² term is n²κZ²/4, the linear term is absorbed in δeff, and dε/dZ = 0 at δeff = 0 gives sqrt(1−Z²) = ℏΩ/(|κ|n) for κ<0, so Ωc = |κ|n/ℏ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (1)
- **Summary:** The functional and critical point follow from the standard two-component mean field.

### A-02: Scattering lengths and immiscibility

**Check.** [26] gives the same three values from coupled-channel calculations [C-003]. a12² > a11 a22 (4134 > 3504 in a0²), so the pair is immiscible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-003; paper: p.1
- **Summary:** Values match the system reference and satisfy the immiscibility condition.

### A-03: Calibrated critical coupling

**Check.** The method (oscillating to self-trapped transition at Ωc/2) is consistent with energy conservation for a fully polarized start at δeff=0, and self-trapping is described in the cited work [C-010]. The calibration data are not shown. Cross-check: |κ| and Δ are both 4.9 a0 in magnitude, so nΔ/h equals Ωc/2π = 750 Hz; a 10 % atom-number change then shifts δeff by up to about 75 Hz (0.1 Ωc).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.7; C-010
- **Summary:** Standard calibration with a stated uncertainty; raw data not shown.

### A-04: Regimes during a slow ramp

**Check.** Recomputed for τq=8 ms, Ωc/2π=750 Hz with the paper's definitions (frozen where Egap² < h|dEgap/dt|, Egap from the mean-field gap): the frozen window runs from about −1.6 to +1.2 ms around tc, close to the shading in Fig. 3(b,d). Using ℏ in place of h would shrink it about 3.4 times, so the boundary is a convention.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(d), Fig. 3(b,d)
- **Summary:** Adiabatic-frozen-adiabatic sequence follows from the gap.

### A-05: Instability modes trigger domains in fast ramps

**Check.** At Z=0 the spin branch is unstable for wave numbers with ℏ²k²/2m < ℏ(Ωc−Ω), and Im ω is largest at k=0 for Ω ≥ Ωc/2; for Ω < Ωc/2 the maximum moves to ℏ²k*²/2m = ℏ(Ωc/2−Ω), which reaches kξs = 0.71 only at Ω=0. Fig. 1(c) peaks at kξs≈0.7, so it corresponds to Ω=0, although its caption gives no Ω and panel (b) is at 0.5 Ωc. The physics of the claim holds; the caption needs the value of Ω.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c), p.2
- **Summary:** Linear instability of the Z=0 state is established; Fig. 1(c) omits the coupling it is drawn for.

## Group A summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-03, A-05
- Registry changes made in this phase: none
