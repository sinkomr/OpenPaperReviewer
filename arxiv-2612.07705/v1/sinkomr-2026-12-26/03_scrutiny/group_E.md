# Phase 3: Group E, angular magnetoresistance and fermi surface

### E-01: C4 to C2 crossover

**Claim (verbatim).** "In weak magnetic fields, the angular dependence exhibits a distinct four-fold (C4 ) symmetry that transitions into a two-fold (C2 ) symmetry with increasing field" (Sec. 3.2, p. 11; Fig. 3c)

**Internal evidence.** Fig. 3c at 1 T: ρ(90°)/ρ(0°) ≈ 1.0015; Fig. 3d at 1 T: up to 1.0023 at 4 K, with the arms at 0° near 1.000. A C4-symmetric pattern requires equality. Values at 0°, 45° and 90° from Fig. 3c,d give, at 2 K and 1 T, cos 2θ and cos 4θ amplitudes of similar size (about 0.07-0.08% each). Between 1 and 3 T, ρ(90°)/ρ(0°) falls through 1 to about 0.987: the two-fold term changes sign and grows to several times the four-fold one.

**Literature.** Cross-shaped patterns that mix cos 2θ and cos 4θ are common in cubic metals.

**Alternatives.** Rotator misalignment or contact geometry could add a two-fold term; no alignment check is described.

**Standard practice.** Decompose into cos 2θ and cos 4θ amplitudes against field (P-26).

**Strongest reading.** The angular MR has both two-fold and four-fold components already at 1 T, and the two-fold one dominates by 3 T. The paper's account of a change from a four-fold-looking to a two-fold pattern survives with that caveat.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c,d
- **Would settle it:** Fourier amplitudes C2(B, T) and C4(B, T) with uncertainties.
- **Summary:** At 1 T a two-fold term about as large as the four-fold one is already present; it dominates by 3 T.

### E-02: Lorentz force reading

**Claim (verbatim).** "transitions into a two-fold (C2 ) symmetry with increasing field, reflecting the growing influence of the Lorentz force" (Sec. 3.2, p. 11)

**Internal evidence.** With θ the angle between I and B (as the text defines it), the Lorentz force on the drift current vanishes at 0° and is largest at 90°. Fig. 3c at 3 T has ρ(90°) about 1.3% below ρ(0°). If instead B rotates in the (100) plane, normal to I, the force is the same at every θ and cannot produce a two-fold term.

**Literature.** Textbook magnetotransport.

**Alternatives.** Spin-disorder or spin-orbit anisotropic MR tied to the magnetisation direction can give either sign.

**Standard practice.** State the geometry (P-26).

**Strongest reading.** The two-fold term at high field is real; a simple Lorentz-force origin does not give its sign: ρ at 90° falls relative to 0° as the field grows. A strongly anisotropic Fermi surface could reverse the usual order, but none is shown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; Sec. 3.2, p. 11
- **Would settle it:** Geometry statement and a separate orbital versus spin decomposition.
- **Summary:** Orbital (Lorentz) MR is largest for B ⊥ I, but at high field ρ at 90° is the minimum.

### E-03: Four-fold to 50 K

**Claim (verbatim).** "the C4 periodicity remains evident up to 50 K under an external magnetic field of 1 T" (Sec. 3.2, p. 11; Fig. 3d)

**Check.** Each curve in Fig. 3d, including 50 K, has four lobes. The lobes at 0° and 90° are unequal (E-01), so this is a four-fold component rather than exact C4 symmetry.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Summary:** A four-fold cross-shaped modulation is visible at every temperature to 50 K.

### E-04: [100] called two-fold

**Claim (verbatim).** "HoNiSb crystallizes in a non-centrosymmetric cubic structure, in which the [100] axis possess a two-fold symmetry." (Sec. 3.2, p. 11)

**Internal evidence.** F-43m has point group -43m, whose <100> axes are -4 (S4) axes. B is an axial vector, unchanged by inversion, so -4 acts on B as a 90° rotation. With I ∥ [100] and B rotated normal to I, ρ(B) must then repeat every 90°. With B rotated in a plane containing I, four-fold harmonics from cubic anisotropy are allowed (cos 4θ), alongside cos 2θ.

**Literature.** Transverse rotation about a cubic axis giving four-fold and transverse-to-longitudinal giving two-fold patterns is what Ref. [47] shows for cubic Pd3Pb [C-011]; the earlier DyNiSb paper reports the same pair [C-005].

**Alternatives.** The only proper rotation about [100] in -43m is indeed two-fold, which may be what the sentence means. The axis is nevertheless -4, and for a field-dependent resistivity the difference disappears, because inversion leaves B unchanged.

**Standard practice.** Compare the observed symmetry with that required by the crystal (P-26).

