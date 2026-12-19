# Group E: Comparison with the polycrystal and anisotropy

Readings from Fig. 2(b) (±0.1 µΩm on the single crystals, ±0.2 on the polycrystal): at 312, 328, 375, 426, 473 K, RbCd4As3 single crystal 2.8, 3.0, 3.45, 4.0, 4.6 µΩm; polycrystal 6.6, 7.0, 8.05, 9.0, 9.8 µΩm.

### E-01: single crystal has the smaller resistivity

**Check.** Fig. 2(b): the single crystal is lower at every temperature, by a factor 2.1–2.4 (ρp/ρa at 312–473 K: 2.4, 2.3, 2.3, 2.2, 2.1). The polycrystal comes from ref. 7 (hot-pressed Rb(Cd,Zn)As; composition of the plotted sample not stated here) [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The single-crystal curve lies 2.1–2.4 times below the polycrystal curve.

### E-02: ρp = 3/2 ρab from blocked c-axis conduction

**Claim (verbatim).** "The electrical resistivity in the polycrystalline sample (ρ p ) should be approximately 3/2 of resistivity along ab-plane in single crystal (ρab ); that is, ρ p = 3/2ρab because the high resistivity along the c-axis restricts the cross-sectional area of electrical conduction in polycrystalline RbCd4 As3 to 2/3." (p. 2)

**Internal evidence.** An argument in words. My derivation (a calculation, no source): for a randomly oriented polycrystal of a uniaxial conductor, the Voigt (uniform-field) average is σ̄ = (2σab + σc)/3, an upper bound on the polycrystal's conductivity, so ρp ≥ 3ρab/(2 + σc/σab). For σc = 0 the bound is ρp ≥ 1.5 ρab; for σc/σab = 1/5–1/7 (effective-mass ratio 5–7 at equal scattering time, from ref. 7) it is 1.36–1.40. A Bruggeman effective-medium estimate for spherical grains gives ρp/ρab = 2.0 for σc = 0 and 1.53–1.62 for σc/σab = 1/5–1/7. So 3/2 is the lower bound for σc = 0, and expected values lie between about 1.4 and 2.

**Literature.** The averaging is a standard bound; no source was opened [unverified judgement, P-25].

**Alternatives.** Grain boundaries, porosity of a hot-pressed pellet and a different carrier density all raise ρp above the anisotropy estimate.

**Standard practice.** A bound is stated as a bound, with the assumptions.

**Strongest reading.** ρp ≥ 1.5 ρab if conduction along c is negligible; ρp = 3/2 ρab is the lower limit, not a prediction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2, argument; calculation in this file
- **Would settle it:** a measured ρc on a thick crystal, or the polycrystal's density and a grain-orientation estimate.
- **Summary:** 3/2 is the lower bound for blocked c-axis conduction, not an expected equality.

### E-03: ρa ≈ 2/3 ρp

**Claim (verbatim).** "In fact, the electrical resistivity along the a-axis in single crystal RbCd4 As3 (ρa ) was approximately 2/3ρ p (Fig. 2(b))." (p. 2)

**Internal evidence.** ρa/ρp from the readings: 0.42, 0.43, 0.43, 0.45, 0.47 (312–473 K), each ±0.02. The claim is 0.67. The distance from 0.67 is 0.20–0.25, ten times the reading uncertainty, and ρp/ρa is 2.1–2.4 against the 1.5 the paper quotes. If the low-temperature instrument's 300 K value (ρ(Rb) ≈ 3.3 µΩm, D-05) is used instead, ρa/ρp at 300 K is about 0.5. The paper calls the gap a "slight downward deviation"; it is about 30 % in ρa/ρp.

**Literature.** None needed.

**Alternatives.** The measured ratio of 2.1–2.4 is close to the effective-medium value 2.0 for σc = 0 (E-02); it can also be affected by pellet density, composition of the plotted polycrystal, and the geometry uncertainty of 15–20 % seen in D-05.

**Standard practice.** Quote the ratio with its uncertainty (P-15).

**Strongest reading.** ρa is about 0.42–0.47 of ρp over 312–473 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b), values read at 300 dpi
- **Would settle it:** the ratio quoted with its uncertainty and the polycrystal's composition and density.
- **Summary:** Fig. 2(b) gives ρa/ρp ≈ 0.42–0.47, not 0.67.

### E-04: grain-boundary scattering suppressed in the crystal

**Claim (verbatim).** "Slight downward deviation might be due to the suppression of charge carrier scattering at the grain boundaries." (p. 2)

**Internal evidence.** Asserted. The deviation is a factor 1.4–1.6 in ρ, not slight (E-03). No measurement of grain size, density or grain-boundary resistance is shown.

**Alternatives.** Pellet porosity; a different carrier density (the polycrystal's |S| is 20 % lower at 310 K, about −31 against −38 µV/K); Zn content of the plotted polycrystal; the geometry uncertainty of the single-crystal measurement. Nothing in the paper excludes these.

**Strongest reading.** The direction (polycrystal more resistive than the anisotropy bound) is what grain boundaries would give; no evidence singles them out.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2, no data
- **Would settle it:** polycrystal density and microstructure, or the resistivity of a hot-pressed pellet of the crushed crystals.
- **Summary:** The explanation is hedged and untested; the gap it explains is larger than "slight".

### E-05: effective masses 5–7 times smaller along ab

**Check.** The values come from ref. 7's band calculation. Its abstract mentions first-principles calculations but gives no effective masses [C-001]. The paper's second sentence ("approximately isotropic in the ab-plane") follows from the trigonal symmetry of R-3m, for which any second-rank tensor property is isotropic in the plane (a general crystallographic result), so it needs no calculation.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-001
- **Would settle it:** the effective-mass table in the full text of ref. 7.
- **Summary:** The 5–7 ratio is in text of ref. 7 that was not reached.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-01 (F-06)
- Registry changes made in this phase: none
