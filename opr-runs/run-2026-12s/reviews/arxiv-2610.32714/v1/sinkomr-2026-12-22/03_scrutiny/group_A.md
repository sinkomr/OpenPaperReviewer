# Group A: Sample and structure

Calculations marked "reviewer TB" use the paper's Sec. 2 parameters on a commensurate rigid cell with θ = 2.45° (2188 atoms), unfolded per layer as |Σ_i u_i|². No relaxation, matrix elements or substrate.

### A-01: Tear-and-stack fabrication

**Check.** A standard method [27], described with temperatures and solvents (p. 2). The stage rotation of 2° differs from the measured 2.4°, which the paper does not discuss; such relaxation of angle during transfer is ordinary.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Routine fabrication, described in enough detail for this level of claim.

### A-02: Moiré wavelength and twist angle

**Claim (verbatim).** "From the Fourier transform the wavelength of the moiré pattern, λM , was determined to be 5.8 ± 0.2 nm corresponding to a twist angle 𝜗 of 2.4 ± 0.2°" (p. 4)

**Internal evidence.** Fig. 1a,b show a periodicity: the reviewer's own FFT of the embedded panel a reproduces peaks at 0.175–0.186 nm⁻¹. Radii of the spots in Fig. 1b, with the 0.68 nm⁻¹ scale bar, are 0.173–0.185 nm⁻¹. For a hexagonal lattice and frequencies in cycles per length, λ = 2/(√3 f) = 6.2–6.7 nm (mean about 6.4), giving θ = 2 arcsin(a/2λ) ≈ 2.2°. The quoted 5.8 nm agrees instead with 1/f = 5.4–5.8 nm. The circles drawn on Fig. 1a are spaced 5.6 nm (θ ≈ 2.5°), so the two panels do not agree with each other under one convention.

**Literature.** The relation λ = a/(2 sin(θ/2)), with λ averaged over three directions, is that of [42] [C-006].

**Alternatives.** A different reciprocal-unit convention in the image software, or drift and scan distortion (the spot hexagon has angles of 56–65°), would change λ. The paper reports neither.

**Standard practice.** P-20: the three wavelengths, their average and the scan calibration are not given.

**Strongest reading.** The image shows a moiré with θ between about 2.2° and 2.5°.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 1b; C-006
- **Would settle it:** The three fitted FFT peak positions and the formula used to convert them.
- **Summary:** A moiré is present, but the plotted FFT spots imply about 6.4 nm (2.2°) under the hexagonal relation, not 5.8 nm.

### A-03: No h-BN moiré

**Claim (verbatim).** "no secondary periodicity associated with the h-BN substrate is observed in the c-AFM image. This confirms that the large rotational misalignment …" (p. 4)

**Internal evidence.** Fig. 1b shows one set of spots. The image is noisy, with a strong streak along one FFT axis, and the graphene/h-BN angle is never stated or measured.

**Literature.** Not tested by the cited work.

**Alternatives.** A short-period graphene/h-BN moiré buried under the top graphene layer may be below the sensitivity of a surface current image. Non-observation then does not measure the misalignment.

**Standard practice.** P-19: the h-BN orientation (optical edges, LEED or h-BN bands in ARPES) is normally reported.

**Strongest reading.** No second periodicity is detected in this image.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3–4, Fig. 1
- **Would settle it:** The measured graphene/h-BN angle.
- **Summary:** The non-detection is shown; it does not by itself confirm the size or effect of the h-BN misalignment.

### A-04: Spectra come from the 2.4° TBG

**Claim (verbatim).** "Consequently, the electronic structure discussed below can be attributed predominantly to the TBG itself." (p. 4)

**Internal evidence.** The only measurement of twist is the c-AFM image. The paper does not say where on the stack it or the 600 nm ARPES spot was taken, and shows no spatial ARPES map. (i) Fig. 2a: two bands split by 0.38 eV at K̄, rising to about 0.63 eV 0.3 Å⁻¹ toward Γ̄. The reviewer TB gives 0.38 to 0.65 eV, so this cut fits a 2.4° bilayer. It also fits a Bernal bilayer: a reviewer four-band calculation with the measured hoppings of [C-004] (γ1 = 0.42, γ3 = 0.07, γ4 = 0.22 eV) gives 0.42 to 0.67 eV. Fig. 2a does not separate the two. (ii) Fig. S1, a second cut through K̄: two band pairs, both centred at one momentum (k ≈ +0.015 Å⁻¹; apexes −0.06 and −0.45 eV), down to −1.7 eV. At 2.4° the two Dirac points are 0.07 Å⁻¹ apart, perpendicular to Γ̄–K̄. A perpendicular cut should show a second apex near the top energy 0.07 Å⁻¹ to one side, and cones centred on two different momenta. At −0.06 eV, the intensity 0.07 Å⁻¹ either side of the apex is at most about 13% of the apex value, and lies on the flank of the main peak. A reviewer continuum-model simulation (interlayer 0.11 eV) gives a second apex at 30% of the first even with the lower layer attenuated to 0.3.

**Literature.** ARPES on a 12.2° bilayer shows two separated cones along the line joining the Dirac points, the lower-layer one weaker but visible [C-001]. Large-angle bilayer contours are two circles centred at K1 and K2 [C-003].

**Alternatives.** (a) The spot lies on a locally untwisted (Bernal) area: Fig. S1 looks as that would. (b) Fig. S1 is not perpendicular to Γ̄–K̄: the paper does not define "Ā". Both sides of the cone are bright in S1, unlike the suppressed side in Fig. 2a, which argues against a Γ̄–K̄ cut; an oblique cut would still offset the two cones. (c) The second cone is suppressed by attenuation or matrix elements: this would have to be far stronger than in [C-001].

**Authors' best reply.** Both exfoliated flakes are described as monolayer graphene in a tear-and-stack process (p. 2), so a bilayer spectrum should come from the overlap. This supports a bilayer region of the stack, not its local twist angle: the c-AFM image is not registered to the spot, and no flake thickness check is reported.

**Standard practice.** P-17 and P-18 are not met: no spot location, no constant-energy map showing two Dirac points.

**Strongest reading.** The spectra come from a bilayer-graphene region of this stack. That its twist is 2.4° where they were taken is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p. 3–4, Figs. 1, 2a, S1; C-001; C-003; C-004
- **Would settle it:** A constant-energy map near −0.3 eV at the same spot showing (or not) two Dirac points separated by about 0.07 Å⁻¹, with a spatial map locating the spot.
- **Summary:** No co-registration, and the second K̄ cut shows band pairs centred on one momentum where a 2.4° bilayer should show two offset Dirac points.

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
