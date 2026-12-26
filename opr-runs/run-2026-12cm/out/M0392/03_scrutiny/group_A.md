# Phase 3: Group A, Moiré geometry and plan-view strain

### A-01: Moiré periods

**Check.** With a = 0.392 nm, a/(2 sin(θ/2)) gives 3.35, 1.48 and 0.76 nm, and 74.9 nm at 0.3°, matching Fig. 1. No uncertainty is given, which affects nothing here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed periods match the stated values.

### A-02: Strain follows the moiré

**Check.** The 6.7° and 15.2° maps show a regular lattice at the moiré spacing. The 30° map is irregular but clearly finer. The claim stands as a description of the maps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Periodic maps are clear at 6.7° and 15.2°; the 30° map is noisy but fine-scaled.

### A-03: Strain magnitude versus angle

**Claim (verbatim).** "With increasing twist angle, the moiré periodicity decreases while the Exy becomes more localized, concentrating strain variations over shorter length scales and amplifying the strain magnitude." (Fig. 1 caption)

**Internal evidence.** Fig. 1 uses scales of ±0.03, ±0.07, ±0.07 and ±0.15. The 6.7° and 15.2° maps both reach the ends of the same scale.

**Literature.** No reference is cited.

**Alternatives.** A scale chosen per panel, and noise amplification at short periods (30°), can both look like larger strain. Nothing in the paper quantifies either.

**Standard practice.** A trend claim needs one amplitude per angle with a noise floor (P-20); the 0.3° map could serve as that floor but is not used so.

**Strongest reading.** Modulation wavelength shrinks with angle, and the 30° and 0.3° maps differ in amplitude from the middle two.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1 colour scales
- **Would settle it:** Amplitudes with uncertainties for each angle on one unsaturated scale.
- **Summary:** Localization holds; 6.7° and 15.2° share a ±7% scale and both saturate, so growth between them is not shown.

### A-04: Strain and gradient values

**Claim (verbatim).** "The Exy field reaches values of up to ~7%, and the average strain-gradient magnitude is ~2 × 108 m-1 over a characteristic length scale of ~1.5 nm." (p. 3)

**Internal evidence.** Estimate: a sinusoid of amplitude 0.07 and period 1.49 nm has peak gradient 2π(0.07)/(1.49e-9 m) = 3.0e8 m^-1 and mean magnitude about 2/π of that, 1.9e8 m^-1. The quoted 2e8 m^-1 agrees. The ±0.07 scale saturates in Figs. 1C, 2B and 3C, so 7% is a floor or a display limit, not a measured maximum.

**Literature.** The method is in fig. S2, not supplied.

**Alternatives.** A plan-view image of 15.2° twisted crystals superposes two lattices; peak fitting of the superposition can give moiré-periodic apparent strain with no lattice distortion. No rigid-bilayer control is shown.

**Standard practice.** No uncertainty, pixel filtering or strain-mapping window is stated (P-14, P-20).

**Strongest reading.** Apparent shear in projection of order several percent, varying on a scale of about 1.5 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1C, Fig. 3C
- **Would settle it:** Unclipped strain distribution, the gradient calculation, and the same pipeline applied to a simulated rigid bilayer.
- **Summary:** Order of magnitude is consistent with the maps, but 7% is where the scale clips and the values describe a projection of two lattices.

### A-05: Comparison with twisted BaTiO3

**Claim (verbatim).** "This gradient is about one order of magnitude larger than the ~107 m-1 gradients reported for twisted BaTiO3 membranes (22), which exhibit shear strain of ~3%." (p. 3)

**Internal evidence.** 2e8 / 4e7 = 5. A sinusoid with the paper's amplitude and period peaks near 3e8 m^-1 (A-04), about 7 times the cited maximum.

**Literature.** The cited article [C-001] states that its maps have large strain gradients with maximum values of ±4 × 10^7 m^-1. Its average shear strain of 2.9% matches the ~3% quoted.

**Alternatives.** The paper may have read "10^7" as an order of magnitude. That drops a factor of 4, and compares a mean here with a maximum there. Set against 10^7 the ratio is 20; maximum against maximum it is about 7 on the estimate above.

**Standard practice.** A comparison needs the same statistic on both sides.

**Strongest reading.** The gradient here is about 5 to 7 times the cited maximum. That the gradient is larger holds; 'about one order of magnitude' is loose, and the value given for the cited work is not the one it reports.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** Compare like with like: mean or maximum gradient from both data sets, computed the same way.
- **Summary:** The gradient is larger than in the cited work, but that work reports maxima of ±4×10^7 m^-1, so the factor is about 5 to 7.

### A-06: Strain locked to the moiré

**Check.** The overlaid grid in Fig. 2A-B shows strain lobes repeating with the moiré cell. A projection artefact would also be moiré-locked, so this supports registry only; origin is judged under C-09.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The strain lobes sit on the moiré cell grid; this shows registry, not its physical origin.

## Group A summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
