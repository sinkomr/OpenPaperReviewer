# Phase 3: Group C, Magnetization and critical fields

### C-01: Bulk superconductivity

**Check.** ZFC 4πχ ≈ -1.6 and FC ≈ -0.5 at 0.4 K. The FC value supports bulk superconductivity. Shielding above 100% signals an uncorrected demagnetizing or mass/volume factor; for H//ab on a single thin plate the demagnetizing part should be small, so the origin is not clear.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a)
- **Summary:** A large field-cooled signal supports bulk superconductivity; the excess over 100% is unexplained.

### C-02: Type-II character

**Check.** For H//ab, where demagnetization is weakest, M(H) passes a minimum near 35 Oe and decays smoothly towards zero up to ≳100 Oe with hysteresis, the signature of a mixed state. The H//c loop of a thin plate is less diagnostic (edge barriers, intermediate state). An independent estimate, dirty-limit κ ≈ 0.72 λL/l with λL ≈ 280 nm and l ≈ 47 nm from n and ρ0 (free-electron mass, one band), gives κ ≈ 4 > 0.71. The support therefore does not rest on the κ values of C-08.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b), 3(c)
- **Summary:** M(H) for H//ab returns gradually to zero, as in a mixed state.

### C-03: Lower critical fields

**Check.** No demagnetizing correction is mentioned. The initial slope in Fig. 3(e) (≈ -0.7 emu/g/Oe) with the X-ray density 7.72 g/cm³ (computed here from the cell, Z = 2) gives 4πχ ≈ -68 for H//c, that is 1/(1-N) of order 70 for a fully shielding sample (some tens even after allowing for the ≈1.5 excess shielding seen for H//ab). The first flux entry field is then far below the intrinsic Hc1; the factor for a flat plate depends on shape and edge barriers, so no corrected value is given [C-001]. For H//ab the crystal is thin along the transverse direction (6 x 4 x 0.05 mm, p. 4) and demagnetization is small, so that value is much less affected. It still depends on the extrapolation: a 1-(T/Tc)² law through the 0.4 K points gives about 11 Oe instead of 15 (2.4 instead of 4 for H//c). Narrower statement established: for H//ab, flux enters at a field that extrapolates to roughly 11-15 Oe; the 4 Oe for H//c is an apparent entry field, not Hc1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4; paper: Fig. 3(c), 3(e), 3(f); C-001
- **Would settle it:** Measure sample dimensions and apply a demagnetizing correction, at least for H//c.
- **Summary:** The in-plane value is a usable estimate; the out-of-plane 4 Oe lacks a large demagnetizing correction.

### C-04: Upper critical fields

**Check.** The 50% points read from Fig. 4(a), (c) at 0.1 K (≈0.40 and 0.23 kOe) agree with Fig. 4(b), (d). Data reach T/Tc ≈ 0.12, so the extrapolation hardly depends on the model. The G-L form does not follow the H//ab points well at T/Tc > 0.6 (points lie below the curve), which affects the shape more than Hc2(0). No uncertainties are given. The abstract quotes the H//c value.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Data reach T/Tc ≈ 0.12, so the zero-temperature values are well constrained.

### C-05: Value in the Conclusion

**Check.** Abstract, p. 8 and Fig. 4(d) give 231 Oe for H//c. The Conclusion's Pauli-limit argument is unaffected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(d); paper: p. 8; paper: Abstract
- **Would settle it:** Correct to 231 Oe.
- **Summary:** 404 Oe is the in-plane value; out of plane is 231 Oe.

### C-06: Weak coupling

**Check.** 1.83 × 0.84 K = 1.54 T is correct and Hc2 is far below it. Coupling strength is set by quantities such as 2Δ/kBTc, ΔC/γTc or λ_ep, none measured or computed here. An Hc2 below the Pauli limit is equally compatible with strong coupling when the orbital limit is low. The claim may be true; PbTaS2's classification in [23] used specific heat [C-002].

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 8; paper: Conclusion
- **Would settle it:** Specific-heat jump or tunnelling gap.
- **Summary:** Hc2 far below the Pauli limit says the field limit is orbital, not that the coupling is weak.

