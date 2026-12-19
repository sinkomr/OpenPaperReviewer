# Group D: Measured exponent and its comparison with the model

Fit and scale checks below are reviewer calculations on values read from Fig. 3e (600 dpi crop, ±3% reading; table in `00_extraction.md`) and on my reproduction of the model (see group C). The scratch code is not published.

### D-01: Exponent about half the single-crystal value (headline)

**Claim (verbatim).** "We find that the density of topological vortices follows an apparent power law with an exponent approximately half that observed in single crystals." (Abstract)

**Internal evidence.** Four polycrystal points, one sample per rate, about 20 grains each (Fig. 3e). No fit is described. With the plotted error bars converted to symmetric σ in log10 n (0.18 to 0.28; their meaning is not stated), a weighted fit gives µ = 0.24 ± 0.18 for the three points up to 1 K/min and µ = 0.13 ± 0.09 for all four. The first value differs from 0.58 by 1.9σ, the second by 4.9σ. The two-point slope between 10^-2 and 10^0 K/min is 0.245; the 10 K/min point lies below the 1 K/min point. The single-crystal squares scatter by up to a factor of 8 at fixed R (0.003 and 0.024 at 10^-2; 0.028 and 0.105 at 10^-1); the polycrystal points at 10^-1 and 10^0 K/min fall inside or next to that scatter. The difference from the bulk trend arises at the two ends: at 10^-2 K/min the polycrystal is higher than both single-crystal values (0.042 against 0.003 and 0.024), and at 10 K/min it is lower than the single crystals by about a factor of 10 (0.10 against 0.55-1.3).

**Literature.** [31] reports that the slowest ErMnO3 single-crystal points fall below the KZ line because of vortex-antivortex annihilation, and a spread of up to a factor of 4 between batches of one material at a given rate [C-002]; the lowest orange point at 10^-2 K/min is probably such a point. [23] supports 0.58 for the KZ range [C-001].

**Alternatives.** A statistical fluctuation of four points with ±60% bars; sample-to-sample variation (no replicates); rate-dependent annihilation or stoichiometry (group E); anti-KZ behaviour at the fastest rate.

**Standard practice.** An exponent is reported with a fit over more than two decades, an uncertainty, replicate samples and the regime boundaries stated (P-20-P-25).

**Strongest reading.** The vortex density of this polycrystal rises by about a factor 3 between 10^-2 and 10^0 K/min and then does not rise further; its nominal log-log slope is 0.13 to 0.25 with an uncertainty of about 0.1 to 0.2, which makes it weaker than 0.58 at the 2σ to 5σ level depending on whether the 10 K/min point is excluded. "About half" is a nominal statement without a stated uncertainty.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 3e, p. 5; C-001; C-002
- **Would settle it:** at least three pellets per cooling rate over six or more rates spanning 10^-3 to 10^2 K/min, error bars defined, a stated fit with uncertainty, and single-crystal references measured in the same furnace.
- **Summary:** nominally half the bulk slope, but with no fit or uncertainty and a conclusion that depends on one excluded point.

### D-02: The 10 K/min point attributed to anti-KZ behaviour

**Claim (verbatim).** "is most likely influenced by anti-KZ behavior, as discussed in Ref. [31]" (p. 4)

**Internal evidence.** The sentence is the only treatment of the 10 K/min point. It lies at 0.10 µm^-2 (0.062-0.142), below the model segment (about 0.15-0.20 at that rate in Fig. 3e) and below the 1 K/min point. The same figure shows single-crystal data still rising at 10 K/min (0.55 to 1.3 µm^-2). Whether the point is included decides the exponent (0.24 without it, 0.13 with it).

**Literature.** [31] reports anti-KZ behaviour in single crystals, with the ErMnO3 turn-around at a rate higher than DyMnO3's 1 K/min; its text gives no rate above which ErMnO3 is in the anti-KZ regime; in its Fig. 3 (read at 300 dpi in Phase 7) the ErMnO3 single-crystal density rises up to about 70 K/min and is lower only from about 10^3 K/min [C-002]. The single-crystal turn-around is at least 7 times above 10 K/min; no lower threshold for a polycrystal is shown. [23] puts the YMnO3 exit from KZ at about 1 K/min [C-001].

