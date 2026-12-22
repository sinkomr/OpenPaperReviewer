# Phase 3: Group E: Diffusion-model interpretation

### E-01: DM mitigates mode collapse

**Claim (verbatim).** "This suggests that the generative formulation can mitigate mode collapse in inverse prediction and provide multiple feasible parameter sets" (Sec. 2.6)

**Internal evidence.** At D = 10 the Inverse NN collapses to near-constants while DM samples spread widely, but the DM MAE is higher (0.38 against 0.31). The sentence is hedged ("suggests"). DM sets at D = 10,000 are clustered (Fig. 6b).

**Literature.** None.

**Alternatives.** Spread at D = 10 can be sampling noise from an untrained conditional model.

**Standard practice.** Coverage would be shown by forward-validating distinct samples.

**Strongest reading.** The DM returns a distribution rather than one point.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a(i), b(i), c
- **Would settle it:** Measured spectra of dissimilar DM recipes at small and large D.
- **Summary:** Broader scatter at small D comes with higher error, so it is not shown to be useful coverage.

### E-02: selection among DM candidates

**Claim (verbatim).** "The diffusion model generated multiple candidate parameter sets, allowing selection among alternative solutions based on ease of fabrication, cost, and scalability." (Abstract)

**Internal evidence.** Fig. 6b shows ten DM sets with PVDF about 126 to 137 uL, no Dm or BaSO4, and similar SiO2, CaCO3, Si3N4 and TiO2 shares. The paper says many occupy similar regions, suggesting few design directions. No cost, ease or scalability criterion is applied anywhere.

**Literature.** None.

**Alternatives.** The narrowness may follow from forward-NN ranking and filtering rather than from physics; the number generated and the filter are not stated.

**Standard practice.** A claimed selection ability is normally shown with at least one example. Sec. 2.6 says the sets "can be selected" by cost and that many are similar; the abstract states the capability without that limit.

**Strongest reading.** The DM yields several similar recipes with comparable measured spectra (Fig. 5d).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6b; Sec. 2.6
- **Would settle it:** One worked selection with stated criteria, using recipes that differ materially.
- **Summary:** Multiple candidates exist, but they are near-identical and no cost or fabrication selection is made.

### E-03: violin width shows parameter constraint

**Claim (verbatim).** "Narrow distributions indicate parameters that are more strongly constrained for achieving the target spectrum, whereas broad distributions indicate greater flexibility." (Fig. 6a caption)

**Internal evidence.** Fig. 6a plots raw values ("Values", no units) on one axis with no sampling ranges, so a wide violin may be narrow relative to its range. DS appears concentrated near 8, yet the paper reports DS as weakly influential and unpredicted even at 10,000 samples (Fig. 4a,b). BaSO4 and Dm are sharply "narrow" at about 5 (see E-06).

**Literature.** None.

**Alternatives.** Width can reflect the training prior, the VAE decoder, or filtering and ranking, not sensitivity of the spectrum.

**Standard practice.** A sensitivity analysis or forward-model perturbation would test it (P-8). Sec. 2.6 warns that the tendencies are not causal, yet the Conclusion still reports insight into parameter importance.

**Strongest reading.** The DM samples cluster for this target.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a; Fig. 4a,b; Sec. 2.4
- **Would settle it:** Widths normalised by sampled range, compared with prior samples and forward-model sensitivities.
- **Summary:** Widths have no units or ranges, and DS looks narrow although the paper finds it has little effect.

### E-04: convergence to low DMAc high PVDF

**Check.** Fig. 6b shows this directly. The paper adds that preprocessing artefacts may contribute, which is consistent with B-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6a,b
- **Summary:** All ten DM sets have little or no DMAc and about 130 uL PVDF solution.

### E-05: limited number of design directions

**Claim (verbatim).** "suggesting that only a limited number of effective design directions exist within the current parameter space" (Sec. 2.6)

**Internal evidence.** Ten clustered recipes are the only support. The number of candidates before filtering and their spread are not reported, and the best existing sample (D-04) is not compared by recipe.

**Literature.** None.

**Alternatives.** Ranking by one Forward NN concentrates the top candidates.

**Standard practice.** The unfiltered distribution and recipes of the best measured samples would be shown.

**Strongest reading.** The top-ranked DM sets are similar.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b
- **Would settle it:** Compare with the recipes of the best measured samples.
- **Summary:** Similar generated sets can follow from the model or the ranking.

### E-06: Fig. 6a values

**Claim (verbatim).** "Violin plots showing the distributions of parameter values suggested by the DM for achieving the target spectrum." (Fig. 6a caption)

**Internal evidence.** Sec. 4.5 sets a minimum of 6.5 uL for a used liquid, with unused pigments at 0. The violins for Dm (a flat line) and BaSO4 sit at about 5 +- 1, while the ten sets in Fig. 6b show no Dm or BaSO4 segment. The axis has no unit.

**Literature.** None.

**Alternatives.** The plot may show values before a threshold sets them to zero; the paper does not say.

**Standard practice.** Plotted suggestions should satisfy the stated constraints.

**Strongest reading.** The violins show raw model outputs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a,b; Sec. 4.5
- **Would settle it:** Units, and whether values are before or after constraint filtering.
- **Summary:** Dm and BaSO4 near 5 uL fall below the 6.5 uL minimum and do not appear in Fig. 6b.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
