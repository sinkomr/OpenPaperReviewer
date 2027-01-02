# Group C

### C-01: ellipsoidal hole pocket

**Claim (verbatim).** "The angular‑dependent SdH oscillation frequencies (Fig. 3g) aligns well with the three‑dimensional anisotropic Fermi surface model" (p. 7, Fig. 3g)

**Internal evidence.** Fig. 3g shows points at 15° steps in two planes lying on the ellipsoid curves; the end values anchor the curves. Fig. 3b, e show few periods at 75–90°. No error bars are visible (P-3).

**Literature.** Galeski et al. fit the same form to electron-doped HfTe5 [C-006].

**Alternatives.** A 2D (1/cos θ) law differs from this ellipsoid by only about 5% (a side) and 12% (c side) at 75°, so the discrimination comes mostly from 90°.

**Standard practice.** Errors on F at 75–90° would be usual; optional for this claim.

**Strongest reading.** The frequencies follow an ellipsoid with F_a : F_b : F_c ≈ 11 : 1 : 7 in A1.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3g
- **Summary:** Angle dependence follows the ellipsoid; fan diagrams are in the SI.

### C-02: band masses

**Check.** m_a = m_b* m_c*/m_a* = 0.0099, m_b = 0.77, m_c = 0.023 m0, as stated (P-9). It assumes a parabolic ellipsoid, and the a- and c-field LK data are in Fig. S7, not supplied; no uncertainties.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Algebra reproduces the stated values.

### C-03: quasi-2D then 3D

**Claim (verbatim).** "at small angles, the log‑periodic QOs follows a quasi-2D behavior, scaling with the perpendicular field component (Fig. 3i). At larger angles, the 2D approximation breaks down, revealing a 3D character" (p. 8)

**Internal evidence.** Fig. 3i: extrema of 0–45° traces align in B cos θ1. Beyond 45° λ changes (Fig. 3h: 3.2 at 60°, 2.2 and 1.43 at 75° and 90°).

**Literature.** No cited test.

**Alternatives.** The paper's own ellipsoid predicts F(45°)/F(0°) = 1.41 = 1/cos 45°, so B cos θ scaling is expected from a 3D pocket and does not show 2D character. λ at 60° is above the 0° value, then falls.

**Standard practice.** Comparison with scaling by the ellipsoidal F(θ) at all angles would decide (P-7).

**Strongest reading.** Extrema up to 45° scale with B cos θ, as the elongated 3D pocket also would.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3g–i
- **Would settle it:** Replot all angles against B·F(0)/F(θ).
- **Summary:** Scaling is observed, but it does not distinguish 2D from the 3D ellipsoid.

### C-04: λ falls for in-plane fields

**Claim (verbatim).** "Aligning the magnetic field with the a‑ or c‑axes results in a reduction of λ" (p. 8, Fig. 3h)

**Internal evidence.** Fig. 3h: λ ≈ 2.97 at 0°, 1.43 (a) and 2.1 (c) at 90°. Fig. 3f at 90° shows maxima near 12 and 50 T, about two cycles. Fig. 3c at 90° (B∥a), magnified eight times, is irregular structure over 14–56 T with no periodicity evident by eye, yet carries λ = 1.43 with a very small error bar. The text cites Fig. 3i for this; Fig. 3h is meant.

**Literature.** None cited for the observation.

**Alternatives.** At B∥a the structure may be noise or background residue; a λ near 1.4 can be fitted to closely spaced wiggles. Small misalignment also matters.

**Standard practice.** Index plots are said to be in Figs. S8–S10, not supplied; how the error bars arise is not stated (P-3, P-11).

**Strongest reading.** λ is lower for B∥c than for B∥b in A1, from about two cycles; for B∥a the value is not established by what is shown.

**Authors' reply considered (Phase 7).** Index plots are said to be in Figs. S8–S10, and λ at 75° toward a (2.2) is already below the 0° value. This supports a reduction on tilting toward a, not the value at B∥a itself, so the claim as written for the a-axis still needs evidence shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, f, h
- **Would settle it:** Show index plots with errors for B∥a with a longer, quieter trace or repeat on a second sample.
- **Summary:** The c-axis reduction is visible; the a-axis value rests on a trace with no clear periodicity.

### C-05: scale-factor formula

**Claim (verbatim).** "The scale factor λ follows the relation λ = e^(π/s0) , where s0 = √((Z*α*)² − 1)" (p. 8)

**Internal evidence.** The paper defines λ = B_{i+1}/B_i (p. 5). Its Fig. 4c writes R_i = R_{i+1} λ^(1/2), while Fig. 1a writes R_i/R_{i+1} = e^(π/s0) and the Discussion (p. 10) R_i/R_{i+1} = λ. Fig. 1a with Fig. 4c implies λ = e^(2π/s0).

**Literature.** The cited flake paper states B_{n+1}/B_n = e^(2π/s0) = λ, with R_{n+1}/R_n = sqrt(λ) = e^(π/s0) [C-002]. Ref. 11 writes e^(π/s0) for the radius ratio, and its fit function has period 2π/s0 in ln B (s0 ≈ 5.4 against a measured field ratio of 3.16) [C-001].

**Alternatives.** A definition of λ as a radius ratio would give e^(π/s0), but the measured λ is a field ratio.

**Standard practice.** P-13.

**Strongest reading.** The radius ratio is e^(π/s0); the measured field ratio is e^(2π/s0).

**Authors' reply considered (Phase 7).** The equation is the radius ratio of refs. 11 and 24, and Figs. 1a and 4c are mutually consistent. But the sentence is about λ, which p. 5 defines as a field ratio. The paper quotes no s0 or Z*α*, and the p. 9 step (ln λ ∝ 1/Z*) is unchanged by a constant factor, so correcting the formula leaves every conclusion as it is.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5, p. 8, Figs. 1a, 4c; C-001; C-002
- **Would settle it:** Correct the formula and check any value of s0 or Z*α* derived from it.
- **Summary:** The field scale factor is e^(2π/s0); the stated e^(π/s0) is the radius ratio.

### C-06: velocity anisotropy explains λ

**Claim (verbatim).** "The reduced vF leads to a larger effective fine-structure constant, thereby providing a plausible explanation for the reduction in the scale factor λ" (p. 8)

**Internal evidence.** vF = ħkF/m* with the paper's values gives about 4.2×10^5 m/s (B∥b), 1.6×10^5 (B∥a), 1.9×10^5 (B∥c): ratios 2.7 and 2.2. With λ = e^(2π/s0), Z*α* = 5.9, 17.6, 8.5, ratios 3.0 and 1.45. Direction agrees; sizes only roughly.

**Literature.** Ref. 48 measured ARPES on the a–c face of ZrTe5 (v_a ≈ 6.4, v_c ≈ 4.5 eVÅ) [C-009]; in the text read, no b-axis velocity is quoted to compare with.

**Alternatives.** Anisotropic Coulomb screening or the unreliability of λ at B∥a (C-04) would also change the comparison; no model of an anisotropic quasi-bound state is given.

**Standard practice.** A calculation of the anisotropic problem would be needed to move beyond plausibility.

**Strongest reading.** Smaller in-plane-field cyclotron velocities are qualitatively compatible with smaller λ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7–8; C-009
- **Would settle it:** Solve the anisotropic Dirac–Coulomb problem with these velocities.
- **Summary:** A heuristic with the right direction; the paper words it as plausible.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04
- Registry changes made in this phase: none
