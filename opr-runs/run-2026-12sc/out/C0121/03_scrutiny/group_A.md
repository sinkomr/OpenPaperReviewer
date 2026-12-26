# Phase 3: Group A, Sample and equilibrium properties

### A-01: the sample

**Check.** Routine. No structural characterization is shown. As a cross-check, Fig. S2 gives Ic = 3.36 mA at 1.8 K, 1.4 T; over 30 µm × 120 nm (3.6×10⁻⁸ cm²) this is 93 kA/cm², matching Fig. S7, so the nominal thickness is the one used.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II, p. 2
- **Summary:** Routine growth statement; no structural data are shown, but the measured current densities are consistent with a 120 nm film.

### A-02: Bc2 temperature dependence

**Check.** Fig. 1b: the square-root curve follows the blue points near Tc and reaches about 0.82 T at 1.8 K against a measured 2.0 T, as the text describes. Fit range and uncertainties are not given. Whether a 120 nm film with ξ(0) = 12.7 nm is two-dimensional is taken up under A-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b
- **Summary:** Square-root fit follows the data close to Tc and visibly departs below it, as the text says.

### A-03: coherence length

**Check.** Linear 3D-GL extrapolation of the red points: Bc2⊥(0) = 1.00 T / (1 − 1.8/3.57) = 2.02 T. Then ξ = [Φ0/(2π Bc2)]^(1/2) = [2.07×10⁻¹⁵ Wb/(2π × 2.02 T)]^(1/2) = 12.8 nm. Agrees. No uncertainty is quoted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b
- **Summary:** Recomputed from the out-of-plane critical field; no uncertainty quoted.

### A-04: cusp sharper than Tinkham

**Claim (verbatim).** "This cusp is substantially sharper than predicted by the conventional Tinkham model for a two-dimensional superconductor" (Sec. II, p. 3; Fig. 1c)

**Internal evidence.** With Bc2∥ = 2.0 T and the measured Bc2⊥ = 1.0 T, Tinkham, |B sinθ/Bc2⊥| + (B cosθ/Bc2∥)² = 1, gives 1.93, 1.84, 1.70 and 1.22 T at 2°, 5°, 10° and 40°. Read from Fig. 1c the data are about 1.89, 1.75, 1.60 and 1.20 T (±0.02 T). The excess sharpness is therefore about 0.04–0.10 T (2–6%). Fig. 1c does not draw this curve. The red fit has x = 0.99, which is essentially the Tinkham form with a fitted, smaller Bc2⊥ (about 0.5–0.6 T).

**Literature.** The interpolation form is from Matsuoka et al. [C-009], read as abstract only.

**Alternatives.** Surface nucleation or a thickness-dependent order parameter in a 120 nm film; not tested.

**Standard practice.** Show the Tinkham curve constrained by the measured end points (P-6).

**Strongest reading.** The cusp is modestly sharper than Tinkham with the measured Bc2∥ and Bc2⊥.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c; paper: SM Sec. I
- **Would settle it:** Plot the Tinkham curve fixed to the measured Bc2∥ and Bc2⊥ with residuals.
- **Summary:** The data fall about 0.1 T below a Tinkham curve built from the measured fields; the red fit is itself the Tinkham form with a different perpendicular field.

### A-05: two-dimensional confinement

**Claim (verbatim).** "the superconductivity exhibits an enhanced two-dimensional confinement near the parallel alignment" (Sec. II, p. 3)

**Internal evidence.** Only the cusp of Fig. 1c. The film is 120 nm thick while ξ(0) = 12.7 nm and the period is 3 nm, so ξ spans several periods and the film spans many ξ at 1.8 K (ξ(1.8 K) ≈ 18 nm).

**Literature.** No source is cited for reading a cusp as enhanced confinement.

**Alternatives.** Surface superconductivity in parallel field, anisotropy of a thick superlattice, or a combined orbital and paramagnetic limit; none is tested.

**Standard practice.** A thickness series or a comparison with a thick-film model (P-5).

**Strongest reading.** The angular dependence near parallel is cusp-like and sharper than at 3.4 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c; paper: Fig. 1b
- **Would settle it:** Bc2(θ, T) on films of different total thickness at the same period.
- **Summary:** A sharper cusp alone does not establish enhanced confinement in a film ten coherence lengths thick.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
