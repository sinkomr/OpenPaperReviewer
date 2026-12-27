# Group D: Calculation and interpretation (Fig. 4, Eq. 1)


### D-01: Interference of opposite-sign pairing amplitudes [38]

**Check.** [38] shows that the critical current between an s-wave tip and a d-wave cuprate changes sign under π/2 rotation as a direct consequence of the gap symmetry [C-001]; the citation is accurate. [38] goes further: it predicts the pattern now measured (largest above O, zero above Cu and along Cu-Cu directions, tip 5 Å above the BiO plane, only |Ic| measurable) and calls it independent of tip and Wannier details. The paper cites [38] for the interference and the equation but does not say that the observed pattern was predicted there.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-02: Bilayer tight-binding model and Wannier tunneling amplitudes

**Check.** [44] gives bilayer tight-binding parameters "for several doping levels" in its Table 1 [C-008]; the paper does not say which was used and quotes no values. [45] supplies the planar Cu dx2-y2 Wannier function for Bi2212 in a single-plane framework [C-006]; the bilayer sum with a common prefactor t0 is the paper's own extension. Doping, chemical potential, momentum mesh and Wannier details are not given, so Fig. 4 cannot be reproduced from the text (P-2, P-26).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-03: Critical current from the coherent pair-transfer amplitude

**Check.** [38] expresses Ic to lowest order in the tunneling amplitude t0 as a frequency integral of the product of tip and sample anomalous functions with Wannier weights [C-001]; Eq. (1) is the finite-temperature (Matsubara) form of the same expression. I did not check every prefactor.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-04: Calculated LDOS and critical current

**Check.** Fig. 4(a) has its maximum at the Cu positions and its minimum at the plaquette centres (weak contrast, 0.4 to 1.0); Fig. 4(b) has maxima at the O positions and zeros at Cu and along the diagonals, and is fourfold symmetric in |Ic|. [38] shows the same two maps (LDOS maxima near Cu, Ic maxima near O) [C-001].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-05: Symmetry argument for the diagonal and Cu-site cancellation

