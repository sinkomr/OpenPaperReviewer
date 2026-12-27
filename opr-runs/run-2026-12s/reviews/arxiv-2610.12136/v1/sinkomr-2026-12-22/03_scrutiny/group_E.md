# Group E: Below- and above-gap fluence dependence

### E-01: Linear response at low fluence

**Check.** The 0.4 eV HH3 curve rises about 0.7 by 0.5 mJ/cm2 and only about 0.35 more by 1 mJ/cm2; others bend less. Linear holds below roughly 0.5 mJ/cm2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3B
- **Would settle it:** A fit of the initial slope with the fluence range of linearity.
- **Summary:** Linear only at low fluence; several curves bend before 1 mJ/cm2.

### E-02: Saturation near F*

**Check.** All five curves flatten; two decline. The onset is gradual and differs by curve, so the data locate a crossover region, not a sharp common point.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3B
- **Summary:** All five curves flatten or turn over around 1-2 mJ/cm2.

### E-03: Absorption saturation minor

**Claim (verbatim).** "the absorption saturation and excitation-induced dephasing play a minor role in this regime" (Sec. IV (absorption saturation part); SI Sec. 10)

**Internal evidence.** Fig. S14B: the mid-IR signal leaves the low-fluence line near 1 mJ/cm2 and is about 52 percent of it at 4.16 (pixel reading, about +-5 percent). Monotonic rise excludes only complete saturation. From F* to 4.16 the mid-IR signal still roughly doubles (0.47 to 0.92, pixel reading), while the Fig. 3B yields change by about +5 to -25 percent, so pump saturation alone cannot produce the flattening. This registry entry judges the absorption part; the dephasing part is E-04.

**Literature.** dR/R at 0.124 eV is not shown to be linear in carrier density.

**Alternatives.** Sublinear carrier injection would bend the HHG curves in the observed way; the 0.2 eV decline needs a loss term as well, which dephasing supplies.

**Standard practice.** Measure absorbed energy versus fluence (P-12).

**Strongest reading.** Pump absorption saturation alone does not account for the HHG saturation and turnover (Figs. 3B, S14B). That its contribution is minor is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3B, S14B
- **Would settle it:** Absolute absorbed fraction versus fluence, then replot Fig. 3B against absorbed density.
- **Summary:** Saturation cannot be the whole cause, but the control reaches only about half its linear extrapolation, so it is not shown to be minor.

### E-04: Dephasing cannot explain saturation

**Claim (verbatim).** "We therefore conclude that EID at the single-particle level, while successfully capturing the qualitative competition between carrier injection and relaxation, fails to rationalize the saturation dynamics of the below-gap HHG." (SI Sec. 11; Sec. IV)

**Internal evidence.** S15A dashed curves reproduce rise, plateau and turnover; above F* they miss the data by up to about 10 percent, mostly lying above, and the 6200 nm curve deviates in shape. The text calls this severe. The argument from fitted tau decreasing with wavelength rests on differences of 0.08-0.1 in two or three points without uncertainties and on a heuristic expectation. S17 shows peak positions moving with drive energy for one choice of T2, tau_p, alpha, beta. The text contrasts this with a universal F*, but in Fig. 3B the maxima are not at one fluence: about 1.3-1.5 mJ/cm2 for two curves, near 2.3 for two, and one shows no decline.

**Literature.** C-018 attributes pump-dependent HHG in VO2 to dephasing plus a phase transition.

**Alternatives.** Add sublinear carrier density (E-03) to the model; not tried.

**Standard practice.** Fit with measured absorbed density and state residuals and parameter uncertainties (P-2, P-12).

**Strongest reading.** The simplest model leaves a modest residual above F*.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. S15A,C, S17
- **Would settle it:** Global fit with density from measured absorption, with residuals and uncertainties.
- **Summary:** A one-parameter carrier-gain and relaxation model follows the data to roughly ten percent.

### E-05: Reflectivity-HHG correspondence as control

**Claim (verbatim).** "This strong correspondence between transient reflectivity and HHG yield provides a clear demonstration of many-body control over HHG in La2 CuO4 ." (Sec. IV)

**Internal evidence.** Coincidence of a coarsely located F* with broad saturation. The mid-IR response also bends there (S14B).

**Literature.** None.

**Alternatives.** Common cause (carrier density, relaxation) without band reorganization.

**Standard practice.** Vary something that moves one threshold and check the other follows (temperature, pump photon energy) (P-4).

**Strongest reading.** Both observables change character near 1-2 mJ/cm2. The HHG yield is controlled by the pump.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, S14
- **Would settle it:** Show F* and the HHG turnover moving together under a changed condition.
- **Summary:** Two smooth crossovers at a similar fluence do not show that one causes the other.

### E-06: Above-gap insensitive to renormalization

**Check.** Smoothness is seen. Where the yield is already a few percent below F* (for example 0.161 eV HH17) the data cannot show sensitivity either way; HH7 and HH9 give the only real test.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3C, S18
- **Would settle it:** Linear-response check of the orders still well above noise at F*.
- **Summary:** Curves are smooth, but several have decayed to near zero before F*.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03, E-04
- Registry changes made in this phase: none
