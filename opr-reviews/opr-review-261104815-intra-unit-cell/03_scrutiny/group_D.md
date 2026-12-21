# Group D: Model and comparison

### D-01: bilayer tight-binding from [44] and Wannier functions from [45]

**Check.** Both sources exist as cited and provide what is used: [44] gives bilayer tight-binding parameters for Bi2212 at several doping levels (its Table 1) [C-009], and [45] provides DFT-derived Cu dx2−y2 Wannier functions for the Bi2212 surface [C-003]. The paper does not say which doping row of [44] was used, nor whether Pb in the BiO layer changes the Wannier tails (P-2, P-24); for a symmetry-driven pattern these details are unlikely to matter.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-02: Eq. (1) from [38]

**Check.** [38] gives the critical current to lowest order in t0 as an integral over the anomalous Green functions of tip and sample, generalized to a continuum Wannier representation (its Eqs. 5–7) [C-001]. The paper's Matsubara-sum form with sites summed before taking the magnitude is an equivalent statement, extended to a bilayer.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-03: LDOS largest over Cu; Ic maximal near O

**Check.** Fig. 4(a) shows zero-energy LDOS highest at and around Cu and lowest at plaquette centres; Fig. 4(b) shows |Ic| maximal on both O sublattices and zero at Cu and along the diagonals. This is the same contrast reported for the single-layer model in [38] [C-001].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-04: symmetry argument J(y,x) = −J(x,y)

**Check.** For a junction symmetric under x↔y, the Wannier products map onto symmetry-related sites while the d-wave anomalous amplitudes change sign, so J is odd under the diagonal mirror and vanishes on it; [38] states the same and gives an analytical proof in its supplement (not read) [C-001]. The argument holds for an ideal C4-symmetric junction; it also implies equal |Ic| on the two O sublattices.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-05: calculated pattern reproduces the principal features

**Claim (verbatim).** "The calculated pattern reproduces the principal spatial features of the measurements" (p5 L; abstract: "reproduce the observed spatial pattern")

**Internal evidence.** Qualitatively the principal features match: O-site maxima (C-02), Cu-site minima (C-03), low g0 at plaquette centres (path B minima, ~2.5 nS) and along the diagonals (C-04). The comparison is visual only: no line cut of the model is overlaid on Fig. 2(c,d), and no contrast ratio is compared (the model has exact zeros, the data a ~2 nS floor). Three differences are not addressed: (i) the model is C4 symmetric (equal |Ic| on both O sublattices, D-04), while the data show the bond-direction O sites along A about 1.5 times stronger than those along B, with the map in Fig. 2(b) dominated by one sublattice; the paper notes only that "detailed peak amplitudes vary between the two paths"; (ii) the model is at fixed tip height (~5 Å), the data at constant current (P-24, P-17); (iii) g0 ∝ Ic² is measured, while Fig. 4(b) shows |Ic|, which makes the bright regions look broader than in an Ic² map.

**Literature.** The same qualitative pattern was predicted in [38] [C-001] and observed independently in [46] [C-004]. Ox/Oy inequivalence within the Bi2212 unit cell is a documented phenomenon in quasiparticle STM [C-007], and an admixed s component of the gap would also make the two O sublattices unequal in a pair-tunnelling map, because the d contribution changes sign between them while an s contribution does not; neither possibility is discussed.

**Alternatives.** The agreement in principal features could also come from any model whose pair-tunnelling weight sits on the Cu–O bonds and vanishes at Cu; see D-06.

**Standard practice.** A quantitative comparison (overlaid line cuts, Ic² rather than |Ic|, the experiment's setpoint condition) would be expected (P-24, P-25); its absence limits confidence, not the qualitative match.

**Strongest reading.** As written in the body: the model reproduces the principal features (O maxima, Cu and diagonal minima); it does not account for the Ox/Oy asymmetry, which is part of the observed pattern.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b–d), Fig. 4(b), p4 L; C-001; C-004; C-007

### D-06: interpretation in terms of d-wave interference

**Claim (verbatim).** "providing a microscopic interpretation of the bond-centered enhancement and diagonal suppression in terms of the dx2−y2-wave pairing state of Bi2212." (p5 L)

**Internal evidence.** The symmetry argument (D-04) and the model (D-03) give a mechanism; the data match its principal features (D-05). The paper computes only the d-wave state; it shows no calculation for an s-wave or extended-s sample with the same Wannier filter (P-25).

**Literature.** [38] argues that the Cu-site and diagonal zeros are "independent of the particulars of the s-wave tip and details of the sample's Wannier function, and thus, can be regarded as signatures of dx2−y2 superconducting gap symmetry" [C-001]. For an isotropic s-wave sample the on-site pair amplitude is nonzero and the signal would not vanish at Cu. The paper takes dx2−y2 pairing in Bi2212 as established (its refs [5]–[28]); the interpretation is consistent with that premise.

**Alternatives.** (i) Extended s-wave bond pairing would put pair weight on the bonds but would not cancel above Cu; the measured Cu-site suppression (no zero-bias peak at Cu, Fig. 3(b)) argues against it, provided the ~2 nS Cu-site value is background (C-05). (ii) Setpoint-induced contrast (C-10). (iii) An s admixture, which the Ox/Oy asymmetry could indicate (D-05); this would modify rather than overturn the d-wave reading.

**Standard practice.** P-25: computing competing pairing states with the same settings is the usual way to show that the pattern discriminates. Here the discrimination is taken from [38], which is acceptable for an interpretation offered as "a microscopic interpretation".

**Strongest reading.** As written: the d-wave interference picture provides a consistent microscopic interpretation of the principal features.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b), Fig. 4, p5 L; C-001

## Group D summary

- Verdicts: 6 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05, D-06 (for E-01)
- Registry changes made in this phase: none
