# Phase 3: Group A, Samples and density

### A-01: Fluence from flux and time

**Claim (verbatim).** "The thermal neutron flux was approximately 1012 neutrons · cm−2 · s−1 , and the irradiation duration was varied between 1 hr (sample L3), 10 hrs (M3), and 60 hrs (H3), corresponding to total fluences of 1.4 × 1016 , 1.4 × 1017 , and 8.4 × 1017 neutrons · cm−2" (Supplement Sec. I.A, p.10)

**Internal evidence.** 1e12 n cm^-2 s^-1 × 3600 s = 3.6e15 cm^-2 (stated 1.4e16); × 36000 s = 3.6e16 (1.4e17); × 216000 s = 2.2e17 (8.4e17). The ratios 1:10:60 agree; the absolute values need a flux of 3.9e12. 'Approximately 10^12' does not cover a factor of 3.9.

**Literature.** No outside source is needed.

**Alternatives.** None material.

**Standard practice.** No further control is needed for the claim as judged. Checklist: P-11.

**Strongest reading.** The relative fluences 1:10:60 are consistent.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Supplement Sec. I.A
- **Would settle it:** The reactor's dosimetry record for the flux.
- **Summary:** Flux times duration gives fluences about 3.9 times lower than stated.

### A-02: Thickness below defect spacing

**Claim (verbatim).** "defects in few-layer hexagonal boron nitride (hBN), where the flake thickness is smaller than the average inter-defect spacing" (Abstract)

**Internal evidence.** 68 ppm of ~1.1e23 atoms/cm^3 is ~7e18 cm^-3, so n^-1/3 ≈ 5.2 nm (recomputed). Areal density n·d ≈ 2e12 cm^-2 gives ~7 nm in-plane spacing. AFM shows 3 nm for one flake.

**Literature.** No outside source is needed.

**Alternatives.** A much higher true density (Fig. 7 blue curve, 320 ppm, spacing ~3 nm) would remove the margin; the paper prefers 68 ppm, see A-03.

**Standard practice.** AFM thickness is standard (P-9). The density it is compared with is model-derived. Checklist: P-9.

**Strongest reading.** The claim holds for the stated density.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f; p.4
- **Summary:** 3 nm is below the ~5 nm spacing implied by the stated density, and below ~7 nm for driven spins.

### A-03: Densities from T2

**Claim (verbatim).** "For the highest-density samples, we obtain ρ ≈ 68 ppm, corresponding to an average inter-defect spacing of ∼ 5 nm" (p.4; Table I; Supplement Sec. III)

**Internal evidence.** Recomputed for H3: 6500/(0.34×68) = 281 ns; 1/(1/281+1/850) = 211 ns, matching 210 ns, so 68 ppm is the inversion of H3's T2 itself. No uncertainty is given. The calibration is three-dimensional; H2 takes 68 ppm from its shared fluence, not from a measurement of its own.

**Literature.** No outside source is needed.

**Alternatives.** Different charge-state fraction near surfaces in 3 nm flakes; the paper does not test it.

**Standard practice.** A density with a stated uncertainty and a 2D inversion for thin flakes, or a second method (P-3, P-4). Checklist: P-3, P-4.

**Strongest reading.** H3 density is of order tens of ppm within the model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supplement Sec. III.B Eq. (11); Fig. 7
- **Would settle it:** An independent density measurement on the 3 nm flake.
- **Summary:** A model-dependent estimate from thick samples, without uncertainty, assumed also for the 3 nm sample.

### A-04: ODMR cross-check of density

**Claim (verbatim).** "the VB− densities extracted from the E-splittings are in good agreement with those independently obtained from XY-8 many-body noise spectroscopy" (Supplement Sec. III.D.2, p.22)

**Internal evidence.** Fig. 7 shows fits at the XY-8 densities with donor ratios of 20 and 30, different for the two samples. The free ratio absorbs the difference between 27 and 130 ppm (M3) or 68 and 320 ppm (H3). The caption's 'donor-to-vacancy ratios of 20 and 30' is the inverse of the text's ND/NVB ~0.04 (NVB/ND ~25).

**Literature.** No outside source is needed.

**Alternatives.** The random-charge model with ratio 1 also fits, at higher density.

**Standard practice.** An independent check needs the donor ratio fixed without reference to the XY-8 result (P-5). Checklist: P-4.

**Strongest reading.** The E-splitting spectra can be reconciled with the XY-8 densities for a plausible charge-correlation parameter.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7 caption; Sec. III.D.2
- **Would settle it:** An independent measurement of the donor or charge-state fraction.
- **Summary:** The donor ratio was chosen per sample to reproduce the XY-8 densities, so agreement is not independent.

### A-05: Driven-spin fraction

**Claim (verbatim).** "we estimate ratio of ρ̃/ρ ≈ 0.34 at Ω = (2π) 65 MHz where ρ̃ denotes the density of driven spins, while ρ denotes the total density" (Supplement Sec. III.A, p.15)

**Internal evidence.** Residual S_x = 0.34 is read as a driven fraction, with no derivation of why residual polarization equals the fraction. 0.34×68 = 23 ppm, while footnote 57 quotes 3/8 and 26 ppm; p.4 says 28 ppm where Table I says 27.

**Literature.** No outside source is needed.

**Alternatives.** None material.

**Standard practice.** No further control is needed for the claim as judged. Checklist: P-11.

**Strongest reading.** The value is near the 3/8 weight of one hyperfine manifold.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; footnote 57
- **Would settle it:** One stated fraction, with its uncertainty, used throughout.
- **Summary:** A heuristic from a single-spin simulation; footnote and text use 3/8, 26 ppm and 28 ppm inconsistently.

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
