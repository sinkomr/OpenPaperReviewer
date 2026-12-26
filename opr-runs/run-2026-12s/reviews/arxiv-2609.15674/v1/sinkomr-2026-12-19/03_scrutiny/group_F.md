# Group F: Data processing

### F-01: Band-stop filtering leaves the line shapes unaffected

**Claim (verbatim).** "We therefore remove the modulation with narrow band-stop filters applied in the Fourier domain, suppressing only the components at the interference frequency and its second harmonic while leaving the D0 X line shapes unaffected as shown in Fig S1." (SI, p. 8)

**Internal evidence.** Fig. S1c shows the unfiltered trace with a peak at ≈1700 µeV of height ≈0.96 and a fringe ripple of ±0.15–0.2, and the filtered trace with the peak at ≈0.74 ± 0.03: the peak amplitude is lowered by about a quarter and the line is visibly modified (the filtered peak has a right-hand shoulder). The statement that the line shape is "unaffected" is therefore not what the figure shows. Part of the reduction is legitimate if a fringe maximum sat on the peak. The bands are 0.003–0.006 and 0.007–0.010 µeV^-1; for a Lorentzian of FWHM Γ the Fourier amplitude falls as exp(−πΓf), which at Γ = 140 µeV is 0.27 at 0.003 and 0.07 at 0.006 µeV^-1, so the notch removes 7–27 % of the line's own spectral content. A numerical test (Lorentzian FWHM 140 µeV, hard notches, 2000–4000 µeV window; my calculation, sensitive to window and edge treatment) lowers the peak by about 25 % (0.74–0.76 of the original for windows of 3000–12000 µeV, repeated in Phase 7) and raises the apparent half-maximum width from 140 to about 250 µeV (ringing from the removed band; indicative only). A crude re-read of Fig. S1c gives a peak of 1.00 → 0.75 and a half-maximum width of ≈310 → ≈350 µeV above an assumed baseline of 0.2, in the same direction. The fringe period (222 µeV) is close to the line width, which is why the two cannot be separated cleanly. No unfiltered fit and no filter-robustness test is shown, and the filter was applied to B only.

**Literature.** none needed (P-24; my numerical test is unverified against a source).

**Alternatives.** An alternative is to fit the fringe (sinusoid plus harmonic) simultaneously with the line, or to average over wavelength.

**Standard practice.** Fits with and without the filter, and variation of the stop bands (P-9, P-10).

**Strongest reading.** The fringe is identified and removed; the filter changes the peak height and probably its width, so the quoted B width (140 µeV lower limit) and the B–C comparison depend on a processing step whose effect is not quantified; the existence of the resonance and its ≫bulk width do not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S1c, SI p. 8
- **Would settle it:** the fit of B's unfiltered spectrum with a fringe model, and fit widths as a function of the filter bands.
- **Summary:** Fig. S1c shows the filter lowers the peak by about a quarter, so the line shape is not unaffected and the B width depends on it.

### F-02: Fringe period consistent with the handle wafer

**Check.** The fringe frequency 0.0045 µeV^-1 is a period of 222 µeV. The free spectral range of a slab is hc/(2 n_g L); with n_g = 3.8 and L = 725 µm it is 1239.84 eV nm / (2 × 3.8 × 7.25×10^5 nm) = 225 µeV, and L = 1239.84 eV nm/(2 × 3.8 × 222×10^-6 eV) = 734 µm, matching the stated ≈730 µm and the nominal 725 µm within a percent. The second harmonic is plausible for a high-finesse cavity. Supported by recomputation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A 222 µeV period gives 734 µm for n_g = 3.8, consistent with the 725 µm handle wafer.

## Group F summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01 (D-04, E-01)
- Registry changes made in this phase: none
