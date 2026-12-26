# Phase 3: Group C, Penetration-depth measurement

### C-01: shielding onset

**Check.** M′ falls from about 800 nH at 3.05 K, with M″ peaking near 2.95 K. Small steps near 2.2 and 2.7 K suggest inhomogeneity; they do not affect this claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(a)
- **Summary:** Seen in Fig. 3(a).

### C-02: penetration depth

**Claim (verbatim).** "the large low-temperature penetration depth, λ0 ≈ 8.8 μm" (Abstract; p. 5; Fig. 3(b))

**Internal evidence.** λ = 8.8 µm at 0.3 K gives n_s = m_e/(µ0 e² λ²) = 9.11×10⁻³¹ / (1.257×10⁻⁶ × 2.567×10⁻³⁸ × 7.74×10⁻¹¹) m⁻³ = 3.65×10²³ m⁻³, matching Fig. 3(c). No uncertainty, raw calibration or background is shown.

**Literature.** The inversion follows a published numerical method with background subtraction and normalization [C-010].

**Alternatives.** Stray coupling or edge leakage would add to M′ and change λ; the paper does not show the subtraction for this run. Amplitude dependence is not shown.

**Standard practice.** Background, drive-amplitude test and uncertainty (P-8, P-9). These are caveats; a factor-of-several error is not indicated.

**Strongest reading.** λ(0.3 K) of about 9 µm.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a,b); C-010
- **Summary:** Standard technique; value consistent with the plotted n_s, though without an error bar.

### C-03: agreement with microwave work

**Claim (verbatim).** "Such uncharacteristic large value of λ for a conventional superconductor, has earlier been reported for BDD films from microwave measurements" (p. 5)

**Internal evidence.** Cited only.

**Literature.** Oripov et al. (preprint) report λ(0) from 2.19 to 4.03 µm for BDD films with T_c 1.5 to 6.7 K, and temperature dependence consistent with a fully gapped s-wave superconductor [C-008].

**Alternatives.** Not applicable.

**Standard practice.** Numbers should be compared.

**Strongest reading.** Micrometre-scale λ has been reported in granular BDD.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-008
- **Would settle it:** Quote the cited values (2 to 4 µm).
- **Summary:** The cited values are large but less than half of 8.8 µm.

### C-04: effective mass does not matter

**Check.** n_s/m* = 1/(µ0 e² λ²), so ρ_s depends on λ only, and the fit of n_s/n_s^0 is independent of m*. The absolute n_s values scale with the assumed m*.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: eqs. (1)-(3)
- **Summary:** J_s from λ and the relative slope do not depend on m*.

### C-05: linear n_s(T)

**Claim (verbatim).** "below Tc, the superfluid density (ns) varies linearly over a wide temperature range" (Abstract; Fig. 3(c))

**Internal evidence.** Digitized from Fig. 3(c): a straight line from 1.2 to 2.9 K gives slope −1.61×10²³ m⁻³/K, intercept 4.8×10²³ m⁻³, rms 0.05×10²³ (under 2 % of the range). The local slope varies between about 1.2 and 2.1×10²³ m⁻³/K, with a shoulder above 2.4 K, so linearity is approximate.

**Literature.** Linear λ⁻²(T) was also reported in disordered NbN [C-002].

**Alternatives.** Inhomogeneity (a spread of junction T_c or I_c) can give a quasi-linear sum; this bears on the interpretation (D-01), not the observation.

**Standard practice.** Fit window and residuals are not reported (P-4).

**Strongest reading.** Approximately linear over 1.2 to 2.8 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c)
- **Summary:** n_s is approximately linear from about 1.2 to 2.8 K.

### C-06: quadratic low-temperature form

**Check.** Refit of digitized points: n = 3.74×10²³ m⁻³, B ≈ 0.13 to 0.15 K⁻², rms 0.02×10²³. n_s changes by only about 14 % over this range and data stop near 0.33 K, so other low-order forms are not distinguished; the claim is only that this form fits.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(c) inset
- **Summary:** The T² form fits 0.33 to 1.1 K.

### C-07: other batches differ

**Check.** Samples 2 and 3 have smooth, concave n_s(T) with low-temperature values near 19 and 15×10²³ m⁻³ and no long linear section.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S2
- **Summary:** Fig. S2(b) shows it.

## Group C summary

- Verdicts: 6 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-05, C-06
- Registry changes made in this phase: none
