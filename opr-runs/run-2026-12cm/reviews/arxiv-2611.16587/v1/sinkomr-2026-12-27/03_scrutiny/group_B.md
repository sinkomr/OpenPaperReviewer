# Phase 3: Group B, SANS under salt

### B-01: Curves overlap above q = 0.01

**Claim (verbatim).** "The two curves overlap in the range of 𝑞 > 10⁻² , which corresponds to the size of individual silica particles (110 Å), whereas a clear difference is observed in the low-𝑞 region (the yellow area in Fig. 2a)." (Results, p. 4)

**Internal evidence.** Read from Fig. 2a at 300 dpi or more: the 100 mM points lie above the 0 mM points from q = 0.01 to about 0.04 1/Å, by about 18% at q = 0.02 (≈ 7.3 vs 6.2 cm^-1; reading uncertainty about 5%) and about 15% at q = 0.025. They coincide only above about 0.05, where the flat background matters.

**Alternatives.** A difference in silica concentration between the two separately prepared samples, or a change of S(q), would act at these q. The R ≈ 258 Å population contributes mainly at much lower q.

**Standard practice.** Error bars are shown; no replicate preparation is reported.

**Strongest reading.** The difference is largest below q = 0.01 but does not vanish above it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Would settle it:** Overlay the ratio I(100 mM)/I(0 mM) against q, with replicate samples.
- **Summary:** Fig. 2a shows a 15-20% difference where the text says the curves overlap.

### B-02: Unimodal fails, bimodal fits

**Check.** Fig. 2b shows Model 1 below the data at low q and Models 2 and 3 following them.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Summary:** The figure shows the stated difference in fit.

### B-03: Model 2 has the highest evidence