**Alternatives.** Anti-KZ behaviour of the polycrystal at a lower threshold; thermal lag or temperature inhomogeneity at the fastest rate; a counting limit (the spacing at 0.1 µm^-2 is about 3 µm, well above the PFM resolution); grain-size or batch variation.

**Standard practice.** An excluded point is stated as excluded, with the fit with and without it (P-22, P-25).

**Strongest reading.** The 10 K/min value is lower than the model and than the trend, and the paper suggests an anti-KZ turn-over without a measurement to show it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 3e, p. 5; p. 4; C-002
- **Would settle it:** cooling rates between 10 and 100 K/min on the polycrystal to show a turn-around, or a polycrystal and a single crystal cooled together at 10 K/min.
- **Summary:** the point that lowers the fitted exponent is attributed to anti-KZ behaviour without a test.

### D-03: Weaker rate dependence than the single crystals

**Claim (verbatim).** "substantially weaker than the bulk KZ scaling reported for single-crystal ErMnO3 (µbulk ≈ 0.58) [23, 31]" (p. 4)

**Internal evidence.** See D-01: the nominal slope is smaller; the statistical weight is modest (1.9σ using the first three points), and the single-crystal reference carries a factor-8 scatter. The points at 10^-1 and 10^0 K/min are not distinguishable from the single crystals.

**Literature.** [31]: spread and slow-rate annihilation deficit [C-002].

**Alternatives.** Differences between laboratories, furnaces and sample batches (the single-crystal points come from two sources, [30] and [31]).

**Standard practice.** Compare against a reference made in the same way (P-6).

**Strongest reading.** The nominal polycrystal slope is smaller than the single-crystal trend; the difference is significant at about the 2σ level over the first three points.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 3e, p. 5; C-002
- **Would settle it:** a same-furnace single-crystal series.
- **Summary:** weaker in nominal slope; significance about 2σ against scattered references.

### D-04: The model predicts µeff ≈ 0.25 over the accessible window

**Claim (verbatim).** "the EFS–KZ framework predicts an apparent effective exponent of µeff ≈ 0.25 over the experimentally accessible cooling-rate window" (p. 4)

**Internal evidence.** The model is run with ξ̄0 = 1 and τ0/Tc = 1 (Suppl. S1C), so the microscopic length equals the mean grain size (14.9 µm); Fig. 1c is dimensionless and no relation R̄ ↔ R (K/min) is given. The local exponent rises from 0 to 0.57 over about two decades (my reproduction), so a window's value depends on where it lies. With a single-crystal scale (2.2 µm at 1 K/min: [23]'s correlation length at the YMnO3 crossover, and n^(-1/2) for the single-crystal n ≈ 0.2 µm^-2 in Fig. 3e) the slope over 10^-2 to 10^1 K/min is 0.59, the bulk value. A slope of 0.25 over the first three rates needs 8 µm at 1 K/min (12 µm for all four), 3.6 to 5.5 times larger. Read literally (R̄ = R in K/min) the model has 12.9 µm at 1 K/min and n̄ = 1.00, 1.00, 1.32, 4.7 at 10^-2 to 10^1 K/min: flat where the data rise threefold, and 3.6 times higher at 10 K/min where the data fall (Phase 7 recomputation).

**Literature.** [23] gives ξ0 = 0.06 Å and, for YMnO3, a crossover out of KZ scaling near 1 K/min at a correlation length of about 2.2 µm [C-001].

**Alternatives.** An undisclosed horizontal shift of the curve.

**Standard practice.** State the mapping to the experiment.

**Strongest reading.** The model has a crossover from slope 0 to 0.57 about two decades wide; the window average depends on an unstated mapping; neither the single-crystal calibration nor the literal reading gives the measured behaviour.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Suppl. S1C and S2, pp. 10-11; Fig. 1c, p. 3; Fig. 3e, p. 5; C-001
- **Would settle it:** the model parameters in physical units (ξ0, τ0), with the curve for the four rates drawn from them.
- **Summary:** the exponent depends on an unstated mapping of model units to K/min.

### D-05: Data quantitatively consistent with 0.25

