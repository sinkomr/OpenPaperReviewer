# Group D: Linewidths

Re-read for this group: p. 4, Fig. 4 (rendered and viewed), Fig. 3c, Methods Eq. 2, SI III E.

### D-01: Relative-energy width grows on cooling

**Claim (verbatim).** "the width along the relative-energy direction (anti-diagonal, Fig. 4(e)) increases substantially upon cooling" (p. 4)

**Internal evidence.** Fig. 4a–c contours are visibly more elongated along the anti-diagonal at 8.5 K than at 70 K. Fig. 4e: normalized anti-diagonal cuts with about 14 meV point spacing; at ±15 meV the 8.5 K points are about 0.55–0.6 of the peak, the 70 K points about 0.3; at ±30–55 meV the 8.5 K points stay near 0.2–0.25 while the 70 K points fall to about 0.05. Fig. 4f gives FWHM ≈ 23 ± 2, 16 ± 2, 13.5 ± 1 meV. So the difference in these datasets is larger than the plotted errors. Weaknesses: (1) the 70 K and 30 K widths are close to the point spacing, so they rest on one or two points per side; (2) the Lorentzian has no constant term, while P(2) has a positive noise floor (Fig. 3c: about 1 against a peak of about 7.5 at 8.5 K, i.e. about 0.13 of the peak); a floor that differs in relative size between datasets changes the fitted width; (3) error bars are fit-covariance errors, not the bootstrap used in Fig. 3c; (4) all three temperatures are below Tc, and the order of measurement, surface age and counts per temperature are not given (P-40, P-44); (5) one sample.

**Literature.** Not applicable.

**Alternatives.** Surface ageing during a cooling sequence (would broaden later datasets); different statistics and noise floor between datasets; fit artefacts from the missing background term. The diagonal widths (Fig. 4d) do not change, which argues against a noise-floor artefact affecting both directions equally, but the anti-diagonal and diagonal cuts sample different bins, so it does not exclude it.

**Standard practice.** Fits with a background term and resolution convolution, bootstrap errors, residuals, and stated measurement order; ideally a repeat at 70 K after 8.5 K (P-34 to P-37, P-40).

**Strongest reading.** In these three datasets the fitted anti-diagonal width of P(2) is larger at 8.5 K than at 30 and 70 K; that this is an intrinsic, reversible temperature dependence is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a–f; Fig. 3c
- **Would settle it:** the anti-diagonal width at 70 K re-measured after the 8.5 K data on the same cleave, fitted with a background term and bootstrap errors.

### D-02: Total-energy width nearly unchanged

**Check.** Fig. 4d shows the three normalized diagonal cuts and their Lorentzian fits almost on top of each other; this is what the claim says. No diagonal FWHM values or uncertainties are quoted (P-21), and the diagonal width may be resolution-limited at all three temperatures, which would make it insensitive to changes; but the claim is only that it does not change, and that is shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-03: FWHM from about 12 meV at 70 K to 23 meV at 8.5 K

**Claim (verbatim).** "Lorentzian fits to the experimental cuts yield a relative-energy full width at half maximum that increases from approximately 12 meV at 70 K to 23 meV at 8.5 K, as shown in Fig. 4(f)." (p. 4)

**Internal evidence.** Fig. 4f reads about 23 meV at 8.5 K, as stated, but about 13.5 meV (error ≈ ±1) at 70 K, not 12. The 30 K point is plotted near 33 K. The widths are widths of P(2), which is close to the square of the excess-coincidence rate (Eq. 2). For a Lorentzian rate of FWHM W, its square has FWHM W·√(√2 − 1) ≈ 0.64 W; so the excess-coincidence widths would be about 21 meV (70 K) and 36 meV (8.5 K). The 70 K value is then about what the stated per-electron resolution of 15 meV gives along E− (√2 × 15 ≈ 21 meV), i.e. resolution-limited, and the 8.5 K width exceeds it. The paper does not make this conversion or quote the resolution along E−. The fit is not convolved with the resolution (P-37).

**Literature.** Not applicable.

**Alternatives.** As D-01.

**Standard practice.** Quote values as plotted, with errors; fit a resolution-convolved lineshape (P-3, P-37).

**Strongest reading.** Fitted P(2) anti-diagonal FWHM ≈ 13.5 ± 1 meV at 70 K and ≈ 23 ± 2 meV at 8.5 K (fit-covariance errors).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; Fig. 4f
- **Would settle it:** the fitted values with uncertainties in a table, and the corresponding widths of the excess-coincidence rate.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01 (E-01 to E-04, E-08)
- Registry changes made in this phase: none
