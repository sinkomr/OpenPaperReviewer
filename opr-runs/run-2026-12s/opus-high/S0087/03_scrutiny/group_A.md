# Group A: Samples and electronic structure

### A-01: EDX composition range

**Check.** EDX with EPMA cross-check is standard for compositions of this level (p. 5). No uncertainty on x is given (P-3); at ≈ 1–2 at.% Fe (x = 0.27–0.67 out of 32 atoms per formula unit) a typical EDX uncertainty is a sizeable fraction of x, but no conclusion depends on x to better than its ordering.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** EDX/EPMA compositions are reported; uncertainties are missing but no conclusion depends on their precision.

### A-02: Homogeneous elemental distribution

**Claim (verbatim).** "EDX elemental mapping confirms the homogeneous spatial distribution of Rh, Fe and S elements across the as-grown single crystals, verifying the absence of elemental segregation during synthesis." (p. 5, Fig. 1e)

**Internal evidence.** Fig. 1e shows uniform-looking maps with a 20 µm scale bar; the Fe map for x = 0 is replaced by an SEM image. EDX maps of this kind resolve features of order 1 µm and detect concentrations of order 0.1–1 at.%.

**Literature.** No source is needed.

**Alternatives.** Fe clusters or Fe-rich inclusions below the micron scale, or below the EDX detection limit, are not excluded. This matters for D-04 (ppm-level ferromagnetic impurities) and D-08 (clusters behave like a cluster glass).

**Standard practice.** EDX maps establish homogeneity at the micron scale (P-8). Excluding nanoscale segregation would need TEM/STEM-EDX or a local probe; that is optional for the doping claim itself.

**Strongest reading.** No segregation is visible at the micron scale and at the EDX detection limit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** STEM-EDX on a doped crystal, or Mössbauer spectroscopy to identify the Fe environments.
- **Summary:** Maps show homogeneity at the micron scale only; they cannot exclude nanoscale Fe clustering or ppm-level impurity phases.

### A-03: Single phase on Fe substitution

**Claim (verbatim).** "These results indicate that the crystal structure of Rh17-xFexS15 is essentially retained upon Fe substitution, with no impurity phases formed." (p. 6)

**Internal evidence.** Fig. 1g shows powder XRD for x = 0 and x = 0.67 with all peaks indexed to Pm-3m; intermediate compositions are not shown. No refined lattice parameter is given for the "marginal" peak shift.

**Literature.** Naren et al. [C-001] report the same structure (a = 9.9093 Å, two formula units per cell).

**Alternatives.** Laboratory powder XRD detects secondary phases at about the 1% level. Impurities that could produce the weak ferromagnetism of Fig. 3e need only be at the ppm level (see D-04), far below this.

**Standard practice.** Rietveld refinement with stated lattice parameters for each x is usual (P-2).

**Strongest reading.** For x = 0 and 0.67 the Rh17S15 structure is retained with no secondary phase above the XRD detection limit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** Rietveld refinements for all x with lattice parameters and a stated detection limit.
- **Summary:** XRD shows no secondary phase at the percent level for x = 0 and 0.67; "no impurity phases" holds only at that sensitivity.

### A-04: Flat bands and vHs near EF

**Check.** Fig. 1b shows flat band segments shaded along R-X-M-R and Fig. 1c shows sharp DOS peaks within ±0.05 eV of EF, consistent with the text. DFT settings are in the unavailable SI, so the calculation cannot be reproduced, but the claim is a description of the computed result.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The computed bands and DOS in Fig. 1b–c show the flat segments and DOS peaks described.

### A-05: Experimental γ three times the DFT value, indicating strong correlations

**Claim (verbatim).** "As will be shown later, the experimental specific coefficient is 3 times larger than the calculated value, indicating strong electron correlations in this material." (p. 5)

**Internal evidence.** 113/35.2 = 3.2, so the ratio is as stated. Converting the DFT γ: 35.2 mJ mol⁻¹ K⁻² ÷ 2.357 mJ mol⁻¹ K⁻² per (state/eV/f.u.) = 14.9 states/eV per formula unit (calculation). The paper's own McMillan λe-p for x = 0 is 0.57 (Fig. 2i; recomputed 0.574 from ΘD = 472 K, Tc = 5.3 K, µ* = 0.13), which accounts for a factor 1.57 of the 3.2.

**Literature.** Naren et al. [C-001] report an LDA DOS at EF of "around 27 states/eV-formula unit" for Rh17S15, against 46 from heat capacity, and infer "a λ of 0.7" from the ratio. With that band DOS (γband ≈ 64 mJ mol⁻¹ K⁻²), the ratio is 113/64 ≈ 1.8 ≈ 1 + λ. The introduction itself cites refs. 22–24 for a ratio of "3-5".

