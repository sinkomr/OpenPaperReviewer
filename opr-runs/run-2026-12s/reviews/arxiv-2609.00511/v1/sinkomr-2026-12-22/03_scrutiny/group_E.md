# Group E

### E-01: Mg transmittance from the two spectra

**Claim (verbatim).** "The experimental transmittance was determined by taking the intensity ratio of the spectra measured with and without the film." (p. 5)

**Internal evidence.** Fig. 5a and 5b do not agree. From the vector data (blue on the x10^4 axis, red on x10^5), baseline-removed peak-height ratios at H33, H35, H37, H39, H41 are 0.0169, 0.0252, 0.0363, 0.0464, 0.0604; the Fig. 5b points are 0.0123, 0.0191, 0.0263, 0.0331, 0.0388. Ratio 1.3-1.6. No window half-width from 0.2 to 1.2 eV, with or without a local baseline, brings area ratios down to the points from 34.7 to 46.8 eV (all >= 1.17 times); at 32.3 eV some choices agree. The same procedure on Fig. 3a returns the Fig. 3b points within about 10% from 30 to 49 eV. The blue trace also keeps a pedestal between harmonics after the stated background subtraction.

**Literature.** Nothing cited.

**Alternatives.** A different integration window or an extra background step applied to the CCD data but not to the plotted traces; an exposure or scale factor; a plotting error in one panel. The paper does not allow choosing among them.

**Standard practice.** State the window and tabulate integrated counts per harmonic (P-6, P-9); repeats and a support-only Parylene-N reference (P-4, P-10).

**Strongest reading.** The film was measured, with T of order 0.01-0.06 below the Mg edge and a sharp drop at the edge; the plotted values are uncertain by at least a factor of about 1.5.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a, 5b
- **Would settle it:** The raw integrated counts, background counts, exposure settings and window for each harmonic.
- **Summary:** Plotted transmittances are 1.3-1.6 times below what the plotted spectra give.

### E-02: T = 0.0389 at 49.2 eV

**Claim (verbatim).** "At the experimental peak energy of 49.2 eV, the measured transmittance was 0.0389" (p. 5)

**Internal evidence.** Matches the Fig. 5b marker (0.0388). Fig. 5a at H41 gives a peak-height ratio of 0.060 (baseline removed), 0.069 (raw), area ratio 0.068. No uncertainty is given.

**Literature.** None.

**Alternatives.** The conclusion's statement that the calculation remains substantially higher than the data holds at 0.06-0.07 too, so correcting this number changes no conclusion. As E-01. H41 also lies 0.3 eV below the Mg L3 edge, so bandwidth and calibration matter.

**Standard practice.** An uncertainty from repeats (P-2).

**Strongest reading.** T near the edge is of order 0.04-0.07.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a, 5b
- **Would settle it:** As E-01.
- **Summary:** Value matches Fig. 5b but not the spectra of Fig. 5a.

### E-03: Calculated values

**Check.** Recomputed with Henke constants [C-001], Parylene-N C8H8 at an assumed 1.11 g/cm3 (the paper gives none): 0.269, 0.234, 0.204 at 49.2 eV against 0.267, 0.232, 0.202.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. S15; C-001
- **Summary:** Reproduced independently.

### E-04: 13-24% reduction

**Check.** (0.267-0.232)/0.267 = 13%; (0.267-0.202)/0.267 = 24%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputes.

### E-05: Layer cannot explain discrepancy

**Claim (verbatim).** "…the calculated transmittance remained substantially higher than the experimental values and did not fully reproduce their photon-energy dependence. The reacted surface region therefore cannot alone account for the discrepancy." (conclusion)

**Internal evidence.** Measured/ideal is 0.09-0.25 across the range. Even with the 8 nm model, matching the data would need a further 36-71 nm of Mg(OH)2, about 4.5-9 times the 8 nm upper bound. The conclusion survives the factor 1.5 doubt of E-01.

**Literature.** Calculations rest on Henke constants [C-001]; measured Mg constants exist [C-005]; how far they differ from these tables was not read.

**Alternatives.** A second reacted face at the Mg/Parylene interface or elsewhere, or a support thicker than 100 nm, is not probed by front-face XPS; the claim says only that the modelled region cannot alone account for it.

**Standard practice.** A support-only reference (P-4).

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5b; C-001
- **Summary:** Gap is far larger than the modelled layer can give.

### E-06: Other contributors

**Check.** Hedged list; none excluded. Parylene-N matters strongly (calculated transmission 0.05 at 32 eV, 0.32 at 49 eV for 100 nm), so its unmeasured thickness belongs at the top of the list.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Reasonable hedged list.

### E-07: Response not ideal-Mg

**Claim (verbatim).** "the XPS results demonstrate that the optical response cannot be described solely in terms of an ideal metallic Mg film" (p. 5)

**Internal evidence.** XPS shows that the surface is not pure Mg. Its optical effect is calculated (13-24% at 49 eV), and the measurement is 3-11 times below every model, with an unknown cause, so the data do not test the layer.

**Literature.** Mg and MgO optical responses are said to differ [30], [31]; only the abstract of [30] was read [C-005].

**Alternatives.** Support film, normalization and thickness can each dominate the observed gap.

**Standard practice.** A film with a protective cap, or before and after exposure, would test it (P-4, P-5).

**Strongest reading.** A faithful layer model should include the reacted region; XPS alone does not show its optical effect in this measurement.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Fig. 5b
- **Would settle it:** Transmission of a capped and an exposed film from one batch.
- **Summary:** XPS shows chemistry; the optical effect is calculated, not measured.

### E-08: No adjusted parameters

**Check.** Eq. S15 uses nominal thicknesses, tabulated constants and XPS-derived fractions; the independent recomputation in E-03 needed no fit.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Confirmed by recomputation.

## Group E summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-05
- Registry changes made in this phase: none
