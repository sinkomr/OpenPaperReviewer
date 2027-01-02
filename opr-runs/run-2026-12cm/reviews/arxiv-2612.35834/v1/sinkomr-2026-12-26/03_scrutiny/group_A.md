# Phase 3: Group A, Samples and structure

### A-01: average √3a×√3a superlattice

**Check.** Green-circled reflections in Fig. 2b, the 136.3 cm⁻¹ mode in Fig. 2c and weak FFT spots in Fig. 2e agree. Craig et al. find √3a×√3a order persisting down to quarter filling [C-010].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b; paper: Fig. 2c
- **Summary:** Superlattice reflections and the 136 cm-1 mode show a √3a×√3a arrangement.

### A-02: composition 0.27

**Claim (verbatim).** "Elemental analysis via SEM-EDS confirmed a final composition of Co0.27TaS2" (Results, p. 7)

**Internal evidence.** Only the value is given. No uncertainty, number of spots or crystals, or standard is stated in the main text; SEM-EDS of a light dopant in a heavy host is typically uncertain at the level of 0.01–0.02 in x (reviewer's judgement, unverified).

**Literature.** No outside source bears on this beyond those cited in the paper; the verdict rests on the paper.

**Alternatives.** An x of 0.29–0.30 would bring the crystals to the edge of the composition range studied [C-001].

**Standard practice.** P-13, P-16: give x with its uncertainty, the number of crystals, and a second method.

**Strongest reading.** The nominal Co feed was 0.30, so the crystals are Co-poor relative to 1/3.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7
- **Would settle it:** Table S5 with uncertainties, or ICP analysis of the crystals used for magnetometry.
- **Summary:** The EDS data and uncertainty are in supplementary material that was not supplied.

### A-03: density on 2b sites

**Claim (verbatim).** "our Co0.27TaS2 crystals also exhibit persistent electron density at the Wyckoff 2b positions" (Results, p. 7)

**Internal evidence.** Fig. 2a draws partial sites but gives no occupancy, uncertainty or R factor. The caption names 2c and 2b as the partial sites while the text calls 2c or 2d the regular sites, so which site is the displaced one cannot be fully settled from the main text.

**Literature.** No outside source bears on this beyond those cited in the paper; the verdict rests on the paper.

**Alternatives.** Residual density near a heavy atom (Ta) can arise from absorption correction or series termination.

**Standard practice.** P-1, P-2: occupancies with uncertainties and difference-map peaks for both compositions.

**Strongest reading.** The authors report a refinement that needs density off the regular Co sites.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; paper: p. 7
- **Would settle it:** Table S3 and the CIF with structure factors for both compositions.
- **Summary:** Occupancies, residuals and refinement statistics are in Table S3, which was not supplied.

### A-04: mixed-domain models fail

**Claim (verbatim).** "Structural models attempting to incorporate mixed 2a × 2a and" (Results, p. 7)

**Internal evidence.** The statement is asserted. No model, statistic or table for the mixed refinement is given in the main text.

**Literature.** No outside source bears on this beyond those cited in the paper; the verdict rests on the paper.

**Alternatives.** A minority 2a×2a fraction too small to improve a single-crystal refinement.

**Standard practice.** P-15: report the rejected models and their R factors.

**Strongest reading.** The authors tried such models and preferred a disordered single phase.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7
- **Would settle it:** R1, wR2 and refined domain fraction for the mixed models.
- **Summary:** No fit statistics for the rejected models are shown.

### A-05: high-L 2a×2a reflections are not a phase

**Claim (verbatim).** "these spots may instead arise from disorder or reciprocal-space multiple-scattering effects" (Results, p. 9)

**Internal evidence.** The extra spots appear only at high L (Fig. 2b) and, per the text, not in stoichiometric crystals (Fig. S1, not supplied). The broad 118 cm⁻¹ Raman feature that the shading assigns to 2a×2a appears in both Co0.27TaS2 and Co0.33TaS2 (Fig. 2c), so it does not discriminate.

**Literature.** No outside source bears on this beyond those cited in the paper; the verdict rests on the paper.

**Alternatives.** A minority or stacking-disordered 2a×2a component; Renninger reflections, which would depend on azimuth and wavelength.

**Standard practice.** P-6: an azimuthal or wavelength scan, or selected-area diffraction, decides this.

**Strongest reading.** The spots are weak and do not match a fully ordered 2a×2a phase.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; paper: Fig. 2c
- **Would settle it:** A psi scan of one high-L 2a×2a position, or the same position at a second X-ray wavelength.
- **Summary:** No test separates multiple scattering from a minority 2a×2a phase.

### A-06: IFFT shows clusters of order

**Claim (verbatim).** "inverse-FFT (IFFT) reconstructions" (Results, p. 9, Fig. 2f)

**Internal evidence.** Fig. 2f shows brightness modulation after masking superlattice spots that are only weakly above the noise in Fig. 2e. No domain size, correlation length, mask size or number of regions is given.

**Literature.** No outside source bears on this beyond those cited in the paper; the verdict rests on the paper.

**Alternatives.** Fourier masking of a noisy image produces patchy amplitude by construction; thickness, mistilt and beam damage across the lamella also modulate the weak spots.

**Standard practice.** P-4, P-11, P-12: the same processing on Co0.33TaS2 and on noise, and a quoted correlation length.

**Strongest reading.** The image contains √3a×√3a periodicity whose amplitude varies across the field of view.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; paper: Fig. 2e; paper: Fig. 2f
- **Would settle it:** Identical masked IFFT of a stoichiometric lamella of similar thickness, or the XRD superlattice peak width compared with the host peaks.
- **Summary:** A masked inverse FFT of very weak spots, with no stoichiometric control, cannot establish clustering.

### A-07: under-intercalation and kinetics induce misregistry

**Claim (verbatim).** "Through a combination of targeted under-intercalation and kinetic cooling protocols, we induce structural misregistration" (Abstract)

**Internal evidence.** Co0.27TaS2 was grown with less Co, at lower final temperatures, with an extra 7-day step and a 0.67 °C/min ramp (the text says ∼1 °C/min); Co0.33TaS2 used 0.33 °C/min. No series varies one of these alone.

**Literature.** Kinetic control of superlattice order is reported in Cr1/4TaS2 [C-012]; that supports plausibility, not this case.

**Alternatives.** The disorder may follow from composition alone, with the cooling rate irrelevant.

**Standard practice.** P-4: vary cooling rate at fixed x, and x at fixed rate.

**Strongest reading.** A Co-poor growth gave crystals that the authors find more disordered than their stoichiometric ones.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 18; paper: p. 7
- **Would settle it:** Growths at two cooling rates with the same feed, compared by occupancy and superlattice peak width.
- **Summary:** One Co-poor recipe differs from the reference in composition, time, temperature and cooling rate at once.

## Group A summary

- Verdicts: 1 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: A-03, A-07
- Registry changes made in this phase: none
