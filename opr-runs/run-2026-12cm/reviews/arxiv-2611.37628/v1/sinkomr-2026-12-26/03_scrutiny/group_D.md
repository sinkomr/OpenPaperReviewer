# Group D: Mode volume and vacuum Rabi coupling

### D-01: Extinction grows as mode volume falls

**Claim (verbatim).** "Using a low-power broadband beam, we resolve an extinction dip for each line of the exciton fine structure, which grows up to about 10% when reducing the cavity mode volume." (Abstract; Results, p. 4)

**Internal evidence.** From the 33 points of Fig. 3, the slope is 0.9 +- 0.3 points per 0.01 in lambda^3/V for X1 and 1.1 +- 0.25 for X2. The largest-volume mode is a single spectrum and the smallest-volume mode has ten. Over the six intermediate modes (22 spectra) the slopes are 0.15 +- 0.46 and 0.46 +- 0.40, not distinguishable from zero.

**Literature.** Not needed.

**Alternatives.** Day-to-day or alignment differences could affect the end modes; repeated spectra at p = 15 span several points.

**Standard practice.** More spectra at the largest volume (P-17).

**Strongest reading.** Extinction is higher at the smallest mode volume than at the largest, reaching a mean of 9.5% and 7.1%. The wording "increases overall" in the Results fits the scatter. The cause is judged in D-02.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Summary:** Overall upward slope is significant, but it rests mainly on the two end modes.

### D-02: Growth attributed to enhanced coupling

**Claim (verbatim).** "This increase with λ3/V is the signature of light-matter coupling in the cQED regime." (Results, p. 4; Introduction, p. 2)

**Internal evidence.** The dips show cavity-enhanced coupling (C-01). Their growth is a separate matter: the dip depth depends on C = 4g^2/[kappa(gamma+gamma*)] (Eq. 3), not on g alone. With g^2 proportional to 1/V and, at constant finesse, kappa proportional to 1/p, C is proportional to p lambda^3/V. Using the paper's abscissae with mode orders taken from ref. [17] (p = 26, 22, 20, 19, 18, 17, 16, 15) [C-001], p x (lambda^3/V) = 0.824, 0.843, 0.854, 0.863, 0.871, 0.881, 0.891, 0.903: a rise of 10% end to end. The Introduction says extinction increases "as a consequence of an enhanced vacuum Rabi coupling". The observed a1 rises by 1.60 (5.9 to 9.45%), a2 by 1.65, and the C implied by Fig. 4b from 0.095 to 0.21.

The paper does not list kappa(p), but kappa proportional to 1/p is evidently what it used: Fig. 4b is reproduced at all eight modes to within about 2% by the dip areas of Figs. 3 and S5, hbar kappa = 106 x 15/p ueV, hbar(gamma+gamma*) = 250 ueV and Eq. (S11). With kappa = 106 ueV at every mode, which would let C follow 1/V, the p = 26 value of g^2 would be about 640 ueV^2 instead of the plotted 360.

**Literature.** For an open plano-concave cavity the waist changes only slowly with length here (radius of curvature 10 um), so Q/V, and with it C, is nearly flat. The emission data of [17] also rise faster than 1/V [C-001].

**Alternatives.** (i) Coupling falls faster with length than the mode-volume model says (lateral misalignment, tilt, the computed V): not excluded. (ii) Loss of dot-cavity overlap or drift on particular days: not excluded; the largest-volume point is one spectrum. (iii) Scatter: intermediate modes are flat (D-01). (iv) Linewidth changes: Fig. S5 shows no trend.

**Standard practice.** Compare measured C or a with the prediction using both kappa(p) and V(p) (P-25). Not done.

**Strongest reading.** Extinction and the fitted g both rise toward shorter cavities; a rise of g with falling V is expected, but the V dependence alone does not account for the rise in extinction.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 3, Figs. 3, 4b, S5; C-001
- **Would settle it:** Measured kappa(p) and V(p), with the predicted C(p) overlaid on the data, and repeated spectra at p = 26.
- **Summary:** kappa also rises as the cavity shortens, so 1/V coupling predicts about 10% change in C, not the observed 1.6-fold rise in extinction.

### D-03: g squared linear in inverse mode volume

**Claim (verbatim).** "It increases linearly with λ3 /V" (Results, p. 6)

**Internal evidence.** An unweighted line through the eight points of Fig. 4b has slope about 296 ueV^2 per 0.01 and intercept -555 ueV^2. The claim says linearly, not proportionally, and a line with a free intercept is a fair reading of the rise; but cQED scaling requires the proportionality. g^2 should be proportional to 1/V, through the origin. g^2/(lambda^3/V) runs from 114 (largest V) to 229 ueV^2 per 0.01 (smallest V), and the points scatter beyond their error bars.

**Literature.** The emission values of [17] also give a line with negative intercept [C-001], so the two methods agree on the departure.

