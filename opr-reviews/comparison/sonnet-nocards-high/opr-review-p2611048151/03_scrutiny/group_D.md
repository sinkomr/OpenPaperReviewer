# Group D: Calculation and interpretation (Eq. 1, Fig. 4)

### D-01: bilayer tight-binding model with parameters from [44]

**Claim (verbatim).** "The sample is described by a bilayer tight-binding Hamiltonian with parameters reported for Bi2212 [44]." (p. 4)

**Internal evidence.** No hopping parameters, interlayer coupling, doping or chemical potential are given in the paper (P-2, P-27). The gap is stated: Δ(k) = Δ0[cos(kx a) − cos(ky a)]/2 with Δ0 = 19 meV.

**Literature.** The reachable record of [44] (C-017, abstract only) is an ARPES doping study; the abstract does not say whether bilayer tight-binding parameters are reported. The calculation in C-001 uses a one-band model with 15% doping and an explicit pairing interaction, so parameters can differ from case to case.

**Alternatives.** Not applicable to this input claim.

**Standard practice.** List parameters or give a table (P-27).

**Strongest reading.** A bilayer model with unstated parameters was used.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 4 (no parameters); C-017
- **Would settle it:** the parameter list (hoppings, bilayer splitting, doping, Δ0) and the page of [44] it is taken from.

### D-02: Wannier functions from [45], tip coupled to both layers

**Claim (verbatim).** "The spatial tunneling amplitudes are constructed from the Cu ... Wannier functions ... of Choubey et al. [45], with the tip coupled coherently to both layers." (p. 4)

**Internal evidence.** Eq. (1) sums over sites i, j "in both layers" with a common prefactor t0 and the same w_i(r). The paper does not say how the lower-layer Wannier function, a few ångström farther from the tip, is obtained or weighted (P-27).

**Literature.** C-004 (full text) derives the Cu d_{x²−y²} Wannier functions of BSCCO from DFT on a slab holding one Bi2Sr2CaCu2O8 unit, builds a two-band (two-plane) Wannier Hamiltonian and reduces it to one band by cutting the interplane hopping; evaluated about 5 Å above the surface. Wannier functions for both planes therefore exist in that work, and C-001 uses the same function in a one-band model.

**Alternatives.** If the lower layer enters with the same amplitude as the upper one, the sum overweights it; the effect on the pattern is not shown. C-001 states its result is independent of details of the Wannier function.

**Standard practice.** Specify the construction (P-27).

**Strongest reading.** The Wannier functions are those of [45]; the way the lower-plane function enters the sum is a modelling choice that is not described.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 4, Eq. (1); C-004

### D-03: weak-tunneling expression for the critical current

**Check.** Eq. (1) is the lowest-order pair-transfer amplitude with the continuum Wannier sum, as in C-001 (Eqs. 5 to 7, where F_s(r,r) = Σ F_s(R,R′) w_R(r) w_R′(r)), written in Matsubara form with Ic = (2e/ħ)|J|. The structure matches; prefactor conventions were not checked against the supplemental material of C-001, which was not available. Summing over sites and layers before taking the magnitude is what the model requires for cancellation (P-27).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-04: LDOS largest above Cu, Ic maximal near O

**Check.** Fig. 4a shows the LDOS maximal around Cu sites and Fig. 4b the critical current maximal near O sites, dark on Cu sites and along both diagonals; the paper does not show line cuts, so read by eye. The same qualitative result is in Fig. 1 of C-001 ("the continuum LDOS ... exhibiting maxima in the vicinity of Cu positions, in sharp contrast to Ic(r)"). The calculation uses the tip 5 Å above the BiO surface, as C-001, and is not otherwise checkable because the inputs are not given (D-01, D-02). No uncertainty or parameter study is shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-05: J(y,x) = −J(x,y) and cancellation along x = y

**Check.** Under reflection through a diagonal the products w_i w_j map onto products of symmetry-related sites while the d-wave anomalous amplitudes change sign and the s-wave tip function does not, so J(y,x) = −J(x,y) and J = 0 on x = y, provided the junction (tip apex, surface, crystal) is reflection-symmetric, which the paper states as "an ideal reflection-symmetric junction". C-001 reaches the same conclusion and gives an analytical proof in its supplement (not available). The step is a symmetry argument, with no free parameter (P-29). Real junctions can break the symmetry (tip asymmetry, orthorhombic distortion, residual superstructure, C-003), which is a limit on the experiment, not on the statement.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-06: lifting of cancellation toward O sites

