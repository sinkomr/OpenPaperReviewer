# Group B: Bound states and their field dependence

Reviewer's reference numbers used below (recomputed in Phase 7): Bohr magneton μB = 0.05788 meV/T. For g = 2, gμB·B = 1.04 meV at 9 T and 0.23 meV at 2 T; a spin-polarised level shifts by half of this (0.52 meV at 9 T, 0.12 meV at 2 T). Thermal broadening 3.5 kBT at 4.3 K = 1.30 meV. A lock-in modulation of 0.5 mV rms is 1.41 mV peak to peak.

### B-01: Bound-state energies and strength

**Check.** Fig. 1e shows a sharp peak on the type A defect just below zero bias (dashed line near -3 meV) and Fig. 1f a peak near -8 meV on type B, both with suppressed coherence peaks; the type A peak height is well above the normal-state background at ±30 meV, consistent with "up to three times". No uncertainty is given on the energies, but they are used only descriptively.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-02: No shift or splitting up to 9 T (out-of-plane) or 2 T (in-plane) at 4.3 K

**Claim (verbatim).** "no shift or splitting of these peaks are observed up to 9 T out-of-plane or 2 T in-plane fields" (p. 5)

**Internal evidence.** In Figs. 1e-f the 0 T, 2 T in-plane and 9 T out-of-plane spectra, offset vertically, have their main peaks on the same dashed line within the line width; no doubling is visible. The figure is legible enough to support this as an observation at the resolution of the 4.3 K data.

**Literature.** Not needed for the observation.

**Alternatives.** The observation is limited by resolution: at 4.3 K with 0.5 mV rms modulation the peaks are of order 1-2 meV wide, larger than the 0.52 meV shift expected at 9 T for a spin-polarised level and much larger than the 0.12 meV expected at 2 T. That limits what the observation means (B-03), not whether it was made.

**Standard practice.** Field values at the sample and remanence are not discussed (P-46), a minor point at 2-9 T.

**Strongest reading.** At 4.3 K, no shift or splitting larger than about 1 meV occurs up to 9 T out-of-plane, or 2 T in-plane.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-03: The 4.3 K field data indicate the defects are nonmagnetic

**Claim (verbatim).** "indicating both these types of defects are nonmagnetic." (p. 5)

**Internal evidence.** The paper itself says the 4.3 K data were insufficient and moves to 400 mK "with improved energy resolution ... which should be sufficient to resolve the 1 meV Zeeman splitting" (p. 5). By the numbers above, a 0.52 meV Zeeman shift at 9 T (or 0.12 meV at 2 T in-plane) is below the 4.3 K resolution (thermal 1.30 meV plus 1.41 mV peak-to-peak modulation).

**Literature.** Ref. 31 [C-007] resolved field shifts of a magnetic Fe-vacancy state only at 0.4 K.

**Alternatives.** A magnetic scatterer whose spin-polarised level shifts by ~0.5 meV at 9 T would look the same in Figs. 1e-f.

**Standard practice.** The energy resolution must be smaller than the expected Zeeman shift (P-28).

**Strongest reading.** The 4.3 K data exclude field shifts above about 1 meV, not a magnetic moment.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5, Figs. 1e-f, Fig. 1 caption (4.3 K); C-007
- **Would settle it:** The 400 mK data (B-05) with fitted peak positions versus field.

### B-04: Energy resolution 0.36 meV at 400 mK

**Check.** The Pb calibration is in S5 (not available). 3.5 kBT at 0.4 K is 0.12 meV, so 0.36 meV is plausible only if the modulation was reduced well below the default 0.5 mV rms (1.41 mV peak to peak); the modulation used at 400 mK is not stated ("unless otherwise specified", p. 11).

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, p. 11; Supplementary Fig. S5 (not available)
- **Would settle it:** Supplementary Fig. S5 with the modulation amplitude and the fit used to extract 0.36 meV.

### B-05: No shift or splitting at ±9 T at 400 mK

**Claim (verbatim).** "Magnetic-field dependent tunneling spectra of the dumbbell defects taken at this temperature are shown in Supplementary Fig. S6, where again no shifting or splitting of the bound states are observed at ± 9 T magnetic field." (p. 5)