**Check.** Fig. 2b: F ≈ 3200 for Model 1 and near or below zero for Models 2 and 3, p(Model 2) ≈ 1. The statement is about the three models tried. None contains a structure factor, and the priors of the two-component parameters are not given, so the evidences cannot be reproduced. The selection says nothing about whether Model 2 is physically right (B-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Summary:** Among the three models tried, Model 2 has the highest evidence as plotted.

### B-04: Salt aggregation gives a second radius

**Claim (verbatim).** "This observation suggests that the scattering intensity observed for the sample containing 100 mM NaCl in Fig. 2a can be interpreted as arising from the emergence of a second effective radius (an orange arrow depicted in Fig. 2c) due to aggregation, in addition to the dispersed silica particles at a dilute concentration." (Results, p. 4)

**Internal evidence.** Evidence: a low-q excess over the salt-free curve and the preference for two Gaussians over one. No two-component fit of the 0 mM data is reported (P-3). The fitted main population changes from σ ≈ 30 Å at R = 106.5 Å (0 mM) to σ ≈ 20 Å at R ≈ 115 Å (100 mM), read from Fig. 2c; salt should not narrow the size distribution of the primary particles, so the two models are absorbing something else. The fitted second population (≈ 258 Å, about 0.7% by number and 6% by volume, this review's reading of Fig. 2c) is not an observed object: no image, no time dependence, no concentration dependence.

**Literature.** Ref. 13 studied 30-80 nm particles in KCl and reports stabilisation of the smaller ones by an extra repulsion at low pH and, for small and medium sizes, also at higher pH [C-003]. For Ludox HS-30 (smaller than TM-50) at volume fraction 0.14 with 0.1 M NaCl, gelation takes of order 10^4-10^5 min (read from a plot), with a time scaling near c^-6 [C-004]; at 0.01 one expects slower still. An independent SAXS study of Ludox TM-50 in water, without a structure factor, already finds a small fraction of aggregates of about 70 nm [C-009].

**Alternatives.** (1) Screening of electrostatic repulsion: S(q) < 1 at 0 mM and near 1 at 100 mM raises low-q intensity with no change in size (estimate in A-01). Not excluded. (2) Large species present before salt was added [C-009]; the 0 mM DLS also has a tail to large sizes (Fig. 2d). Not excluded, since K = 2 was not tried on the 0 mM data. (3) A concentration mismatch between the two preparations (see B-01). Not excluded.

**Standard practice.** A salt-induced aggregation claim normally rests on a concentration and time series, a structure factor in the low-salt fit, the same model selection applied to the salt-free control, and imaging or another size-resolved measurement. None is shown; DLS did not resolve a second population (C-03).

**Strongest reading.** The 100 mM SANS curve is higher at low q than the 0 mM curve, and among form-factor-only models a two-Gaussian sum describes it better than one Gaussian.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a-c; C-005; C-004
- **Would settle it:** Fit K = 1 and K = 2, with a screened-Coulomb S(q), to both the 0 and 100 mM data across a dilution series; follow I(q) at 100 mM with time.
- **Summary:** Electrostatic screening and pre-existing large species were not excluded; aggregation is not shown.

### B-05: Main peak matches salt-free particles

**Claim (verbatim).** "The first peak in the particle-size distribution was located at nearly the same radius as that of the silica particles (blue) in the absence of NaCl shown in Fig. 1a." (Results, p. 4)

**Internal evidence.** Fig. 2c: main peak ≈ 115 Å against ≈ 106 Å (about 8% higher), and its width falls from σ ≈ 30 to ≈ 20 Å (heights 0.0197 vs 0.0133 1/Å).

**Standard practice.** The posterior values for Model 2 are in the missing Fig. S2.

**Strongest reading.** The main peak is within about 10% in position; its width is very different.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Would settle it:** Tabulate R, σ and weights of both models with uncertainties.
- **Summary:** Position differs by about 8% and the width by about a third.

### B-06: Few-percent clusters detected

**Claim (verbatim).** "As indicated by the arrow in Fig. 2c, even when clusters formed by aggregation accounted for only a few percent of the sample, SANS measurements of 𝐼 (𝑞) may have sensitively detected these larger structures." (Results, p. 4-5)

**Internal evidence.** Reading Fig. 2c, the second component is about 6% by volume (0.7% by number), so 'a few percent' is consistent with the fit. That these are aggregation clusters that SANS detected rests on B-04.

**Alternatives.** Same alternatives as B-04.

**Standard practice.** A spike-in of known large particles at a few percent into the TM-50 sample would test sensitivity (P-3).

**Strongest reading.** The fit assigns a few percent to a larger component.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: Fig. 2c
- **Would settle it:** Spike-in series at known fractions, fitted blind.
- **Summary:** The clusters are inferred from the model alone, whose interpretation is not established.

### B-07: Sixth-power sensitivity

**Claim (verbatim).** "Since 𝐼 (0) is proportional to the sixth power of the particle radius, 𝐼(𝑞) is highly sensitive to the presence of even a small population of larger particles." (Results, p. 5)

**Internal evidence.** Per particle I(0) ∝ R^6, so the statement holds for number fractions. At fixed volume fraction, which is how the paper quotes mixtures, I(0) ∝ φR^3 (the paper's own Eq. 1).

**Strongest reading.** Large particles are over-weighted by R^6 per particle, R^3 per unit volume.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1)
- **Would settle it:** State which fraction is meant.
- **Summary:** True per particle; per unit volume the weighting is R^3.

### B-08: Better analysis of earlier data

**Claim (verbatim).** "By applying Bayesian inference, SANS data exhibiting bimodal size distributions, as reported in previous studies, could be analyzed more quantitatively and accurately12." (Introduction, p. 2)

**Internal evidence.** No earlier data set is reanalysed and no accuracy comparison is made.

**Literature.** Ref. 12 was not opened [C-008].

**Strongest reading.** A possibility, not a shown result.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Introduction, p. 2
- **Would settle it:** Reanalyse a published bimodal data set and compare.
- **Summary:** Asserted; no comparison is made in the paper.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04
- Registry changes made in this phase: none
