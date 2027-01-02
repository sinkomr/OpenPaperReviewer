# Phase 3: Group B, Defect-free baseline

### B-01: simulated versus measured textures

**Claim (verbatim).** "The simulated POM textures reproduce the experimental patterns closely (compare Fig. 1e and f), which we take as validation of the simulated director configuration." (Sec. II, p. 3)

**Internal evidence.** Brush positions agree qualitatively in Fig. 1e–h. Colours and intensity differ. In the cited pair, Fig. 1e is dim grey to teal and Fig. 1f saturated blue and green. For air, Fig. 1g is purple where lit, while Fig. 1h shows white, yellow, orange and blue bands, indicating a different retardation. Fig. 2b experiment has bent brushes around a round object; the simulation has a symmetric cross. No wavelength, indices or physical thickness are given.

**Literature.** LCPOM is cited for the image method; not at issue.

**Alternatives.** Different director fields can give similar brush positions at two polarizer angles, since brush position fixes only the in-plane director axis (Miller et al. [C-001] describe retardance colour as depending on thickness and orientation).

**Standard practice.** Compare retardation quantitatively, at the physical thickness (P-6, P-13).

**Strongest reading.** Simulated in-plane brush geometry resembles the baseline images.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1e–h, 2b; C-001
- **Would settle it:** quantitative retardation or colour comparison with a simulation at the true depth
- **Summary:** Brush shapes agree; colours and retardation do not, so the director field is not validated.

### B-02: water baseline texture

**Check.** In Fig. 1e the centre is nearly black at 0° (pixel mean about 20,12,18) and dim grey-teal at 45° (58,73,75); the edge brushes named are clear only in one orientation each. "Bright color filling the center" holds, weakly, at 45° only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1e
- **Would settle it:** stating the polarizer angle for which each description holds
- **Summary:** Centre colour appears at 45° only and is dim.

### B-03: air baseline centre

**Claim (verbatim).** "the well centers appear dark under crossed polarizers (Fig. 1g,h), consistent with a director oriented along the microscope axis – i.e., vertically – through the bulk of the well." (Sec. II, p. 3)

**Internal evidence.** The paper notes a residual in-plane component near the walls (p. 3), but Fig. 1g is black at the centre at 0° (RGB 0,0,0) and purple at 45° (about 70,20,77, against a 0,0,0 background), so the centre itself is affected. The simulated Fig. 1h is likewise bright pale blue at the centre at 45°. Measured on a 600 dpi render.

**Literature.** For a homeotropic film the bulk appears dark between crossed polarizers [C-001].

**Alternatives.** A director along the viewing axis is dark at every polarizer angle. Dark at 0° and lit at 45° means an in-plane director component aligned with a well axis. Stray birefringence of epoxy or optics is possible; nothing is shown about it.

**Standard practice.** Show transmitted intensity against polarizer angle (P-11).

**Strongest reading.** The centre is dark at 0° and dimmer than the water case at 45°.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1g,h; C-001
- **Would settle it:** intensity at the well centre against polarizer angle, or conoscopy of the well
- **Summary:** The centre is lit at 45° in both experiment and simulation, so the director is tilted there.

### B-04: near-vertical director

**Check.** In Fig. 1j the two middle slices have high n_z but the two end slices are mostly blue (low n_z), and B-03 shows a tilted component in the centre. "Over most of the volume" is not quantified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1h, 1j
- **Would settle it:** the volume fraction with director within a stated angle of z
- **Summary:** Holds in the middle of the well, not near the ends.

### B-05: cause of the near-wall bend

**Claim (verbatim).** "reflecting the much stronger elastic penalty for maintaining near-homeotropic alignment against a wall anchoring condition that is only weakly tilted from the normal." (Sec. II, p. 3)

**Internal evidence.** The easy axis is 23.6° from each wall normal. On a vertical wall the normal is horizontal, so the preferred director is at least 90 − 23.6 = 66° from the vertical top anchoring. The sentence says as much: a weak tilt from the wall normal means a large conflict with a vertical director. The comparison it explains, a bend "markedly more localized" than in the water case, is not quantified, and Fig. 1j slice 2 shows reorientation across the whole cross-section.

**Literature.** Not needed.

**Alternatives.** Well depth and width also set how localized the bend is, and the simulated depth does not match (A-04).

**Standard practice.** Quantify the bend width in both cases, with a zero-tilt run (P-3).

**Strongest reading.** A large anchoring conflict at the side walls bends the director there.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, 1j; p. 3
- **Would settle it:** the bend width in both cases at the true depth
- **Summary:** The side-wall conflict is real; the stronger localization and its cause are not tested.

## Group B summary

- Verdicts: 0 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03
- Registry changes made in this phase: none