**Internal evidence.** The data are only in S6 (not available). The text adds that "some fluctuations in the energy position of the bound state are observed with magnetic field, they are within the spectral energy resolution, and do not show a linear dependence". The size of these fluctuations, the number of defects measured and the fitted peak positions are not given in the main text.

**Literature.** Ref. 31 [C-007] shows what a resolved linear Zeeman shift looks like at 0.4 K (g = 2.07).

**Alternatives.** Cannot be weighed without the data.

**Standard practice.** Peak positions with uncertainties versus field, for several defects (P-28, P-30).

**Strongest reading.** Asserted; not checkable from the material supplied. This is the only measurement that could exclude a magnetic scatterer at the needed resolution, so its absence matters.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5; Supplementary Fig. S6 (not available)
- **Would settle it:** Supplementary Fig. S6 with fitted peak energies versus field (both signs), with uncertainties, for several type A and B defects.

### B-06: The dumbbell defects are "unambiguously" nonmagnetic

**Claim (verbatim).** "These results show unambiguously that the dumbbell defects, both type A and type B, are not magnetic." (p. 5)

**Internal evidence.** Rests on B-02 (4.3 K, insufficient resolution, B-03) and B-05 (400 mK, not available). The paper's own premise is that its 0.36 meV resolution "should be sufficient to resolve the 1 meV Zeeman splitting" (p. 5).

**Literature.** Ref. 21 [C-003], opened, spells out what each scenario predicts in a field: "The external magnetic field effectively changes J̃. For the sign-changing scenario, it should split the resonance peak as long as Ũ ≠ 0. For the sign-preserving scenario, it shifts the peak without splitting." That is, a bound state of a nonmagnetic impurity in a sign-changing superconductor is spin degenerate and should itself Zeeman-split by gμB·B ≈ 1.04 meV at 9 T, which by the paper's stated resolution should have been seen. A null result (no shift and no splitting) is therefore not the signature of a nonmagnetic scatterer in a sign-changing superconductor; it is unexpected for both scenarios, and the paper does not explain it (Q-4). Ref. 31 [C-007] supports that a magnetic Fe vacancy shifts linearly, but in KFe2Se2, a different material and magnetic environment.

**Alternatives.** (1) A magnetic moment screened or with small effective g in this metallic, electron-doped environment; (2) a magnetic scatterer with weak exchange whose shift is below resolution; (3) a nonmagnetic scatterer whose Zeeman splitting is hidden by width. None is excluded by data shown. The paper argues against magnetism only through the absence of a linear shift.

**Standard practice.** AH-1: compare the measured field response with the expectation of each scenario, including the splitting expected for a Kramers-degenerate state; P-9, P-10 for a tier-3 "unambiguous" claim.

**Strongest reading.** No field-induced shift larger than about 1 meV was seen at 4.3 K; the authors report that none was seen at 400 mK either. This is consistent with a nonmagnetic scatterer but does not establish it, and the absence of the splitting a nonmagnetic bound state should show is unexplained.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-05
- **Basis:** paper: p. 5, Figs. 1e-f; C-003; C-007
- **Would settle it:** Fitted peak energy and width versus field at 400 mK (S6) compared quantitatively with both expectations (linear shift of a spin-polarised level; splitting of a spin-degenerate level), or an independent local magnetic probe (spin-polarised STM).

### B-07: Comparison with Fe vacancies in KFe2Se2 [31]

**Claim (verbatim).** See registry (p. 5).

**Internal evidence.** A citation-based comparison.

**Literature.** Ref. 31 [C-007], opened (arXiv version), reports for Fe vacancies in KFe2Se2 at 0.4 K that "the energy of the subgap resonance in KFe2Se2 exhibits a linear dependence on magnetic field B: E=E0+gμBBS", with g = 2.07 ± 0.07, fields up to 11 T. The linear dependence at 400 mK is supported. The text read does not state "~1 meV at 9 T"; with S = 1/2 the formula gives 2.07 × 0.05788 × 9 × 0.5 = 0.54 meV, so the "~1 meV" figure is not confirmed by the text read (it could be read from the source's figure, not checked).

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Magnetic Fe vacancies in KFe2Se2 show a resolved linear Zeeman shift (g ≈ 2.07) at 0.4 K; the size at 9 T is about 0.5 meV for S = 1/2.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007
- **Would settle it:** The shift at 9 T read from ref. 31's field-dependence figure.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: B-02, B-05, B-06
- Registry changes made in this phase: none
