# Phase 3: Group C, Field dependence and anisotropy

### C-01: Rotation grows above saturation

**Claim (verbatim).** "the TMG induced by the in-plane magnetic field continues to increase even above the saturation field of the longitudinal magnetization parallel to the applied field (Fig. 3b)" (Results p. 7)

**Internal evidence.** Raw rotation goes from 1.0 mrad at 2 T to 2.06 at 7 T (1.41 at 5 T shows scatter). φ and photon energy are not given, there are no error bars and no φ = 0° reference. Field tilt: at 7 T a 5° tilt gives Bz = 0.6 T, but with the spins aligned by the in-plane field the out-of-plane moment is at most about Ms sin 5° (about 4° tilt of M, using 3.5 - 1.8 T as hard-axis field [C-001]), comparable to the polar case at 0.3 T (Fig. 3c, about 1 mrad). Tilt could thus add up to about 1 mrad to the level but only about 0.3 mrad to the 2-7 T rise, so it does not by itself explain the rise. Field-linear terms not set by M are not bounded.

**Literature.** DC in-plane Hall response in the same material also rises linearly above saturation after removing the one-fold out-of-plane part [C-001, C-006].

**Alternatives.** Polar Kerr from misalignment in the superconducting magnet (partial, see above); field-linear rotation from substrate or optics (no substrate-only or φ = 0° sweep is shown).

**Standard practice.** The DC analysis uses φ-scans to remove the one-fold part (P-14); the optics does not at high field.

**Strongest reading.** The measured rotation keeps rising above 2 T; that the rise is the threefold TMG is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, Fig. 3c; C-001
- **Would settle it:** Field sweeps at φ = 90°, 270° (or 150°) and 0°, or φ-scans at several high fields, with the third harmonic extracted.
- **Summary:** No angular or null control separates the high-field rise from polar or optics-related field-linear rotation.

### C-02: Probe of effective out-of-plane magnetization

**Claim (verbatim).** "This distinct field dependence suggests that the TMG essentially probes an out-of-plane magnetization induced by an effective field Beff" (Results p. 7)

**Internal evidence.** Symmetry permits M_z for B∥y. The offered evidence is the field dependence, which carries the C-01 ambiguity; no out-of-plane moment is measured. The sweep also rises slowly at low field while M rises fastest, which the paper does not discuss.

**Literature.** Nakamura et al. interpret the DC counterpart as orbital M_z or Weyl splitting [C-001].

**Alternatives.** Direct Weyl-point splitting or interband matrix-element changes need no net M_z; tilt.

**Standard practice.** No independent M_z measurement.

**Strongest reading.** The signal is consistent with a field-induced out-of-plane axial response.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: Fig. 3b; C-001
- **Would settle it:** Torque or XMCD measurement of M_z under in-plane field, or C-01's angular control.
- **Summary:** Consistent with symmetry and DC work, but M_z is inferred, not measured.

### C-03: Orbital origin

**Claim (verbatim).** "This out-of-plane magnetization, which is perpendicular to the applied field, is likely predominantly orbital in origin because the spin moments are expected to align nearly parallel to the applied field" (Results p. 7)

**Internal evidence.** No calculation or measurement separates spin and orbital M_z. A rotation at a 2.2 eV interband transition is set by spin-orbit-split matrix elements, not by ground-state M_z alone. Saturation fields of 1.8 T (in plane) and 3.5 T (out of plane) show sizeable anisotropy [C-001].

**Literature.** Orbital magnetization is offered as one of two equivalent pictures in [C-001].

**Alternatives.** Small spin canting out of plane allowed by spin-orbit coupling.

**Strongest reading.** Orbital M_z is a possible contribution.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7; C-001
- **Would settle it:** Element-resolved XMCD sum rules, or a calculation separating spin and orbital parts.
- **Summary:** Plausible but not demonstrated; the supporting figure is unavailable.

### C-04: Out-of-plane rotation is larger and spectrally different

**Claim (verbatim).** "The magneto-optical rotation spectra exhibit distinct resonance energies and spectral features for the out-of-plane and in-plane field configurations, with the out-of-plane field producing a substantially larger optical rotation" (Results p. 7; Fig. 3c)

**Internal evidence.** Polar peak 1.28 mrad at 2.18 eV and crossing near 2.24 eV; in-plane extrema 0.19 mrad at 2.21 eV and about -0.15 at 2.10 eV, at 0.3 and 0.34 T.

**Strongest reading.** True as plotted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3a, 3c
- **Summary:** Factor of five or more and different line shapes.

### C-05: Reconstruction assuming isotropic susceptibility

**Claim (verbatim).** "Thus, assuming an isotropic magnetic susceptibility (Supplementary Fig. 3), the gyrotropic response for an arbitrary three-dimensional magnetic-field direction can be reconstructed" (Results p. 7; Fig. 3d)

**Internal evidence.** No formula is given. The film system has out-of-plane saturation 3.5 T and in-plane 1.8 T [C-001], so the low-field susceptibilities differ by about a factor of two, which would distort the polar-angle dependence of Fig. 3d. The paper states the assumption in the same sentence and calls Fig. 3d a simulation. The sign change across the equator and the azimuthal threefold form follow from symmetry without it.

**Literature.** [C-001] reports the two saturation fields.

**Standard practice.** Model, its parameters and its error are needed (P-2, P-4).

**Strongest reading.** Fig. 3d is a qualitative illustration built from equator and pole data; its intermediate-angle values are not reliable.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7; C-001
- **Would settle it:** M(B) along both axes for this film, the formula used, and measurements at a few oblique field directions.
- **Summary:** The picture is qualitatively right by symmetry, but the stated isotropy assumption disagrees with the anisotropy reported for these films.

### C-06: 120° modulation over the sphere

**Claim (verbatim).** "the present system displays an additional 120° periodic modulation along the azimuthal direction, superimposed on the conventional 180° periodicity along the polar direction" (Results p. 7)

**Internal evidence.** Only the equator and the pole were measured. Azimuthal threefold symmetry follows from the crystal; the polar dependence is assumed.

**Alternatives.** Cross terms (e.g. sin²θ cos θ) change the polar form.

**Standard practice.** No oblique-field data.

**Strongest reading.** Threefold equatorial part plus a polar part are each measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Would settle it:** Measurements at intermediate polar angles.
- **Summary:** The combined angular form is a model, not a measurement.

### C-07: Vectorial control

**Claim (verbatim).** "This coupling to photon chirality enables vectorial control of the gyrotropic response through the magnetic field direction." (Abstract)

**Internal evidence.** In-plane direction sets sign and size (Fig. 2c); out-of-plane field gives the polar response (Fig. 3c). This establishes direction control for measured directions, independent of Fig. 3d.

**Standard practice.** Control is demonstrated with a static rotated magnet, which is what the sentence claims.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2c, 3c
- **Summary:** Field direction demonstrably sets sign and magnitude.

## Group C summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: none
