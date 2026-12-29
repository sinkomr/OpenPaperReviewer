# Phase 3: Group D, Magnetic field enhancement

### D-01: geometry dependence

**Claim (verbatim).** "Within this model, magnetic field enhancement depends on the relative defect size (δ/λ) and the slope angle [7]." (Sec. III.D, p. 6)

For a periodic triangle wave, δ/λ and θ fix the geometry. My finite-element solution gives β = 1.395 at δ/λ = 4, θ = 45° (paper 1.41).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 19-20; C-002
- **Summary:** Dimensional analysis of the London problem; reproduced.

### D-02: β ≈ 1.2 on the film

**Claim (verbatim).** "The maximum magnetic field enhancement factor β reaches values of approximately 1.2 at the peaks of the corrugations" (Sec. V, p. 11)

**Internal evidence.** Fig. 8's scale tops at 1.2; its pixel colours give median ≈ 1.05 and 99th percentile ≈ 1.13. My finite-element solution gives β = 1.17 for δ = 30 nm, θ = 22° and 1.10 for 16 nm, 13°. So 1.2 is a maximum, as worded.

**Alternatives.** London theory neglects nonlocality at κ ≈ 0.7 [C-003]; the value is a model value, not a measurement.

**Strongest reading.** As written, within the London model.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; C-003
- **Summary:** Matches Fig. 8 and an independent solution, as a model maximum.

### D-03: low-Ra surfaces can be severe

**Claim (verbatim).** "even surfaces that possess low average roughness can contain geometric features that generate substantial local field enhancement and significantly suppress the Bean–Livingston barrier." (Abstract)

**Internal evidence.** Field enhancement up to about 1.2 (median 1.05) reproduces within London theory. Barrier suppression rests on an image-vortex model outside its range [C-001]; its typical periodic values are 0.8–0.9, and 0.65 is a tail (C-05).

**Alternatives.** That roughness below λ-scale matters is consistent with the cited bulk-Nb work [C-002].

**Strongest reading.** A surface with Ra ≈ 7 nm has local features that, in London theory, raise the surface field by up to about 20 %; some barrier suppression is expected, of poorly known size.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5, 8; C-001; C-002
- **Would settle it:** A κ-appropriate barrier calculation, or local penetration-field measurement.
- **Summary:** Features are present and modelled; the size of the barrier suppression is not established for clean Nb.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