**Alternatives.** Error in V (penetration depth, simulation), position or alignment changing with cavity length, scatter. A proportional fit (slope about 181) is much worse: with the plotted error bars, and an assumed error of 20-100 ueV^2 for the p = 26 point, which has none visible, chi^2 is 25 or more for 7 degrees of freedom, against 13 for 6 for the free line. The result leans on that single point at the largest V.

**Standard practice.** Fit through the origin, or state and explain the offset (P-13, P-25).

**Strongest reading.** g^2 increases with 1/V, roughly fourfold while 1/V roughly doubles.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; C-001
- **Would settle it:** A weighted fit with and without intercept, and the source and uncertainty of V.
- **Summary:** A straight line fits only with a large negative intercept; the proportionality expected for g^2 is not shown.

### D-04: Coupling and cooperativity at smallest volume

**Claim (verbatim).** "reaching ℏg ≈ 37 µeV at the smallest mode volume, which corresponds to a mean cooperativity C ≈ 0.2." (Results, p. 6)

**Internal evidence.** Mean area at p = 15 is Lambda = 74.9 +- 4.5 ueV; with kappa = 106 ueV and Eq. (S11) at gamma+gamma* = 250 ueV, g^2 = 1389 ueV^2, g = 37.3 ueV, C = 0.21.

**Literature.** [17] quotes up to 40 +- 10 ueV, but at its smallest volume, p = 14; its four estimates at p = 15 give 27-34 ueV (mean of g^2 gives about 31.5), below the 37 found here [C-001].

**Alternatives.** Baseline bias of order 1% on a 10% dip moves g by several per cent.

**Standard practice.** An uncertainty combining fit, baseline, kappa and linewidth would be expected (P-22).

**Strongest reading.** As written, with an uncertainty of at least a few per cent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4b, S5
- **Summary:** Reproduced from the paper's data with the exact area relation; no systematic uncertainty is given.

### D-05: Which expression gives g

**Claim (verbatim).** "We estimate g from the total area Λ of the two dips in the normalised transmission, deduced from the two-Lorentzian fit (Supplementary Note 4)." (Results, p. 5-6)

**Internal evidence.** The text goes on to the weak-coupling Eq. (4). At p = 15, Eq. (4) gives g^2 = 74.9 x 106/(2 pi) = 1264 ueV^2 (g = 35.6 ueV), while Fig. 4b shows 1380. The full relation, Eq. (S11), gives 1389. The same holds at all eight modes (Eq. 4 is about 2-8% low, the full relation within about 2%). Supplementary Note 4 also ends by saying that Eq. (4) yields the plotted mean squared coupling. Methods, p. 8, says the relation beyond the weak limit is in Supplementary Note 4, which gives Eq. (S11) but not how it was inverted or which linewidth was used.

**Literature.** Not needed.

**Alternatives.** A different kappa could mimic the offset, but not the stated 106 ueV at p = 15.

**Standard practice.** State the inversion and the linewidth assumed (P-14).

**Strongest reading.** g comes from the dip area; the values use the exact relation with gamma+gamma* close to 250 ueV, so they are not independent of the linewidth, although only weakly dependent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 4, Eq. S11, Fig. 4b
- **Would settle it:** State the formula and inputs used for Fig. 4b.
- **Summary:** The plotted values include the finite-cooperativity correction, not the weak-coupling Eq. (4) the text then gives.

### D-06: Agreement with emission-based couplings

**Claim (verbatim).** "The extracted vacuum Rabi couplings are consistent with those deduced on the same quantum dot from its cavity-modified emission spectrum and Purcell-accelerated decay." (Abstract)

**Internal evidence.** Ratios of extinction to emission g from Fig. 4b: 1.01, 1.00, 1.45, 1.31, 0.95, 1.17, 0.99, 1.19 (mean about 1.13).

**Literature.** The stars reproduce the values of [17] (means of the four estimates per mode in its Fig. S14) [C-001, read as the preprint]. Extinction lies above all four estimates at p = 15, 17, 19 and 20 (barely at 17) and inside their spread at the other four modes. [17] quotes 40 +- 10 ueV at p = 14, an uncertainty of 25%; the mean ratio of 1.13 is within that, p = 19 and 20 (1.31, 1.45) are not.

**Alternatives.** The two methods share the dot, the cavity, kappa, V and the model family, so a common error would not show.

**Standard practice.** Show the emission uncertainties in Fig. 4b and state the mean ratio (P-18, P-21). This is a caveat, not a failure of the statement.

**Strongest reading.** As written, at the level of 20-45% in g for individual modes.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; C-001
- **Summary:** Same trend and scale; g agrees within about 20% at six of eight modes, but is 31% and 45% higher at p = 19 and 20.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-04, D-06
- Registry changes made in this phase: none
