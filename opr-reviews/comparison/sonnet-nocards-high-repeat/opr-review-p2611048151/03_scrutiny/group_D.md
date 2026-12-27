# Group D: Calculation

### D-01: Tight-binding parameters from [44]

**Check.** [44] (C-003, opened) gives in its Table 1 "Tight binding parameters for Bi2Sr2CaCu2O8+delta" (mu, t, t', t'', t-perp, for several dopings) and the dispersion formula with a bilayer-splitting term "+- t_perp (cos kx - cos ky)^2/4" (superscript as in the printed formula) for the antibonding and bonding bands. That is what the paper uses it for. The doping (which column of the table) used in the calculation is not stated, and the sample's doping is not known (Q-1 of the extraction, P-2), so the match between calculation and sample is not checkable.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-02: LDOS largest above Cu sites, critical current largest near O

**Check.** Fig. 4(a) shows the zero-energy LDOS highest at the Cu positions (red markers) and lowest at the plaquette centres (range about 0.4 to 1.0 of its maximum); Fig. 4(b) shows |I_c| with lobes centred on the O positions and zero on Cu sites and the diagonals. The statement describes the figure. The same two patterns are reported by [38] (C-001, Fig. 1(c,d) and text: LDOS "exhibiting maxima in the vicinity of Cu positions, in sharp contrast to Ic(r) variation").

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-03: Why the two patterns differ

**Check.** The explanation (normal Green function for the LDOS, anomalous functions summed coherently for I_c, Eq. (1)) is the content of the formalism of [38] (C-001, its Eqs. 5-9), which the paper uses. The sentence restates it correctly. Eq. (1) is in the form of the Matsubara sum with a common prefactor t0^2 and Wannier products w_i(r) w_j(r); it agrees in structure with Eq. (6)-(7) of [38] (Fs(r,r) = sum Fs(R,R') w_R(r) w_R'(r)).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-04: Symmetry argument for cancellation along x = y

**Check.** Under the exchange of x and y the products w_i w_j map to those of the mirrored sites while a d_x2-y2 anomalous function changes sign, so J(y,x) = -J(x,y) and J = 0 on x = y. The step needs the whole junction (lattice, Wannier function, tip position and bilayer) to be mirror-symmetric about the diagonal, which the paper says ("for an ideal reflection-symmetric junction"). Since the lattice is periodic, every Cu site lies on such a diagonal, so Cu sites are zero too. [38] (C-001) states the same ("the continuum anomalous Greens function Fs(r, r; omega) vanishes only along Cu-Cu directions, where dx2-y2 symmetry is exact") and refers its analytic proof to a supplement I did not see. A real junction (tip shape, orthorhombic distortion) breaks the symmetry slightly, which can leave a small residual Josephson signal on the diagonals; this is relevant to C-06, not to the validity of the argument.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-05: The calculation reproduces the observed pattern (headline)

**Claim (verbatim).** "Microscopic calculations incorporating the bilayer electronic structure and realistic Wannier-based tunneling matrix elements reproduce the observed spatial pattern through interference between pairing contributions of opposite signs." (abstract; pp. 4-5)

**Internal evidence.** Fig. 4(b) (|I_c| normalised to its maximum, a map of two unit cells) and Fig. 2(b) (g0, one map) are set beside each other in the text; they are not overlaid, and no line cut, lobe width, contrast ratio or correlation coefficient compares them. Qualitatively they agree: lobes on the Cu-O bonds at the O sites, zero on the Cu sites and the diagonals. Three differences are left unaddressed. (i) The paper argues that g0 is proportional to I_c^2 (B-05), yet the calculation is plotted as |I_c|; squaring narrows the lobes and would be the like-for-like comparison. (ii) In the calculation the Cu-site and diagonal values are exactly zero while the data have a floor of about 2 nS (see A-06, C-06), so the comparison needs a background term. (iii) The O-site maxima along A and B differ in the data (5.6-10 nS against 4.4-6.4 nS), which a symmetric calculation does not produce. The calculation has no free parameter that the paper names and shows no sensitivity to the tip height (fixed at 5 Angstrom), to the bilayer treatment (no single-layer comparison is shown), or to the gap form. The words "bilayer" and "realistic" suggest that these ingredients matter; the paper does not show that they do. The method of calculation (Eq. (1)) is not described beyond one equation, and no code is available (P-1, P-2).

**Literature.** The pattern of the calculation, O-centred maxima and zeros on Cu and the diagonals, is the published result of [38] (C-001), whose abstract states it for Bi2212, with the Wannier functions of [45] and a tip about 5 Angstrom above the BiO surface (its Fig. 1 caption); a text search of [38] and [45] finds no mention of a bilayer, and whether their downfolded tight-binding model already contains both CuO2 layers of the Bi2212 unit cell was not settled from the text I read. The paper therefore applies a known calculation, with the bilayer treatment that it describes, and compares it with new data; how much the bilayer changes the result is not shown. The symmetry argument (D-04) makes the diagonal and Cu-site zeros a robust result, which the measurement matches.

**Alternatives.** Whether another gap symmetry (extended s, s with a sign-changing interlayer phase, d+is) would give a similar map is not calculated; no calculation for s-wave pairing is shown. Without it the pattern is shown to be consistent with d-wave but its power to exclude other pairing states is not demonstrated by this paper (the companion study [46] (C-006) reports uniform Josephson signals on an s-wave film and on bulk Fe(Te,Se), which is an experimental contrast that this paper lacks).

**Standard practice.** A model-to-data claim of "reproduces" normally includes (as optional strengthening for a qualitative claim) a like-for-like observable (I_c^2 or g0 with background), an overlay or line cuts, and a test of sensitivity to the main parameters (P-28, P-8).

**Strongest reading.** A Wannier-based d-wave calculation of the kind of [38], with the bilayer treatment described, gives a critical-current map with the same qualitative layout as the measured zero-bias conductance map: maxima at the O sites on the Cu-O bonds, zeros on the Cu sites and the diagonals, produced by the cancellation of opposite-sign pair amplitudes (D-04). That is the pattern the abstract calls "the observed spatial pattern", and the text of p. 5 itself limits "reproduces" to "the principal spatial features". A quantitative reproduction, the role of the bilayer and the exclusion of other gap symmetries are not shown and are not claimed. They would strengthen the comparison (optional): the calculated I_c^2 plus a constant background on the line cuts of Fig. 2(c,d), an s-wave and a single-layer variant, and two tip heights.

*Verdict history: written as Partially Supported (Major) in Phase 3 because of the missing like-for-like comparison; raised to Supported in the Phase 7 defence pass, see 07_verification.md, since the claim as worded is qualitative and the shortfalls are optional strengthening.*

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b) beside Fig. 2(b); paper: pp. 4-5, Eq. (1) and the symmetry argument; C-001

### D-06: Principal spatial features reproduced; d-wave interpretation

**Claim (verbatim).** "The calculated pattern reproduces the principal spatial features of the measurements, providing a microscopic interpretation of the bond-centered enhancement and diagonal suppression in terms of the d x2 −y2 wave pairing state of Bi2212." (p. 5)

**Check.** This version of the claim is limited to the "principal spatial features" (bond-centred enhancement, diagonal suppression), which are what the two maps share (D-05), and it offers an interpretation in terms of d-wave pairing, which the symmetry argument (D-04) and [38] (C-001) support: a sign-changing d_x2-y2 order parameter is what forces the diagonal zeros in a mirror-symmetric junction. The claim does not say that no other state could do it. The caveats of D-05 about the lack of quantitative comparison apply to "reproduces" only in the sense that it is qualitative, which the claim's wording allows.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group D summary

- Verdicts: 6 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05, D-06 (E-04)
- Registry changes made in this phase: none
