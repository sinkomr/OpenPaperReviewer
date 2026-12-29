# Phase 3: Group E, Fit of model to data

### E-01: Model reproduces the measured spectrum

**Claim (verbatim).** "A model combining correlated and uncorrelated disorder reproduces the measured terahertz absorption spectrum of NbN films, including its subgap tail" (Abstract, p. 1)

**Internal evidence.** Digitized from the embedded raster of Fig. 4 (±30 S/cm), data/model in S/cm: ω/Δ0 = 1.3: 210/30; 1.4: 290/50; 1.5: 230/90; 1.6: 350/200; 1.7: 390/270; 1.8: 520/380; 2.0: 730/710; 2.5: model 1510; 3.0: model 2170. The model tends to zero near 1.3 while the data stay at 200-300 S/cm. It does produce weight below 2 mean Δ of the right size near the edge. The band is the spread over realizations (about ±400 S/cm near the edge), not the uncertainty of the mean; below ω/Δ0 ≈ 1.55 the data lie above even the band, apart from isolated spikes.

**Alternatives.** Any mechanism that rounds the edge would match as well over this range (see E-06).

**Standard practice.** Residuals and a goodness-of-fit measure; convergence with lattice size and realizations.

**Strongest reading.** With fitted parameters the model matches the spectrum from about 1.75 to 3.7 Δ0 and gives part of the tail below it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Would settle it:** Residual plot down to the lowest reliable frequency with the fit range stated.
- **Summary:** Good above about 1.75 Δ0; the deeper tail is underestimated by up to a factor of several.

### E-02: Quantitative over the entire range

**Claim (verbatim).** "the calculated absorption spectrum [red line in Fig. 4] quantitatively reproduces the measured spectral shape over the entire frequency range considered." (p. 4)

**Internal evidence.** See the digitized values under E-01: at ω/Δ0 = 1.3 to 1.5 the model is 14 to 40 percent of the measured σ1, and the data there lie above the realization band too (apart from isolated spikes). The plotted range starts at 1.25; Fig. S1(a) shows data to about 6 cm^-1 (0.35 Δ0) with large scatter.

**Strongest reading.** Quantitative agreement holds above about 1.75 Δ0.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Would settle it:** Either a model that keeps finite weight below 1.5 Δ0 or a restated range.
- **Summary:** The paper's own Fig. 4 has the model far below the data under 1.7 Δ0.

### E-03: Three adjustable parameters

**Claim (verbatim).** "the absorption spectrum near the MB threshold can be described using only three adjustable parameters, all associated with the disorder potential." (p. 4)

**Internal evidence.** The Fig. 4 caption fits V_u, V_c, ξ_V and an overall normalization; p. 4 mentions that normalization too. The energy scale Δ0 = 17.45 cm^-1 (2Δ0 = 34.9 cm^-1) equals the onset of the Zimmermann fit in Fig. S1(a). U and n are fixed by choice.

**Strongest reading.** Three disorder parameters plus a normalization, with the gap fixed beforehand.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4 caption, p. 4
- **Would settle it:** List all fitted and fixed quantities with values and uncertainties.
- **Summary:** The caption lists a fourth fitted normalization, and the frequency scale comes from another fit.

### E-04: High-frequency part set by V_u alone

**Claim (verbatim).** "its high-frequency part can be reproduced by adjusting only the amplitude Vu of the uncorrelated disorder component." (p. 4)

**Internal evidence.** Only one parameter set is plotted. With V_c = 1 twice V_u = 0.5, it is not evident that the correlated part is negligible at high frequency.

**Strongest reading.** One parameter set reproduces the high-frequency part.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 4
- **Would settle it:** σ1 curves for several V_u at V_c = 0 and V_c = 1.
- **Summary:** No calculation with V_c = 0 or varied V_u is shown.

### E-05: Each parameter controls one feature

**Claim (verbatim).** "the former sets the relative magnitude of the subgap absorption, whereas the latter determines the slope of the low-frequency tail." (p. 4)

**Internal evidence.** The paper shows no σ1 at a second value of V_c/V_u or ξ_V/ξ0 for the fit. Figs. 1-2 vary ξ_V only up to 1.5ξ0 at V = 0.25, not the fitted regime.

**Alternatives.** V_c and ξ_V may trade against each other, leaving the pair undetermined.

**Standard practice.** Curves or a χ² map over (V_c/V_u, ξ_V/ξ0).

**Strongest reading.** Correlated disorder changes the subgap part of the spectrum (B-05).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** A χ² map over the two parameters.
- **Summary:** No parameter variation is shown, so neither the separation nor the sensitivity is established.

### E-06: Fit is strong evidence for the mechanism

**Claim (verbatim).** "The quantitative agreement between theory and experiment provides strong evidence linking subgap absorption to spatial correlations in the disorder potential." (p. 4)

**Internal evidence.** One sample type, one temperature, no comparison model that could fail, and a fit that falls short below 1.75 Δ0. The fitted disorder is far from that of Figs. 1-2: V_c = 1t has a Gaussian rms of 1.25t against a Fermi energy of 2.5t above the band bottom, V_u = 0.5 alone would give k_F l ≈ 14 with ħ/τ ≈ 2Δ; the scattering added by V_c is not estimated here, so how the fitted run compares with the film (flat normal-state σ1, ħ/τ far above 2Δ) is not established either way.

**Literature.** C-006 describes below-gap σ1 in NbN with a single Dynes parameter. C-001 obtains tails from collective modes. C-007 reports a homogeneous gap in sputtered NbN films thicker than 8 nm.

**Alternatives.** Pair breaking (Dynes), collective modes, a gap difference between the two films, thickness or composition gradients: none is tested.

**Standard practice.** A competing fit to the same data and a sample series varying the proposed cause.

**Strongest reading.** A correlated-disorder BdG model can produce edge rounding of about the measured size.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4; C-006
- **Would settle it:** Films with different domain sizes, measured and fitted with the same procedure, against Dynes and collective-mode alternatives.
- **Summary:** A four-parameter fit to one edge-shaped spectrum does not select among mechanisms.

### E-07: Correlation length agrees with TEM

**Claim (verbatim).** "yields a disorder correlation length consistent with the characteristic domain size observed by transmission electron microscopy (TEM)." (Abstract, p. 1)

**Internal evidence.** ξ_V = 2ξ0 with ξ0 ~ 5 nm (literature) gives ~10 nm; h ~ 10 nm is one marked length. ξ_V is defined through the correlator exp(−r²/ξ_V²), which is not the same measure as a domain width. No scan shows how far ξ_V can move. p. 4 says the modelling was "Guided by the observed structure", so the fit is not stated to be blind to TEM. The lattice (about 32 sites, ξ_V ≈ 7.7a if ξ0 ≈ 3.8a) holds only about 32²/(π·7.7²) ≈ 5.5 correlation areas.

**Standard practice.** Uncertainty on ξ_V from the fit and a size distribution from TEM.

**Strongest reading.** The value used in the fit is of the same order as a domain seen by TEM.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 3-5, Figs. 3(a), 4
- **Would settle it:** Confidence interval on ξ_V and a TEM size histogram.
- **Summary:** Same order of magnitude only: no uncertainty on ξ_V and one domain length.

## Group E summary

- Verdicts: 0 Supported, 3 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other claims depend on: E-01, E-05, E-06, E-07
- Registry changes made in this phase: none
