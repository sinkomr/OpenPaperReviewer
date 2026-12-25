# Phase 3: group D, Effective model against data

### D-01: Eq. (6) describes the k.p levels

**Check.** Fig. 4a: points lie on the curves for five pairs; the parameters come from the two limits, so intermediate dV is a real test. Small departures appear only for the lowest pair at large dV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Curves follow the points across the computed range.

### D-02: Isoparity crossover in k.p

**Check.** alpha/s = 0.38/0.35 = 1.09 meV, matching the quoted 1.1 meV; Fig. 4b points follow the curves.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Agreement is visible and the 1.1 meV crossover recomputes.

### D-03: Single scale factor fits all transitions

**Claim (verbatim).** "we find that the single value s = 0.47 fits well for all transitions" (Sec. II.C, p.8)

**Internal evidence.** The overlaid lines of Fig. 4c track the bright ridges at large |u| by eye. No residual, uncertainty on s or fitting procedure is given.

**Literature.** Not applicable.

**Alternatives.** Unequal or u-dependent cross-capacitances could give different slopes within the reading precision.

**Standard practice.** Extracted transition positions with residuals (P-3).

**Strongest reading.** One slope gives a visually good overlay.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Would settle it:** Plot transition positions and residuals against the model.
- **Summary:** Visual agreement only; no residuals or uncertainty on s.

### D-04: Fitted offset and half-splitting against theory

**Claim (verbatim).** "we find nj = (2.15 ± 0.05) × 1011 cm−2 and α̃j = (0.10 ± 0.02) × 1011 cm−2 . (The theoretical predictions are 12 eB/h" (Sec. II.C, p.8)

**Internal evidence.** eB/h = 0.181e11 cm^-2 at 0.75 T, so 12 eB/h = 2.18e11 and eB/2h = 0.091e11 (recomputed). Consecutive transitions at nu = 11.5 and 12.5 are, by state counting, at n = 11.5 eB/h and 12.5 eB/h for any splitting large enough to resolve them; their mean is 12 eB/h and half their difference eB/2h. The density scale is itself fitted to the transitions j + 1/2 on P-Q (SI C).

The paper itself gives 12 eB/h and eB/2h as the theoretical values (p.8), so the numbers are a consistency check, not evidence for the mechanism.

**Literature.** Not needed: state counting.

**Alternatives.** Any mechanism that resolves both transitions, whatever its energy, gives the same nj and alpha~_j.

**Standard practice.** A test needs a quantity that depends on the splitting energy (P-13).

**Strongest reading.** The calibration is self-consistent: resolved transitions on P-Q are spaced by one level degeneracy.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II.C, p.8; SI C, p.12
- **Would settle it:** An activation gap or field and temperature dependence of the odd plateaus.
- **Summary:** The agreement follows from level counting and the calibration, so it does not test the model.

### D-05: The model fits the data and establishes the picture

**Claim (verbatim).** "The perturbative model fits accurately to the experimental conductance map, establishing the following physical picture" (Sec. I, p.2)

**Internal evidence.** Eq. (9) is written by analogy with Eq. (6) in density, not derived from it (p.7). nj and alpha~_j are read from the intercepts on P-Q and s from the slopes; the curvature between is the only remaining shape test, judged by eye. In the authors' favour, the intercepts agree with level counting and one s serves all pairs; but then any coupling that resolves a pair gives much the same curve. The k.p alpha and s (in meV) are not compared quantitatively, and the paper says the two energy values cannot be compared directly (p.8).

**Literature.** Zyuzin and Burkov [C-001] support the qualitative picture for hybridized films.

**Alternatives.** Any two-branch anticrossing with the same intercepts and asymptotes, from tunnelling or interactions, would overlay similarly.

**Standard practice.** Fit residuals, and a parameter-free comparison using k.p densities with realistic electrostatics (P-15).

**Strongest reading.** A two-branch anticrossing form is consistent with the measured map, and the k.p calculation independently predicts resolved pairs at equal density.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; Eq. (9); SI C
- **Would settle it:** Overlay k.p transition positions computed with self-consistent electrostatics, with no parameters taken from the map.
- **Summary:** The fit reproduces the topology of the map but its parameters are read from the same map.

### D-06: Isoparity extracted from the experiment