**Check.** The explanation (opposite-sign contributions with unequal weights near O) follows from Eq. (1) and from C-001, which says the continuum anomalous function vanishes only along the Cu–Cu lines. The paper gives no decomposition of the sum to show which terms cancel and which do not (P-28). The statement is a qualitative mechanism consistent with Fig. 4b.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-07: calculations reproduce the observed spatial pattern

**Claim (verbatim).** "Microscopic calculations incorporating the bilayer electronic structure and realistic Wannier-based tunneling matrix elements reproduce the observed spatial pattern through interference between pairing contributions of opposite signs." (Abstract)

**Internal evidence.** Fig. 4b and Fig. 2b share the main features: maxima around O positions, minima on Cu sites and along both diagonals, with the LDOS (Fig. 4a) showing the opposite pattern. The agreement is qualitative. There is no overlay, line cut or difference map; the calculation gives Ic(r), normalised to its maximum, whereas the paper says g0 ∝ Ic² and plots g0 (P-28). The experimental floor (about 2 nS, 15 to 35% of the map maximum and path maxima) is absent from the calculation. No input parameters are given (D-01, D-02) and no calculation for another gap symmetry or for one layer is shown, so the paper does not show that the bilayer or the "realistic" matrix elements matter. C-001 states that the O-maximum and diagonal-zero pattern is independent of the tip and Wannier details.

**Literature.** C-001 predicted the pattern; C-005 observed it independently with another tip. The pattern is therefore not a fit but a symmetry consequence.

**Alternatives.** Any state odd under diagonal reflection gives the diagonal zeros; a quantitative difference between models would need a tested comparison (P-29).

**Standard practice.** Overlay the calculated Ic or Ic² on line cuts of the data with the same registry, and show a control calculation.

**Strongest reading.** The calculation and the data show the same qualitative pattern (O maxima, nodal diagonals, LDOS opposite); quantitative reproduction and the role of the bilayer and the matrix elements are not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; Fig. 4a,b; C-001
- **Would settle it:** line cuts of the measured baseline-subtracted g0 against calculated Ic² along the same paths, for the stated parameters and for a one-layer and an s-wave comparison calculation.

### D-08: sign-changing d-wave order parameter manifests in atomic-scale Josephson tunneling

**Claim (verbatim).** "Our results reveal how the sign-changing d-wave superconducting order parameter manifests itself in atomic-scale Josephson tunneling, providing complementary evidence for unconventional pairing symmetry in cuprates." (Abstract)

**Internal evidence.** The data show O-site maxima and diagonal suppression (C-01, C-03); the calculation shows that a d-wave state gives this pattern (D-04, D-05). The measurement is of g0 ∝ Ic², which has no sign, so the sign change is inferred, not measured; the inference is that the diagonal zeros require an order parameter odd under diagonal reflection. No control sample or calculation with a sign-preserving state is in the paper (P-29). Because the sign structure of Bi2212 is already established independently, the result is a test of the method more than a discrimination between candidate states. The summary on p. 5 says "evidence consistent with", weaker than "reveal how".

**Literature.** C-001 states the pattern as a signature of d_{x²−y²} symmetry. C-005 reports uniform Josephson signals on a Pb film and on bulk Fe(Te,Se), which are s-wave-like, and modulated signals only where the gap changes sign (different materials).

**Alternatives.** Tip or surface asymmetry would not give both diagonals; a non-sign-changing state with matrix-element structure would not give exact nodal lines. These are argued, not tested.

**Standard practice.** An s-wave or extended-s calculation and, ideally, a measurement on an s-wave surface with the same tip (P-29, P-11).

**Strongest reading.** The pattern is consistent with, and was predicted for, a sign-changing d_{x²−y²} state, adding a real-space line of evidence to an established property; it does not independently determine the sign structure.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 4; p. 5 summary; C-001; C-005
- **Would settle it:** the same pattern calculated for s-wave and extended-s order parameters and measured on an s-wave surface with the same Pb tip.

## Group D summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-07 (D-08)
- Registry changes made in this phase: none
