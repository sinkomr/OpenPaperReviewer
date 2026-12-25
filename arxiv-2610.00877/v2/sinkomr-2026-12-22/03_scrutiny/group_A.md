# Phase 3: Group A, samples, structure and electronic structure

### A-01: Globally centrosymmetric structure

**Claim (verbatim).** "this compound crystallizes in a globally centrosymmetric structure with partially occupied intercalated Cr sites" (Sec. I, p. 4; Sec. II, p. 5)

**Internal evidence.** A C2/m refinement with partial Cr3 and Cr4 occupancies is described (Sec. V.D). No R factors, goodness of fit, reflection count, CIF or test of an acentric alternative is given. The setting was chosen by comparing R_int between trigonal and monoclinic options, which does not test inversion symmetry.

**Literature.** Saha et al. [C-001] found in Cr1+δTe2 (δ ≈ 0.3) that the integer reflections alone reproduce a centrosymmetric model, while weak half-order reflections reveal a 2×2×2 superstructure with unequal occupation of the two gaps and no inversion centre. Their δ differs from x = 0.205.

**Alternatives.** An acentric superstructure would give a net bulk DMI and change the interpretation of E-07. Nothing shown excludes it.

**Standard practice.** Refinement statistics, the deposited CIF and a search for superlattice reflections (P-26).

**Strongest reading.** The average structure can be described in C2/m with partially occupied intercalant sites.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. V.D; C-001
- **Would settle it:** Deposit the CIF with refinement statistics and test acentric subgroups against long-exposure data for half-order reflections.
- **Summary:** Partial occupancy is refined; centrosymmetry is assumed by the chosen group and no refinement statistics or superstructure test is shown.

### A-02: Partial occupancies

**Check.** Fractional occupancies from a free refinement imply that not every equivalent site is filled. No uncertainties on the occupancies or refinement statistics are given, and whether the vacancies are short-range ordered is not tested.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. V.D
- **Summary:** Partially occupied sites imply site disorder in the average structure.

### A-03: Stoichiometry

**Claim (verbatim).** "the compound has a precise stoichiometry (within ±0.05) of Cr4.82Te8 (x = 0.205 in Cr1+x Te2)" (p. 5)

**Internal evidence.** With site multiplicities 2 (Cr3) and 4 (Cr4), which the paper does not state, 2×0.430 + 4×0.194 = 1.64 intercalants per cell of 8 host Cr, x = 0.204, consistent. The ±0.05 has no stated origin.

**Alternatives.** Crystal-to-crystal variation; the refined fragment may differ from the magnetometry, transport, ARPES and LTEM pieces.

**Standard practice.** EDX, EPMA or ICP on the measured crystals (P-17, P-22).

**Strongest reading.** The refined fragment has x ≈ 0.20.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. V.D
- **Would settle it:** Composition analysis of the measured crystals and the lamella.
- **Summary:** One refined fragment, no independent composition analysis, and no statement that other samples have this x.

### A-04: SAED agrees with SCXRD

**Check.** For the reported cell, d(040) = b/4 = 1.953 Å and d(023̄), from the projected axes b = 7.811 Å and c sin β = 6.760 Å, is 1.952 Å, so the hexagonal appearance follows. The simulated pattern is in the supplement, not supplied; it is not needed for this check.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(d)
- **Summary:** Sharp pattern with spacings that match the reported cell.

### A-05: STM in-plane constant

**Claim (verbatim).** "This value corresponds to half of the b lattice constant obtained from the SCXRD-measured unit cell, indicating good agreement between surface-sensitive and bulk measurements." (p. 6; Fig. 1(e))

**Internal evidence.** 4.05 / 3.905 = 1.037. No piezo calibration or uncertainty is given, and STM was at 4.6 K against ambient-temperature XRD.

**Alternatives.** Piezo calibration or drift; neither is quantified.

**Standard practice.** Calibration and uncertainty (P-23).

**Strongest reading.** The STM periodicity agrees with b/2 to about 4%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6
- **Would settle it:** STM calibration on a reference surface.
- **Summary:** 4.05 Å against b/2 = 3.905 Å is a 3.7% difference with no STM uncertainty.

### A-06: STM step height

**Claim (verbatim).** "Additional topographic STM measurements confirm a step height consistent with approximately one-half of the SCXRD-measured a lattice constant" (p. 6)

**Internal evidence.** Only asserted in the main text. a/2 = 5.99 Å is the layer spacing expected for the cell.

**Strongest reading.** Not assessable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6
- **Would settle it:** The supplementary topographs and line profiles.
- **Summary:** The topographs are in supplementary material that was not supplied.

### A-07: ARPES hole pockets

**Claim (verbatim).** "There are two hole pockets clearly visible from the spectrum with one crossing the Fermi energy, giving rise to the metallic character of Cr1+x Te2." (p. 7; Fig. 1(f))

**Internal evidence.** The PDF builds Fig. 1(f) from two embedded images that match pixel for pixel (correlation 0.9999 after a 1 px offset), one placed mirrored. So the two sides are one data set, and neither caption nor methods says the spectrum was symmetrized. After contrast enhancement broad hole-like features are visible; no momentum or energy distribution curves are shown.

**Alternatives.** Not applicable to metallicity, which ρ(T) also shows.

**Standard practice.** State symmetrization, show the unsymmetrized cut and MDCs (P-14, P-15).

**Strongest reading.** Broad hole-like dispersions reach toward the Fermi level on the measured side; the compound is metallic.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(f)
- **Would settle it:** The unprocessed spectrum on both sides of Γ with MDC fits at E_F.
- **Summary:** The panel is one half-spectrum mirrored, which is not stated, and the bands are faint and unfitted.

### A-08: Resemblance to CrTe2 bands

**Claim (verbatim).** "these ARPES features closely resemble previously reported band structures of CrTe2 [7]" (p. 7)

**Literature.** Zhang et al. [C-006] report two hole-like valence bands near the Fermi level at Γ in MBE CrTe2 films, measured at 21.2 and 40.8 eV.

**Alternatives.** Te 5p-derived hole bands at Γ are common to many tellurides, so resemblance alone says little.

**Strongest reading.** Both show hole-like bands near Γ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; paper: Fig. 1(f)
- **Would settle it:** Overlaid dispersions from both materials with fitted positions.
- **Summary:** Qualitative resemblance to hole bands near Γ; no side-by-side comparison, and the films and photon energies differ.

### A-09: Fermi-level shift from intercalation

**Claim (verbatim).** "The excess Cr intercalated in Cr1+x Te2 shifts the Fermi energy relative to CrTe2, as demonstrated by the consistency between experimental and simulated ARPES results." (p. 7)

**Internal evidence.** No shift value is given in the main text. The DFT is for CrTe2 with STM lattice constants (Sec. V.E).

**Alternatives.** Hybridization with intercalant states, k_z selection at 11 eV.

**Strongest reading.** Not assessable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7; Sec. V.E
- **Would settle it:** The simulated spectra, the applied shift, and a supercell calculation including intercalants.
- **Summary:** The simulation and the size of the shift are only in the missing supplement.

## Group A summary

- Verdicts: 2 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
