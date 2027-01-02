# Group D: Triple junctions

### D-01: angle change versus TJ travel

**Check.** Fig. 7b labels match. Intervals on ρ are not given; the two Al values are indistinguishable.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.4, Fig. 7b
- **Summary:** Values match the figure.

### D-02: slope values

**Check.** Text and figure agree. No slope uncertainties; intercepts of about 5–7° at zero displacement indicate an angle noise floor.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.4, Fig. 7b
- **Summary:** Slopes match the figure; no uncertainties.

### D-03: greater rearrangement in fine grains

**Claim (verbatim).** "TJ translation involves greater angular rearrangement of the adjoining GBs per unit displacement in finer-grained microstructures" (Sec. 3.4)

**Internal evidence.** The slope ordering supports the statement as written per nanometre.

**Literature.** No outside source needed.

**Alternatives.** A rotation of an arm of length ℓ by displacement D is about D/ℓ, so shorter arms give larger angles. Slope × grain size is 138, 189 and 147°, with no trend (D-07).

**Standard practice.** The arm length used for angles is not stated (P-8).

**Strongest reading.** Per nm of TJ travel, angles change more in the finer-grained films.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.4
- **Summary:** Follows from the slopes, and also from length scale alone.

### D-04: near-junction statistics

**Claim (verbatim).** "Near the TJs, all three specimens exhibit positive correlations (Fig. 7c1), with Spearman correlation coefficients of 0.53 (Ni), 0.64 (Al-100), and 0.69 (Al-200). The corresponding fitted slopes, 0.55, 0.58, and 0.68" (Sec. 3.4, Fig. 7c1)

**Internal evidence.** Fig. 7c1 labels give ρ = 0.47, 0.63, 0.70 and m = 0.49, 0.58, 0.73. The text's ρ values are close to Fig. 7c3 at s = 5 nm (0.51, 0.64, 0.69), suggesting a different distance window.

**Literature.** No outside source needed.

**Alternatives.** A version mismatch between text and figure.

**Standard practice.** Text and figure should use the same window, stated in nm (P-11).

**Strongest reading.** Correlations are positive and ordered Ni < Al-100 < Al-200 under either set.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.15 text; Fig. 7c1, 7c3
- **Would settle it:** Correct the text or the figure and state the window.
- **Summary:** Fig. 7c1 prints ρ 0.47, 0.63, 0.70 and slopes 0.49, 0.58, 0.73.

### D-05: boundary lags junction

**Claim (verbatim).** "show that local GB displacement is, on average, smaller than expected for a uniform translation of the adjoining TJ" (Sec. 3.4)

**Internal evidence.** Slopes are below 1.

**Literature.** Noise in the predictor lowers a fitted slope (regression dilution) [C-015].

**Alternatives.** TJ localisation noise in T would give slopes below 1 even for rigid translation.

**Standard practice.** Estimate the noise in T and correct, or use an errors-in-variables fit (P-17).

**Strongest reading.** The fitted slopes are below 1; how much reflects physical lag is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7c; C-015
- **Would settle it:** Repeat tracing to measure the noise in T.
- **Summary:** Noise in junction position also pulls slopes below one.

### D-06: decay with distance

**Check.** ρ falls from about 0.51 to 0.29 (Ni), 0.64 to 0.47 (Al-100) and 0.69 to 0.62 (Al-200) between 5 and 10 nm. The Al-200 change lies within its plotted intervals.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.4, Fig. 7c3
- **Summary:** Fig. 7c3 shows the decline, small for Al-200.

### D-07: constraint explanation

**Claim (verbatim).** "analysis of triple-junction motion suggests that the enhanced migration activity at larger grain sizes could result from reduced geometrical constraints imposed by the surrounding GB network" (Abstract; Conclusion 3)

**Internal evidence.** No measurement links a boundary's velocity to its junction constraint. For a 120° junction moving D with arm ends fixed at length ℓ, Sθ ≈ 1.22 D/ℓ rad, or 70°/ℓ per nm; for ℓ = d this is 4.4, 1.3 and 0.75°/nm, and for ℓ = d/2 it is 8.8, 2.6 and 1.5°/nm, close to 8.6, 3.4, 1.6. Slope × grain size (138, 189, 147°) shows no trend. Using tracked segment length instead (20, 25, 42 nm) leaves a fall (about 170, 85, 65°), so the answer depends on the unstated measurement length.

**Literature.** [37] reports size-dependent mobility in simulations [C-009]; its junction argument could not be checked.

**Alternatives.** Trivial size scaling; film thickness; driving force.

**Standard practice.** A dimensionless comparison and a within-specimen test of velocity against constraint (P-7).

**Strongest reading.** Junction geometry data are compatible with, but do not test, a constraint contribution.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7b, Sec. 4
- **Would settle it:** Within one film, compare boundary velocity between strongly and weakly constrained junctions.
- **Summary:** A possible contribution; the angle trend also follows from length scale and is not linked to velocity.

### D-08: simulation precedent

**Check.** The abstract reports mobility rising with grain size and a size-effect model [C-009]; low-mobility junction regions are not mentioned, and the full text was not obtained.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-009
- **Would settle it:** Read the full article.
- **Summary:** Abstract confirms a mobility size effect, not the junction mechanism.

### D-09: fraction affected by drag

**Claim (verbatim).** "in smaller-grained microstructures, a larger fraction of the GB network may be affected by constraints associated with TJ drag" (Sec. 4)

**Internal evidence.** The argument holds if junctions influence a similar length in all films. Fig. 7c3 instead shows the correlation persisting furthest in Al-200 and fading fastest in Ni. A correlation between u_n and T also does not measure drag.

**Literature.** No outside source needed.

**Alternatives.** Lower ρ in Ni may be lower signal-to-noise.

**Authors' reply from the paper.** Fine grains have more junctions per unit boundary length, and the claim says only "may". But Al-200's correlation has barely fallen by 10 nm, so its influence length is unbounded by these data and the fractions cannot be compared.

**Standard practice.** A decay length per specimen relative to boundary length.

**Strongest reading.** Fine grains have more junctions per unit boundary length, a geometric fact these data do not extend.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7c3, Sec. 4
- **Would settle it:** Fit decay lengths with noise correction and divide by boundary length.
- **Summary:** The inference needs a common influence length; Fig. 7c3 shows it is shortest in Ni.

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
