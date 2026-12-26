# Phase 3: Group A

### A-01: Magnetic transitions from earlier work

**Check.** Ref. 32 [C-001] (arXiv:2309.08898, full text) reports T_C = 310 K, an AFM-like transition below 50 K and fluctuating moments between 50 and 150 K for Cr2.76Te4 crystals. The same research group grew the crystals used there and here by the same route, but no magnetization of the measured crystal is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Ref. 32 reports both temperatures for this composition.

### A-02: Two exponentials up to 80 K, three above

**Claim (verbatim).** "For T ≲ 80 K, the relaxation dynamics are adequately described by a bi-exponential function … an additional slower component can be resolved above T ∼ 80 K, requiring a tri-exponential description" (p. 7-8)

**Internal evidence.** Fig. S5 overlays both models at 7, 80, 90 and 294 K. At 90 and 294 K the two-exponential curve misses the first few ps. No residuals, R² values (defined in Eq. S10) or parameter correlations are given. At 7 and 80 K (Fig. S5a,b) the three-term curve lies on the two-term curve, so the third term adds nothing there; the structure neither follows is the oscillatory residual. This supports the statement as written.

**Literature.** No source is needed beyond standard fitting practice.

**Alternatives.** The change in the number of resolved components could be a change in the data, or two time constants merging below 80 K (offered in S4). Parameters compared across the 80-90 K model switch can still step for that reason (τ1 goes from about 0.5 to 1.0 ps there); this is judged under B-04.

**Standard practice.** P-14 is met only visually: no residuals or R² are reported, and no fit window or starting values (P-6). These are notes.

**Strongest reading.** A third exponential visibly improves the fit at 90 K and 294 K and not at 7 or 80 K, as the paper says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(a), S5, S12(b)
- **Summary:** Fig. S5 shows the third term adds nothing at 7 and 80 K and is needed at 90 and 294 K; no goodness measure is reported.

### A-03: Single-pulse temperature rise and negligible heating at 294 K

**Claim (verbatim).** "the estimated temperature rise at a fluence of 232 µJ/cm2 is approximately 0.40 K (SM Sec. S6), suggesting that laser-induced heating has a negligible influence on the measured frequency at 294 K." (p. 18)

**Internal evidence.** S6 gives ΔT = 0.40 K at 310 K and 14.23 K at 7 K for 232 µJ/cm². The absorption coefficient, penetration depth, reflectivity and excited mass used are not stated, so the numbers cannot be recomputed. The formula E = FA(1 − exp(−αδ)) with δ the penetration depth (1/α) would absorb a fixed 63 % and omits reflection.

**Literature.** The heat capacity is from Ref. 13 of the SM, not opened.

**Alternatives.** Average heating at 250 kHz is not estimated. With the paper's spot size, F = 232 µJ/cm² is about 6 nJ per pulse (πr²F) and about 1.6 mW. For an assumed absorbed 0.8 mW and a Gaussian spot on a thick sample, ΔT ≈ P/(2√(2π) κσ) with σ = 25 µm is about 6 K at κ = 1 W/(m K) and 1 K at κ = 5 W/(m K). κ of this crystal is unknown to this review.

**Standard practice.** P-15 is not met. This matters little at 294 K and matters at 7 K.

**Strongest reading.** Heating at 294 K is very unlikely to move the frequency.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S6, Table TS2, S2
- **Would settle it:** State the optical constants used and estimate or measure the steady-state spot temperature.
- **Summary:** The 294 K conclusion is plausible; the inputs are missing and cumulative heating is not considered.

### A-04: Two velocity estimates agree

**Check.** Recomputed: f = 20 GHz, n = 2.1, θ = 15° give v = 3.89 km/s; sqrt(3B(1−ν)/(ρ(1+ν))) with B = 43.8 GPa, ν = 0.22, ρ = 6300 kg/m³ gives 3.65 km/s. The second uses CrTe's bulk modulus, Cr2Ge2Te6's Poisson ratio [C-005] and an isotropic approximation for a layered monoclinic crystal of unstated orientation, and the first rests on an n that was not verified (A-06). Agreement shows the order of magnitude is reasonable, not that v is confirmed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 12-13; C-005
- **Would settle it:** Ultrasound or resonant-spectroscopy velocity on the same crystal, or measured n and crystal orientation.
- **Summary:** The agreement is an order-of-magnitude check built from other materials' constants.

### A-05: Reproducibility of the measurements

**Claim (verbatim).** "To verify the reproducibility of the measurements, transient reflectivity data were recorded in two independent runs at each and every temperature across 7 to 350 K" (S2)

**Internal evidence.** Fig. S3 shows two overlapping runs at 7 and 294 K only. At 294 K and 155 µJ/cm² the paper reports the same condition twice more, in the temperature series and the fluence series, and they disagree: τ1 = 1.6 ± 0.3 ps against 0.79 ± 0.08 ps, τ2 = 16.3 ± 0.9 ps against 8.8 ± 1.3 ps, τ3 ≈ 165 against 128 ± 15 ps (Figs. 2 and S16). The pulse extrema A(P1+P2) are about −0.17×10⁻⁶ against +0.55×10⁻⁶ (Figs. S9b and S10b). At 7 K the two series agree (τ2 ≈ 7.6 ps, A ≈ −0.29×10⁻⁶).

**Literature.** Not applicable.

**Alternatives.** Different crystal, spot, day, sample temperature or analysis settings could each explain the difference; the paper does not say which conditions differed.

**Standard practice.** P-8 is not met. A factor of two between nominally identical conditions is larger than the quoted fit uncertainties and sets the real uncertainty of the 294 K values.

**Strongest reading.** Back-to-back repeats within a session overlap at 7 and 294 K. Both 294 K series give times inside the ranges quoted in the abstract, and each series is internally smooth, so the disagreement calls for a stated run-to-run uncertainty; its effect on the sign of the pulse extrema is judged under D-03.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2, S3, S9(b), S10(b), S16
- **Would settle it:** State the conditions of both 294 K data sets and fit them with identical code; show a repeat on a different day or spot.
- **Summary:** Short-term repeats agree, but 294 K values from two series differ by about a factor of two and in the sign of the pulse extrema.

### A-06: Refractive index from reflectivity data

**Check.** The only record found for these authors and volume is a paper titled 'Magneto-optical effect in a single crystal of Cr3Te4' [C-009], which was not opened (hosts blocked). Whether it contains reflectivity from which n ≈ 2.1 at 790 nm follows cannot be judged. Cr3Te4 is also a metal, so the extinction coefficient should be quoted with n. The frequency ratios do not depend on n; the absolute velocity does.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-009
- **Would settle it:** The n and k values at 790 nm and how they were obtained, or an ellipsometry measurement.
- **Summary:** The cited source was not accessible and n has no stated derivation.

## Group A summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
