# Phase 3: Group D, Resonant ARPES

### D-01: α band bottom moves 0.14 eV deeper

**Check.** Fig. 4(b) shows the two parabolic fits coinciding after the shift. The x = 0.25 MDC points extend only to about 0.45 eV below EF after shifting (0.31 eV in the plot), so its bottom is extrapolated; no error bar or raw x = 0.25 map is shown. The shift itself (abstract) is established for this one band.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b)
- **Summary:** The fitted dispersions overlap after a 0.14 eV shift; no uncertainty is given and the x = 0.25 points do not reach the bottom.

### D-02: Nearly rigid band shift from electron doping

**Claim (verbatim).** "Ni substitution induces electron doping, resulting in a nearly rigid shift of the band structure" (Sec. III C)

**Internal evidence.** Only the α band's shift is measured; the paper says β and γ shifts could not be determined. With the fitted parabola (bottom 0.47 eV, kF ≈ 0.36 Å⁻¹), a 0.14 eV rigid shift gives kF ≈ 0.36 × (0.61/0.47)^½ = 0.41 Å⁻¹ and a pocket about 30 % larger. Fig. 4(f) gives α = 0.305 and 0.308 Å⁻² (+1 %).

**Literature.** Hall data [C-001] show electron doping.

**Alternatives.** Orbit not circular or cut at a different kz; contour tracing error; x = 0.25 parabola fitted with unresolved kF. Any of these would undercut either the shift or the areas.

**Standard practice.** kF from MDCs at EF for both compositions, compared with the traced contours (P-10).

**Strongest reading.** One electron band lies 0.14 eV deeper at x = 0.25, consistent with electron doping.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a), 4(b), 4(f); C-001
- **Would settle it:** Overlay MDC kF values on the α contour for x = 0 and 0.25.
- **Summary:** Electron doping is supported; a rigid shift of the band structure is not, and the unchanged α pocket area conflicts with it.

### D-03: β expands, γ shrinks, total area grows 0.697→0.880

**Claim (verbatim).** "The total Fermi-surface area, which is the sum of the electron and hole sheets, is 0.697 Å−2 for x = 0 and 0.880 Å−2 for x = 0.25." (Sec. III C)

**Internal evidence.** x = 0: 0.305 + 0.236 + 0.271 = 0.812 Å⁻². x = 0.25: 0.308 + 0.416 + 0.156 = 0.880 Å⁻². The x = 0 total equals 0.305 + 0.236 + 0.156, i.e. it uses the x = 0.25 hole area. The correct ratio is 1.08, not 1.26. The same areas give ne − nh = 0.270 and 0.568, as quoted.

**Literature.** None needed.

**Alternatives.** None: the values are printed in the same paragraph and plotted in Fig. 4(f).

**Standard practice.** Recompute derived numbers (P-6).

**Strongest reading.** The β pocket is larger and the γ pocket smaller at x = 0.25 by the traced contours; the summed area rises about 8 %.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III C; Fig. 4(f)
- **Would settle it:** Correct the total and every statement derived from it.
- **Summary:** The quoted x = 0 areas sum to 0.812, not 0.697 Å⁻².

### D-04: Carrier density up about 26 %

**Claim (verbatim).** "the carrier density increases by about 26 %." (Sec. V; Sec. III C (as 'Drude weight by about 26%'))

**Internal evidence.** 0.880/0.697 = 1.263 reproduces the 26 %, but 0.697 is an addition error (D-03). Luttinger's count is the net ne − nh (0.270 → 0.568 Å⁻², ×2.1), as the same paragraph then uses; electron plus hole area is not a carrier density or a Fermi volume. No Drude parameters are reported for x = 0 or 0.25, so the Drude-weight version cannot be checked against σ1. A plasma edge 0.9 → 1.0 eV would suggest (1.0/0.9)² ≈ 1.23 only if ε∞ and masses were unchanged, with no uncertainty.

**Literature.** Hall density rises by a factor of about 2.2 (0.77 → 1.70 ×10²² cm⁻³) [C-001].

