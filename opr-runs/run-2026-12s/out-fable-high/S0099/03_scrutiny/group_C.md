# Group C: Sample, domains and NV imaging

### C-01: PFM resolves 71° stripe domains

**Check.** Fig. 2a is a lateral PFM image with regular bright and dark stripes, the pattern commonly reported for BiFeO3 on DyScO3(110): [C-001] and [C-006] both report two polarization variants separated by 71° walls in such films. The image has no scale bar, and no vertical PFM is shown, which is what distinguishes 71° from 109° walls (P-18); the assignment is therefore by analogy with the usual behaviour of this film type and not shown independently. The text's "45° relative to the [110] direction of DSO" and "rotated by 71°" for in-plane projections is loosely worded (the in-plane projections of 71° variants differ by 90°), without consequence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The stripe pattern is the usual 71° structure of BiFeO3 on DyScO3; vertical PFM and a scale bar are not shown.

### C-02: NV imaging visualizes the moment distribution and rotation

**Claim (verbatim).** "directly visualizing the magnetic moment distribution and rotation behavior within individual 71◦ ferroelectric domains" (p. 3, Fig. 2b)

**Internal evidence.** Fig. 2b shows a stripe-like modulation whose stripes run along different diagonals on the two sides of a dashed line, as expected for cycloids with q along [110] and [1̄10]. The image is about 440 nm wide with pixels of roughly 12 nm; the modulation is visible but close to the pixel noise, and no line cut, Fourier transform or period is given (P-9, P-29). The colour bar reads "Stray field (Gauss)" from 0.8 to 0.95, while the same scale in Fig. 3a is labelled "Iso-B signal", so it is probably a normalized photoluminescence signal and not a field (P-5, P-18). The text places the scan in "a part of BFO region in Fig. 1a", presumably Fig. 2a; whether PFM and NV were taken at the same place is not stated (P-28). An NV map records a stray-field signal: it shows where the cycloid propagates, not the moments themselves, and the paper extracts no sense of rotation from it.

**Literature.** [C-006] images the same contrast in this film type and identifies it as the ≈ 65 nm cycloid, with PFM at the same location.

**Alternatives.** Topography or domain-wall stray fields could give stripes; two orientations locked to the two domains argue for the cycloid.

**Standard practice.** Co-located PFM, a period from the Fourier transform and a calibrated scale (P-28, P-29) are usual. Their absence weakens the image as a measurement, not what it shows qualitatively.

**Strongest reading.** The NV image shows a periodic magnetic modulation with two propagation axes in adjacent regions, consistent with the known cycloid.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, p. 7; Fig. 3a colour bar, p. 8
- **Would settle it:** the Fourier transform of each domain with the extracted period, and the PFM image of the same area
- **Summary:** The image shows a stripe modulation with two orientations, consistent with the cycloid, but not the moments or their rotation sense.

### C-03: The handedness in each domain

**Claim (verbatim).** "The magnetic chirality is clockwise in the left domain and counter-clockwise in the right domain." (Fig. 2 caption, p. 7)

**Internal evidence.** Nothing in the paper measures a rotation sense. The NV data are used for the stripe orientation only (C-02): a rotation sense could in principle be extracted from the stray-field amplitude with a quantitative model of the cycloid, but the paper presents no such analysis, so the assignment does not come from Fig. 2b as shown. It must be inferred from the polarization direction through the coupling of A-08. "Clockwise" and "counter-clockwise" are not defined: the sense of rotation of a cycloid depends on the direction along q in which one walks and on the side from which the plane is viewed, and neither is specified (P-16).

**Literature.** The coupling is predicted by simulation [C-013]; [C-006] measures the propagation axis only.

**Alternatives.** Not applicable: the issue is that the statement is an inference presented as a property of the image.

**Standard practice.** Handedness is measured with probes sensitive to it, such as circularly polarized resonant X-ray scattering (P-29, unverified judgement). Here it is assigned.

**Strongest reading.** If the rotation sense is fixed by P as theory predicts, the two domains, having different P, have cycloids related by the mirror that exchanges the domains. That is a prediction, and it is all the later argument has.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2 caption and Fig. 2b, p. 7
- **Would settle it:** a handedness-sensitive measurement in each domain, or a statement that the handedness is assumed from the polarization direction, with the convention defined
- **Summary:** No measurement in the paper determines a rotation sense; the handedness is inferred from the polarization and its convention is undefined.

### C-04: The net spin-splitting direction is [010]

**Claim (verbatim).** "Therefore, since the net ferroelectric polarization is aligned along [101] directions, the effective net spin splitting ⟨σ⊥ ⟩ should be along [010] direction based on real-space magnetic configuration." (p. 4, Fig. 2b)

**Internal evidence.** From Fig. 2b (the text has lost its overbars): left domain P ∥ [11̄1], q ∥ [110], σ⊥ ∥ [1̄12]; right domain P ∥ [111], q ∥ [1̄10], σ⊥ ∥ [112̄]. The in-plane parts of the σ⊥ labels, [1̄10] and [110], add to [010], the stated result.

What holds: the two σ⊥ labels are mirror images of each other. The mirror normal to [010] exchanges the polarization labels ([11̄1] ↔ [111]) and takes the axial vector [1̄12] to [112̄]; the sum of such a pair lies along the mirror normal, so ±[010] is the axis the two-domain configuration singles out for any net axial quantity or helicity-odd current (D-05).

What does not: a signed "net spin splitting" is not defined. The spin polarization is odd in k (p. 3) and sums to zero in each domain; σ⊥ names an axis whose sign follows the direction chosen for q, and q and −q describe the same cycloid. The labels show it: recomputing P × q, left [11̄1] × [110] = [1̄12], equal to the label; right [111] × [1̄10] = [1̄1̄2], the opposite of the label [112̄]. The mirror-related pair requires reversing the labelled q in one domain; the rule σ⊥ ∝ P × q with the labelled q in both gives in-plane parts adding to [1̄00]. No rule in the paper fixes the choice (P-16, P-17).

**Literature.** [C-002] frames the corresponding argument for NiI2 as a statement about light and detection directions fixed by symmetry.

**Alternatives.** Not applicable.

**Standard practice.** A tensor prediction from the magnetic point group (P-27); none is given.

**Strongest reading.** The real-space configuration of Fig. 2b singles out ±[010], by its mirror symmetry, as the axis of a net axial quantity or helicity-odd response. That narrower statement stands. A net spin-splitting vector with a sign is not derived.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b labels, p. 7; Fig. 3a arrows, p. 8; text p. 3–4
- **Would settle it:** the CPGE tensor allowed by the spin and magnetic point group of each domain, giving the current direction and sign for each helicity without reference to a sign of q
- **Summary:** The labelled spin axes are mirror images of each other, so ±[010] is the axis symmetry singles out; a signed net spin splitting is not defined for a polarization odd in k.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03 (E-03), C-04 (D-05, E-03)
- Registry changes made in this phase: none
- Changed in Phase 7: C-04 from Unsupported, Major to Partially Supported, Minor (see 07_verification.md)
