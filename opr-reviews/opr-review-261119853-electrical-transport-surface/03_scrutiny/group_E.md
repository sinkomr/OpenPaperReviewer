# Group E: Density and mobility

Passages re-read: Sec. V (pp. 6-7), Fig. 5 inset, Sec. VI (pp. 7-8).

### E-01: RS = 1.18 MOhm and ns/gamma = 5.6e10 m^-2

**Claim (verbatim).** "From the linear fit to Eq. (7) shown by the solid line we determine Rs = 1.18 MΩ and ns/γ = 5.6 × 10^10 m^-2." (Sec. V, p. 6)

**Internal evidence.** Slope = 1/(e ns/gamma) = 1/(1.602e-19 x 5.6e10) = 1.11e8 Ohm Vs/m^2; at mu^-1 = 0.1 Vs/m^2, R = 1.18 + 11.1 = 12.3 MOhm, matching the inset line. No uncertainties are given. ns/gamma scales inversely with the calculated mu^-1 values, hence linearly with the cross section A and inversely with b; in the high-R limit R ~ C^-1/2 (from Eq. 5), so ns/gamma also scales roughly as C^1/2.

**Literature.** With the neon scattering length of the opened sources (0.12-0.127 A, D-05, C-001), A drops ~9-10x and ns/gamma would be ~6e9 m^-2.

**Alternatives.** See D-01 and D-06.

**Standard practice.** Fit uncertainties and sensitivity to fixed inputs (P-16, P-18, P-26).

**Strongest reading.** Under the paper's inputs, the fit gives these values; their absolute scale is uncertain by about an order of magnitude through A alone.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-05
- **Basis:** paper: Fig. 5 inset; C-001
- **Would settle it:** the fit repeated with a justified cross section, with uncertainties on both parameters.

### E-02: Density two orders of magnitude below screening

**Claim (verbatim).** "Using an earlier estimate for γ = 0.29, we estimate the electron density ns = 1.6 × 10^10 m^-2. Surprisingly, this is significantly lower (more than two orders of magnitude) than the density expected from the electric field screening." (Sec. V, p. 6)

**Internal evidence.** 5.6e10 x 0.29 = 1.62e10 m^-2; 2.7e12/1.6e10 = 170. The arithmetic is right. The value rests on a chain: Eq. 5 with assumed V0 (D-01), a T-independent RS (D-06), calculated vapour mobility with a cross section that the opened literature puts ~10x lower (D-05), and gamma taken from helium, where the pool diameter was fitted, applied to a thinner neon sample with a different, unknown pool (A-07). No independent density measurement is offered.

**Literature.** Using the literature scattering length would lower ns further, to ~2e9 m^-2 (C-001, C-002), so the direction of the claim is not weakened by D-05, but its magnitude is not fixed to better than an order of magnitude.

