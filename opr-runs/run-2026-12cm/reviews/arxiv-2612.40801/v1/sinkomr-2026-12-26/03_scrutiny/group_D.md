# Group D: higher shells near 30°

### D-01: contributions from multiple shells identified

**Claim (verbatim).** "identifies contributions from multiple moiré reciprocal shells" (Abstract)

**Internal evidence.** Rests on Fig. 4 (D-02).

**Literature.** Higher-order moiré scattering with weaker intensity was observed in a twisted SiN bilayer [C-002].

**Alternatives.** See D-02.

**Standard practice.** See D-02.

**Strongest reading.** Features near 30° that the first-shell calculation does not account for are present, and higher-order moiré scattering is a physically expected candidate.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Fig. 4; C-002
- **Would settle it:** As D-02.
- **Summary:** Higher shells are a plausible origin but the identification of measured features is not shown.

### D-02: 30° manifold from second shell

**Claim (verbatim).** "The correspondence between these calculated second-shell trajectories and the measured resonances provides evidence that the 30° manifold originates from higher-order moiré momentum transfer." (p. 14)

**Internal evidence.** In Fig. 4c the features at a/λ ≈ 0.555–0.59 are arcs highest at 30°, spanning roughly 22–38°. In Fig. 4b the first-shell curves in this range are lowest at 30°, and the second-shell curves are steep near-straight lines with a few small humps; none follows the measured arcs. No feature is assigned. The reviewer's exact-vector empty-lattice calculation, which follows the published curves (C-03), gives no arc of this shape either.

**Literature.** Ref. 8 shows higher-order replicas in iso-frequency contours [C-002]; it does not establish these features.

**Alternatives.** Finite incidence angle (the features depend strongly on NA, Figs. S14–S15, and NA = 0.4 spans |k_inc| up to about 0.23 at a/λ = 0.57); interlayer hybridization beyond the one-slab correspondence; other shells. None is tested.

**Standard practice.** Branch-by-branch overlay, with finite NA (P-10, P-11).

**Strongest reading.** The calculation with two shells puts more resonances in this window than first shell alone.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,c; C-002
- **Would settle it:** Exact-momentum or converged full-wave branches, averaged over the pupil, that follow the measured arcs.
- **Summary:** No calculated second-shell curve follows the measured arcs; agreement is only in density of lines.

### D-03: second Fourier amplitude about 80%

**Check.** G1 r = 4π r/(√3 a) = 0.907, F = 2J1(x)/x = 0.90; G2 r = 1.571, F = 0.72; ratio 0.80. This is one layer's dielectric harmonic. A G = g − g′ channel involves a harmonic of each layer, so a perturbative coupling ratio would be nearer 0.80² = 0.64 (reviewer estimate).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The form-factor ratio recomputes to 0.80.

### D-04: visibility favoured by geometry and contact

**Claim (verbatim).** "their visibility is favored in our structure by the unit-cell geometry and direct interlayer contact." (p. 14)

**Internal evidence.** An argument from D-03 and the absence of a gap. No structure with another r/a or with a spacer is measured, and contact is not demonstrated: interference rings in Fig. 1e show a varying gap somewhere in the dome–bilayer–substrate stack.

**Literature.** Ref. 12 models bilayers with a spacer [C-005]; the reviewer found no passage on relative attenuation of higher harmonics.

**Alternatives.** NA of the optics alone changes their visibility strongly (Figs. S14–S15).

**Standard practice.** A comparison sample.

**Strongest reading.** Both factors are physically expected to help.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 14; C-005
- **Would settle it:** The same measurement with a known spacer.
- **Summary:** Plausible argument with no comparative measurement.

### D-05: gap attenuation factor 0.6

**Claim (verbatim).** "a hypothetical 50 nm air gap would introduce an additional attenuation factor of approximately 0.6 for the second shell relative to the first shell." (SI S13.6)

**Internal evidence.** At a/λ = 0.55, κ = (2π/a)√(|k|² − f²). With the moiré lengths |G| = 0.598 and 1.035: Δκ d = 0.0157 nm⁻¹ × (0.876 − 0.234) × 50 nm = 0.50, e^−0.50 = 0.60, matching the paper. But the field that crosses the gap at normal incidence carries a single layer's reciprocal vector g (length 2/√3 or 2), not g − g′. With those: κ1 d = 0.80, κ2 d = 1.51, ratio e^−0.71 = 0.49.

**Literature.** Evanescent decay is textbook.

**Alternatives.** Near-field coupling between full mode profiles would change both numbers.

**Standard practice.** Use the momentum of the field in the gap.

**Strongest reading.** A gap suppresses the second shell more, by about 0.5 for 50 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI S13.6
- **Would settle it:** A full-wave calculation with the gap.
- **Summary:** The direction holds; the estimate uses the moiré momentum where the layer harmonic applies.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