**Alternatives.** None for the arithmetic.

**Standard practice.** Derive the number from one stated quantity with an uncertainty (P-2).

**Strongest reading.** The net electron density rises; by how much is given by the paper's areas (×2.1), not 26 %.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-03
- **Basis:** paper: Sec. III C; Fig. 4(f); paper: Eq. (A3); C-001
- **Would settle it:** Recompute from ne − nh, or report Drude weights from the fits.
- **Summary:** 26 % is the ratio of 0.880 to a wrong total; the paper's own net areas give a factor 2.1, so the density rise stands but not the number.

### D-05: Factor 2.1 agrees with Hall

**Claim (verbatim).** "an increase by a factor of about 2.1. This ratio is consistent with the increase in the carrier density reported from the Hall resistivity [18]." (Sec. III C)

**Internal evidence.** 0.568/0.270 = 2.10.

**Literature.** Koizumi Table I [C-001]: ×2.2 with the 9 T value at x = 0, ×1.85 with the 73 T value.

**Alternatives.** Chance agreement: ne − nh is a small difference of larger traced areas, so modest contour errors change the ratio strongly.

**Standard practice.** Error bars on areas (P-2, P-10).

**Strongest reading.** The traced areas give a ratio compatible with the Hall ratio.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; paper: Fig. 4(f)
- **Would settle it:** Contour uncertainties propagated into ne − nh.
- **Summary:** The arithmetic and the Hall ratio agree, but the contour areas carry no uncertainty and conflict with the band shift.

### D-06: Densities of 1.81 and 3.81 ×10²² cm⁻³

**Claim (verbatim).** "we obtain the difference between the electron and hole densities as ∼ 1.81 × 1022 cm−3 for x = 0 and ∼ 3.81 × 1022 cm−3 for x = 0.25" (Sec. III C; Fig. 4(f))

**Internal evidence.** ABZ = (2π/a)² with 2π/a ≈ 1.36 Å⁻¹ (Fig. 4c) is 1.86 Å⁻². n_cell = 2 × 0.270/1.86 = 0.29. Cell volume with a ≈ 4.61 Å and c from 2π/c ≈ 0.83 Å⁻¹ (≈ 7.55 Å) is about 161 Å³ = 1.61×10⁻²² cm³, so n = 0.29/1.61×10⁻²² = 1.8×10²¹ cm⁻³. For x = 0.25: 3.8×10²¹ cm⁻³.

**Literature.** Cross-check: Hall 0.77×10²² cm⁻³ is quoted as 1.2 per formula unit [C-001], so 1.81×10²² would be about 2.9 per cell, not 0.29.

**Alternatives.** A spin or sheet-multiplicity factor cannot supply 10 while keeping the quoted areas.

**Standard practice.** State lattice constants and the per-cell value (P-6).

**Strongest reading.** The traced areas correspond to 0.29 and 0.61 net electrons per cell.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (A3); Sec. III C; Appendix A3; Fig. 4(c)
- **Would settle it:** Publish the conversion with a and c.
- **Summary:** Eq. (A3) with the quoted areas gives 1.8 and 3.8 ×10²¹ cm⁻³, ten times smaller.

### D-07: ARPES densities about twice Hall because of the cylinder approximation

**Claim (verbatim).** "These values are about twice those obtained from the Hall resistivity [18]. The reason for this discrepancy is considered to be that the present estimate is based on the cylindrical approximation" (Sec. III C)

**Internal evidence.** Corrected values 1.8 and 3.8 ×10²¹ cm⁻³ (D-06).

**Literature.** Hall: 0.77 and 1.70 ×10²² cm⁻³ at x = 0 and 0.25 [C-001]; ratios 0.23 and 0.22.

**Alternatives.** Missing sheets or multiplicities, CeCoIn5 being a multiband near-compensated metal, or single-band reading of RH [C-001]; the cylinder approximation is not shown to account for a factor of 4–5.

**Standard practice.** A sheet-by-sheet count compared with dHvA (P-10).

