# Phase 3: Group E, Polarization and orbital character

### E-01: Polarization changes the intensity

**Claim (verbatim).** "Polarization dependent ARPES measurements performed in s- and p-polarized geometries exhibit pronounced variations in spectral intensity, indicating symmetry selective orbital contributions to electronic states." (Abstract; Sec. III.E; Fig. 5a)

**Internal evidence.** Fig. 5a: under p light the inner ring is strong at ±k_x and the outer at ±k_y; under s light the pattern is interchanged. The change is large and visible in the raw maps.

**Literature.** Polarization dependence from orbital symmetry is established [C-009].

**Alternatives.** Light incidence geometry and final-state effects also modulate intensity; the interchange under polarization is hard to explain without orbital character.

**Standard practice.** Normalization of the two maps is not stated (P-4); the orbital identity is judged separately (E-05).

**Strongest reading.** The intensity pattern depends strongly and systematically on polarization.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a; C-009
- **Summary:** Fig. 5a shows a clear interchange of the intensity pattern between s and p light.

### E-02: Which segments are strong

**Check.** Fig. 5a shows the reverse for the outer pocket: under p light it is strong at top and bottom (the horizontal parts of the contour), and under s light at left and right (the vertical parts). The text does describe the inner pocket if 'outer' is a slip for 'inner'. If 'vertical segments' meant segments along the vertical axis the sentence would match; the usual meaning is the opposite.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a
- **Would settle it:** Swap 'vertical' and 'horizontal', or name the k_x and k_y directions.
- **Summary:** The outer-pocket description is swapped relative to Fig. 5a.

### E-03: Even and odd selection rule

**Check.** The rule holds for emission within the mirror plane; away from it there is no definite parity [C-009]. The sentence omits that restriction, and the paper then applies it over the whole (k_x, k_y) map.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-009
- **Would settle it:** State that the rule applies to k_y = 0 and compare intensities there.
- **Summary:** The selection rule holds only for momenta in the mirror plane.

### E-04: DFT projections match the patterns

**Check.** Read from Fig. 5a: As-p_x weight is large at ±k_x on the inner ring and ±k_y on the outer, as the p-pol map; As-p_y is the complement, as the s-pol map. This is a match of azimuthal pattern by eye, not of momenta or absolute intensity.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III.E, p. 6; Fig. 5a
- **Summary:** The azimuthal pattern of the As-p_x and As-p_y weights matches the two maps.

### E-05: As-px is the dominant orbital

**Claim (verbatim).** "confirming that the dominant contribution originates from the even symmetry As-px orbital." (Sec. III.E, p. 6)

**Internal evidence.** Fig. 5a shows only As-p_x and As-p_y, on a Min–Max colour scale with no values, and no other orbital. A dominant contribution cannot be read from that. The sentence concludes the p-polarized comparison, so its natural meaning is that As-p_x supplies most of the p-pol intensity (and As-p_y, in the next sentence, of the s-pol intensity). It cannot mean that p_x outweighs p_y on the rings as a whole: the threefold axis rotates p_x and p_y into each other and maps each contour onto itself, so their weights averaged over a ring are equal. What the panels show is in-plane As-p weight that is radial-like on one ring and tangential-like on the other.

**Literature.** Ref. [29] assigns the valence states near E_F mainly to As-p [C-001], which supports As-p but not p_x over p_y. Parity is defined only in the mirror plane [C-009].

**Alternatives.** Eu-d or Ag-d admixtures with the same angular symmetry would give the same pattern.

**Standard practice.** Show all orbital weights on a common absolute scale, restricted to mirror-plane momenta for the parity argument (P-5, P-8).

**Defence.** With p light, parity favours p_x in the mirror plane, so the match of Fig. 5a is evidence for an in-plane As-p contribution. It does not exclude Eu-d or Ag-d states with the same parity, or out-of-plane orbitals, which p light also excites.

**Strongest reading.** The angular intensity pattern is consistent with in-plane As-p character; which p component dominates depends on the momentum direction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a; C-001; C-009
- **Would settle it:** Orbital-resolved weights with numbers, and one-step photoemission simulations for both polarizations.
- **Summary:** Only As-p_x and As-p_y are plotted, without values, so dominance over other orbitals is not shown.

### E-06: DFT reproduces the matrix-element modulations

**Claim (verbatim).** "These matrix element driven intensity modulations are well reproduced by DFT calculations." (Abstract)

**Internal evidence.** The comparison is between measured maps and DFT orbital weights (Fig. 5a). No photoemission matrix element, photon energy or experimental geometry enters the calculation, so the modulations themselves are not calculated. The azimuthal pattern matches at 9 eV (E-04); the ring radii do not (0.057 and 0.177 Å⁻¹ against 0.10 ± 0.01 and 0.20 ± 0.02 Å⁻¹). For 21 eV, Fig. 5c shows no data.

