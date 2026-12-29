# Phase 3: Group E, Numerical model

### E-01: Model funnelling area ~34 µm²

**Claim (verbatim).** "We find from the numerical model that the funneling area is ∼ 34𝜇𝑚2" (p. 7, Fig. 5b)

**Internal evidence.** The caption says the value counts only the area inside the hole. Counting red pixels of the embedded Fig. 5b image inside the yellow circle gives 22.7 µm² if the circle is the 10 µm hole, or about 27 µm² using the printed 4 µm scale bar. All red pixels, including those on SiN, give 30–36 µm². The red pixels fill 29 % of the circle, so no choice of scale for a circle 10 µm across gives 34 µm².

**Literature.** Not applicable.

**Alternatives.** Not interpretive.

**Standard practice.** State how the area was integrated (P-7).

**Strongest reading.** About 23–27 µm² inside the hole has λ ≥ 50 % in the plotted map.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5b and caption
- **Would settle it:** The pixel mask and integration code.
- **Summary:** The plotted map holds about 23–27 µm² inside the circle, not 34.

### E-02: Model confirms hole funnelling

**Claim (verbatim).** "Nevertheless, the numerical model confirms that funneling is dominant for the hole compared to the pit." (p. 7)

**Internal evidence.** λ is a local ratio of drift to diffusion current near a raster spot. It does not give the fraction of excitons that reach a strain maximum or the PL of any pixel, so it is not compared with the measured intensity. The input SG is the slope-only AFM estimate (B-01), which S11c puts at the rim, while Fig. 5b marks a band reaching well inside. D = 0.3 cm²/s is the low-density value measured for WS2 [C-006], not WSe2. Drift lengths are about 0.2 µm or less for the line-cut gradients (C-05).

**Literature.** Ref. 9 [C-001], which the model follows, concluded that funnelling was negligible in its devices.

**Alternatives.** Not applicable.

**Standard practice.** Report a funnelling efficiency or a simulated PL map, with a parameter sweep (P-14).

**Strongest reading.** Where the AFM-derived SG is large, the model has a larger drift-to-diffusion ratio than in the pit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. 7–10, Fig. 5, S11c; C-001; C-006
- **Would settle it:** Simulate the measured PL map and a funnelling efficiency from the same model.
- **Summary:** Shows a local drift ratio higher for the hole, not efficient transport or the measured brightness.

### E-03: Auger term neglected

**Claim (verbatim).** "for simplicity we employed cartesian coordinates for calculation and neglected the Auger term." (p. 11)

**Internal evidence.** Estimate at 120 µW and 633 nm: 3.8×10¹⁴ photons/s; assuming 5 % absorption (the value used in ref. 10) and τ = 1.1 ns gives 2×10⁴ excitons over an effective area 2πσ² = 5.5×10⁻⁹ cm² (FWHM 0.7 µm), about 4×10¹² cm⁻² without Auger loss, as the model assumes. With R_A = 0.14 cm²/s (freestanding WS2) the Auger rate is about 5×10¹¹ s⁻¹ against 1/τ = 9×10⁸ s⁻¹. At 12 µW it is still about 60 times 1/τ. The stated n0 = 10⁸ cm⁻² is 4 orders of magnitude lower. Including Auger self-consistently (n ≈ √(G/R_A), diffusion ignored) lowers the density to about 1.6×10¹¹ cm⁻², where the Auger rate is still about 25 times 1/τ.

**Literature.** Kulig et al. [C-006] find Auger processes and density-dependent diffusion important at these densities in WS2.

**Alternatives.** A smaller R_A for suspended WSe2 would reduce but probably not remove the ratio.

**Standard practice.** Include the term or show the density (P-14).

**Strongest reading.** Neglect would be valid only at powers far below those used.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 11; C-006; C-002
- **Would settle it:** Exciton density from measured absorption and the model with Auger.
- **Summary:** Estimated densities make Auger recombination far from negligible, even allowing for its own self-limiting effect.

## Group E summary

- Verdicts: 0 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
