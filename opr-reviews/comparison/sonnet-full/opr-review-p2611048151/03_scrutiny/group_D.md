# Phase 3: Group D: Calculation and its comparison with the data

### D-01: Bilayer tight-binding model with parameters from [44]

**Check.** [C-005] fits bonding and antibonding Fermi surfaces of Bi2212 with a tight-binding formula and lists hopping parameters for selected samples at different doping. The statement is true of [44], but the paper does not say which doping or parameter set is used, nor give the values, nor say how Pb doping changes them (P-46, P-47, P-2). The claim needs only that [44] provide bilayer parameters; the missing detail limits reproducibility.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-02: Weak-tunnelling Ic from coherent pair-transfer amplitude

**Check.** [C-002] Eq. (5) gives Ic(R) to lowest order in t0 as an integral of the product of tip and sample anomalous Green functions; Eqs. (6)-(7) generalise to continuum positions with Wannier weights. Eq. (1) here is the Matsubara form of the same quantity for a bilayer. The prefactor, the unequal decay of the two layers' amplitudes and the layer dependence of w_i(r) are not spelled out (P-2).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-03: Calculated LDOS largest over Cu, Ic maximal near O

**Check.** Fig. 4(a) is broad and brightest at the Cu positions; Fig. 4(b) is dark at Cu and along diagonals and bright at O. The same pattern for a pristine bilayer is the main result of [C-002], so the calculation is not new in this respect. I did not re-run it, so confidence is Medium. It is a single height (5 Å above BiO) and one parameter set, with no sensitivity test (P-47).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-04: Symmetry forces cancellation on the diagonals

**Check.** Exchanging x and y leaves w_i w_j products mapped onto symmetric sites and flips the sign of d-wave amplitudes, so J(y,x) = -J(x,y) and J = 0 on x = y. This is the symmetry statement of [C-002] ('Ic changes sign under pi/2-rotation'). It holds only for a mirror-symmetric tip and an undistorted lattice, as the paper says ('ideal reflection-symmetric junction').

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-05: Unequal weights lift the cancellation near O

**Check.** Over an O site at (a/2, 0) the mirror x ↔ y maps the tip to (0, a/2), a different site, so no symmetry forces J to vanish, and the nearer bond has the larger weight. The verbal explanation is qualitative but consistent with Fig. 4(b) and [C-002].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-06: Calculated pattern reproduces the principal features

**Claim (verbatim).** "The calculated pattern reproduces the principal spatial features of the measurements" (p. 5)

**Internal evidence.** Fig. 2(b) and Fig. 4(b) share the symmetry-determined features: O-site maxima, Cu-site minima, plaquette-centre and diagonal minima. The comparison is visual; the two panels are not overlaid, no line-profile comparison is given, and no number measures agreement (P-4). The calculated quantity is |Ic| normalised to its maximum, while the paper itself says g0 ∝ Ic²; squaring would sharpen the contrast. The calculation has no free parameters adjusted to the data (gap 19 meV, tip gap 1.4 meV, T = 1.6 K), which is to its credit.

**Literature.** The same features are the published prediction of [C-002] for the pristine surface and the observation of [C-003].

**Alternatives.** The claim is about 'principal spatial features' only; nothing else is claimed here (see D-07 for uniqueness).

**Standard practice.** A quantitative overlay of line cuts on the same scale, with Ic² and a floor (P-4).

**Strongest reading.** Qualitative match of the symmetry-fixed features.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b), Fig. 2(b)

### D-07: Calculation reproduces the pattern through interference of opposite-sign contributions

**Claim (verbatim).** "Microscopic calculations incorporating the bilayer electronic structure and realistic Wannier-based tunneling matrix elements reproduce the observed spatial pattern through interference between pairing contributions of opposite signs." (Abstract; p. 4-5; Summary)

**Internal evidence.** The cancellation along x = y is a symmetry result (D-04) and the O-site maximum follows. The measured map has the same features (D-06). Not shown: (a) the same calculation for a gap without a sign change, so a reader cannot tell what the pattern would look like otherwise; (b) a calculation at the constant-current condition of the experiment (the experiment is closed at 30 mV/85 nA; the calculation is at one fixed height 5 Å above BiO) and for Ic²; (c) any sensitivity of the pattern to the tip height, to the doping-dependent band parameters (D-01) or to the lattice termination (P-46, P-47); (d) a sign: g0 ∝ Ic² is insensitive to the sign of J, so 'interference of opposite signs' is inferred through the nodes it forces, not observed. The calculation does include the bilayer, with equal prefactor t0 for both layers.

**Literature.** [C-002] gives the same prediction for the same Wannier basis; [C-003] observes the same pattern independently. [C-004] pairs the experiment with a calculation for conventional NbSe2 showing only weak atomic-scale variation; this paper has no such control. Symmetry-based arguments in [C-002] support the logic that the zero on the diagonals needs a sign change.

**Alternatives.** (i) Tunnelling-geometry effects without a sign change: Ic ∝ Σ w_i w_j F_ij would, for an extended-s or sign-preserving gap, peak where the Wannier weights are largest, likely over Cu, but the paper does not compute it. (ii) Setpoint/height variation across the cell (C-01). (iii) A different registry (C-08).

**Standard practice.** A pairing-state test should show what a competitor predicts (P-48, P-52). That is available in the companion paper's NbSe2 calculation and could be done here with the same code.

**Strongest reading.** A d-wave bilayer model with Wannier tunnelling weights, with no parameters adjusted to the data, produces the same symmetry-determined pattern as the map; that shows the data are consistent with a sign-changing gap. It does not show that no sign-preserving state would produce it, and it observes magnitudes only.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Eq. (1), p. 4-5; C-002; C-003
- **Would settle it:** The same calculation for an s-wave (or extended-s) gap and for Ic², plus maps at a second setpoint.

## Group D summary

- Verdicts: 6 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-07
- Registry changes made in this phase: none
