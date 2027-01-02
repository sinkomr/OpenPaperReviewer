# Group E: Band model and bending

### E-01: Three-band input

**Claim (verbatim).** "DFT predicts three conduction bands in the bulk centered on the Γ point, CB1; CB2 and CB3, with respective effective masses 0.09 me, 0.15 me and 3 me, and bottom band energies at 80 meV and 310 meV below CB3 [31]." (p. 4)

**Internal evidence.** Fig. 4b and the 317 meV figure imply CB1 at 0, CB2 80 meV above it, CB3 about 310 meV above it; the sentence says both are "below CB3".

**Literature.** Xu et al. [C-003] give 0.09 and 0.15 me with about 80 meV splitting and a 3 me band, explicitly for the antiferromagnetic state, where the light pair is a magnetic splitting of one band.

**Alternatives.** None.

**Standard practice.** P-11.

**Strongest reading.** The masses and the 80 meV splitting are in the source.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003
- **Would settle it:** State the energies relative to CB1 and that they are for the antiferromagnetic state.
- **Summary:** Masses match; energy wording is garbled and the state is omitted.

### E-02: Bulk Fermi level

**Claim (verbatim).** "this corresponds to a bulk Fermi level about 317 meV above the bottom of the conduction band CB1" (p. 4)

**Internal evidence.** With parabolic bands (CB1, CB2 spin-degenerate; EF 317 meV) I get 2.2e19 + 3.0e19 + 1.4 to 2.8e19 cm^-3, consistent with 6.7e19 for EF a few meV above the CB3 bottom.

**Literature.** The bands are for the antiferromagnetic state [C-003]. The measurements are far above the 7 T saturation field, where the magnetisation is uniform and the splitting of the bands differs; Lei et al. [C-005] discuss a Weyl band structure there.

**Alternatives.** A field-polarised band structure with different filling and pockets.

**Standard practice.** Use bands for the measured magnetic state (P-11).

**Strongest reading.** In the zero-field model the Fermi level sits about 0.3 eV above CB1.

**Defence pass.** p. 4 says a more exact density-of-states model would not change the result qualitatively, given the large carrier density. That answers the parabolic approximation, not the change of band structure with magnetic state, and the conclusions still quote 317 meV and more than 150 meV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-003
- **Would settle it:** Bands computed for the field-polarised state, or quantum-oscillation frequencies of the bulk pockets.
- **Summary:** Reproducible for zero-field bands; not shown for the 40-55 T state.

### E-03: Upward band bending

**Claim (verbatim).** "this results in an upward band bending of more than 150 meV between bulk and surface" (p. 4, Fig. 4b)

**Internal evidence.** 317 - (255 - 100) = 162 meV: arithmetic is consistent. The paper stresses that the result is qualitative. With the frequency spread of B-05 (EF 230 to 290 meV) the same sum gives about 190 to 130 meV, so "more than 150 meV" is not secure.

**Literature.** The 100 meV Dirac-point-to-CB1 separation is broadly compatible with ARPES gaps of 130-200 meV around a mid-gap Dirac point [C-004]. Upward bending at high bulk doping is reported for Bi2Se3 [C-006].

**Alternatives.** If the pocket is bulk (C-02), no bending follows.

**Standard practice.** Uncertainty on each input (P-2).

**Strongest reading.** Conditional on the assignment, the bulk filling exceeds the surface filling by order 100 meV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01, E-02
- **Basis:** paper: p. 4; C-004
- **Would settle it:** An independent measure of the bulk pocket energies in high field.
- **Summary:** Holds only if the surface assignment, the offset and zero-field bands hold.

### E-04: ARPES would underestimate

**Check.** No ARPES on these crystals and no direct measurement of CB3 filling is shown; the statement follows only if the model of E-02 and E-03 holds.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: p. 4, no bulk-sensitive measurement
- **Would settle it:** Bulk-sensitive spectroscopy of the same crystals.
- **Summary:** An untested consequence of the model.

## Group E summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Registry changes made in this phase: none
