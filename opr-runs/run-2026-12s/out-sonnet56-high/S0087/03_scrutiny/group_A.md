# Phase 3, group A: electronic structure and topology (calculations)

### A-01: two bands at the Fermi level along Γ-R-X

**Claim (verbatim).** "Two bands cross the Fermi level (EF) with pronounced degeneracy near the R point along the Γ-R-X path" (Results, p. 4; Fig. 1b)

**Internal evidence.** Fig. 1b plots Γ-X-M-Γ-R-X-M-R. On the segments touching R, only the band drawn in red crosses EF. The other highlighted band (teal) stays above EF everywhere on the plotted path. The two meet at R, but at about +0.05 eV (read from the plot, ±0.02 eV), not at EF.

**Literature.** Ref. 45 reports two bands at the Fermi surface in its own calculation [C-006], so a second sheet may well cross EF away from the plotted lines.

**Alternatives.** A crossing too shallow to see at this energy scale: the teal band does not approach EF closely enough on the plotted path for that.

**Standard practice.** A Fermi-surface plot or an enlarged band panel would show which bands are partly filled (P-14).

**Strongest reading.** One highlighted band crosses EF along these directions and two bands are degenerate at R slightly above EF.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1b
- **Would settle it:** An enlarged band plot (±0.2 eV) with band indices, or the calculated Fermi surface.
- **Summary:** On the plotted Γ-R-X path only one highlighted band crosses the Fermi level; the second stays above it.

### A-02: flat regions and van Hove peaks

**Check.** Fig. 1c shows a sharp DOS peak just above EF (about 70 states per eV) and another near −0.03 eV, matching the flat segments of Fig. 1b. Spin-orbit coupling is included (SI 1.1); peak energies are model values and no k-mesh convergence test is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1c shows the stated peaks near EF.

### A-03: calculated γ = 35.2 mJ mol⁻¹K⁻²

**Check.** γ = (π²/3)k_B²N(EF) = 2.357 mJ mol⁻¹K⁻² × N(EF in states/eV per formula unit). Fig. 1c gives N(EF) ≈ 30 ± 8 states/eV per cell of two formula units, so γ ≈ 35 ± 9: consistent. The value is sensitive to the position of EF on the flank of the peak. Ref. 45 quotes a larger experiment-to-calculation ratio from another calculation [C-006].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Recomputed from the plotted density of states within reading accuracy.

### A-04: threefold ratio as evidence of strong correlations

**Claim (verbatim).** "the experimental specific coefficient is 3 times larger than the calculated value, indicating strong electron correlations in this material" (Results, p. 5)

**Internal evidence.** 113/35.2 = 3.2, so the ratio is right. The measured γ also contains the electron-phonon factor (1 + λ). The paper's own λ ≈ 0.57 (Eq. 3, parent) gives 3.2/1.57 ≈ 2.0 left for electron-electron and spin effects.

**Literature.** The NMR study attributes the enhancement to correlations among Rh 4d states [C-008].

**Alternatives.** Electron-phonon enhancement (not subtracted); EF placed differently on a sharp DOS peak, which changes the calculated γ strongly.

**Standard practice.** The ratio is normally corrected for (1 + λ) before correlations are quoted (P-7).

**Strongest reading.** The mass is enhanced by about a factor of 3 over the band value, of which about a factor of 2 is not accounted for by the paper's phonon estimate: moderate correlation, on this model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5 and Eq. 3; C-008
- **Would settle it:** The DOS at EF with a convergence test, and the ratio γ_exp/[γ_band(1+λ)] from an independent λ.
- **Summary:** The ratio is correct but includes the phonon mass enhancement; about half is left for correlations.

### A-05: surface states traversing the zone edge

**Claim (verbatim).** "Surface state calculations for the (001) termination reveal multiple non-trivial topological surface bands with dispersions that traverse the Brillouin zone edge" (Results, p. 5; Fig. 1d)

**Internal evidence.** Fig. 1d is a single constant-energy map in (kx, ky), covering 0 to 0.65 Å⁻¹ (2π/a = 0.634 Å⁻¹). It shows contours. It shows no E(k) dispersion, no projected bulk continuum and no termination detail, so neither dispersion across the edge nor non-trivial character can be read from it.

**Literature.** No reference is offered and none was opened on this point.

**Alternatives.** Bulk-projected states or ordinary dangling-bond surface states give contours of the same kind.

**Standard practice.** A surface spectral function along momentum lines through the bulk gap, with connectivity traced (P-14, P-30).

**Strongest reading.** The calculated (001) spectrum has intensity contours reaching the zone boundary.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d
- **Would settle it:** E-versus-k surface spectra along a closed path, with the bulk projection.
- **Summary:** A single constant-energy map shows no dispersion and cannot establish topological surface bands.

### A-06: Z2 indices (1; 011)

**Claim (verbatim).** "the system is in a strong topological phase characterized by Z2 indices (1; 011), where v0 = 1 indicates nontrivial bulk topology." (Results, p. 5)

**Internal evidence.** No Wilson-loop or parity data are shown. The space group given is cubic Pm-3m.

**Literature.** The weak indices define the vector G = ν1·b1 + ν2·b2 + ν3·b3, defined modulo reciprocal lattice vectors, which is a property of the crystal [C-010].

**Alternatives and symmetry check.** The threefold axis along (111) permutes b1, b2 and b3 and leaves the crystal unchanged, so it must leave G unchanged modulo 2. That requires ν1 = ν2 = ν3. The values (0, 1, 1) violate this. The same paragraph assigns different invariants to the planes kx = π, ky = π and kz = π, which the same axis maps onto one another. Separately, Z2 indices need a gap separating occupied from empty states at every k; A-07 calls the system an enforced semimetal, and the band chosen as "occupied" is not stated.

**Standard practice.** State the band cut, show the Wannier-centre evolution on the six planes, and check the result against the symmetry (P-11, P-30).

**Strongest reading.** Some band cut may carry a non-trivial ν0; the quoted set of indices cannot belong to this cubic structure.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4 (space group), p. 5 (indices); C-010
- **Would settle it:** Recomputed Wilson loops for all six planes with the band cut stated.
- **Summary:** Weak indices (0,1,1) are not allowed by the cubic threefold symmetry of Pm-3m.

### A-07: enforced semimetal

**Claim (verbatim).** "conclusively identifies Rh17S15 as an enforced semimetal wherein the Fermi-level band crossings are symmetry-protected and cannot be gapped without breaking crystalline symmetries" (Results, p. 5)

**Internal evidence.** Asserted. No irreducible representations, compatibility relations or symmetry-indicator output are shown. The electron count per cell is even, so band filling alone does not force a metal.

**Literature.** Ref. 29 is cited for the method or database; it was not opened in this run.

**Alternatives.** An ordinary metal with accidental crossings.

**Standard practice.** Give the database entry or the representations at the high-symmetry points and the filled-band count (P-10, P-30).

**Strongest reading.** The calculation gives a metal with a degeneracy at R near EF.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** The irreducible representations along the crossing lines with the occupied-band count.
- **Summary:** No symmetry analysis is shown for the enforced-semimetal assignment.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-04, A-06, A-07
- Registry changes made in this phase: none
