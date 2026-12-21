# Group C: Specific heat and magnetic entropy

Passages re-read: p. 4–5 (specific-heat paragraphs, Eqs. (1)–(4)); Fig. 3(a) at 110 dpi and Fig. 3(b) cropped at 400 dpi.

### C-01: Dulong–Petit value at 250 K

**Check.** With N = 53 atoms per formula unit, 3NR = 3 × 53 × 8.314 = 1322 J mol⁻¹ K⁻¹. The curve in Fig. 3(a) reaches ≈ 1180 J mol⁻¹ K⁻¹ at 250 K, about 89 % of the limit, as expected for a Debye temperature near 480 K. The paper's own fit parameters give 1175 J mol⁻¹ K⁻¹ at 250 K (reviewer's evaluation of Eqs. (1)–(3)), so text, figure and fit agree. "Close to" is fair for a curve still rising.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 3NR is 1322 J/(mol K); the measured ≈ 1180–1200 at 250 K is 89–91 % of it and matches the paper's fit.

### C-02: Peak at 19 K as second-order antiferromagnetic ordering

**Claim (verbatim).** "shaped peak at ∼ 19 K corresponds to the second-order long range AFM ordering, which is consistent with the magnetic and resistivity measurements" (p. 4; Fig. 3(a))

**Internal evidence.** The peak (≈ 590 J mol⁻¹ K⁻¹ at ≈ 18.7 K) coincides with the cusp in M(T) and the kink in ρzz(T). Fig. 3(b) shows a tail of Cmag/T above the peak, out to ≈ 40 K, and a gradual rise below it, the asymmetric shape of a continuous transition with short-range correlations above T_N. ZFC and FCW magnetization coincide at 500 Oe (Fig. 2(a)), so there is no thermal hysteresis at low field.

**Literature.** None cited.

**Alternatives.** A weakly first-order transition would also give a sharp peak; the relaxation method used by a PPMS smears latent heat, and no warming/cooling comparison of the specific heat is shown. The peak in Fig. 3(a) is narrow. The absence of magnetic thermal hysteresis argues against a strongly first-order transition.

**Standard practice.** Several probes at the same temperature (P-12): done. The order of the transition would be settled by heat-pulse analysis across the peak.

**Strongest reading.** The peak marks the bulk magnetic ordering seen in the other probes, with the shape of a continuous transition. The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a), (b); Fig. 2(a), (d)
- **Summary:** The specific-heat peak coincides with the magnetic and transport anomalies and has the asymmetric shape of a continuous transition; the order is inferred from shape alone.

### C-03: Debye–Einstein fit parameters

**Claim (verbatim).** "The fitted curve in the paramagnetic regime yields m = 0.82, θD = 484.2 K, θE = 124.7 K, and γ = 146 mJ mol−1 K−2." (p. 4)

**Internal evidence.** Evaluating Eqs. (1)–(3) with these values and N = 53 gives 490, 924 and 1175 J mol⁻¹ K⁻¹ at 80, 150 and 250 K, which matches the red curve in Fig. 3(a). The numbers are therefore the parameters of the plotted fit. No uncertainties or correlations are given. Above 80 K the term γT is 12–37 J mol⁻¹ K⁻¹, 2–3 % of the total, so a four-parameter fit there cannot separate it from small changes in θD, θE and m. The fit lies visibly below the data between ≈ 20 and ≈ 70 K, and the derived Smag decreases slightly above ≈ 45 K (Fig. 3(b)), which means the fitted curve exceeds the data there.

**Literature.** [27], cited for the weighting, was not opened.

**Alternatives.** Any magnetic (crystal-field) contribution above 80 K is absorbed into the fitted parameters. γ = 146 mJ mol⁻¹ K⁻² (24 mJ per mol Tb) would be a strongly enhanced electronic term; a fit above 80 K is not evidence for that.

**Standard practice.** γ from C/T versus T² at low temperature in a non-magnetic analogue, and the lattice term from that analogue (P-27, P-10).

