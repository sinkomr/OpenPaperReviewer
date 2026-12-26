# Group B: Angle-dependent transport and the step direction

### B-01: AFM step-terrace orientation

**Check.** Fig. 2b (1 nm height range) shows faint diagonal stripes; the autocorrelation map Fig. 2c shows clear periodic stripes from lower left to upper right. The AFM instrument, tip and the area relative to the transport region are not stated (P-21), but the orientation reading is not sensitive to them.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: Single-step along the steps, two-step across them

**Claim (verbatim).** "when the current flows predominantly parallel to the step edges (purple configuration), a single-step superconducting transition is observed, whereas a pronounced two-step transition emerges when the current flows perpendicular to the step terraces (red configuration)." (p.2–3)

**Internal evidence.** Fig. 2d: five configurations on one La2SmNi2O7 device. Purple (arrow along stripes) and blue (overlapping purple) drop to ~0 by ~27 K; red (arrow across stripes) shows a shoulder near 20 K and reaches zero near 10 K; yellow and green are intermediate. The insets mark electrode pairs and current direction. Fig. 4a,c (apparently the same circular electrode layout) repeat the pattern with in-line and variable-separation configurations. The observation is shown, on one device.

**Literature.** The same pattern was reported for YBCO on vicinal SrTiO3 (C-004).

**Alternatives.** (i) Contact-geometry effects in a non-standard four-probe layout: the comparison across configurations on the same film and the monotonic angle dependence (Fig. 2e) argue against a single bad contact, but contact I–V and excitation dependence are not given (P-14, P-17). (ii) Self-heating or critical-current effects in the lower step: the excitation current is not stated (P-17); a weak link with low Ic would make the lower step current-dependent.

**Standard practice.** Which contacts were used is shown in insets (P-14 partly met). Excitation current and its independence are not reported (P-17); needed for a weak-link reading, optional for the bare observation.

**Strongest reading.** The claim as written, for this device.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d; Fig. 4a,c

### B-03: Polar dependence of ρ(20 K)/ρ(60 K)

**Check.** Fig. 2e shows a two-lobed pattern, radial scale 0–0.2, with near-zero values along one axis and maxima ~0.18 along the orthogonal axis, roughly perpendicular to the Fig. 2c stripes. The angular axis has no tick values (P-5; Q-12 in 00_extraction.md), so the angle between the maximum and the step normal cannot be read precisely; the qualitative claim does not need it. Only one evaluation temperature (20 K) is shown (P-30); the shoulder in Fig. 2d is largest near 20 K, so this choice maximizes contrast but does not create it.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-04: The correlation establishes the step connection

**Claim (verbatim).** "A direct correlation between the azimuthal-angle-dependent two-step transition and step-terrace orientation establishes this connection" (Abstract; "this connection" refers to sentence 2: the features "arise from superconducting weak links at substrate step-terrace structures")

**Internal evidence.** One device with full angle dependence (Fig. 2; Fig. 4a,c appear to come from the same device). Three further superconducting samples in Fig. 5e–g show the larger low-temperature tail for current across the AFM step direction. The step direction in Fig. 2 is diagonal to the substrate edges, which separates it from the crystallographic axes; in Fig. 5 the steps run "roughly along the vertical axis", i.e. along an edge, so those samples do not separate step direction from crystal axis. No sample count or yield is given (P-25).

**Literature.** Matches the YBCO precedent (C-004), which used bars cut along and across steps on five samples and a field-dependence test.

**Alternatives.** (i) Other uniaxial features (cracks, twin or domain walls, thickness or oxygen gradients from the ozone anneal) that happen to align with steps: in one device the diagonal step direction makes coincidence with crystal-defined features less likely; nothing tests cracks or anneal gradients. (ii) Step-related but not weak-link: step bunches could carry intergrowths or oxygen-deficient strips with an intrinsically lower Tc (the paper mentions (La,Pr)2NiO4 at steps); the correlation cannot distinguish a lower-Tc strip from a Josephson weak link. No field, current or I–V dependence of the lower step is shown (P-12).

**Standard practice.** Correlation on more than one angle-resolved device, and a control film with no or differently oriented steps (P-7, P-25), would be expected for a tier-2 mechanism claim.

**Strongest reading.** In the samples shown, the lower-temperature resistive step appears for current across the step direction and is absent along it, so the two-step feature is tied to step-terrace orientation. That the link is a weak link (rather than a lower-Tc strip), and that the correlation alone "establishes" the mechanism, is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b–e; Fig. 5a–g; C-004
- **Would settle it:** angle-resolved transport on several devices, including one on a substrate whose step direction is rotated relative to the crystal axes, together with the magnetic-field and current dependence of the lower step.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04 (C-04, G-01)
- Registry changes made in this phase: none
