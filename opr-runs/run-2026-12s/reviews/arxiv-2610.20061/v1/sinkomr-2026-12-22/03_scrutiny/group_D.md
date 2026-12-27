# Phase 3: Group D, Calculation

### D-01: Calculated maps reflect the ferroaxial symmetry

**Claim (verbatim).** "The Berry-curvature distribution for φ = 150° (Fig. 4c) reflects the ferroaxial symmetry and can be approximately understood as that for φ = 90° (Fig. 4b) rotated by 60° following the magnetization direction and accompanied by a sign reversal" (Results p. 8; Fig. 4)

**Internal evidence.** Image analysis of the panels (red minus blue as signed proxy). Central features (|k| < 0.1): c resembles minus b rotated by 60° (correlation about 0.5-0.7, depending on sampling). Their mirror lines in a, b and c all match the expected ones if the plot frame is offset by 60° from the [100] axis. Outer region (0.12-0.19): c matches b unrotated (correlation 0.96), and the background is odd under k → -k in a, b, c (correlation about -0.7 to -0.97), which inversion forbids for a kz = 0 or kz-integrated map. On the logarithmic colour scale this background is orders of magnitude weaker than the central features. kz, magnetic configuration and frame are not stated.

**Alternatives.** A plane at kz ≠ 0 would relax the inversion constraint; an interpolation or unsymmetrized-Wannier artefact would give a weak background; the consistent mirror-line offset points to an unstated plotting frame.

**Standard practice.** Symmetry check of the maps is routine (P-19).

**Strongest reading.** The central features transform "approximately" as described; the frame and the weak background need explanation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Would settle it:** State kz (or integrate), the crystal-axis frame, and replot; show the kz-integrated σxy versus φ.
- **Summary:** Central features transform as stated; the frame and kz are unstated and a weak outer background does not follow the expected symmetry.

### D-02: Integrated curvature and sign

**Claim (verbatim).** "As a result, the net Berry curvature also changes sign (Supplementary Fig. 4). By contrast, for φ = 0° (Fig. 4a), the Berry curvature remains locally finite, while its momentum-space integral vanishes" (Results p. 8)

**Internal evidence.** No integrated values appear in the main text. Symmetry requires both statements for a correct calculation.

**Strongest reading.** Expected from symmetry; not shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8
- **Would settle it:** Supplementary Fig. 4 or the integrated σxy values.
- **Summary:** The evidence is only in supplementary material that was not supplied.

### D-03: Qualitative agreement with experiment

**Claim (verbatim).** "These field induced rotational variations of Berry curvature are qualitatively consistent with the experimentally observed characteristics of the TMG" (Results p. 8)

**Internal evidence.** The agreement turns on the integrated sign, shown only in the supplement; its sign relative to experiment is not stated.

**Alternatives.** Any calculation with the crystal symmetry reproduces a sin 3φ pattern, so agreement in pattern does not test the mechanism.

**Strongest reading.** Symmetry-level consistency only.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: p. 8
- **Would settle it:** Integrated σxy(φ) with sign convention matched to θK.
- **Summary:** Depends on an unavailable figure.

### D-04: Spectral differences from curvature

**Claim (verbatim).** "The markedly different Berry-curvature distributions should lead to the distinct resonance energies and spectral intensities in the optical rotation spectra" (Results p. 8)

**Internal evidence.** Static Berry curvature summed over occupied states sets the DC Hall response; it gives no photon-energy dependence. No σxy(ω) is computed. The sentence also cites Figs. 3a and 3b where 3a and 3c are meant. The paper itself notes the non-equivalence.

**Alternatives.** Selection rules and joint density of states set resonance energies.

**Standard practice.** An interband σxy(ω) calculation is the normal step.

**Strongest reading.** The two field directions give different band structures.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8
- **Would settle it:** Calculated σxy(ω) for both field directions at 1.9-2.5 eV.
- **Summary:** No finite-frequency calculation connects the maps to the spectra.

### D-05: Functional citation

**Claim (verbatim).** "The generalized gradient approximation of PerdewBurke-Ernzerhof was adopted for the exchange-correlation functional" (Methods p. 15)

**Internal evidence.** Ref. 35 is Perdew, Ernzerhof and Burke, 'Rationale for mixing exact exchange…', J. Chem. Phys. 105, 9982, not the PBE generalized-gradient paper.

**Literature.** PBE is Phys. Rev. Lett. 77, 3865 (1996) [C-007].

**Strongest reading.** PBE-GGA was presumably used; the citation is wrong.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Methods; C-007
- **Would settle it:** Cite PRL 77, 3865.
- **Summary:** Method is clear but the reference is the wrong paper.

## Group D summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
