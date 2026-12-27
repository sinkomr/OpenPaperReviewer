# Phase 3: Group D, SAXS mixture

### D-01: Single-population radii

**Claim (verbatim).** "First, Bayesian fitting was performed separately for each nanoparticle type (black lines in Fig. 3a), yielding estimated radii of 79 Å and 139 Å for NP1 and NP2, respectively" (Results, p. 5)

**Internal evidence.** The values are stated without uncertainties. The fits miss the data at both ends: NP1 by about a factor of two at q ≈ 0.005, and both by one to two decades at q ≈ 0.08-0.09, where the data fall towards zero. The radii are 13% and 26% above nominal. The text then says the two-component model (K = 2) was used here, but gives one radius per sample.

**Alternatives.** Over-subtracted background (the prior forces b ≥ 0, Eq. 20), S(q) at low q, or an unsuitable size distribution. None is examined. NP2 in DLS appears at ≈ 100 Å (Fig. 3e), below the 139 Å fitted core radius.

**Standard practice.** Residuals and a fit range are needed (P-5, P-9).

**Strongest reading.** The fits locate characteristic radii that are larger for NP2 than for NP1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a, e
- **Would settle it:** Redo with checked background subtraction, S(q), and a stated q range; report uncertainties.
- **Summary:** Visibly poor fits and 13-26% offsets from nominal radii.

### D-02: 10% NP2 changes low-q intensity

**Check.** Fig. 3b: the mixture is about 20-35% above NP1 for q ≈ 0.005-0.012, well beyond the error bars, and matches it above 0.02. Eq. (1) with 70 and 110 Å at 9:1 predicts 29% at q = 0 (calculation). One preparation is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** The low-q rise is visible and of the expected size.

### D-03: Mixture radii

**Claim (verbatim).** "From these results, we estimated the radii of NP1 and NP2 and their mixing ratio, as 79 Å, 121 Å and 9:1." (Results, p. 5)

**Internal evidence.** This block judges the radii; the ratio is D-05. Digitised Fig. 3d gives peaks at 79.3 and 120.9 Å, as stated. Against nominal 70 and 110 Å these are 13% and 10% high, and NP2 alone was fitted at 139 Å. No uncertainties are given and the fit misses the data (Fig. 3c).

**Alternatives.** The same misfit causes as D-01.

**Standard practice.** Uncertainties and residuals (P-2, P-9).

**Strongest reading.** The fit returns two radii within about 15% of nominal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c, d
- **Would settle it:** Report uncertainties from repeat preparations and a fit that reproduces the data.
- **Summary:** Radii are reproduced only to 10-13% and differ from the single-sample fit of NP2.

### D-05: Mixing ratio recovered

**Claim (verbatim).** "These estimates were consistent with the known particle radii and mixing ratio of the prepared sample, confirming the validity of our Bayesian analysis." (Results, p. 5-6)

**Internal evidence.** Judged on the mixing ratio (radii: D-03). Digitised Fig. 3d (two-Gaussian fit to the plotted curve, maximum residual 0.0001 1/Å): σ = 12.8 and 5.6 Å, areas 0.916 and 0.084. P(R) is number-weighted (Eqs. 9-11), so the volume fraction of the large component is a2<R^3>2/Σa<R^3> = 0.23 (reading uncertainty about ±0.02). The mixture was prepared 9:1 by particle volume (p. 5), which at nominal radii is 2.8% by number: n2/n1 = (0.1/0.9)(70/110)^3 = 0.0286. The areas resemble 9:1 only if read as if they were volume fractions; as number fractions they are about 3 times too high in the large component. The Discussion repeats that mixing ratios were estimated (p. 7).

**Weighting check.** The black fit of Fig. 3c (405 digitised points) was recomputed from the Fig. 3d Gaussians, fitting only scale and background. With the areas as number fractions it agrees to 0.002 rms in log10 I (maximum 0.006); read as volume fractions it misses by 0.054 rms (maximum 0.097, about 25%). The areas the fit used are therefore number fractions.

**Alternatives.** A mixture richer in large particles than stated (DLS, E-02, would need about 40% by volume) would not restore agreement with 9:1. The low-q rise in Fig. 3b (about 20-35%) is closer to that expected for 10% (29%) than for 23% (67%), at nominal radii.

**Standard practice.** Fitted weights with uncertainties, converted to the basis of the preparation (P-12).

**Strongest reading.** The fit detects a minor larger component; the plotted distribution does not reproduce the prepared ratio.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3c, d; Eqs. (1), (9)-(11); p. 5
- **Would settle it:** Tabulate fitted weights as volume fractions, with uncertainties, and verify the mixture composition.
- **Summary:** The plotted P(R) corresponds to about 23% large particles by volume against 10% prepared.

### D-04: Validation of the analysis

**Claim (verbatim).** "The Bayesian analysis successfully captured the contribution of the larger-particle population, supporting the validity of the inferred size distribution." (Introduction, p. 3)

**Internal evidence.** Only K = 2 is fitted to the mixture; no K = 1 comparison and no two-component fit of NP1 alone as a null is reported, and a forced two-component model returns two components by construction. The fit misses the data as in D-01, and the recovered volume fraction is about 2.3 times the prepared one (D-05). The mixture was measured by SAXS, the salt sample by SANS, on different particles with a different radius ratio (1.57 against about 2.2), so it does not test the B-04 inference.

**Literature.** Hayashi et al. advise synthetic-data tests at the anticipated noise and parameters before relying on model selection [C-002]; none is shown.

**Alternatives.** A minor component placed by the fit to absorb misfit (S(q), background). Not excluded.

**Standard practice.** A null control, model selection on the mixture and blind recovery at several fractions.

**Strongest reading.** The imposed two-component fit puts a minor component near the larger particle size.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c, d; C-002
- **Would settle it:** Model selection (K = 1, 2, 3) on NP1 alone and on mixtures at 0, 1, 3, 10% with S(q) handled.
- **Summary:** The check recovers an approximate radius, not the fraction, and lacks a null and model selection.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-05
- Registry changes made in this phase: none