**Check.** Exchanging x and y maps the products wi wj onto those of symmetry-related sites and flips the sign of the d-wave anomalous amplitudes, so J vanishes on any diagonal mirror line, and, by fourfold symmetry, at Cu sites and plaquette centres; [38] states the same and gives a proof [C-001]. It holds for an "ideal reflection-symmetric junction" (the paper's words); a real tip that breaks the symmetry lifts the zeros, and the data have a floor and an Ox:Oy inequality (C-01, C-05).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-06: Calculation parameters

**Check.** Delta_t = 1.4 meV equals the measured tip gap (A-04), T = 1.6 K equals the measurement temperature, and Delta_0 = 19 meV with Delta_t gives coherence peaks at 20.4 meV, matching the observed ±20 meV (A-05). The tip height of 5 Å is the value used in [38] [C-001]. The bilayer values of the hopping parameters are not stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-07: Calculation reproduces the observed spatial pattern

**Claim (verbatim).** "Microscopic calculations incorporating the bilayer electronic structure and realistic Wannier-based tunneling matrix elements reproduce the observed spatial pattern through interference between pairing contributions of opposite signs." (Abstract; p. 4-5; Fig. 4 against Figs. 2, 3)

**Internal evidence.** Fig. 4 and Figs. 2 and 3 are compared in words only: there is no overlay, profile or quantitative measure. What matches is what symmetry fixes: zero at Cu sites and along the diagonals, maxima near O. Differences that are not discussed: (1) the measured g0 is proportional to Ic² (B-05) but |Ic| is plotted, so contrast and widths differ; (2) Fig. 4(b) is fourfold symmetric, while the measured Ox:Oy ratio is 1.9 (C-01); (3) the calculation is zero at Cu, the data keep a floor near 2.5 nS (C-05). The inputs are incomplete: tight-binding parameters (they depend on doping in [44]), chemical potential, doping, mesh and Wannier details are missing, so Fig. 4 cannot be reproduced. "Realistic" and the roles of the bilayer and the Wannier functions are not tested; no single-layer, other-basis or same-sign comparison is shown.

**Literature.** [38] computed this pattern with a single-layer model and says that the vanishing above Cu, the maximum near O and the sign change under π/2 rotation "are independent of the particulars of the s-wave tip and details of the sample's Wannier function" [C-001]. The agreement therefore comes from symmetry, was predicted in 2024, and does not depend on the bilayer or Wannier ingredients named in the abstract. [32] shows an s-wave contrast calculation (NbSe2) with weak modulation [C-004]; none is shown here. [45] supplies single-plane Wannier functions [C-006].

**Alternatives.** Opposite-sign interference is the standard cause of these nodes, and any state that changes sign under a 90 degree rotation gives the same zeros. A same-sign state is not computed here. A tip that breaks the reflection symmetry, or a small s-wave admixture, would lift the zeros and could account for the floor and the Ox:Oy inequality; neither is tested.

**Standard practice.** Expected: an overlay of the calculated |Ic|² on the measured profiles, complete parameters (P-2), and a calculation for a same-sign pairing for contrast (P-26). A qualitative match is a reasonable start for a short paper, and the symmetry argument is sound.

**Strongest reading.** A calculation that follows [38] with a bilayer extension and a symmetric tip gives zero |Ic| at Cu sites and on the diagonals and maxima near the O sites. This matches the locations of the measured maxima and minima. Quantitative agreement, the role of the bilayer and Wannier details and the Ox:Oy inequality are not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 4; p. 4-5; C-001; C-004
- **Would settle it:** An overlay of |Ic|² on the measured profiles with the stated parameters and doping, and the same calculation for a same-sign pairing and for a single layer.

### D-08: The results reveal how the sign-changing order parameter manifests itself

**Claim (verbatim).** "Our results reveal how the sign-changing d-wave superconducting order parameter manifests itself in atomic-scale Josephson tunneling, providing complementary evidence for unconventional pairing symmetry in cuprates." (Abstract, last sentence; p. 5)

**Internal evidence.** The step from the map to a statement about the sign-changing order parameter rests on C-01, on the calculation (D-07) and on the symmetry argument (D-05), which is sound for an ideal junction. JSTM measures |Ic| (as [38] notes), so the sign change is inferred from the nodal pattern, not observed. The data depart from the ideal in three ways that the paper does not use as tests of the picture: a floor of 2.5 nS, an Ox:Oy ratio of 1.9, and 4 of 12 vertical-bond O sites within the Cu range. No Tc, doping, tip count or s-wave control is given.

**Literature.** [46] reports the pattern independently on Bi2212 and finds the modulation absent, with relatively uniform maps, on s-wave Pb/Si(111) and on bulk Fe(Te,Se) [C-003]; [32] shows a weak, nodeless NbSe2 map [C-004]; [38] predicted the pattern [C-001]. These raise confidence in the d-wave reading, but this paper does not use them. [33]'s long version says Pb-tip experiments on Bi2212 rely on coupling to an s-wave component [C-007].

**Alternatives.** (1) A tip or vacuum-geometry modulation: excluded by the s-wave controls in [32] and [46], not here. (2) Other states with the same symmetry-protected nodes (any state that changes sign under a 90 degree rotation) are not distinguished. (3) A small s-wave admixture or an asymmetric tip would give the floor and the Ox:Oy ratio; untested.

**Standard practice.** Expected: an s-wave control with the same tip (P-6; the group's own [32] treats it as necessary), tip and area statistics (P-24), a quantitative model comparison (P-26). "Complementary evidence" is a modest wording that the data support; "reveal how" asks for more.

**Strongest reading.** The measured pattern is consistent with the symmetry expected of a d-wave state in an ideal junction and with the earlier prediction in [38], and so is complementary evidence for d-wave pairing. That it reveals how the sign-changing order parameter manifests itself, or separates d-wave from other sign-changing states, is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2-4; C-001; C-003; C-004
- **Would settle it:** The same Pb tip on an s-wave surface (for instance the Pb films used to make the tips) showing a uniform map, and a quantitative |Ic|² comparison.

## Group D summary

The calculation is sound as far as symmetry goes and follows [38]. The two headline claims here (D-07, D-08) are Partially Supported because the match is qualitative, the inputs are incomplete, the agreement does not depend on the ingredients the abstract names, and the paper's own control and statistics are absent.

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-07, D-08
- Registry changes made in this phase: none