**Alternatives.** Electron-phonon renormalization (1 + λ ≈ 1.6–1.7) accounts for part or all of the enhancement, depending on which band DOS is used; the DFT DOS at EF of a system with sharp vHs within ±0.03 eV is very sensitive to the exact Fermi level and functional.

**Standard practice.** A correlation claim from γexp/γband normally separates 1 + λe-p and states the DFT settings (P-2, P-8).

**Strongest reading.** γexp exceeds this paper's DFT γ by 3.2; after the paper's own λe-p ≈ 0.57, a residual factor ≈ 2 remains, but with another published DFT DOS the residual is ≈ 1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 2i; C-001
- **Would settle it:** the DFT DOS at EF with stated settings and its sensitivity to EF, compared with γ/(1 + λe-p).
- **Summary:** The factor 3 is right arithmetically, but λe-p ≈ 0.57 explains part of it and another DFT DOS leaves almost no residual correlation enhancement.

### A-06: Z2 indices (1; 011)

**Claim (verbatim).** "Our calculations reveal that the system is in a strong topological phase characterized by Z2 indices (1; 011), where v0 = 1 indicates nontrivial bulk topology." (p. 5)

**Internal evidence.** The paper states the space group is cubic Pm-3m (p. 4, Fig. 1g) and gives the weak indices as "v1 = 0 for the kx = π plane, while v2 = v3 = 1 for the ky = π and kz = π planes" (p. 5). In Pm-3m the threefold rotation about [111] maps kx → ky → kz, so the planes kx = π, ky = π and kz = π are symmetry-equivalent and must have the same 2D Z2 invariant. Weak indices (011) single out the x direction, which the cubic structure does not allow. The text gives each plane's result separately ("v1 = 0 for the kx = π plane, while v2 = v3 = 1 …", p. 5), so the inconsistency lies in the computed plane invariants, not in one misprinted digit; ν0 is built from the same plane invariants (Eqs. 2–3 of [C-005]), so it is not established either, although a corrected calculation could still give ν0 = 1 (e.g. (1; 111)). The WCC evolution is not shown, so where the error lies cannot be traced. The claim that the Fermi-level crossings are enforced (A-07) also raises the question of which gap the indices are defined across; at the R point, which lies on all three π planes, the text describes "pronounced degeneracy" of the two bands crossing EF.

**Literature.** Fu, Kane & Mele [C-005] show that the weak indices define a reciprocal lattice vector Gν and "(ν1ν2ν3) can be interpreted as Miller indices for Gν"; a Gν must be invariant (mod 2) under the point group, and for a cubic point group only (000) and (111) are invariant.

**Alternatives.** The calculation could have been done for a structure of lower symmetry (a magnetic or distorted cell), or the indices refer to a band subset chosen differently in each plane; neither is stated.

**Standard practice.** Topological indices are reported with the band count, the gap, SOC treatment and the WCC plots, and checked against crystal symmetry (P-31, P-2).

**Strongest reading.** A Z2 calculation was performed; its stated outcome is inconsistent with the stated crystal symmetry, so the classification as a strong topological phase with these indices is not established.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4 (space group Pm-3m), p. 5 (v1 = 0, v2 = v3 = 1); C-005
- **Would settle it:** the WCC plots for all six planes, with the band index, gap and SOC setting, computed in the cubic cell.
- **Summary:** Weak indices (011) break the cubic symmetry that makes kx, ky, kz = π planes equivalent; the stated topological classification cannot be right as given.

### A-07: Enforced semimetal

**Claim (verbatim).** "conclusively identifies Rh17S15 as an enforced semimetal wherein the Fermi-level band crossings are symmetry-protected and cannot be gapped without breaking crystalline symmetries" (p. 5)

**Internal evidence.** No irreducible representations, compatibility relations or EBR analysis appear in the main text; the SI is not available. The classification also sits uneasily with A-06: if crossings at EF are enforced, the occupied band set has no continuous gap, and the Z2 indices of A-06 then need a stated gap.

**Literature.** Vergniory et al. (ref. 29) is cited for the method; not opened in this run.

**Alternatives.** Without the irreps, an accidental crossing cannot be told from an enforced one.

**Standard practice.** TQC classification is usually reported with the irreps at high-symmetry points and the database entry (P-2).

**Strongest reading.** The paper states this classification; its evidence is not in the material available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Would settle it:** the irreps at Γ, X, M, R and the resulting classification, or the TQC database entry for Rh17S15.
- **Summary:** The symmetry analysis behind the enforced-semimetal classification is not shown in the available material.

## Group A summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-04, A-05, A-06 (F-01, F-05); A-02, A-03 (D-04)
- Registry changes made in this phase: none
