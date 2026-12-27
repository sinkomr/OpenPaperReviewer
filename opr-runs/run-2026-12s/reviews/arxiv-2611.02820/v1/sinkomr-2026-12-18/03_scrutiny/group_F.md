# Group F: Monte Carlo results

### F-01: T$_C$ falls with vacancy fraction

**Check.** Fig. 6 shows the ordered region shrinking from T$_{MC}$ ≈ 1.4 at x$_{vac}$ = 0 (reading ± 0.15, where the colour fades) to ≈ 1.1 at x$_{vac}$ = 1/3 and to ≈ 0 near x$_{vac}$ ≈ 0.8. A diluted ferromagnet is expected to behave so. At x$_{vac}$ = 0 the model is the simple-cubic nearest-neighbour Heisenberg ferromagnet, for which I recall T$_C$ ≈ 1.44 J for unit-length spins (recollection, not opened; the benchmark source's abstract does not give the number [C-017]); the figure's ≈ 1.4 is consistent, which suggests the temperature scale in T$_{MC}$ is that of unit spins.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 6 shows T$_C$ falling with vacancy fraction, as expected for site dilution.

### F-02: "linear decrease in average coordination number"

**Claim (verbatim).** "Increasing vacancy fractions leads to a linear decrease in average coordination number, so TC could also be expected to decrease linearly." (Sec. 3.3.1, p. 6)

**Internal evidence.** The model is a bipartite net with all P sites present and a fraction x of R sites vacant. Calculation: a P site has 6(1 − x) R neighbours on average, an R site has 6 P neighbours, so the P-site coordination is linear in x. The average over all sites is 2 × (bonds)/(sites) = 2 × 6N$_R$(1 − x)/[N$_P$ + N$_R$(1 − x)] = 12(1 − x)/(2 − x) (N$_P$ = N$_R$): 6.0 at x = 0, 4.8 at x = 1/3, 3.0 at x = 2/3 and 0.92 at x = 11/12, which is not linear. So the sentence is correct only for the P-site coordination, or if "average coordination number of magnetic sites" means that.

**Literature.** Ref. 16 is cited for mean-field T$_C$ ∝ coordination (not opened, unverified).

**Alternatives.** Not applicable; this is arithmetic.

**Standard practice.** State which coordination number is meant (P-16).

**Strongest reading.** P-site coordination falls linearly in x; the all-site average does not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.3.1 p. 6, Fig. 2; calculation above
- **Would settle it:** a statement of which coordination number is meant.
- **Summary:** Linear for P sites; the average over both sublattices is 12(1 − x)/(2 − x), not linear.

### F-03: Percolation threshold 0.136, vacancy fraction 0.864

**Check.** Ref. 50's abstract gives p$_c$ = 0.198 (first neighbours) and 0.136 (first plus second neighbours) for site percolation on fcc [C-005]. The paper's mapping: the R sublattice is fcc and each R reaches 12 first-neighbour and 6 second-neighbour R sites through a P site (the paper says 18 on p. 8), so first plus second neighbours is appropriate, and 1 − 0.136 = 0.864.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Ref. 50's abstract gives 0.136 for fcc with first plus second neighbours; 1 − 0.136 = 0.864.

### F-04: Mean field without percolation "accounts for the non-linear relationship"

**Claim (verbatim).** "The lack of consideration of percolation in mean field theory accounts for the non-linear relationship between vacancy concentration and T C ." (Sec. 3.3.1, p. 6)

**Internal evidence.** The mean-field T$_C$ for a bipartite nearest-neighbour Heisenberg net scales as $\sqrt{z_P z_R}$ = 6$\sqrt{1 - x}$ (virtual-crystal assumption; my derivation, not in the paper), which is already non-linear in x: ratio to x = 0 of 0.82 at x = 1/3, 0.58 at x = 2/3. The simulated ratio at x = 1/3 is ≈ 1.1/1.4 = 0.79 (readings from Fig. 6, ± 0.1), close to 0.82. The non-linearity at small and moderate x thus does not need percolation; percolation matters near p$_c$ ≈ 0.86, where the simulated order vanishes (no order is seen at 0.833 down to T$_{MC}$ = 0.25 in the paper; a finite 9 × 9 × 9 cell and a floor of T$_{MC}$ = 0.25 limit what that shows). The paper's explanation attributes to percolation a non-linearity that mean-field counting already gives.

**Literature.** Ref. 16 for mean-field T$_C$ ∝ coordination (not opened). Ref. 50 gives p$_c$ [C-005].

**Alternatives.** The mean-field coordination dependence of the two-sublattice net.

**Standard practice.** Compute the mean-field curve and compare it with the simulation (P-7, P-16).

**Strongest reading.** Percolation explains the loss of order at very high x$_{vac}$; the curvature at moderate x$_{vac}$ is already present in mean-field counting. The side explanation has no effect on any conclusion.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.3.1 p. 6, Fig. 6; calculation above
- **Would settle it:** overlay the mean-field curve 6$\sqrt{1 - x}$, scaled at x = 0, on the simulated T$_C$(x).
- **Summary:** The curvature of T$_C$(x) is already in mean-field coordination counting; percolation is needed only near p$_c$.

### F-05: Essentially no difference between random and correlated vacancies

**Claim (verbatim).** "There is essentially no difference between the random and correlated vacancies cases" (Sec. 3.3.2, p. 7; Fig. 7a,b)

**Internal evidence.** In Fig. 7b the order-parameter curves overlap at T$_{MC}$ ≤ 0.9 and ≥ 1.3 within the symbol size. In the enlarged window φ differs by ≈ 0.03 at T$_{MC}$ ≈ 1.1 (random ≈ 0.25, correlated ≈ 0.22, ± 0.02) and by ≈ 0.05 at T$_{MC}$ ≈ 1.16 (0.15 against 0.10) (readings from the 300 dpi crop), and H$_{tot}$ differs by up to ≈ 0.05 at T$_{MC}$ ≈ 1.1 (−1.0 against −0.95, ± 0.02). These are the largest differences, in the critical region, and the paper reports them next in the text. The statement is therefore correct for A = 1, logB = 0.25, x$_{vac}$ = 1/3 away from the transition, with a small difference at the transition.

**Literature.** Not applicable.

**Alternatives.** The correlated ensemble at these parameters may be only weakly different from random: no pair statistic, Warren–Cowley parameter or calculated diffuse scattering of the configurations is given (E-01).

**Standard practice.** Quantify the degree of correlation of the correlated ensemble when claiming it has no effect (P-20, P-28).

**Strongest reading.** For one parameter set, away from T$_{MC}$ ≈ 1.1 the random and correlated ensembles give indistinguishable φ and energy; near the transition φ differs by ≈ 0.03–0.05.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7a,b, Sec. 3.3.2 p. 7
- **Summary:** Fig. 7a,b overlap away from the transition and differ by ≈ 0.03–0.05 in φ at it.

### F-06: Vacancy distribution "does not impact magnetic order for Co[Cr]$_{2/3}$"

**Claim (verbatim).** "suggesting that vacancy distribution does not impact magnetic order for Co[Cr]2/3 ." (Sec. 3.3.2, p. 7)

**Internal evidence.** Rests only on F-05. It is stated for Co[Cr]$_{2/3}$, whose vacancy correlations are unknown (E-01, A-05), in a model with one exchange constant. "Suggesting" is a hedge.

**Alternatives and practice.** As F-05 and F-10.

**Strongest reading.** In this model, with this assumed ensemble, vacancy arrangement has little effect except near the transition.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7a,b, Sec. 3.3.2 p. 7
- **Would settle it:** see F-10.
- **Summary:** Hedged statement for the real compound, resting on one model ensemble with assumed parameters.

### F-07: Small differences for all A, notable only near the transition

**Claim (verbatim).** "For all values of A tested, the difference between the onset of magnetic order observed for random and correlated vacancies remains small, with the only notable differences seen near the transition (Fig. 7(c))." (Sec. 3.3.2, p. 7)

**Internal evidence.** Fig. 7c right panel: at T$_{MC}$ ≈ 1.1 the φ values for A = 0.25–1.5 span ≈ 0.20 to ≈ 0.27 (± 0.02), against 0.25 for random: the spread is ≈ 0.07 where the local slope is dφ/dT$_{MC}$ ≈ −2 (readings: φ ≈ 0.46 at T$_{MC}$ = 1.0 and ≈ 0.10 at 1.16, ± 0.02), i.e. a shift in the transition's position of ≈ 0.07/2 ≈ 0.035 T$_{MC}$ (≈ 3 % of T$_{MC}$ ≈ 1.1; calculation from readings, ± 40 %). That is small. No T$_C$ is extracted, no uncertainty is drawn, and only logB = 0.25 and one cell size (9 × 9 × 9, 2916 P sites) are shown, so "small" is correct for what was run.

**Alternatives.** Finite-size rounding of a transition in a system of 5832 sites (4860 spins at x = 1/3: 2916 P + 1944 R) hides shifts below roughly the rounding width.

**Standard practice.** Extract T$_C$ via Binder cumulants or susceptibility maxima with several L and quote uncertainty (P-28) [C-016, unverified].

**Strongest reading.** At logB = 0.25 and x = 1/3, the A-dependent shift of the transition is of the order of 3–4 % of T$_{MC}$ (≈ 0.035) at the resolution of a single 9 × 9 × 9 cell.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7c, Sec. 3.3.2 p. 7
- **Summary:** For A = 0.25–1.5 at logB = 0.25 the curves differ by ≲ 0.07 in φ near the transition and overlap elsewhere.

### F-08: A weak A-dependence "related to the PBA chemistry"

**Claim (verbatim).** "This suggests that magnetic ordering behaviour in PBAs at the transition may be impacted (if only extremely weakly) by the specific vacancy distribution and is therefore related to the PBA chemistry." (Sec. 3.3.2, p. 7)

**Internal evidence.** The effect is the ≈ 0.07 spread of φ in F-07, with no T$_C$, no standard error drawn, a single size and a single logB. Whether the A-ordering of the curves is statistically significant is not shown. The link "therefore related to the PBA chemistry" interprets A (a ratio of two effective vacancy interactions in the model of Ref. 27) as a chemical property, which is plausible for A as defined by the paper (centrosymmetric P sites favoured at small A, Jahn–Teller) but is not tested here.

**Strongest reading.** A small, monotonic dependence of φ on A near the transition is visible in the figure; its significance and chemical meaning are not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7c, Sec. 3.3.2 p. 7
- **Would settle it:** T$_C$(A) with error bars from several system sizes.
- **Summary:** A weak trend is visible; significance and "chemistry" interpretation are not shown.

### F-09: Robustness due to high connectivity of superexchange pathways

**Check.** The argument is qualitative: each R site connects to six P sites and through them to 18 further R sites (p. 8), so removing one-third of R sites at random or with correlation leaves many paths. A sharper statement follows from the model's mean-field limit: with nearest-neighbour exchange, the mean coordination numbers (6(1 − x) for P, 6 for R) are fixed by x and independent of the arrangement, so a mean-field T$_C$ is independent of the correlations, and differences arise only from fluctuations, which matter near p$_c$ (0.864) or when exchange varies by site. This is consistent with the paper's result and its explanation ("likely").

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A hedged connectivity explanation, consistent with mean-field arguments for a nearest-neighbour model at x = 1/3.

### F-10: "robust to the extent and nature of vacancy correlations, with only minor effects noticeable in the critical region"

**Claim (verbatim).** "This model shows that magnetic ordering is robust to the extent and nature of vacancy correlations, with only minor effects noticeable in the critical region" (Abstract; Sec. 4 p. 7–8)

**Internal evidence.** What is shown: x$_{vac}$ = 1/3; ensembles generated at logB = 0.25 with A from 0.25 to 1.5 (Fig. 7c), and one ensemble at (A, logB) = (1, 0.25) against random (Fig. 7a,b); 9 × 9 × 9 cells; 30 configurations. Gaps against the wording: (i) "extent" — logB is the effective temperature of the vacancy ensemble (B = T/J$_2$, p. 3), so the strength of correlation is set by it; it is held at 0.25 while the paper itself quotes 0.1 and 0.4 for two samples of one compound (p. 7). (ii) The degree of correlation of the generated configurations is not quantified, so it is not known how far "correlated" is from "random" at logB = 0.25 (B = 10$^{0.25}$ ≈ 1.8 if logB is base 10, which I assume; larger B is a hotter, less correlated ensemble per the paper's own convention). (iii) No T$_C$, no finite-size scaling and no uncertainty is given, so "minor" is by eye (φ differences ≈ 0.03–0.07 near the transition, F-05, F-07). (iv) One exchange constant, nearest neighbours only, equal J on all bonds; the paper itself states (p. 8) that Co$^{II}$ coordination near vacancies could alter the exchange and so make the magnetism depend on the vacancy distribution, and leaves it to future work. (v) The model result is expected: mean coordination is fixed by x (F-09), so the tested question is whether fluctuations matter at x = 1/3, far from p$_c$.

**Literature.** Ref. 27's abstract supports the simple vacancy model [C-003]. Its arXiv preprint (v1, read in Phase 7) states that the diffuse scattering and the vacancy-network topology are "an extremely sensitive function of J′ and T′", that T′ reflects synthesis conditions (the same composition gives different T′), and that low T′ stabilises "uniform vacancy-networks and/or phase segregation": ensembles at stronger correlation than logB = 0.25 differ qualitatively from the one tested, so logB cannot be treated as inconsequential for "extent". Refs. 18 and 29 (abstracts) support hydration- and coordination-dependent exchange in Co–Cr PBAs [C-004, C-009], which is outside the model.

**Alternatives.** The observed robustness could reflect (a) genuine insensitivity of a nearest-neighbour Heisenberg net far from percolation, (b) weak correlation in the sampled ensembles, or (c) finite-size rounding hiding small shifts. The paper does not separate them.

**Standard practice.** Span the parameter that sets the extent of correlation, quantify the correlation in the ensembles, and extract T$_C$ with uncertainties (P-28, P-30).

**Strongest reading.** In a nearest-neighbour Heisenberg ferromagnet with one-third R vacancies on a 9 × 9 × 9 cell, ensembles from Ref. 27's vacancy model at logB = 0.25 and A = 0.25–1.5 give φ(T) within ≈ 0.07 of random, differing only for 1.0 ≲ T$_{MC}$ ≲ 1.2. "Extent" and "nature" are only partly spanned: nature through A, extent not at all.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7, Sec. 3.3.2 p. 7, Sec. 2.5.1 p. 3, Sec. 4 p. 8; C-003
- **Would settle it:** φ(T) and T$_C$ (Binder cumulant, several L) for a grid in logB (including 0.1–0.4 and stronger correlation) and A, with a measure of vacancy correlation for each ensemble.
- **Summary:** Shown at one logB and one size with no T$_C$; "extent" is not varied and "minor" is by eye.

## Group F summary

- Verdicts: 5 Supported (F-01, F-03, F-05, F-07, F-09), 5 Partially Supported (F-02, F-04, F-06, F-08, F-10), 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-05 (F-06, G-04), F-07 (F-08, F-10), F-10 (G-01, G-02, G-03)
- Registry changes made in this phase: none
