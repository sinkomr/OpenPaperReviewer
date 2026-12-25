# Group C: Fluence dependence and calculations

### C-01: Box ratio falls with fluence

**Claim (verbatim).** "Their ratio decreases systematically with increasing pump fluence (Fig. 3E), showing that the avoided-crossing dichroic response grows relative to the response at the original Dirac point." (pp. 3-4, Fig. 3E)

**Internal evidence.** Read from Fig. 3E: 1.53, 1.58, 1.09, 0.51, 0.11 at 0.2, 0.4, 1.2, 1.6, 2.0 mJ/cm2. The first step rises. My rough pixel read of the boxes in Fig. 3A, B gives 1.7 at 0.4 and 0.3 at 1.6, the same trend. No uncertainties, and box choice is not justified; the AC box (-0.19 to -0.225 eV) sits at different offsets from the Dirac point than in Fig. 4B.

**Literature.** None needed.

**Alternatives.** A change of the ratio can come from the numerator alone (C-02).

**Standard practice.** Error bars and a box-placement sensitivity test (P-8).

**Strongest reading.** The fixed-box ratio is much lower at 1.6-2.0 than at 0.2-0.4 mJ/cm2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 3-4, Fig. 3E
- **Would settle it:** Ratio with uncertainties for several box positions, or integrals that follow the features.
- **Summary:** The ratio falls overall, but rises slightly first, has no error bars and depends on fixed boxes.

### C-02: Drive redistributes the geometric response

**Claim (verbatim).** "With increasing pump fluence, the dichroism near the avoided crossings and replicated Dirac points increases relative to that at the original Dirac point. The drive therefore redistributes the geometric response among distinct regions of the Floquet band structure." (pp. 3-4)

**Internal evidence.** In Fig. 3B the Dirac-point box is nearly empty while strong lobes lie near -0.10 and -0.29 eV. For the paper's own model I find that, with the drive at the value that reproduces Fig. 3D (C-04), the mean in the paper's DP box falls by a factor of ten or more, compared with a drive that reproduces Fig. 3C (beta 0.13-0.26), because the gap lobes move out of it, while the AC-box mean changes by less than a factor of two. Replicated-point boxes are not defined or quantified.

**Literature.** Theory expects stronger hybridization at higher drive [C-002].

**Alternatives.** (1) Lobe displacement by a growing Dirac gap. (2) Broadening or heating changing the DP box with fluence.

**Standard practice.** Momentum-energy integrals that track each feature (P-8).

**Strongest reading.** The D pattern changes markedly with fluence, with less weight at the original Dirac-point position.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 3-4; C-002
- **Would settle it:** Integrate D over regions that follow each gap, and report the DP and AC integrals separately.
- **Summary:** Fixed boxes cannot separate transfer of curvature from a widening gap moving features out of the box.

### C-03: Field estimate

**Claim (verbatim).** "The resulting peak driving field amplitude is: Edrive ≃ 1.6 × 107 V/m and 3.2 × 107 V/m" (SM III, Eq. 27)

**Internal evidence.** Recomputed: I = 0.94 F/500 fs = 3.0e13 W/m2 at 1.6 mJ/cm2; circular amplitude sqrt(I/(c eps0)) = 1.06e8 V/m; times 0.3 gives 3.2e7 V/m; a quarter of the fluence gives half.

**Literature.** Martinez et al. give n = 5.5-6 [C-009]; Wang et al. [12] give n = 4.93, not 5.5-6 [C-001]; transmission then about 0.32-0.34, a change under 15%.

**Alternatives.** Fluence calibration and spot size are not described.

**Standard practice.** State the spot size and uncertainty.

**Strongest reading.** As written, as an order-of-10% estimate given the inputs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SM III, Eq. 27; C-001; C-009
- **Summary:** The numbers follow from the stated fluence, pulse length and transmission.

### C-04: Stated parameters of the calculated maps

