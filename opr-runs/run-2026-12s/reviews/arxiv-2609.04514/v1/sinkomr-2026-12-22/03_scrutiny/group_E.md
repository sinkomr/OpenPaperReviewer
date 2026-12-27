# Phase 3: Group E, First-principles calculations

### E-01: DFT static permittivity

**Claim (verbatim).** "ZIF-zni exhibits a theoretical static dielectric constant value of ε’≈2.09, which is in agreement with experimental measurements" (p. 13; Fig. 6a)

**Internal evidence.** Fig. 6a: Re ε at the lowest wavenumbers ≈ 2.55 ± 0.1; near 1800 cm⁻¹ ≈ 1.95. A static value includes the phonon contributions and must be the low-frequency limit. 2.09 is near the value above the phonons or mid-range, not the limit. Figure and number disagree by about 0.5, far above reading error.

**Literature.** No outside source bears on this beyond any listed under Basis.

**Alternatives.** A different averaging or a figure from another calculation; neither is stated.

**Standard practice.** P-27: departs.

**Strongest reading.** The computed permittivity is between about 2 and 2.6; the claimed agreement at 2.09 is not shown by the figure.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6a
- **Would settle it:** State the static tensor, electronic and ionic parts, and the averaging; recompare with a density-corrected pellet value.
- **Summary:** Fig. 6a's computed ε′ tends to about 2.6 at zero frequency, not 2.09.

### E-02: Direct gap

**Claim (verbatim).** "The computed electronic band structure shows a direct bandgap of 7.20 eV" (p. 14; Fig. S14)

**Internal evidence.** The highest valence state (0.000 eV) is at Z; the lowest conduction states (≈ 7.204 eV) are at X and along the Γ–Z segment, while at Z the lowest is ≈ 7.217 eV. So the minimum gap is indirect by about 0.013 eV. The bands are nearly flat, so no conclusion changes.

**Literature.** No outside source bears on this beyond any listed under Basis.

**Alternatives.** None material to the claim as judged.

**Standard practice.** P-27: departs.

**Strongest reading.** A gap of about 7.2 eV with nearly flat edges.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S14a, b
- **Would settle it:** Report VBM and CBM positions with values.
- **Summary:** Band edges plotted sit at different k points, so the gap is slightly indirect.

### E-03: Band-edge character

**Claim (verbatim).** "the conduction band minimum is dominated by the localized antibonding σ* states centered on the tetrahedral nodes comprising ZnN4" (p. 14; Figs. 6b, S14c)

**Internal evidence.** In Fig. S14c's conduction panel the largest traces are C pz (up to about 14), then C px, C py and N pz; Zn s and p are barely visible. Weight on ring carbon and negligible Zn do not fit states centred on ZnN4. The px, py, pz labels are crystal axes, so they do not by themselves separate π from σ; H, C s, N s and Zn d are not plotted. Fig. 6b's LUCO lobes sit on linker atoms as well as near Zn.

**Literature.** Refs 26 and 27, cited for consistency with ZIF electronic structure, are titled on halide perovskites [C-007] [C-008] (titles only; texts not read).

**Alternatives.** Zn d or diffuse s weight might be missing from the plotted projections; the paper shows none.

**Standard practice.** P-27: departs.

**Strongest reading.** The conduction edge is mainly on linker carbon and nitrogen in the plotted PDOS.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S14c; Fig. 6b
- **Would settle it:** Give integrated atom-projected weights at both edges, including C s and H.
- **Summary:** The plotted PDOS shows carbon p states, mostly pz, at the conduction edge; Zn is negligible.

### E-04: Born charges

**Claim (verbatim).** "density functional perturbation theory (DFPT) reveals large calculated Born effective charges (ZZn ≈ +2.1 and ZN ≈ -0.85), reflecting strong Zn-N covalency and efficient coupling" (p. 14)

**Internal evidence.** No tensor, anisotropy or reference value is given. Z*(Zn) ≈ +2.1 equals the formal charge within 5%; large covalent enhancement would show as a clear departure. Born charges alone do not give a strain response; the piezoelectric tensor, allowed for the polar space group I4₁cd, is not computed.

**Literature.** No outside source bears on this beyond any listed under Basis.

**Alternatives.** Nominal ionic charges.

**Standard practice.** P-27.

**Strongest reading.** The computed Z* values are near nominal.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 14
- **Would settle it:** Report full tensors, compare a porous Zn imidazolate at the same level, and compute the piezoelectric tensor.
- **Summary:** +2.1 is close to the nominal +2, with no comparison showing it is large.

### E-05: Dominant oscillators

**Claim (verbatim).** "Imidazolate ring bending (~667 cm-1) and Zn-N stretching (~350 cm-1) modes exhibit the strongest oscillator strengths" (p. 14; Fig. 6a)

**Internal evidence.** The sentence sits in a discussion of THz modes (p. 13–14). Below 700 cm⁻¹, Fig. 6a's groups near 310 and 667 cm⁻¹ carry the largest ωε″ (about 2.3 and 1.5 in height), so the ranking holds there. Over the whole plot, peaks near 1085 (≈ 2.1) and 1495 cm⁻¹ (≈ 1.8) exceed the 667 one. The Zn–N mode is plotted near 310, not 350 cm⁻¹.

**Literature.** No outside source bears on this beyond any listed under Basis.

**Alternatives.** None material to the claim as judged.

**Standard practice.** P-27.

**Strongest reading.** Among the far-infrared (THz) modes, those near 310 and 667 cm⁻¹ are the strongest.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a
- **Would settle it:** Say "among the far-infrared modes" and tabulate oscillator strengths per mode.
- **Summary:** Holds for the far-infrared modes; over the whole plotted range, higher modes are as strong or stronger.

## Group E summary

- Verdicts: 0 Supported, 1 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-03, E-04
- Registry changes made in this phase: none