**Strongest reading.** The two methods do not agree in absolute value.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-06
- **Basis:** paper: Eq. (A3); C-001
- **Would settle it:** Count all sheets per Brillouin zone at a known kz and compare with Hall.
- **Summary:** With the conversion corrected the ARPES densities are four to five times smaller than Hall, not twice larger.

### D-08: Dc(EF) increases with Ni

**Claim (verbatim).** "it is rather natural to expect Dc (EF ) to increase with Ni substitution." (Sec. III C)

**Internal evidence.** The paragraph notes that a 2D parabolic band has constant DOS. The one measured band (α) is parabolic, quasi-2D as drawn, with unchanged curvature, which gives unchanged DOS. β areas rise and γ areas fall, with unknown masses.

**Literature.** Chen et al. [C-008] report a small Fermi-volume change from hybridization in CeCoIn5 (about 0.1 electron), which bears on separating the two effects but not on Dc.

**Alternatives.** DOS unchanged or falling while n rises, depending on band shapes.

**Standard practice.** Estimate DOS from measured vF and pocket size, or specific heat of the non-4f bands.

**Strongest reading.** The conduction-electron number increases; the sign of the change in Dc(EF) is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III C
- **Would settle it:** kF/vF for every sheet at both x, giving the band DOS.
- **Summary:** No density of states is measured or calculated; a larger carrier number does not fix Dc(EF), as the paragraph itself says.

### D-09: Clear EF peak at x = 0.25 suggests itinerancy

**Claim (verbatim).** "The spectrum of x = 0.25 has a clear peak at EF compared to that of x = 0, suggesting more itinerant behavior." (Appendix E, Fig. 10)

**Internal evidence.** Fig. 10(b): a peak near 0.03 eV appears in both solid (122 eV) and dashed (118 eV) curves. The difference near EF is about 0.11 for x = 0.25 and 0.13 for x = 0, with each panel normalized to its own on-resonance maximum, which lies at different energies.

**Literature.** Not needed.

**Alternatives.** A non-4f band feature, or normalization.

**Standard practice.** A common normalization and a 4f/background ratio (P-4).

**Strongest reading.** The raw x = 0.25 spectrum has a sharper feature at EF, not shown to be 4f weight.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 10
- **Would settle it:** Compare difference spectra normalized identically, with several cleaves.
- **Summary:** The small peak is also in the off-resonance spectrum, and the on−off 4f difference near EF is not larger at x = 0.25.

### D-10: Fermi surface expands

**Claim (verbatim).** "accompanied by an expansion of the Fermi surface and a shift in the band dispersion" (Abstract)

**Internal evidence.** ne − nh 0.270 → 0.568 Å⁻²; summed area +8 % (not 26 %). Fig. 4(d) is dominated by broad non-dispersive intensity; β and γ contours for x = 0.25 are traced on faint structure, partly after curvature processing, by an unstated procedure.

**Literature.** Electron doping and a larger net electron density are consistent with Hall [C-001].

**Alternatives.** Contour assignment, matrix elements and kz integration (the paper puts Δkz above the zone height). The paper argues kz error is common to both samples.

**Standard practice.** Stated contour-extraction method, uncertainties, more than one cleave (P-7, P-10).

**Strongest reading.** The β electron pocket appears larger and the γ hole pocket smaller at x = 0.25.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c)–(f)
- **Would settle it:** MDC-based kF with error bars at both compositions, repeated on further samples.
- **Summary:** The net electron count of the traced contours rises, but α is unchanged, the hole sheet shrinks, the x = 0.25 contours sit on weak features and no uncertainty is given.

### D-11: Carrier density increases

**Check.** Split from D-04 in Phase 7: the direction and the figure of 26 % are judged separately. The paper's net areas rise from 0.270 to 0.568 Å⁻², and Hall data [C-001] give a rise from 0.77 to 1.70 ×10²² cm⁻³.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(f); C-001
- **Summary:** Both the paper's net Fermi-surface areas and published Hall data show the carrier density rising with Ni.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-08
- Registry changes made in this phase: none (D-11 split from D-04 in Phase 7)
