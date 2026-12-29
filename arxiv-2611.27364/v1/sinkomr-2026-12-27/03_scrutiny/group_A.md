# Phase 3: Group A, SNR model

### A-01: photon-statistics variance

**Check.** For g2 normalised by each frame's mean and β ≪ 1, error propagation gives 1/(Npix k²) at any k; a simulation in this review reproduces it at k = 0.1 and low CV. Falus and Jakeman were reached only as abstracts [C-009, C-010], so the verdict rests on the derivation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 2.2
- **Summary:** Follows by error propagation for frame-normalised, low-contrast data.

### A-02: fluctuations can cost SNR

**Check.** The abstract of [C-001] reports a substantial decrease in the SNR of g2 under conventional sequential analysis, and protocols that improve it. Full text was not reached; the paper's words "calculated numerically" were not checked.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** The cited abstract reports a substantial SNR loss under conventional analysis.

### A-03: SNR formula with fluctuations

**Claim (verbatim).** "This equation describes the SNR of multispeckle XPCS at pulsed, fluctuating sources." (Sec. 2.4, Eq. 21; Abstract)

**Internal evidence.** Eqs. 17–18 are correct for the estimator of Eq. 11: E[1/k] = 1/(k̄(1−CV²)) for a gamma variable, so Var ∝ (1−CV²)⁻². A simulation in this review (Poisson frames, 2500 pixels, 200 frames, 1000 repeats, variance good to ≈5%) gives normalised variances 4.15, 2.40, 1.53, 1.03, 0.97 at CV² = 0.5, 0.33, 0.2, 0.04, 0.008, against Eq. 20's 4.00, 2.25, 1.56, 1.09, 1.02. Eq. 20 as printed omits 1/((Nfr−1)Nrep), which Eq. 21 restores.

**Literature.** [C-011] gives the gamma distribution of pulse energy for SASE in the linear regime and says the statistics change and become non-Gaussian near saturation; at CV ≈ 0.16 this hardly matters, since (1−CV²)⁻² ≈ 1+2CV² then, but at large CV it could. [C-001] reports protocols that recover SNR.

**Alternatives.** The penalty is a property of equal weighting, not of fluctuating light. Weighting each pair by k_i k_(i+1) gives Var = g2/(Npix Σ k_i k_(i+1)), whose expectation has no CV term; the same simulation gives 1.04, 0.92, 0.93, 0.93, 0.95. The paper mentions a weighted average only with a truncation cut.

**Standard practice.** The formula also assumes no noise besides photon counting. Table 1, where the paper applies it at k = 2–7.5, shows an overprediction of the per-pair SNR by 9–42% (P-21). That range lies outside the sparse regime (⟨k⟩ < 1) stated before Eq. 13.

**Authors' best reply.** Eq. 11 states the estimator, the text restricts Eq. 13 to sparse data, and a weighted average is mentioned for CV ≥ 1. This fixes the scope of the algebra but does not say that the penalty comes from the weighting, and Sec. 4 speaks of a "demonstrated dependence of the SNR on intensity fluctuations" that no data show.

**Strongest reading.** Eq. 21 estimates the SNR of an equal-weight, shot-noise-limited pair average with independent gamma-distributed frame means, tested on data at k ≈ 0.05–0.5.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 2.4, Eqs. 11, 17, 18; paper: Table 1; C-001
- **Would settle it:** Analyse the same trains with equal and count-weighted pair averages over subsets of differing CV.
- **Summary:** Holds for an equal-weight pair average in the shot-noise limit; the CV penalty vanishes with count weighting.

### A-04: numerical check of the CV factor

**Claim (verbatim).** "A numerical validation is shown in Appendix A." (Sec. 2.4; App. A, Fig. 7)

**Internal evidence.** The y-axis of Fig. 7a is labelled Var(g2)·k²·Npix·Nrep/(1+β), but the points and line fall from ≈1 to ≈0.25 at CV² = 0.5. By Eq. 20 that quantity rises to ≈4. The plotted values match its reciprocal. The legend says (1−CV²)², the caption and App. A text (1−CV²).

**Literature.** Not applicable.

**Alternatives.** A plotting inversion or label error. The simulation run for A-03 confirms the rise as (1−CV²)⁻².

**Standard practice.** A validation figure should plot the quantity it names (P-5).

**Strongest reading.** The simulation agrees with Eq. 20 once the plotted quantity is read as the reciprocal of the label.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7a, Eq. 20
- **Would settle it:** Replot with the correct label and exponent.
- **Summary:** Plotted 'variance' falls with CV, the reciprocal of what its axis label and Eq. 20 give.

### A-05: behaviour as CV approaches 1

**Check.** CV = 1 is the one-mode gamma (exponential) case, where E[1/k] diverges for the equal-weight average of Eq. 11. A count-weighted average stays finite (see A-03). The statement holds for that estimator only; the paper notes truncation and weighting as remedies but not that weighting removes the singularity without a cut.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.4, Eq. 18
- **Would settle it:** A corrected or narrowed statement with the missing quantities.
- **Summary:** True of the gamma model with equal weighting, not of the measurement.

### A-06: log binning helps long delays

**Check.** Fig. 1d shows up to ≈5000 pairs per bin against 349 at the first lag. The SNR gain follows if pairs are near-independent, as expected for sparse counts; measured SNR against τ is not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d
- **Summary:** Pair counts per bin rise by about an order of magnitude; the SNR gain is inferred, not plotted.

## Group A summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