**Literature.** Matrix elements depend on final states, photon energy and geometry beyond orbital character [C-009].

**Alternatives.** Any two-lobe orbital basis with radial/tangential character would reproduce the pattern.

**Standard practice.** A matrix-element calculation, or the claim worded as a qualitative symmetry match (P-2, P-6).

**Strongest reading.** The azimuthal symmetry of the 9 eV polarization pattern is consistent with the As-p_x/p_y weights of the calculated rings.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5a,c; C-009
- **Would settle it:** One-step-model spectra for the experimental geometry, overlaid on the data with radii compared.
- **Summary:** Orbital weights match the 9 eV pattern qualitatively; no matrix elements are computed and radii differ.

### E-07: 21 eV weight at four corners

**Check.** The 21 eV s-pol FS in Fig. 3a shows intensity concentrated in four spots around the contour; Fig. 5b's top face is consistent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III.E, p. 6–7; Figs. 3a, 5b
- **Summary:** The 21 eV map has four intensity maxima.

### E-08: Photon energy selects orbital character

**Claim (verbatim).** "allowing different photon energies to selectively probe distinct orbital characters." (Abstract; Secs. III.C, III.E)

**Internal evidence.** Figs. 3a and 5b show that the intensity distribution changes between 9 and 21 eV. That the change selects different orbitals is an interpretation. The same initial state keeps its orbital composition; photon energy changes the cross-sections, the final state and k_z. The 21 eV assignment rests on supplementary material that was not supplied (E-09).

**Literature.** Photon energy enters the matrix element through final states as well as atomic cross-sections [C-009].

**Alternatives.** k_z dependence of the states, final-state diffraction and resonances.

**Standard practice.** Separate k_z from cross-section effects with both polarizations at each energy (P-3, P-9).

**Defence.** Orbital cross-sections do change with photon energy, so a change of relative orbital weight is expected in general; the paper does not separate it from final-state and k_z effects.

**Strongest reading.** The measured intensity distribution depends strongly on photon energy; that this isolates distinct orbitals is plausible but not demonstrated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3a, 5b; C-009
- **Would settle it:** Both polarizations at several energies with assigned k_z, compared with matrix-element calculations.
- **Summary:** Intensity changes with photon energy are shown; the orbital selection behind them is not.

### E-09: 21 eV states are Eu-dyz

**Check.** The only evidence is in the supplementary information, which was not supplied. In the main text the same Fermi surface is assigned to As-p (Sec. III.E) and the Wannier basis includes Eu-d, but no Eu-d_yz weight is shown. Note also that the cited structure study describes As-p valence states [C-001].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III.E; C-001
- **Would settle it:** The supplementary orbital-resolved Fermi surfaces with absolute weights.
- **Summary:** The Eu-d_yz assignment rests on supplementary material that is not available.

### E-10: Different intensity on equivalent cuts

**Check.** Fig. 5b shows the two Γ–M faces with visibly different intensity. The perspective rendering does not allow a ratio to be read.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b caption
- **Summary:** The two cuts differ in intensity.

### E-11: Higher-binding-energy bands are Eu-dxy

**Claim (verbatim).** "These bands are mainly derived from the Eu-dxy orbital, which possesses odd symmetry with respect to the experimental mirror plane" (Sec. III.E, p. 7; Fig. 5c)

**Internal evidence.** Fig. 5c is a calculation only: it shows Eu-d_xy weight on the M–Γ–M bands and no experimental data, although the text cites a 'close correspondence between the experimental dispersions and the calculated orbital projections'. Fig. 5b shows data (21 eV, s light) along two Γ–M directions at the same 120° opening, which is the likely comparison, but its broad features are not overlaid on or matched to the calculated bands. No other orbital is plotted, so 'mainly' cannot be judged. The two M directions drawn are not in the stated xz mirror plane for both cuts, so d_xy parity does not select them.

**Literature.** The cited structure study describes the valence states near E_F as mainly As-p [C-001]. Parity selection applies in the mirror plane [C-009].

**Alternatives.** As-p bands with a small d_xy admixture would give the same marker plot.

**Standard practice.** Weights of all orbitals on one scale, overlaid on measured peak positions (P-6, P-8).

**Strongest reading.** The calculated hole bands carry some Eu-d_xy weight that differs between bands.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c, Sec. III.E; C-001; C-009
- **Would settle it:** A stacked orbital decomposition of these bands, overlaid on 2D ARPES cuts.
- **Summary:** Only one orbital is plotted and no band-by-band comparison with data is made, so neither 'mainly' nor the correspondence is shown.

## Group E summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