**Strongest reading.** The crystal lattice is an ordinary and sufficient source of a four-fold component.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 1, p. 2 (space group F-43m)
- **Would settle it:** None needed beyond stating the rotation plane.
- **Summary:** In F-43m the cube axes are four-fold rotoinversion axes, so the lattice alone permits and can require four-fold angular MR.

### E-05: Magnetism not sole cause

**Claim (verbatim).** "the magnetic symmetry cannot be the sole reason for the four-fold periodicity observed in ρ(θ)" (Sec. 3.2, p. 11)

**Check.** The component is present at 50 K, about ten times TN, so long-range magnetic order cannot be its only source.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Summary:** The four-fold component persists far above the ordering temperature.

### E-06: Pd3Pb comparison

**Claim (verbatim).** "A similar temperature-independent four-fold symmetry was reported, for example, in the flat-band topological metal Pd3 Pb [47]." (Sec. 3.2, p. 11)

**Internal evidence.** Cited only.

**Literature.** The submitted version of Ref. [47] shows the transverse four-fold pattern at 1.8 K and 9 T; no temperature series of the angular MR appears [C-011]. The published version was not opened.

**Alternatives.** Not applicable.

**Standard practice.** Cite a source that shows the temperature dependence.

**Strongest reading.** Pd3Pb shows four-fold transverse angular MR, attributed there to Fermi-surface anisotropy.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-011
- **Would settle it:** The published text of Ref. [47], or a different source.
- **Summary:** The cited work shows four-fold angular MR only at 1.8 K and 9 T.

### E-07: TbPtBi comparison

**Claim (verbatim).** "magnetic torque measurements revealed a four-fold symmetry that transitions to two-fold at elevated temperatures in a field of 1 T" (Sec. 3.2, p. 11)

**Check.** The abstract of Ref. [46] says torque and temperature-dependent AMR show spin order governs the symmetry below TN at low field, with two-fold symmetry taking over as field increases [C-010]; the temperature statement at 1 T cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-010
- **Would settle it:** Full text of Ref. [46].
- **Summary:** Only the abstract was reached; it does not state the torque result as described.

### E-08: Fermi-surface symmetry

**Claim (verbatim).** "these features most likely reflect the symmetry of the Fermi surface, similar to the behavior reported for the sister compound DyNiSb [31]" (Sec. 3.2, p. 12)

**Internal evidence.** The argument is elimination: the lattice (dismissed through E-04), magnetism (E-05), leaving the Fermi surface. The first step is wrong.

**Literature.** The DyNiSb paper infers the same from the same kind of data [C-005]; it is not independent evidence.

**Alternatives.** Crystal anisotropy of scattering, paramagnetic spin anisotropy in a CEF-split ion with a field-induced moment, or Fermi-surface anisotropy; the last is itself one form of crystal symmetry.

**Standard practice.** Quantum oscillations, or a calculation of angular MR from the bands (P-27).

**Strongest reading.** The four-fold component is consistent with the cubic electronic structure; that says nothing specific about the Fermi surface topology.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c,d; C-005
- **Would settle it:** Angular MR calculated from the computed bands compared with data, or quantum oscillations.
- **Summary:** Crystal and spin-scattering anisotropy give the same symmetry and are not excluded.

### E-09: Fermi-surface reconstruction

**Claim (verbatim).** "an external magnetic field likely induces a reconstruction of its Fermi surface" (Abstract; Sec. 3.2, p. 12)

**Internal evidence.** The only evidence is the change of ρ(θ) with field at 2 K: a smooth evolution of a 0.1-1.3% anisotropy. No Hall effect, quantum oscillations or field-dependent band calculation is reported; the DFT has no field and keeps Ho 4f in the core. Over the same 1-3 T the magnetisation rises from 1.9 to 5.4 µB (Fig. 2b) and passes the dM/dB maximum.

**Literature.** The cited HH examples [46, 48, 49] concern other compounds; for TbPtBi the abstract proposes field-induced band splitting [C-010].

**Alternatives.** (i) Longitudinal versus transverse anisotropic MR whose spin part grows with M. (ii) Spin-reorientation or metamagnetism near 1.25 T in the ordered state. (iii) Change of the orbital term against the spin term. Each gives a field-driven change of symmetry without any change of the Fermi surface topology; none is excluded.

**Standard practice.** A tier-3 electronic-structure claim needs a probe of the Fermi surface (P-10, P-27).

**Strongest reading.** The angular anisotropy of ρ at 2 K changes with field. That is all the data show.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3c; paper: Sec. 3.2, p. 11; C-005
- **Would settle it:** Quantum oscillations or field-dependent Hall and MR in high field on the same crystal; alternatively show that the C2 and C4 amplitudes do not scale with M(B, T).
- **Summary:** A smooth change of anisotropy between 1 and 3 T has ordinary causes; no Fermi-surface probe is used.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 3 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Registry changes made in this phase: none