**Claim (verbatim).** "Calculated z-component Berry curvature distributions for peak drive fields of 1.6 × 107 V/m (corresponding to Floquet parameter β ≈ 0.13) and 3.2 × 107 V/m (β ≈ 0.26), respectively." (Fig. 3C, D caption; SM II)

**Internal evidence.** I rebuilt Eqs. 15-26 (vF = 1.7 eV A, E_D = -0.247 eV, D = 9 eV A2, hw = 0.145 eV, 15 harmonics, ky = 0, Gaussian broadening). beta = vF e E/(w hbar w) reproduces the quoted 0.13 and 0.26. At beta = 0.26 the Dirac gap is sqrt(hw^2 + 4 (beta hw)^2) - hw = 18 meV and the Dirac-point pair at -0.23 and -0.26 eV dominates the map. Fig. 3D has no weight there; its lobes are near -0.20 and -0.29 eV. Cosine similarity of my maps with the Fig. 3D pixels, with broadening optimized separately at each beta: 0.56 at beta 0.26, 0.93 at 0.60 (gap about 80 meV). Side by side, beta 0.55 is visually near identical to Fig. 3D. A second implementation written for verification gives 0.54 at beta 0.26 and 0.87 at 0.60-0.65. Fig. 3C is less diagnostic (0.92 to 0.96 for beta 0.065 to 0.33).

**Literature.** None needed.

**Alternatives.** A different harmonic-coupling convention in the calculation than written, or a different field, would explain it; the paper does not allow a choice. A larger velocity alone does not: vF = 3 eV A at the stated field gives a similarity of 0.56.

**Standard practice.** Code or full parameter list including truncation and broadening (P-2).

**Strongest reading.** Fig. 3D is what the same model gives for a drive roughly twice the stated one.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3C, D caption; SM II
- **Would settle it:** The calculation code, or the velocity and field actually used for Fig. 3C, D.
- **Summary:** Eqs. 15-26 at beta 0.26 do not give Fig. 3D; a drive near beta 0.6 does.

### C-05: Calculation reproduces the experiment

**Claim (verbatim).** "The calculation reproduces the evolution observed experimentally. At weak driving field strength, the calculated Berry curvature is concentrated predominantly near the original Dirac gap." (p. 4; abstract)

**Internal evidence.** Both data and maps move weight away from the original Dirac-point position as drive rises. No quantitative comparison is made, and the calculation omits occupation, matrix elements and the dE weighting of Eq. 14. My pixel cosine similarity of data with calculation is 0.51 (Fig. 3A with C) and 0.40 (B with D); the data have strong features near -0.10 and 0.00 eV that are weak or absent in D. At the stated beta = 0.26 the model stays dominated by the Dirac point.

**Literature.** The gap measured by Wang et al. (53 meV at 2.5e7 V/m, 0.12 eV) follows from this formula with a velocity of 3 eV A [C-001], not 1.7.

**Alternatives.** Agreement in trend can arise from gap opening in any Dirac-Floquet model with a tuned drive.

**Standard practice.** Simulate D from Eq. 14 and compare the box ratio (P-19).

**Strongest reading.** A Dirac-Floquet model at a drive near twice the stated value shows a qualitatively similar change of pattern.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: p. 4; abstract; C-001
- **Would settle it:** Model D including n and dE, computed at stated parameters, with the same box analysis.
- **Summary:** A visual resemblance only, and the strong-drive map does not follow from the stated parameters.

### C-06: Redistribution due to replica weight

**Claim (verbatim).** "This redistribution reflects the increasing spectral weight of Floquet replicas, which enhances the geometric response near the avoided crossings." (p. 4)

**Internal evidence.** No replica weight versus fluence is given.

**Literature.** Higher drive does raise replica weight [C-006].

**Alternatives.** Gap widening moving Dirac-point features out of the fixed box (C-02).

**Standard practice.** A decomposition of the model or data.

**Strongest reading.** A plausible contribution.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-006
- **Would settle it:** Replica weight and AC-region integrals versus fluence.
- **Summary:** No test of this mechanism is shown.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-04
- Registry changes made in this phase: none
