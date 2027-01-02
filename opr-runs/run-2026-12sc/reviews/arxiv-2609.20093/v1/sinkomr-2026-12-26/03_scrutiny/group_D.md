# Group D: ARPES and calculated electronic structure

### D-01: Photon-energy dependence

**Check.** f-state cross-section and kz broadening at 55-75 eV are standard explanations and are offered as such.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: II.D
- **Summary:** Cross-section and escape-depth effects are ordinary and sufficient.

### D-02: Measured 4f energies against calculation

**Claim (verbatim).** "the computed density of states (DOS) reproduces the locations of the 4f5/2 and 4f7/2 peaks" (II.D, p. 4)

**Internal evidence.** In Fig. 3(a-c) the two 4f features are at -0.81 ± 0.03 and -2.10 ± 0.03 eV. The caption gives "≃ -0.9 and -2.3 eV", which matches the calculated bands and DOS (Fig. 3d,e) but not the plotted data. The offsets are 0.1 and 0.2 eV, so no rigid shift removes both, and the splitting differs (1.29 against about 1.4 eV). The text quotes -0.85 eV for the low-energy cuts.

**Literature.** Not needed.

**Alternatives.** An energy-axis calibration difference between plots, or comparison with other spectra in the unsupplied supplement; a surface shift of Yb 4f levels.

**Standard practice.** State EF calibration and compare peak positions numerically (P-12).

**Defence.** An offset of 0.1-0.2 eV is small for DFT+U 4f levels, and II.D reports a slight Fermi-energy shift of the ARPES data against the model. The locations are reproduced approximately; no conclusion of the paper rests on their exact values.

**Strongest reading.** With U chosen for the purpose, the calculation places the 4f peaks within about 0.2 eV of the plotted data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a-c) against Fig. 3 caption and Fig. 3(d,e)
- **Would settle it:** The DOS-spectrum overlay, the EF reference measurement and corrected caption values.
- **Summary:** The tuned calculation matches the 4f positions only to 0.1-0.2 eV, and the caption values differ from the plotted peaks.

### D-03: ARPES agrees with calculation

**Claim (verbatim).** "ARPES measurements show good agreement with key features of the calculated electronic structure, providing complementary experimental constraints on the normal-state band structure" (Abstract)

**Internal evidence.** The flat bands were fitted through U and still differ by 0.1-0.2 eV (D-02). The most intense dispersive feature is not visibly reproduced (D-04). The cuts extend to about ±0.5 Å⁻¹, while the α orbit is centred near kz = 0.71 Å⁻¹ (π/c, on T-Z), so ARPES does not test the pocket behind the topological claims. The Z̄ labels at the panel edges of Fig. 4(b) and the region marked in Fig. 3(d) suggest coverage up to Z, but the momentum axis stops short of 0.71 Å⁻¹. No measured-calculated overlay or Fermi momenta are given.

**Literature.** Not needed.

**Alternatives.** Some weaker features (near -0.7 to -1.4 eV) have rough counterparts; a dense set of projected bulk bands offers a match for many shapes.

**Standard practice.** Overlay on the same axes, with momentum coverage of the pocket discussed (P-12).

**Strongest reading.** ARPES shows Yb 4f levels and dispersive states of broadly the expected energy range; it does not constrain the α pocket.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: Figs. 3-5
- **Would settle it:** Overlaid ARPES and projected bands, and ARPES at the Z point with several photon energies.
- **Summary:** Agreement is limited: tuned 4f levels, a mismatched main band and no coverage of the alpha pocket.

### D-04: Dirac-like band from projection

**Claim (verbatim).** "the resulting spectral intensity along Γ̄ − Z̄ and Γ̄ − X̄ in Figs. 4(d)-(e) reproduces the Dirac-like dispersion observed in ARPES" (II.D, p. 6)

**Internal evidence.** Fig. 4(b,c) show a strong V-shaped band at Γ̄ with vertex at -0.45 to -0.5 eV and arms to about -0.25 eV at |k| ≈ 0.2 Å⁻¹. In Fig. 4(d,e) the region at Γ̄ around -0.45 eV is among the darkest; the nearest V-like features have vertices near -0.7 eV and around -0.2 eV. A shift of the size the text allows ("very slight") does not map one onto the other.

**Literature.** Not needed.

**Alternatives.** A surface state or resonance, which the paper raises as a possible extra contribution; a different kz; a large Fermi-level shift, which would move the 4f levels too.

