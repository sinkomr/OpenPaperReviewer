## Group D: ST-FMR lineshape and angle

### D-01: symmetric part prominent in thin films

**Check.** Fig. 6 amplitudes: |V_S/V_A| at 45° is 2.0, 1.5, 1.7 at 2, 4, 8 nm and 0.69 at 15 nm, and 0.31 at 20 nm once the exchanged V_S labels of that row are corrected (E-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in the spectra and printed amplitudes.

### D-02: V_A grows because more current flows in MoTe2

**Claim (verbatim).** "the antisymmetric component becomes progressively larger, mainly because a larger fraction of the rf current flows through the MoTe2 layer, thereby enhancing the Oersted field." (p. 9)

**Internal evidence.** |V_A| is larger for the thick films (2.0 and 2.76 µV at 15 and 20 nm) than the thin ones, though not monotonically (0.76, 0.44, 0.68 µV at 2, 4, 8 nm). The cause given is not computed. With the paper's ρ(MoTe2) = 9.69×10⁻⁴ Ω·m and ρ(Py) = 45 µΩ·cm = 4.5×10⁻⁷ Ω·m, a literature value for a 4 nm film [C-009] (the paper gives none; ref. [61] tabulates 40 µΩ·cm [C-014]), parallel conduction puts in MoTe2

G_MoTe2 / G_Py = (t_M/ρ_M)/(t_Py/ρ_Py) = (20 nm / 9.69×10⁻⁴)/(7 nm / 4.5×10⁻⁷) = 2.06×10⁻⁵ S / 1.56×10⁻² S = 1.3×10⁻³.

So about 0.13% of the current at 20 nm and 0.02% at 3 nm. Even with ρ(MoTe2) ten times lower and ρ(Py) 10⁻⁶ Ω·m the fraction stays below 3%.

**Literature.** The Oersted field in this method is set by the current in the non-magnetic layer [C-009].

**Alternatives.** Changing Py resistivity or AMR with growth on thicker MoTe2; inductive or capacitive rf currents and CPW fields; a field-like torque; a thick-film MoTe2 resistivity far below the 3 nm value.

**Standard practice.** Measured sheet resistances and a stated current split (P-16).

**Strongest reading.** The authors' reply is that the share does grow with thickness, and that thick films may conduct much better than the 3 nm film measured (about 11% of the current at 20 nm for ρ = 10⁻⁵ Ω·m). The first does not make it the main cause; the second is not measured. As shown, |V_A| is larger in the thickest films and its cause is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: App. A resistivity, Fig. 6; C-009; C-014
- **Would settle it:** Device resistance against MoTe2 thickness and Py-only resistivity.
- **Summary:** On the only MoTe2 resistivity given, well under 1% of the current flows in MoTe2.

### D-03: response not symmetric under 180° rotation

**Check.** Printed |V_A| at 45°/225° are 0.76/0.26, 0.44/0.32, 0.68/0.45 µV (2, 4, 8 nm) and 2.00/1.93, 2.76/2.87 µV at 15 and 20 nm; |V_S| at 2 nm is 1.51/1.50. So an asymmetry is clear in V_A of thin films, weak or absent elsewhere. No uncertainties or angle-zero calibration are given. The sign differs in the 3 nm device of Fig. 8b, where |V_A| is larger near 225°, unlike the films of Figs. 5 and 6.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 5, 6, 8b
- **Would settle it:** Repeated angle scans with fitted offsets and uncertainties.
- **Summary:** Asymmetry is clear mainly in V_A of thin films and changes sign in one device.

### D-04: an out-of-plane torque component

**Claim (verbatim).** "This behavior is reproduced by the fitting curves and reveals the presence of an additional out-of-plane torque component." (p. 9)

**Internal evidence.** The sin 2φ term fits the asymmetry. In Fig. 8b it is about 0.11 µV in V_A. A fit with an added term reproducing the data does not identify the term's origin.

**Literature.** An angle-independent out-of-plane torque is symmetry-forbidden in bilayers without a broken in-plane symmetry [C-006]. Sputtered 1T′-MoTe2 with such torques was textured in plane and strained [C-007]; no texture is shown here.

**Alternatives.** Angle-zero error, magnet or sample misalignment (the [C-006] fits include an offset angle), field-dependent non-collinearity, non-uniform rf current from silver-ink contacts, a thickness or deposition gradient (which would give a real in-plane asymmetry), thermal voltages.

**Standard practice.** Pt/Py control angle scan at the same setup, current-direction rotation, several devices (P-6, P-7).

**Strongest reading.** Some devices have a small V_A asymmetry that a sin 2φ term describes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 6, 8; C-006
- **Would settle it:** The same angle scan on Pt/Py and on MoTe2 devices patterned at several current directions.
- **Summary:** The asymmetry is seen, but setup artefacts are not excluded for a torque that symmetry normally forbids.

### D-05: lineshape assignment of torques (Eqs. 5.1, 5.2)

**Claim (verbatim).** "Since 𝑉𝑆 and 𝑉𝐴 are proportional to 𝜏𝐷𝐿 (𝜙) and 𝜏𝐹𝐿 (𝜙), respectively" (p. 10)

**Internal evidence.** Eq. 5.1 puts the out-of-plane "damping-like" term τ_DL^⊥ in V_S and Eq. 5.2 the "field-like" one in V_A.

**Literature.** V_S measures the in-plane torque and V_A the out-of-plane torque [C-006] [C-007]. A z-polarized spin current gives a damping-like torque m × (m × ẑ), which points out of the plane for in-plane m and so enters **V_A**, and a field-like torque m × ẑ, in plane, which enters **V_S** [C-007]. The assignment for the out-of-plane terms is therefore reversed; for the conventional y-polarized terms it is right.

**Alternatives.** If the paper's τ^⊥ symbols mean "out-of-plane torque" rather than "torque from z spins", the labels DL/FL are still exchanged.

**Standard practice.** P-17.

**Strongest reading.** V_S ∝ conventional DL torque and V_A ∝ conventional FL plus Oersted torques.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 5.1, 5.2; C-006; C-007
- **Would settle it:** Restating Eqs. 5.1–5.2 and the torque types inferred from them.
- **Summary:** For z-polarized spins the damping-like torque appears in V_A, not V_S.

### D-06: origin at the FM/MoTe2 interface

**Claim (verbatim).** "this symmetry reduction likely originates at the FM/MoTe2 interface, where the structural inversion asymmetry, interfacial strain, or local disorder can break the spatial symmetry" (p. 10)

**Internal evidence.** No strain or texture is measured. In the one Au-spacer pair the drawn V_A fit loses its sin 2φ term (F-01), which points to the contact as the location. The sentence says "likely".

**Literature.** Structural inversion asymmetry along ẑ keeps all vertical mirror planes, so by itself it cannot allow the angle-independent out-of-plane torque; an in-plane symmetry must be broken [C-006]. Isotropic disorder does not break it on average.

**Alternatives.** Deposition-geometry anisotropy (oblique sputtering, gradient), in-plane texture or strain, or setup artefacts.

**Standard practice.** Structural evidence for the in-plane anisotropy (P-7).

**Strongest reading.** The asymmetry is tied to the MoTe2/Py contact in one device pair; the symmetry-breaking mechanism is not identified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §2.2, Fig. 8b,d; C-006
- **Would settle it:** In-plane texture and strain measurements and a wafer-rotation dependence.
- **Summary:** The interface location has one-pair support; the listed causes do not by themselves allow the torque.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