**Strongest reading.** These are the parameters of an empirical curve that describes Cp above 80 K. γ is not a measured Sommerfeld coefficient.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(a), (b); Eqs. (1)–(3)
- **Would settle it:** the specific heat of Y6Ti4Al43 or Lu6Ti4Al43, or fit uncertainties with γ fixed from low-temperature data.
- **Summary:** The values reproduce the plotted fit, but γ cannot be determined from a fit above 80 K where it is 2–3 % of the signal, and no uncertainties are given.

### C-04: Magnetic entropy at T_N

**Claim (verbatim).** "reaches approximately 6Rln(3) at TN" (p. 4; Fig. 3(b))

**Internal evidence.** 6R ln 3 = 54.8 J mol⁻¹ K⁻¹. Fig. 3(b) shows Smag ≈ 50 ± 1 at the peak (where the paper draws its dashed line) and ≈ 56 just above it, so the stated value lies inside the step at T_N; in units of 6R the reading at the dashed line is ln 2.7. The integral is consistent with the plotted Cmag/T (area under the curve to T_N ≈ 50). The value depends on the lattice subtraction (C-03), which under-estimates the lattice term below ≈ 70 K if anything, and on the extrapolation of Cmag/T from 2 K to 0, which is small. No uncertainty is given (P-4).

**Literature.** Not applicable.

**Alternatives.** A different lattice estimate would move the value by a few J mol⁻¹ K⁻¹, not across the gap to 6R ln 2 = 34.6 or to 6R ln 13 = 128.

**Standard practice.** A non-magnetic reference for the lattice term (P-27); its absence limits the precision, not the statement.

**Strongest reading.** Smag(T_N) ≈ 50–56 J mol⁻¹ K⁻¹, that is 6R ln(2.7 to 3.1): the claim as written, with "approximately" doing some work.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b)
- **Summary:** The plot gives 50–56 J/(mol K) across the transition against 54.8 for 6R ln 3; the subtraction adds an unquantified few-percent uncertainty.

### C-05: Higher crystal-field levels thermally inaccessible up to 50 K

**Claim (verbatim).** "the entropy does not reach the expected value of 6Rln(13), confirming that higher-lying CEF levels are thermally inaccessible within this temperature range [28, 29]" (p. 5; Fig. 3(b))

**Internal evidence.** Smag levels off at ≈ 84 J mol⁻¹ K⁻¹ by ≈ 42 K, 66 % of 6R ln 13 = 128, or 6R ln 5.4. That the plotted entropy stays below 6R ln 13 is correct. The plateau, however, is partly built into the method: the lattice curve is a free fit to the total specific heat above 80 K, so any magnetic contribution there is counted as lattice, and Cmag is forced towards zero as the fit range is approached. The slight decrease of Smag above ≈ 45 K shows the subtraction is already over-correcting. Between T_N and 40 K the plotted Cmag/T is not zero, so levels beyond the lowest group are being populated in that range.

**Literature.** [28] and [29] were not opened; they concern other Tb compounds.

**Alternatives.** Crystal-field levels at 50–150 K giving a Schottky contribution that the Debye–Einstein fit has absorbed. Nothing in the paper distinguishes this from levels that lie much higher.

**Standard practice.** Subtraction of a non-magnetic isostructural reference, which leaves the Schottky term visible (P-6, P-27).

**Strongest reading.** About two thirds of the full J = 6 entropy is recovered by 40 K with this subtraction, so the multiplet is split on a scale larger than T_N. Where the remaining levels lie is not determined.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a), (b); p. 4 (fit above 80 K)
- **Would settle it:** the specific heat of a non-magnetic analogue subtracted from the data up to 250 K.
- **Summary:** The entropy does stay below 6R ln 13, but a lattice curve fitted to the total above 80 K removes any higher-temperature magnetic contribution by construction, so "confirming" is too strong.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
