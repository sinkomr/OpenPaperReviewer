# Group E: Strain-induced transition on Ag nanowires

Re-read: p. 9–11, Fig. 4a–h (viewed). References read: ref. 45 (C-003), ref. 39 (C-002).

### E-01: Flake predominantly AFE before transfer

**Claim (verbatim).** "we first prepared a multilayer NbOCl2 flake, predominantly in the antiferroelectric phase, on a gel-film (Figure S6)" (p. 9)

**Internal evidence.** The evidence is Fig. S6, not supplied. After transfer, Fig. 4f shows the interior of the uncovered flake SHG-dark (~3–5 a.u.), but the flake perimeter is bright (up to ~10^2 a.u. on the map's log scale), so the flake is not uniformly SHG-silent. "Antiferroelectric" rests on D-03.

**Literature.** None.

**Alternatives.** As in D-03.

**Standard practice.** SHG and Raman maps of the same flake before and after transfer.

**Strongest reading.** After transfer the flake interior away from the wire is SHG-dark.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: p. 9 (Fig. S6 not supplied); Fig. 4f
- **Would settle it:** Fig. S6, and SHG/Raman maps of the same flake before transfer.

### E-02: b axis perpendicular to the nanowire

**Check.** The P5 polar plot (Fig. 4c inset) has its lobes perpendicular to the wire, consistent with the method of A-03.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-03: Flake ~89 nm, AgNW ~56 nm

**Check.** Fig. 4e shows a flake step of ~89 nm and a bare-wire height of ~56 nm on line L2, as stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-04: Maximum bending strain ≈ 0.26%

**Claim (verbatim).** "where h is the thickness of NbOCl2 (~89 nm), t is the height of the curved NbOCl2 (~92 nm), w is the width of the curved NbOCl2 (5.7 μm), and v is NbOCl2’s Poisson’s ratio (0.24). Substituting these values yields 𝜀 ≈ 0.26%." (p. 10)

**Internal evidence.** Recomputed: π²·89·92 / ((1−0.24²)·5700²) = 80 810 / 30 620 000 ≈ 0.264%, so the arithmetic agrees. But the bump height t ≈ 92 nm exceeds the wire diameter (~56 nm, E-03); a flake draped over a 56 nm wire cannot be lifted 92 nm without something else under it (residue, a bubble, or a fold). With t = 56 nm the same formula gives ≈ 0.16%. The paper says the value is an upper estimate and that strain changes sign through an 89 nm plate (p. 10). No uncertainty is given and the strain is not measured (e.g. by Raman shifts) (P-3, P-32). The source of Eq. (1) (ref. 45) concerns mono- and bilayer MoS2; its formula could not be read (C-003).

**Literature.** Ref. 39 reports a 0.65% threshold for a strain-driven transition along the polar axis, in the FE→AFE direction (C-002); 0.26% (or 0.16%) is below it, and the paper does not compare.

**Alternatives.** Trapped residue or bubbles alter both the strain and the local optical environment.

**Standard practice.** Strain measured locally (Raman mode shifts with known deformation potentials) and compared with the theoretical threshold (P-32, P-42).

**Strongest reading.** The formula, with the paper's inputs, gives an upper bound of ~0.26%; a lower value (~0.16%) follows if the lift equals the wire diameter.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (1), Fig. 4e; C-002; C-003
- **Would settle it:** a Raman map of P-mode shifts across the wire giving the local strain directly.

### E-05: SHG only where NbOCl2 overlies the AgNW

**Claim (verbatim).** "Within the unstrained regions of the NbOCl2, the SHG emission is nearly undetectable, consistent with antiferroelectric symmetry. In contrast, the NbOCl2 regions directly overlaid with the AgNW exhibit a pronounced SHG signal." (p. 10)

**Internal evidence.** Fig. 4f–g show a narrow line of enhanced SHG along the wire under the flake (peak ~22–25 a.u. over ~3–5 a.u. background) and no signal on the bare wire or substrate. The signal is "pronounced" relative to the background but small in absolute terms: the FE flakes of Figs 1 and 3 reach ~10^4 a.u. in maps (integration conditions are not stated, so the comparison is indicative only; P-40). "Consistent with antiferroelectric symmetry" is consistent with any centrosymmetric state (D-03).

**Literature.** None.

**Alternatives.** Assessed in E-07 and E-08.

**Standard practice.** Bare wire and substrate controls are shown (P-5), which is good.

**Strongest reading.** As written, as an observation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-06: SHG spectrum at S3 matches the ferroelectric phase

**Check.** Fig. 4h shows a peak at 532 nm at S3 only. The spectrum of SHG at 532 nm from a 1064 nm pump is the same whatever the source of χ(2), so its spectral shape cannot identify the FE phase; it identifies SHG. The claim holds only as "S3 shows SHG at the expected wavelength".

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4h
- **Would settle it:** not needed beyond rewording; the identification rests on E-08.

### E-07: Consistent with strain-induced AFE-to-FE, near-field enhancement not excluded

**Check.** The statement is hedged: the data are consistent with a strain-induced transition, and the paper itself names the competing explanation (near-field enhancement of residual FE signal by the AgNW). Both statements are accurate descriptions of what Fig. 4 can and cannot show.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-08: Two-fold pattern along b is direct evidence of a strain-induced polar axis

**Claim (verbatim).** "A clear two-fold polarization pattern is observed, with maxima aligned along the b-axis direction, providing direct evidence that the SHG signal arises from strain-induced emergence of a macroscopic polar axis in NbOCl2, i.e., an AFE-to-FE phase transition." (p. 11)

**Internal evidence.** The inset of Fig. 4h shows a two-lobed pattern with maxima along b. This pattern is what any SHG source with a polar axis along b gives, including the residual FE NbOCl2 that the paper says may be enhanced by the wire (E-07). Here b is perpendicular to the wire, and a metal nanowire's transverse near-field enhancement is strongest for light polarized perpendicular to its axis, that is along b as well; so the pattern does not separate the two explanations. A strain gradient across the bend also breaks inversion along b. The strain is below the 0.65% threshold in C-002, which reports the FE→AFE direction.

**Literature.** C-002 (strain along the polar axis drives FE→AFE above 0.65%, abstract). C-003 (in MoS2/TiO2 the anisotropic enhancement was attributed to directional strain; a dielectric wire there, unlike Ag here).

**Alternatives.** (1) Plasmonic near-field enhancement of residual FE (named by the paper); residual FE is present even in "predominately antiferroelectric" regions by the paper's own fits (P1H ~13% at S7, D-07), so there is material to enhance. (2) Strain-gradient (flexoelectric) SHG. (3) Enhanced SHG from the bright FE perimeter regions coupling to the wire. None is excluded by a measurement.

**Standard practice.** A control with a dielectric nanowire of the same size, or Raman P1 maps over the wire showing a P1L→P1H conversion, would isolate strain from field enhancement (P-39).

**Strongest reading.** The enhanced SHG along the wire has a polar axis along b.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Fig. 4h inset, p. 10; C-002
- **Would settle it:** a Raman P1 map across the wire showing P1L converting to P1H at the bend, plus a dielectric-nanowire control.

### E-09: Spatially selective, strain-mediated AFE-to-FE transition achieved

**Claim (verbatim).** "By integrating NbOCl2 with one-dimensional silver nanowires, we achieve spatially selective, strain-mediated AFE-to-FE phase transition." (Abstract)

**Internal evidence.** One hybrid is shown (P-17). SHG is enhanced along the wire (E-05), with a b-oriented pattern (E-08). Strain is estimated, not measured (E-04). No Raman evidence of AFE→FE conversion at the wire is shown, although the paper uses Raman P1 as its phase criterion elsewhere. The paper's own text (p. 10) leaves near-field enhancement open, but the abstract does not carry that caveat.

**Literature.** C-002 as in E-08.

**Alternatives.** As E-08.

**Standard practice.** P-32, P-39, P-40 and reproducibility across hybrids (P-17).

**Strongest reading.** Draping a SHG-dark NbOCl2 flake over a Ag nanowire produces spatially selective, b-polarized SHG along the wire; its mechanism is not identified.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-08
- **Basis:** paper: Fig. 4; p. 10
- **Would settle it:** Raman P1 mapping over the wire on several hybrids, with a dielectric-wire control.

## Group E summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-09 (G-06)
- Registry changes made in this phase: none
