# Group E: Electronic structure calculations

### E-01: Semi-Dirac-like crossing

**Claim (verbatim).** "Our calculations reveal a semi-Dirac-like band crossing near the Y point, with strongly anisotropic linear and quadratic dispersions" (Sec. I and II G, Abstract)

**Internal evidence.** The insets of Fig. 8 show one branch along S-Y-Γ with its minimum at Y: steep toward Γ, much flatter toward S. No second band forming a node is isolated. The S-Y fit is Aq² + Bq + C (Eq. C4); B is not reported, and in the FM2 inset that side looks nearly straight. A nonzero B means a linear term along the "quadratic" direction. Spin-orbit coupling is not mentioned.

**Literature.** A semi-Dirac-like crossing at Y is reported for CrAs, protected there by the nonsymmorphic Pnma symmetry [C-001], and for FeP [C-005]. Magnetic order can lower that symmetry; the paper does not analyse it.

**Alternatives.** An ordinary anisotropic band edge or a zone-boundary degeneracy from supercell folding could look the same in one-branch insets.

**Standard practice.** Show both branches, the fit with all coefficients and windows, and the effect of SOC (P-12, P-18).

**Strongest reading.** The calculation has a strongly anisotropic band feature at Y within a few meV of E_F.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8, Appendix C; C-001
- **Would settle it:** Band dispersions at Y with SOC, both bands, unfolded, with A and B and their fit ranges.
- **Summary:** An anisotropic feature at Y is shown; linear-quadratic semi-Dirac form is not demonstrated.

### E-02: Crossing approaching the Fermi level

**Claim (verbatim).** "EF − Ec decreases from approximately 6.0 meV in SCR to 2.8 meV in FAN and 2.3 meV in FM2." (Sec. II H, Abstract)

**Internal evidence.** Values of 6.0, 2.8 and 2.3 meV are read from three calculations with different magnetic cells. The FAN-FM2 difference is 0.5 meV. No k-point convergence, Fermi-level method, smearing or SOC is reported.

**Literature.** No source is given for the accuracy of the Fermi level at this scale.

**Alternatives.** Shifts of this size can come from k-sampling (9×9×3), E_F determination or the assumed FAN amplitude and period; none is tested.

**Standard practice.** Convergence tests at the meV level are needed before a 0.5 meV ordering is physical (P-18). This is a judgement without a verified benchmark.

**Defence.** App. B uses the same cutoff and k-mesh for all three states so that differences come from the magnetism. That removes differences of setup, not the dependence of each value on sampling and on the assumed structure, so the 0.5 meV FAN-FM2 step is still untested.

**Strongest reading.** In these calculations, as run, the branch minimum lies 6.0, 2.8 and 2.3 meV below E_F.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8, Appendix B
- **Would settle it:** Convergence of E_F − E_c with k-mesh, smearing, SOC and FAN parameters.
- **Summary:** The numbers are outputs of one setup; their meV-scale trend is not shown to be converged.

### E-03: Stated uncertainties are absent

**Check.** Appendix C gives the fit forms and repeats the values. It contains no uncertainties, fit windows, residuals or B coefficient, and neither does Table IV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Appendix C, Table IV
- **Would settle it:** Add the uncertainties and fit windows.
- **Summary:** Appendix C contains no uncertainties.

### E-04: Growing hole-like character

**Check.** The evidence is line colouring in Fig. 8; nothing is integrated or quantified. The pocket the paper relies on has its band minimum below E_F in the insets, so it is electron-like.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Would settle it:** Fermi surfaces and calculated R_H for each phase.
- **Summary:** Colour of band segments does not measure carrier type, and the featured pocket is electron-like.

### E-05: Existence of a small pocket

**Claim (verbatim).** "Our first-principles calculations reveal the presence of a small Fermi pocket associated with the semi-Dirac-like crossing near the high-symmetry point Y in all three magnetic phases." (Sec. III)

**Internal evidence.** Only a path S-Y-Γ is shown. A band minimum a few meV below E_F on that path implies occupied states near Y, but no Fermi surface, closure along the third direction or carrier density is given. Along Y-Γ other bands also cross E_F.

**Literature.** For CrAs the pocket was argued from a fitted dispersion [C-001].

**Alternatives.** The states near Y could belong to a larger or open sheet, or be a folded image from the supercell.

**Standard practice.** A Fermi-surface calculation and a measured quantum-oscillation frequency (P-16). An estimate from the paper’s m* and v: k along S-Y up to (2m*E)^½/ħ = 1.9×10⁸ m⁻¹, along Y-Γ up to E/ħv = 4.5×10⁷ m⁻¹; with a third extent between 2×10⁸ and 1×10¹⁰ m⁻¹ the density would be about 6×10¹⁶ to 3×10¹⁸ cm⁻³.

**Defence.** The insets of Fig. 8 show the branch rising from its minimum at Y in both directions plotted. That fixes two directions only; closure along the third, and hence that the pocket is small or a pocket at all, is not shown.

**Strongest reading.** There are calculated states just below E_F near Y.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Would settle it:** A 3D Fermi surface for each phase with the pocket volume, and matching Shubnikov-de Haas frequencies.
- **Summary:** A closed small pocket is asserted from one path through the zone.

### E-06: FAN input structure

**Check.** Reference [62] (preprint read) describes the fan for field along the helix propagation axis, with moments in a plane containing that axis [C-007]. The paper’s FAN has moments in the ab plane, normal to the propagation axis, oscillating about the intermediate field axis. The description matches Fig. 1b, but the cited source does not describe it, and no amplitude or period is given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Appendix B; C-007
- **Would settle it:** Cite the source of the FAN structure used and give its amplitude and period.
- **Summary:** The cited work describes a different fan, and the FAN parameters are unstated.

## Group E summary

- Verdicts: 0 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02, E-05
- Registry changes made in this phase: none