**Claim (verbatim).** "the experimental n(R) data are quantitatively consistent with our predicted effective exponent" (p. 4)

**Internal evidence.** The 0.25 line segments in Fig. 3e pass through the first three points within their bars; at 10 K/min the segment is at about 0.15-0.20 and the point at 0.10 (0.062-0.142) lies below it. The same data are consistent, at the 1σ level, with exponents from about 0.06 to 0.42, and at 2σ with 0.58 for the first three points (D-01). The test has little discriminating power. The figure caption speaks of "the fit to the experimental vortex-density data (µeff ≈ 0.25)", so the exponent is, at least in part, fitted.

**Literature.** None needed.

**Alternatives.** Any exponent between about 0.1 and 0.4 would equally be "consistent".

**Standard practice.** Report a goodness-of-fit and a competing hypothesis (bulk 0.58) tested on the same data (P-21).

**Strongest reading.** The data are not inconsistent with 0.25 for the first three rates.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: Fig. 3e and its caption, p. 5
- **Would settle it:** more rates and replicates, and a fit statistic for 0.25 against 0.58.
- **Summary:** consistent with 0.25, and with much else, given ±0.18 on the exponent.

### D-06: Prediction "without fitting" (headline)

**Claim (verbatim).** "This reduced exponent emerges quantitatively from averaging over the experimentally measured grain-size distribution, without fitting to the measured vortex densities." (Abstract)

**Internal evidence.** What is measured is f(L) (⟨L⟩ and σL). The exponent over the window also depends on ξ̄0 and τ0/Tc, which are set to 1 in dimensionless units, and on the mapping from R̄ to the cooling rate (D-04; read literally, with R̄ = R, the model is flat where the data rise). The vertical scale uses α = 12, which the supplement calls "an empirical normalization" chosen for "the closest agreement with the measured density scale". Under the paper's definition, n = α^d ξ^-d with ξ̃ ≤ ⟨L⟩ = 14.9 µm, α = 12 implies a saturation density of 144/14.9² = 0.65 µm^-2, which is 5 to 16 times the measured values (0.04-0.13 µm^-2); with α = 1 the saturation density is 0.0045 µm^-2, below all the data. I found no reading of the stated definition in which α = 12 is consistent with the data in physical units, so the conversion from model to measured density is not reproducible from the paper. The statement in the supplement that α "does not affect the crossover shape or apparent exponent" is correct for a vertical shift only.

**Literature.** [23] gives physical ξ0 and τ0 which the model does not use [C-001].

**Alternatives.** A horizontal shift fixed by the data would amount to fitting the exponent; none is disclosed.

**Standard practice.** A parameter-free prediction needs every parameter fixed by independent measurement; here f(L) is, ξ0, τ0, α and the window are not.

**Strongest reading.** Given f(L), a model with one free vertical scale and one unspecified horizontal scale can give a weak apparent rate dependence like the one measured; that this is predicted "without fitting" is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: Suppl. S1C-S2, pp. 10-11; Fig. 1c, p. 3; Fig. 3e, p. 5; C-001
- **Would settle it:** a statement of how each model parameter was fixed before the comparison, with the physical-unit mapping.
- **Summary:** the exponent depends on a horizontal scale the paper does not fix independently.

### D-07: α = 12 sets the density scale

**Claim (verbatim).** "The absolute density scale is set using the nonuniversal normalization parameter α = 12." (p. 4)

**Internal evidence.** The paper states α is empirical and does not affect the exponent (Suppl. S2); the conversion from n̄ in Fig. 1c to n in µm^-2 cannot be followed (see D-06). Fig. 1c shows the saturated density as n̄ = 1 on its axis with α only as bands.

**Literature.** None needed.

**Alternatives.** None.

**Standard practice.** Define the normalization so that it is reproducible (P-2).

**Strongest reading.** A disclosed free normalization whose definition cannot be reproduced.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Suppl. S2, p. 11; Fig. 1c, p. 3
- **Would settle it:** the equation giving n in µm^-2 from the model output.
- **Summary:** disclosed as empirical; its definition is not reproducible.

## Group D summary

- Verdicts: 0 Supported, 4 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-04, D-05, D-06
- Registry changes made in this phase: none