**Standard practice.** Overlay or extracted dispersion (P-12).

**Strongest reading.** The projection contains dispersive bulk bands, but not the measured feature at its measured energy. Its origin is open.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b,c) against Fig. 4(d,e)
- **Would settle it:** Overlay the extracted dispersion on a slab calculation.
- **Summary:** No V-shaped band with the measured vertex energy appears in the projection.

### D-05: Flat bands at low photon energy

**Check.** Weak flat intensity near -0.87 eV is visible in both cuts, about 0.05 eV above the calculated level.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b,c)
- **Summary:** Weak flat features near -0.85 eV are visible.

### D-06: Coupling from density of states

**Check.** γband = 2.359 × N(EF) gives 3.04 and 2.77 mJ mol⁻¹K⁻², hence λ = 0.58 and 0.73 with γ = 4.8. With γ near 5.7 (B-08) they would be about 0.9 and 1.1, so this check is sensitive to the open heat-capacity question; λ from McMillan stays 0.5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: II.D
- **Summary:** Recomputed 0.58 and 0.73; still weak to moderate with a larger gamma.

### D-07: Fourfold degeneracy along Z-T

**Check.** Both codes give it, and Fig. 5(a) shows the splitting away from the line. Such degeneracy on a zone-boundary line is expected for this nonsymmorphic group with inversion and time reversal; no irrep analysis is printed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(d), 5(a)
- **Summary:** Shown in both codes and expected on a nonsymmorphic zone boundary.

### D-08: Calculated frequencies against experiment

**Claim (verbatim).** "This cylinder-like Fermi surface sheet is accurately reproduced by ab initio calculations and agrees well with experimentally determined frequencies and effective masses" (II.E, p. 7)

**Internal evidence.** Table I: Fα 29 T calculated against 38.1 T (dHvA) and 41.7 T (SdH), 24% and 30% low. The masses, 0.06 and 0.07, are close (14%), so that part of the claim holds.

**Literature.** Not needed.

**Alternatives.** A small Fermi-level shift can change a small pocket's area by this much; the paper does not test one.

**Standard practice.** State the deviation and the EF shift that removes it, and whether other orbits then improve (P-6).

**Strongest reading.** A calculated light cylindrical sheet exists with a mass close to the measured one and a frequency within 25-30% of Fα.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I
- **Would settle it:** Frequencies against EF shift for all sheets.
- **Summary:** The mass agrees, but Table I gives 29 T calculated against 38.1 T measured, which is not accurate reproduction.

### D-09: Assignment of the α orbit to band 111

**Check.** Of the listed orbits only band 111 is close in both frequency and mass. The text places its sheet in Fig. 3(f); by the caption order it is Fig. 3(h).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I
- **Summary:** It is the nearest calculated light orbit.

### D-10: Topology consistent with data

**Claim (verbatim).** "The Fermi-surface topology observed from quantum oscillation and ARPES data is consistent with theoretical calculations, confirming the nontrivial character of YbBi2" (III, p. 9)

**Internal evidence.** Measured and calculated frequencies differ by -24% (α), -39% (β), +67% (γ) and +36% (δ). ARPES does not reach the α pocket (D-03). The phase comparison is not like for like (C-11).

**Literature.** An oscillation phase does not by itself certify topology [C-001].

**Alternatives.** The measured data would look much the same for a topologically trivial light cylindrical pocket.

**Standard practice.** Quantitative agreement, or a stated EF adjustment that produces it.

**Strongest reading.** The calculation predicts symmetry-protected degeneracies near EF; the data show a light anisotropic pocket compatible with it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-10, D-03
- **Basis:** paper: Table I, Figs. 4, 5
- **Would settle it:** Matching frequencies after a stated EF shift and a direct view of the bands near T-Z.
- **Summary:** Consistency is qualitative; the data do not confirm the calculated topology.

### D-11: Higher-frequency discrepancy

**Check.** Calculated masses are lower by 23% (β), 19% (γ) and 8% (δ). Frequencies differ by -39%, +67% and +36%, which "differ quantitatively" does not convey.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I
- **Would settle it:** State the numbers.
- **Summary:** The mass gap reaches 23% and the frequency gaps reach 39-67%.

## Group D summary

- Verdicts: 5 Supported, 5 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-07
- Registry changes made in this phase: none