**Alternatives.** (1) The density is normal but Eq. 5 does not measure the sheet resistance (D-01), in which case ns from the slope is meaningless. (2) gamma differs on neon (smaller pool or partial coverage), changing ns proportionally. (3) The signal deficit (45 vs 255 uV) itself suggests a smaller effective coupling area, which the paper does not discuss as an alternative to low density. (4) Bulk charging or trapping (the paper's own explanation, F-01) is one of these, untested.

**Standard practice.** For a tier-3 departure from the usual screening condition, an independent determination of ns (e.g. magnetoconductance, which the paper proposes; P-33) or a direct test of the bulk-charge explanation is what a careful demonstration would include (P-8, P-9). The paper recognises this ("further improvements of the experimental methods are necessary to confirm the results").

**Strongest reading.** Within the paper's model chain, the fitted ns/gamma implies a mobile-electron density far below the screening estimate; this is an indication, not a measurement, and its size is uncertain by at least an order of magnitude.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5 inset; Fig. 4 inset; Sec. V p. 6; C-001
- **Would settle it:** an independent measurement of ns on the same annealed sample, such as magnetoconductance sigma_xx(B).

### E-03: Two other samples 2.2 and 2.4e10 m^-2

**Claim (verbatim).** "Two other solid samples that were investigated showed similarly low densities of 2.2 and 2.4 × 10^10 m^-2." (Sec. V, p. 7)

**Internal evidence.** Only their Argand plots appear (Fig. 4, squares and triangles), which differ in size by up to ~4x from the main sample. Their R(T), fits, thicknesses and V0 assumptions are not given.

**Literature.** Not applicable.

**Alternatives.** Cannot be assessed without the analysis.

**Standard practice.** Replicates should be shown with the same analysis as the main sample (P-15).

**Strongest reading.** Two further samples are reported to give similar values; the evidence is not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. V p. 7; Fig. 4
- **Would settle it:** R(T) and Eq. 7 fits for the two other samples.

### E-04: Mobility 94 m^2/Vs (41, 48 for other samples)

**Claim (verbatim).** "From the estimated value of ns/γ, we find the electron mobility corresponding to the resistance RS to be µ = γ/(ensRS) = 94 m^2/Vs. Two other solid samples that were investigated showed somewhat lower mobilities of 41 and 48 m^2/Vs." (Sec. V, p. 7)

**Internal evidence.** 1/(1.602e-19 x 5.6e10 x 1.18e6) = 94.5 m^2/Vs. Correct. Note that gamma cancels: mu_S = mu_vapour(T) x (R_vapour/RS), so the result is a ratio of the low-T plateau to the vapour-scattering slope, times the calculated vapour mobility. It is therefore directly proportional to the calculated mu_vapour (i.e. to 1/A) and depends on RS, whose level is set by the assumed V0 (D-07).

**Literature.** With A from the opened scattering-length sources (D-05; C-001, C-002), mu would be ~9-10x larger, ~850-950 m^2/Vs. The qualitative statement "high" would survive; the number would not.

**Alternatives.** If the plateau is not a resistance (D-07), RS is not a roughness-limited resistance and mu_S is undefined.

**Standard practice.** Uncertainties and the sensitivity to C, A and b (P-14, P-18); a value far above earlier reports should be accounted for (P-11). The paper does flag the result as needing confirmation.

**Strongest reading.** Under the paper's inputs the roughness-limited mobility comes out at 41-94 m^2/Vs, which is high compared with earlier reports; the value is model-conditional, carries no uncertainty, and would change ~10x with the literature cross section.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. V p. 7; Fig. 4 inset; Eq. 5; C-001
- **Would settle it:** mobility from magnetoconductance (Drude sigma_xx = e ns mu/(1 + mu^2 B^2)), which gives mu without the vapour-scattering calibration.

### E-05: Larger than previously reported

**Claim (verbatim).** "This mobility is significantly larger than previously reported." (Sec. V, p. 7)

**Internal evidence.** The paper's own E-06 shows that with the screening density, as earlier works assumed, its data would give ~0.6 m^2/Vs, below the earlier <= 10 m^2/Vs. The comparison therefore sets a value obtained with a fitted density against values obtained with an assumed screening density; it is not like for like.

**Literature.** Prior values [7, 14, 21, 22, 37] were not opened (C-009, C-013, C-014, C-015, C-016 unverified); the "did not exceed 10 m^2/Vs" benchmark is taken from the paper.

**Alternatives.** The difference may reflect the density assumption, not the surfaces.

**Standard practice.** Comparisons across laboratories should state how conditions and analyses differ (P-31). The paper does note the density dependence (E-06).

**Strongest reading.** Using its fitted density, the paper's mobility exceeds prior values computed with the screening density; whether the surfaces support higher mobility is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: Sec. V p. 7; C-009
- **Would settle it:** re-analysis of earlier data with the same density method, or a direct mobility measurement on both kinds of sample.

### E-06: Screening density would give mobility two orders lower

**Check.** 0.29/(1.602e-19 x 2.7e12 x 1.18e6) = 0.57 m^2/Vs, ~165x below 94. Agrees.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group E summary

- Verdicts: 1 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-04 (F-01, F-04)
- Registry changes made in this phase: none
