# Group E: Modelling of measurement limits

### E-01: Removing any pixel caps fidelity

**Claim (verbatim).** "With one pixel removed (three detector configuration), fidelity plateaus near 83%, regardless of how many photons are accumulated. With two pixels removed, it plateaus near 73%." (Discussion of Fig. 5c)

**Internal evidence.** The paper normalizes count rates to the input photon flux. Then each pixel gives R_i = a_i (1 + V_i n_i·S), and pixels H, D, L (or V, D, L) have three independent axes: rank 3, no unobservable component. Loss of rank occurs for removing D or L, or for any pixel if the flux is treated as unknown (H and V then fix the flux). Which pixel(s) were removed, whether the flux was used, and whether Fig. 5c is data or simulation are not stated; the caption is titled 'Theoretical limits'. The 83% value equals the mean fidelity (1 + 2/3)/2 = 0.833 expected when one Stokes component of random pure states is set to zero.

**Literature.** Informational completeness requires the POVM to span the operator space [C-011].

**Alternatives.** A reconstruction that treats the total flux as unknown, the usual case for single-qubit tomography, which then needs four measurements [C-011]. The paper states instead that rates are normalized to the input flux.

**Standard practice.** State what was removed (P-11).

**Strongest reading.** Removing D or L (or any pixel, if the flux is unknown) leaves a component unobservable and caps fidelity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c; calibration paragraph; algebra
- **Would settle it:** Fidelity for each of the four single-pixel removals, with the reconstruction equations.
- **Summary:** A plateau follows when the lost pixel breaks rank, but with flux-normalized rates, removing H or V leaves all three Stokes components measurable.

### E-02: Full array converges to near unity

**Claim (verbatim).** "The full four-pixel configuration has no blind spot, and its fidelity continues to improve with photon number until it converges to near unity." (Discussion of Fig. 5c)

**Internal evidence.** Both plots end near 98.5% with a dashed line at ≈100%; the paper elsewhere says saturation is limited by calibration errors.

**Literature.** Not applicable.

**Alternatives.** Calibration bias fixes a ceiling below 100%.

**Standard practice.** Error budget.

**Strongest reading.** No direction is unobservable; fidelity reaches about 98.5%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, 5c
- **Would settle it:** Longer integration and separate systematic-error budget.
- **Summary:** Full rank is right; the data level off near 98–98.5% within the window shown.

### E-03: Three regimes of fidelity

**Claim (verbatim).** "Three regimes emerge. At low photon counts the reconstruction is shot noise dominated; fidelity is largely insensitive to visibility" (Discussion of Fig. 5a)

**Internal evidence.** Only the surface is shown; no formula.

**Literature.** N ∝ 1/V² scaling at fixed accuracy is the standard shot-noise result [C-011].

**Alternatives.** Not applicable.

**Standard practice.** Equations.

**Strongest reading.** The quadratic penalty of low visibility is expected on general grounds.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a; Supplementary Information not supplied
- **Would settle it:** The Supplementary Information.
- **Summary:** The framework is in supplementary material that is not available.

### E-04: Detector B information advantage

**Claim (verbatim).** "Despite lower visibility, detector B achieves a 46% higher Fisher information rate, allowing a ~31% reduction in integration time" (Discussion of Fig. 5b)

**Internal evidence.** 1 − 1/1.46 = 31.5%, consistent. η and V of A and B are not printed and cannot be read reliably from the 3D surface. A and B are hypothetical designs, not measured devices.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Values in text.

**Strongest reading.** The time saving follows from the 46% figure.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b
- **Would settle it:** State η and V for A and B.
- **Summary:** The efficiency and visibility of A and B are not given.

### E-05: 3.5 times more photons than tetrahedral

**Claim (verbatim).** "To achieve near-perfect reconstruction with our basis (𝜅 = 3.23), a factor of approximately 3.5 more photons are required compared to the theoretically optimal tetrahedral basis (𝜅 = 1.73)" (Discussion of Fig. 5d)

**Internal evidence.** Reading the two dashed curves at V = 1: ≈1.8×10³ against ≈1.2×10³ (49 px apart where a decade is ≈284 px), ratio ≈1.5 ± 0.1; the same at V = 0.2. (3.23/1.73)² = 3.5, so the text appears to use κ² while the plot does not.

**Literature.** Tetrahedron-type frames are optimal for qubit polarimetry [C-011].

**Alternatives.** Text quotes κ² as a bound; figure shows simulated mean.

**Standard practice.** Consistency of text and figure.

**Strongest reading.** The paper's basis needs more photons than a tetrahedral one; by its figure about 1.5 times, for ideal axes.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5d
- **Would settle it:** The numbers behind Fig. 5d.
- **Summary:** Fig. 5d's own curves differ by about 1.5, not 3.5.

### E-06: Inverse-square visibility scaling for all bases

**Claim (verbatim).** "all three cases confirming the expected 𝑉−2 scaling" (Discussion of Fig. 5d)

**Internal evidence.** For κ = 1.73 and 3.23 points follow the dashed curves; for κ = 14.15 they are ≈1×10⁵ at V = 0.2–0.35 where the curve is 2–4×10⁵ and lie above it at V = 1.

**Literature.** Not applicable.

**Alternatives.** A ceiling on simulated photon number.

**Standard practice.** Fit exponent.

**Strongest reading.** Two of three cases follow V⁻².

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5d
- **Would settle it:** State the simulation's photon cap and fitted exponent.
- **Summary:** The κ = 14.15 points level off near 10⁵ at low visibility instead of following the dashed V⁻² curve.

## Group E summary

- Verdicts: 0 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
