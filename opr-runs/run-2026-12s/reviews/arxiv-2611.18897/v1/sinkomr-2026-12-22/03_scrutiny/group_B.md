# Group B: Data and processing

### B-01: data come from earlier studies

**Check.** Scheie et al. describe SEQUOIA measurements on an isotopically enriched ¹⁶⁰Gd crystal at 5 K, incident energies 50 and 100 meV, with data symmetrized over the Brillouin zone [C-002][C-003]. The present paper states none of these conditions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited works are the measurements described.

### B-02: combining L = 1 and L = 2 gives both branches

**Claim (verbatim).** "an individual data set may predominantly resolve only one of the two branches, whereas their combination provides access to both modes over the whole momentum space" (p. 7)

**Internal evidence.** Fig. 2a shows that along (H,H) each L displays one branch. To form J at "L=2" an intensity measured at L=1 is therefore used for the other branch. Eq. (7-1) cancels C(Q) only if both intensities are at the same Q; no correction is stated. The L=1 and L=2 maps of Fig. 2b,c are close to exact negatives (pixel correlation −0.99 and −1.00, read from the embedded image), and the paper does not say how much input they share (P-12).

**Literature.** Scheie et al. show that the intensity pattern inverts between ℓ=1 and ℓ=2 [C-002].

**Alternatives.** Estimate of the size at K (calculation; form factor recalled, unverified; moments taken along c). |Q| = 1.59 and 2.46 Å⁻¹ for L = 1, 2 (a = 3.63 Å, c = 5.78 Å). Squared Gd³⁺ form factor ≈ 0.82, 0.63; polarization factor 1+(Qz/Q)² ≈ 1.47, 1.78. Ratio C(1)/C(2) ≈ (0.82×1.47)/(0.63×1.78) ≈ 1.08. At J = 0 this shifts J by (1−1.08)/(1+1.08) ≈ −0.04.

**Standard practice.** Correct intensities for form, polarization and resolution before taking a ratio across Q (P-15, P-16).

**Strongest reading.** Both branches can be accessed this way, with a bias that is probably small at K but is neither stated nor corrected.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Method 2; Fig. 2
- **Would settle it:** The I+ and I− maps with their source L and the normalisation applied.
- **Summary:** Mixing intensities from two Q needs a correction and a statement that are not given.

### B-03: branch intensities from fixed energy windows

**Claim (verbatim).** "integrating the intensity over the energy window of ±FWHM (~1.5 meV) about the respective peak energies" (p. 7)

**Internal evidence.** From Fig. 2a the branch slope near K is about 46 meV per r.l.u. of H (read ±15 %), so the splitting 2×46×ΔH is below 3 meV, and the two windows overlap, for ΔH below about 0.03. The text gives no rule for overlapping or missing peaks. In Fig. 2b,c, sqrt(d̂x²+d̂y²) is about 0.25 within 0.03 (units of a*) of K and 0.83 between 0.03 and 0.07, against 1.00 further out, as expected if the branches are not separated near K (P-17).

**Literature.** Not applicable.

**Alternatives.** Pixel averaging of a winding texture also reduces |d̂| near K.

**Standard practice.** Fit two peaks with the resolution function, or mask the region where they are unresolved.

**Strongest reading.** The windows give branch intensities away from K; close to K the values are not reliable and are not marked.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Method 2; Fig. 2
- **Would settle it:** Representative energy cuts near K with the fitted or integrated windows.
- **Summary:** Fixed windows cannot separate the branches near K and no treatment is stated.

## Group B summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