**Claim (verbatim).** "We determine ⟨P̃z ⟩ as function of u indirectly from the fit parameters α̃j and s, using the identity" (Sec. II.C, p.8)

**Internal evidence.** Eq. (8) is an identity for energies, <P> = alpha/sqrt(alpha^2 + beta^2). Replacing them by densities assumes a fixed proportionality between density splitting and energy splitting. At u = 0 the density splitting is eB/2h however small alpha is (D-04). With DOS = 0.104e11 cm^-2/meV (p.8), eB/2h corresponds to 0.87 meV, half the mean level spacing, against the k.p alpha of 0.38 meV.

**Literature.** Fig. 4b validates Eq. (8) in energy only, inside k.p.

**Alternatives.** The colour scale of Fig. 4c would look the same for any splitting resolved at u = 0 with the same slopes.

**Standard practice.** An energy-sensitive measurement, or a density-to-energy map from the calculated density of states.

**Strongest reading.** eB/(2hs) sets the imbalance at which the fitted hyperbola turns into its asymptote; it is not a measured isoparity.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (8), Eq. (9), p.8
- **Would settle it:** Compute transition densities against u from k.p and compare the curvature near u = 0 for different alpha.
- **Summary:** Density half-spacing is fixed by counting, so it carries no information on the energy ratio.

### D-07: Crossover imbalance and gate voltages

**Claim (verbatim).** "Averaging over all fitted transitions, we find u× = (0.23 ± 0.03) × 1011 cm−2" (Sec. II.C, p.8)

**Internal evidence.** alpha~/s = 0.10/0.47 = 0.21e11 for the highlighted pair and eB/(2hs) = 0.19e11, compatible with 0.23 ± 0.03. The gate changes recompute: dVtg = 0.23/(0.5 x 1.86/0.173) = 43 mV and dVbg = 0.23/(0.5 x 1.86/6.6) = 1.63 V.

**Literature.** Not applicable.

**Alternatives.** Because alpha~ is eB/2h, u_x is predicted to be proportional to B whatever the tunnelling strength.

**Standard practice.** Test the B dependence with the 1 T and 2 T maps already measured.

**Strongest reading.** The curvature region of the density-space fit has half-width about 0.2e11 cm^-2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-06
- **Basis:** paper: p.8; SI C
- **Would settle it:** u_x at 0.75, 1 and 2 T compared with eB/(2hs) and with k.p.
- **Summary:** A geometric scale of the fitted curves, not a measured mixing crossover.

### D-08: Energy scale and density imbalance equated

**Claim (verbatim).** "The crossover between the regimes is gradual and lies at an energy scale of ∼ 1 meV, or equivalently, at a density imbalance of ∼ 0.2×1011 cm−2 ." (Sec. III, p.8)

**Internal evidence.** 1 meV can be read as the k.p potential drop at crossover (1.1 meV), supported as a calculation (D-02), or as the constant-density-of-states conversion of alpha~_j, (1.0 ± 0.2) meV, which the paper says cannot be directly compared (p.8). The density value comes from D-07, which is set by eB/(2hs). No step links dV to u: the potential drop was not computed for the measured densities (linear V(z), no self-consistent solver, SI D).

**Literature.** Not applicable.

**Alternatives.** The equivalence could hold by coincidence or not at all.

**Standard practice.** Self-consistent electrostatics would give dV(u).

**Strongest reading.** k.p puts the crossover at a potential drop near 1 meV for one level pair.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-07
- **Basis:** paper: p.7 (1.1 meV), p.8
- **Would settle it:** Schrodinger-Poisson calculation of dV against u.
- **Summary:** The k.p potential crossover and the density-fit scale are not shown to be the same point.

### D-09: Transitions accurately predicted

**Claim (verbatim).** "The experimentally observed pattern of Hall plateau transitions in the topological surface state regime (region II) can be accurately predicted with our simple perturbative model" (Sec. III, p.8)

**Internal evidence.** Parameters nj, alpha~_j and s are obtained from the data being described (p.8).

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Reserve 'predicted' for parameters fixed independently.

**Strongest reading.** The pattern can be described by the model with fitted parameters.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II.C, p.8
- **Would settle it:** As for D-05.
- **Summary:** It is a fit to the same data, not a prediction.

## Group D summary

- Verdicts: 2 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