### C-07: Anisotropy ratio

**Check.** 404/231 = 1.749 (printed 1.74; rounding). PbTaSe2 preprint tabulates 3.9 [C-009] and Pb1/3TaS2 about 17 [C-010]. The TaSnS2 value was not verified (abstract only).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-009; C-010
- **Summary:** 404/231 = 1.75, below the values checked in two of the three sources.

### C-08: G-L parameters

**Check.** Recomputing Hc2/Hc1 = 2κ²/ln κ (as written in [23], C-002) from the paper's numbers: H//c, 231/4 = 57.8 gives κ = 7.67; H//ab, 404/15 = 26.9 gives κ = 4.50. So 7.67, labelled κab, comes from the H//c data and 4.50, labelled κc, from the H//ab data, while the text defines them 'with H//ab and H//c' (and [23] uses κab for H//ab). The two are also in the wrong order for anisotropic G-L theory, which with γ = 1.75 needs κ(H//ab) > κ(H//c): the cause is Hc1 being larger for H//ab than H//c. The 7.67 rests on the uncorrected H//c Hc1 (C-03) and is probably much too high. The 4.50 rests on H//ab data with little demagnetization (about 5.5 with a quadratic Hc1 law). Narrower statement established: κ is of order a few, above 1/√2, with about 4.5-5.5 for H//ab; no value for H//c.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 8-9; paper: Fig. 3(c), 3(e), 3(f), 4; C-002
- **Would settle it:** Demagnetization-corrected Hc1 for H//c, then κ with labels tied to field direction.
- **Summary:** Labels are swapped against the paper's definition; 7.67 rests on uncorrected Hc1, while 4.50 (in-plane field) is a usable estimate.

### C-09: Coherence lengths

**Check.** Hc2c = Φ0/(2πξab²) with 231 Oe = 0.0231 T gives ξab = √(2.068e-15/(2π × 0.0231)) = 119 nm. Hc2ab = Φ0/(2πξab ξc) with 0.0404 T gives ξc = 68 nm. The printed 37.7 and 21.6 nm are reproduced exactly by using 0.231 and 0.404 T, ten times the stated fields. The relations are those of [23] [C-002]. Neither length appears in the Abstract or Conclusion, so correcting them leaves those conclusions standing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9; paper: Fig. 4; C-002
- **Would settle it:** Recompute with 1 Oe = 1e-4 T.
- **Summary:** Both lengths are low by √10; the stated Hc2 give about 119 and 68 nm.

### C-10: Penetration depths

**Check.** Hc1c = Φ0 ln κ/(4πλab²) with λab = 289.2 nm and κ = 7.67 gives 40 Oe, not the stated 4 Oe; 4 Oe would give λab ≈ 915 nm (itself from an uncorrected Hc1). λ = κξ with ξ low by √10 explains it. λc = 57 nm < λab is opposite to anisotropic G-L, where λc/λab = ξab/ξc = 1.75; the inversion follows from the inverted Hc1 anisotropy. λ is not used in the Abstract or Conclusion.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9; paper: Fig. 3(f)
- **Would settle it:** Correct units and demagnetization, then check λc/λab against ξab/ξc.
- **Summary:** λ inherits the √10 error and λc < λab contradicts the stated Hc2 anisotropy.

### C-11: Lowest Tc in the family

**Check.** Ref. [15], cited on p. 6, reports InxTaS2 with Tc(50%) = 0.34, 0.36, 0.48 and 0.69 K for four samples [C-006] (preprint read; the published abstract also says superconductivity emerges below 0.69 K; a correction to the published article is on record and was not read). The superlative appears only on p. 9, not in the Abstract or Conclusion, and nothing depends on it. The Hc1 part cannot be judged: Table SIV is missing and Hc1 here is uncorrected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-006
- **Would settle it:** Remove the superlative or restrict it.
- **Summary:** InxTaS2, cited by the paper, superconducts at 0.34-0.69 K, below 0.805-0.84 K.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: none
