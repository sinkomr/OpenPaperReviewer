# Group B: Slurry flow and rheology

### B-01: Viscosity changes by more than tenfold

**Claim (verbatim).** "modifying clay slurry viscosity over an order of magnitude" (abstract)

**Internal evidence.** Fig. 1d, read after correcting for the 3D projection: at about 1 1/s the DI slurry is above the NB slurry by about 13–14 times (longest ageing) to 35–40 times (day 1), and above the SA slurry by 45 times or more. Methods (p. 13) give DI about 44 times the yield stress and 67 times the consistency of NB, which agrees in scale. The drip videos (Fig. 1c) show the same ordering. At 4000 1/s the DI/NB ratio is much smaller (see B-05).

**Literature.** Acidification by CO2 changes the rheology of a bentonite drilling fluid [C-007, abstract], but there viscosity rose, in a different formulation. The source says nothing about an effect of this size.

**Alternatives.** Acidification, dissolved salts and cation exchange could change the viscosity (see G-02); these bear on the cause, not on the measured difference. Wall slip in a parallel-plate geometry could lower an apparent viscosity; no gap, roughened plate or slip test is reported. A difference seen also in gravity dripping is unlikely to be slip alone.

**Standard practice.** Replicates and uncertainty are not given (P-7).

**Strongest reading.** CO2-enriched waters give slurries that are more than ten times less viscous than DI slurry at low shear rate.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, p. 13
- **Summary:** The low-shear data show differences well above tenfold; the statement gives no shear-rate condition.

### B-02: Neck-thinning rates

**Check.** The rates order as stated, and Fig. 1c spans (6.48 s DI against about 0.5–0.6 s) agree. No number of drops or uncertainty is given, and three significant figures are not justified by anything shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The ordering is visible in Fig. 1c; uncertainties are absent.

### B-03: Shear thinning

**Check.** All flow curves in Fig. 1d fall steadily with shear rate over 1–4000 1/s. The Herschel–Bulkley parameters are in table S1, not supplied.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1d shows shear thinning for all three.

### B-04: Viscosity rises with ageing

**Claim (verbatim).** "All three slurries show increased viscosities during 30 days of ageing, consistent with continuous clay hydration." (p. 4)

**Internal evidence.** NB and SA rise clearly from day 1. In the SA series the darkest (latest) curve lies below a lighter, earlier one at low shear, so the rise is not monotonic. The DI series changes by less than about a factor of 3. The colour scale does not say which days were measured.

**Literature.** None needed.

**Alternatives.** Water loss from stored samples would also raise viscosity; storage is not described.

**Standard practice.** Sealed storage and replicates (P-7).

**Strongest reading.** Each slurry is more viscous at late times than on day 1; SA passes through a maximum.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d
- **Would settle it:** viscosity at one shear rate plotted against days, with replicates.
- **Summary:** The increase holds from day 1, but the SA series is not monotonic.

### B-05: More than tenfold across the whole range

**Claim (verbatim).** "Across the measured shear-rate range, the NB and SA slurries remain more than an order of magnitude less viscous than the DI slurry." (p. 4)

**Internal evidence.** Contradicted by Fig. 1d at high shear. The plot is drawn in perspective with DI at the back, which moves the DI points up the screen and exaggerates the gap to the eye. Reading marker heights against the cube corners and the labelled ticks, three different fits of the projection give, near 4000 1/s: DI ≈ 0.11–0.25 Pa·s and NB ≈ 0.02–0.075 Pa·s, a DI/NB ratio of 2.6–3.8 for the top (late) curves and 5–8 for day 1. DI/SA is about 3–10 for the top curves and 6–19 for day 1. The curves converge because DI has the steepest slope.

**Literature.** None needed.

**Alternatives.** Reading error: the three fits differ by less than a factor of 1.5 in the DI/NB ratio. A separate rough reading in Phase 7, along the vertical edges of the cube, gave about 2 (late) to 4.5 (day 1). All stay well below 10.

**Standard practice.** A 2D log–log plot with all series on one pair of axes would show this directly (P-6).

**Strongest reading.** The gap exceeds tenfold at low shear rates and shrinks to a few-fold at the highest rates.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1d
- **Would settle it:** the tabulated flow curves.
- **Summary:** Near 4000 1/s the DI slurry is only about 2–8 times more viscous than NB.

### B-06: SA slightly less viscous than NB

**Check.** From Fig. 1d, NB/SA is about 3.5–5 at 1 1/s for the top curves and about 1.3–2.6 at 4000 1/s. "Slightly" describes the high-shear end only. This matters because the paper uses the NB–SA difference to argue about nanobubbles.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d
- **Would settle it:** the tabulated flow curves.
- **Summary:** The ordering holds; at low shear the difference is several-fold.

### B-07: Simulations reproduce three regimes

**Check.** The comparison is in fig. S4 and movies S4–S6, not supplied. The methods show that inflow rates were calibrated per sample and that SA needed an added Maxwell branch, so agreement is partly by construction.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 12–13
- **Would settle it:** fig. S4 with the overlap metrics.
- **Summary:** The validation material is not supplied.

### B-08: Simulations corroborate a microscopic cause

**Claim (verbatim).** "These simulations corroborate that microscopic aqueous environment changes induced by CO2 addition and speciation directly impact slurry characteristics." (p. 4)

**Internal evidence.** The simulations take each slurry's fitted Herschel–Bulkley parameters and calibrated inflow as inputs. They contain no water chemistry or speciation, so they cannot say what caused the difference between inputs.

**Literature.** None needed.

**Alternatives.** Any cause of the measured rheology would give the same simulation.

**Standard practice.** A simulation corroborates a mechanism only if the mechanism enters it (P-5).

**Strongest reading.** Continuum models with fitted rheology can mimic the drip shapes.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 4, 12–13
- **Would settle it:** a model that predicts the rheological parameters from measured water chemistry.
- **Summary:** Speciation does not enter the simulations.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
