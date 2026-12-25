# Phase 3: Group D, Temperature dependence

### D-01: One model fits all spectra

**Check.** Fits at 10 and 190 K look reasonable. No χ², residuals or fit with free asymmetries is reported, so "no need to vary" is not demonstrated. Eq. 1 writes exp(−σ t²/2) with σ quoted in µs^-1; dimensionally it needs σ².

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 1, Table II
- **Would settle it:** χ²(T) with fixed and free A1.
- **Summary:** Only two example temperatures are shown and no goodness of fit or free-asymmetry test is given.

### D-02: Three data sets agree

**Claim (verbatim).** "temperature dependence of the internal field which is consistent for the fitting of all three data sets" (III, pp. 5-6, Fig. 6a)

**Internal evidence.** Read from Fig. 6a. At 110 K: NSR FB 960 ± 75 G, SR FB 1505 ± 160 G (about 3σ). At 130 K: 843 vs 1458 G (about 3σ). At 200 K: NSR FB 515 ± 55 G, SR FB 1620 ± 225 G (about 5σ), SR UD 596 G. NSR FB and SR FB measure the same polarization component (P ∥ c), yet differ systematically between 90 and 140 K. The three sets do share the same vanishing temperature and overall fall.

**Literature.** Not needed.

**Alternatives.** Small P ∥ c oscillating amplitude makes B poorly constrained, with error bars understating it; fit-starting-value dependence.

**Standard practice.** P-16, P-14, P-3.

**Strongest reading.** The SR up-down data give a well-defined B(T); the forward-backward data are consistent with it only in gross trend.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a
- **Would settle it:** Global fit sharing B between the three data sets, with χ² and realistic errors.
- **Summary:** The forward-backward data sets scatter widely and differ from each other and from up-down by several error bars.

### D-03: Smooth through 170 K

**Check.** SR UD B at 155-190 K (1114, 952, 871, 857, 756 G) has no step near the factor-1.8 size expected. Scatter of order ±100 G (for example 130-155 K) means smaller changes are not excluded, and the FB sets are too noisy to add much.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a
- **Summary:** The up-down field data show no step near 170 K on the scale an AFM transition would give.

### D-04: Critical exponent from full-range fit

**Claim (verbatim).** "an exponent of β = 0.33 ± 0.04, consistent with 3D Ising magnetism previously seen in bulk Fe3 GeTe2 [32], results in an extremely good fit throughout the whole temperature range" (III, p. 6, Eq. 2, Fig. 6a)

**Internal evidence.** The fit runs from 10 K to TC (reduced temperature t up to 0.95), far outside any critical region. Reviewer refit (calculation): 29 up-down points digitised from the embedded Fig. 6a, unweighted least squares, TC free: β = 0.29 (all), 0.32 (T ≥ 100 K), 0.35 (T ≥ 150 K), 0.34 (T ≥ 170 K), 0.35 (T ≥ 190 K, 8 points); weighting by estimated error bars agrees within 0.01. Near TC β depends strongly on TC (0.41 if TC is fixed at 211.5 K). The plotted curve gives 1500 G at 10 K against 1356 G measured; the paper does not say which data were fitted.

**Literature.** β = 0.3265 (Ising), 0.3485 (XY), 0.369 (Heisenberg) [C-008]: the quoted 0.33 ± 0.04 covers all three within about 1σ. For TC ≈ 215 K crystals [C-006] found β = 0.327 but γ = 1.079, and concluded the exponents fit no conventional universality class. Fe-deficient crystals give 0.372 [C-007].

**Alternatives.** Fit window, TC–β correlation and disorder broadening can each move β by as much as the Ising–Heisenberg difference.

**Standard practice.** P-17, P-18, P-9: no fit range, window test or error method is given.

**Strongest reading.** B(T) below TC can be described by a power law with exponent about 0.29 to 0.35, compatible with 3D Ising near TC but not selecting it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 6a; C-008; C-006
- **Would settle it:** Dense B(T) within |t| < 0.1 with a stated window analysis, giving β to about ±0.01.
- **Summary:** A full-range fit is not a critical analysis; the exponent moves with the fit window and the quoted error covers Ising, XY and Heisenberg values.

### D-05: Prior 3D Ising in bulk

**Check.** [32] is a thin-flake study; its text compares with bulk β of 0.327 and 0.25 taken from other papers [C-003]. The primary source for 0.327 [C-006] is not cited, and it concludes that the exponents (γ = 1.079) fit no conventional universality class. Fe-deficient crystals give 0.372 [C-007].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003; C-006; C-007
- **Would settle it:** Cite the primary bulk studies, including their conclusions on universality class.
- **Summary:** A bulk β near the Ising value was reported, but its primary source did not conclude 3D Ising universality, and other work finds 0.372.

### D-06: Transition temperature

**Check.** B vanishes between 211 and 212 K in Fig. 6a and my refits keep TC at 211.05-211.13 K (the lower value is the search bound). The ±0.1 K is a fit error only; thermometry uncertainty is not discussed. The fitted value differs from the 215-220 K of magnetometry, which the paper notes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a
- **Summary:** The field vanishes between about 211 and 212 K; refits keep TC near 211.1 K.

### D-07: No FM-AFM change with temperature

**Claim (verbatim).** "magnetism in Fe3 GeTe2 does not change between ferromagnetism and antiferromagnetism as a function of temperature" (III, p. 6)

**Internal evidence.** Spectra keep one frequency and similar amplitude through 170 K (Fig. 3, Fig. 6a); layer-AFM at equal moment would change the field by about 1.8 and cut the P ∥ c amplitude about fourfold. The amplitude argument does not rely on the moment value. A1 was held fixed, so the stability of the amplitudes rests on the fits looking good (D-01) and on the raw spectra at 190 and 10 K.

**Literature.** Neutron diffraction saw no antiferromagnetic reflections [C-002].

**Alternatives.** A new moment size that exactly offsets the field change would need fine tuning and would not restore the amplitude. µSR was not run below 10 K.

**Standard practice.** P-11: magnetometry and µSR both used.

**Strongest reading.** No change of magnetic structure of the FM to layer-AFM kind occurs in this crystal between 10 K and TC.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 6a, Table II; C-002
- **Summary:** Unchanged spectra and continuous field from 10 K to TC argue against a change of magnetic structure.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-07
- Registry changes made in this phase: none
