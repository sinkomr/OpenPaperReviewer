# Phase 3: Group D, Landau model

### D-01: Landau free energy

**Check.** I checked the reduction to K1, K2, the minimum, the stiffness of Eq. (21) and the three K1(τ) forms; they are consistent with one another.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Algebra checks

### D-02: Phonon shift expression

**Check.** Eqs. (32), (35)–(38) follow from Eq. (31) under the stated assumptions (frozen spin angle, one angle per region). Each mode has free Λi and κi of either sign, so the model fixes only a shared temperature shape.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Derivation is consistent under its assumptions

### D-03: Step expected for complete rotation

**Check.** The step −2Λ follows from Eq. (36). That |Λ| exceeds |κ| for every phonon is a heuristic: second derivatives of separately cancelling terms need not be larger than those of K2. No estimate is given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Would settle it:** Estimate Λ and κ from first-principles frozen-phonon anisotropy calculations.
- **Summary:** Step follows from the model; size ordering is heuristic

### D-04: Correlation of basis functions

**Check.** Recomputed correlation of P and P² on the temperature grid: 0.975 (T0 = 290 K, Δ = 45 K) and 0.970 (282 K, 62 K).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced

### D-05: Wobbling needs small regions

**Check.** Arithmetic reproduces (18–38 nm) for K1 = (0.1–1)K2. K2 is borrowed from rare-earth orthoferrites. Neutron data on LaFeO3 at 300 K give single-ion constants Ka = −0.0124, Kc = −0.0037 meV per Fe [C-001]; (Kc−Ka)S² ≈ 0.054 meV per Fe ≈ 1.4×10⁶ erg cm−3 (DM terms not included), which gives regions of about 5 nm. The exclusion of wobbling then becomes stronger, but the numbers and the K2 scale are not those of LaFeO3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** Use measured LaFeO3 anisotropy.
- **Summary:** Conclusion survives but the anisotropy scale is not that of LaFeO3

### D-06: Spin configuration convention

**Check.** G∥a, F∥c is the Pbnm convention [C-001]. The paper states space group Pnma (b long axis, Table 1); in that setting Γ4 has G∥c and F∥b, as in the Pnma description of TbFe0.5Cr0.5O3 [C-004]. The axes are mixed between settings. It does not change the angle θ in the model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001, C-004
- **Would settle it:** State the setting and relabel.
- **Summary:** Axis labels belong to Pbnm, the paper uses Pnma

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
