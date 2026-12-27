# Group D: Interpretation

### D-01: not a single pair of point nodes

**Claim (verbatim).** "The power-law results are inconsistent with a single pair of point nodes on the Fermi surface under weak scattering" (Abstract)

**Internal evidence.** For bulk p-wave quasiparticles α = 2 for currents along the node axis and 4 perpendicular [C-004, Table I]. The paper argues from the number of perpendicular directions. That argument ignores mixing: a composite Δλ that sums the axis responses is dominated at low T by the T² part. Computed here, with equal T² and T⁴ coefficients and a fit over T/Tc 0.05-0.33, a mode with node-axis weight 0.1, 0.2, 0.5 reads α ≈ 2.9, 2.5, 2.15; with a threefold larger T² coefficient, 2.4, 2.2, 2.05. So many mixed modes near 2 are expected. The data that do bear on it are modes with one w_i ≈ 0: for each choice of node axis there is an edge of the triangle with many modes, and these read about 1.7-2.4 rather than 3-4.

**Literature.** Axis-resolved exponents near 2 for all axes [C-004] support the conclusion. Wu et al. find that with chiral surface states a single pair of Weyl nodes gives T² surface terms in both orientations they compute, although the bulk gives T² or T⁴ [C-003, Eq. 1.1].

**Alternatives.** Surface states (above); impurity scattering; errors in w_i (A-04), which affect the edge modes, especially MSF a/b.

**Standard practice.** Fit the composite data with a composite model of each gap structure (P-16).

**Strongest reading.** A single pair of point nodes with bulk quasiparticles only and clean-limit exponents does not fit, given reliable weights and the axis-resolved literature.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; paper: Sec. III; C-003; C-004
- **Would settle it:** a composite forward model (bulk, and bulk plus surface) fitted to α on the triangle.
- **Summary:** Holds for a bulk-only clean model; the stated reasoning omits mixing and the paper's own surface-state reading would evade it.

### D-02: line nodes unlikely from loss magnitude

**Claim (verbatim).** "The case of line nodes is, additionally, particularly unlikely since the residual loss values we observe are less than our estimate of the universal d-wave prediction for many modes" (Sec. III)

**Internal evidence.** The benchmark is about π times too large (C-05): 0.68 rather than 2.1 Ω ps². Some modes still lie below 0.68 (Table I minima 0.00-0.15), but how many is not stated. A universal value also applies to particular current directions relative to the nodes; currents with little velocity along them can dissipate less.

**Literature.** [C-002] gives the d-wave value for in-plane currents of a quasi-2D model.

**Alternatives.** Line nodes with current mostly out of the nodal-plane velocity; G errors.

**Standard practice.** P-17. The exponent data (B-03) are a separate argument against simple line nodes.

**Strongest reading.** Some modes show very small residual loss. The paper's disfavouring of simple line nodes under weak scattering stands on the exponents (Sec. III, "inconsistent with the simple p- and d-wave cases"), so this added argument changes no conclusion.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III; C-002
- **Would settle it:** a direction-dependent line-node prediction with the correct prefactor, compared mode by mode.
- **Summary:** Rests on a benchmark that is too large and ignores direction dependence.

### D-03: against strong scattering

**Check.** RRR values quoted are for the resistivity bars (145, 53, 14), not the measured crystals, and 14 is modest. The reactance peak is shown for one mode (A-05). A long normal-state mean free path also does not exclude unitary impurities setting the low-energy states.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. A2; paper: Fig. 1
- **Would settle it:** residual resistivity and heat-capacity residual γ on the measured crystals, with an impurity-scattering estimate.
- **Summary:** The indicators are indirect and not measured on the studied crystals.

### D-04: surface-state origin of the residual loss

**Claim (verbatim).** "Evidence of anisotropic surface state residual loss in UTe2" (Title)

**Internal evidence.** No measurement or analysis in the paper separates surface from bulk loss: there is no variation of surface area, thickness or surface preparation chosen to test it, no reference sample without surface states, and no calculation of a surface contribution. All microwave loss is measured within a skin or penetration depth of the surface, so "surface impedance" does not by itself indicate surface states. The body says only that the arc "could possibly indicate" Weyl nodes and that a surface-to-bulk mechanism is "conceivable".

**Literature.** Wu et al. predict surface-to-bulk absorption for a p + ip Weyl state [C-003]; at frequencies far below the gap (ħω/Δ ≈ 0.06-0.16 here) their plotted absorbance is small, and it depends on polarisation relative to one node axis. Gu et al. report a surface band by tunnelling [C-006], which does not show that it causes this microwave loss.

**Alternatives.** Damaged or oxidised surface layers from polishing or scraping; disorder or U-rich inclusions; bulk nodal quasiparticles with impurities; calibration error (C-01).

**Standard practice.** P-18, P-8.

**Strongest reading.** Anisotropic residual loss (in the weakened sense of C-01) for which surface states are one possible cause. No part of the surface-state attribution is established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Title; paper: Sec. III; C-003
- **Would settle it:** residual loss against surface-to-volume ratio or controlled surface treatment on one batch, with a quantitative surface-state prediction.
- **Summary:** Nothing in the paper distinguishes surface-state loss from bulk, damage or calibration causes.

### D-05: Ref. [54] predicts isotropic α = 2

**Check.** Wu et al. give bulk Δλ ∝ T² for B ∥ y and T⁴ for B ∥ z (nodes along z), plus a T² surface term in both [C-003, Eqs. 1.1-1.2], and state that for arbitrary node or field directions they expect identical T² contributions from bulk and surface. So α = 2 at low T is predicted for all orientations of their slab, the surface term supplying it where the bulk gives T⁴.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003
- **Summary:** The source predicts T² at low temperature for general orientations, relying on surface states for one special orientation.

### D-06: Ref. [54] predicts zero-temperature loss robust to disorder

**Check.** Wu et al. predict surface-bulk absorption surviving weak disorder, while stronger disorder removes the p-wave features, and their absorbance at frequencies much below the gap is small [C-003, Figs. 2-4]. In their type I limit the features survive fairly strong disorder; in the type II limit, the relevant one for UTe2, they are suppressed as disorder grows. "Robust to disorder" holds only for weak disorder.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003
- **Would settle it:** an evaluation of the Ref. [54] absorbance at 4-11 GHz for UTe2 parameters.
- **Summary:** The source supports survival under weak disorder, with little weight far below the gap.

### D-07: more consistent with Weyl superconductivity

**Claim (verbatim).** "These isotropic power-laws in conjunction with the anisotropic residual loss are more consistent with topological Weyl superconductivity" (Sec. IV)

**Internal evidence.** No alternative is modelled, so "more consistent" has no comparison. The predicted anisotropy is a larger loss for E along one node axis [C-003], which in a linear composite would peak at a corner of the triangle, not along an interior arc (C-02). The paper notes the TRS-breaking requirement and that it is not consistently supported.

**Literature.** Recent tunnelling work concludes a non-chiral state [C-006].

**Alternatives.** As in D-04; multiple bulk nodes; multicomponent order [C-004].

**Standard practice.** P-8, P-9.

**Strongest reading.** A Weyl state is one scenario not excluded by these data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III-IV; C-003; C-006
- **Would settle it:** quantitative predictions of α and R0 on the weight triangle for Weyl and competing states.
- **Summary:** No quantitative comparison supports preferring a Weyl state.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
