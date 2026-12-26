# Group B: Simulation and matching method

### B-01: Point-charge model of the TLF

**Claim (verbatim).** "modelled as a point charge switching between two closely spaced locations" ... "consistent with the treatment adopted in similar prior work [16, 17]" (p. 2; Appendix C)

**Internal evidence.** The paper states the modelling assumption and its limits: the real change of charge configuration "may not physically correspond to a single charge moving" and is approximated by the multipole of a monopole moving. Separations of 1 to 10 Å at a distance of 6 to 10 nm from the nearest gate or the dot make the dipole term dominant, so the idealisation is reasonable.

**Literature.** [16] models noise from "motion of charges trapped at the semiconductor-oxide interface" as point charges displaced by sub-nanometre vectors and computes the shift of the dot ground-state energy (C-004). [17] describes the tunnelling dipole as "a distance between the wells 2p/q for a tunneling charge q" (C-003), the same dipole-equals-charge-times-separation equivalence, though it is an experiment on defects in SiNx and uses no electrostatic simulation. Both agree with the use made of them here.

**Alternatives.** A neutral dipolar defect with a different charge distribution, or a tilted dipole, would give a different potential at short range. The restriction to the three axes is a separate point (C-04).

**Standard practice.** Point-charge or point-dipole defects are the usual model in this literature (P-23).

**Strongest reading.** The monopole idealisation is a standard, stated approximation consistent with the cited works.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard idealisation, stated as an assumption and consistent with [16] and [17].

### B-02: Search near the P gate

**Check.** The lever arms in A-04 show P coupling roughly four times stronger than the next gate (|-5.6| against 1.33 µeV/mV) and [15] reports the TLF "predominantly coupled to the P gate electrode" (C-001). The box (x from -200 to -10 nm, y from 160 to 300 nm) contains the result at x = -157 to -156 nm and y = 230 to 261 nm, away from its edges. A result lying inside the box does not show that no solution exists outside it, but the lever-arm pattern makes a distant source unlikely.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Lever arms and [15] show P as the dominant gate; the result is interior to the box.

### B-03: Finite-difference lever arm

**Check.** The simulated lever arm is a symmetric difference of the detuning proxy for gate voltage shifts of ±1 mV (formulas p. 3). This is the standard definition of a derivative and the proxy ε = φ(r + d/2) - φ(r - d/2) is the electrostatic energy difference of the charge at the two sites. The sentence is ambiguous about whether the other gates stay fixed and whether the Schrödinger-Poisson solution is re-converged at each voltage, which is presumably intended.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A standard central difference of an electrostatic energy difference; minor ambiguity in the text.

### B-04: Excluded potential and screening

**Check.** The excluded potential removes the bare self-potential at the charge's own location so that the energy difference between the two sites contains the environment (gates, 2DEG, dielectric) and its change as the charge moves. Near metal this gives an image-charge contribution that differs between sites. The statement is a design rationale; the paper does not show how large the screening change is, but the physics is standard and the rationale is correct in kind.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard rationale; its size is not shown but the logic holds.

### B-05: Spline interpolation keeps the needed accuracy

**Claim (verbatim).** "Since the simulated observables varied smoothly as a function of TLF position, we used higher-order spline interpolation to efficiently sample the large parameter space while retaining the accuracy needed to resolve angstrom-scale charge motion." (Appendix C, p. 8)

**Internal evidence.** The statement is asserted. The only accuracy figures are a mesh-refinement test (3% change in the sensor chemical potential and 0.1% in the excluded potential at 1 nm above the well; p. 7). No interpolation error, no cross-validation against directly simulated points and no test near the oxide boundaries, where the potential is not smooth, are reported. The detuning proxy is a difference of potentials at two sites 1 to 10 Å apart, so a small relative error on each potential can be a large relative error on the difference. The search grid reaches within 1 nm of material boundaries, where a dielectric discontinuity makes a spline across the boundary inappropriate; the paper excludes the boundary planes themselves but does not say how points on either side are interpolated.

**Literature.** None cited.

**Alternatives.** Interpolation error could displace the edges of the surviving region by about one grid step; the reported x extent is one grid step.

**Standard practice.** Convergence and interpolation error are reported for the quantity actually compared (P-22, C-010, unverified).

**Strongest reading.** A discretisation error of 3% (sensor) and 0.1% (excluded potential) was measured at one plane; that the interpolated differences are accurate enough for the 1 nm region is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Appendix C, p. 8; paper: Appendix B, p. 7
- **Would settle it:** the interpolation error of λ_sim and Δμ against directly simulated points, including near the boundaries and on the surviving cluster
- **Summary:** Only a mesh test is given; interpolation accuracy of the small potential differences is asserted.

### B-06: Uncertainty budget

**Claim (verbatim).** "For each parameter, we take the maximum relative deviation from the nominal result along the linecut as the corresponding uncertainty and propagate it into the simulated detuning lever arms and gate-referred voltage shifts." (Appendix B, p. 7)

**Internal evidence.** The parameters varied are the oxide permittivity (8 against a nominal 10), the sensor-dot electron number (16, 18, 20) and the mesh. The deviation is measured along a single vertical linecut through the sensing-dot centre (Fig. 6) for a dipole whose size and orientation are not stated, then applied at every position. How the separate relative deviations are combined (sum, quadrature) and whether they are applied as multipliers on the simulated value is not stated. The curves for 16, 18 and 20 electrons and for ε_r = 8 almost overlap at the plot scale of Fig. 6, so the budget may be small. Not varied: the gate-stack geometry and heights, the SiGe, Si and inter-gate oxide permittivities, the Thomas-Fermi approximation, the band parameters, the 1 mV step, interpolation error and the thermal-model dependence of the experimental lever arms (A-06). These are model-form errors, not parameter errors.

**Literature.** For calibrating a computer model against data, the standard account separates parameter uncertainty from model discrepancy (C-011, Kennedy and O'Hagan: predictions "allow for all sources of uncertainty" and "correct for any inadequacy of the model").

**Alternatives.** None apply; this is a procedure.

**Standard practice.** An uncertainty budget that is used to set an acceptance tolerance should list each source, its size and its combination (P-4, P-23).

**Strongest reading.** Three simulation-side contributions were estimated along one linecut; the budget omits geometry and other model-form terms and its combination rule is not given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Appendix B, p. 7; paper: Fig. 6; C-011
- **Would settle it:** a full budget (including gate-stack and dielectric terms) evaluated at the surviving configurations and the region recomputed with it
- **Summary:** Three parameters were varied along one linecut with no stated combination; model-form terms are absent.

### B-07: "Consistent ... within 95 % confidence"

**Claim (verbatim).** "We varied the location, orientation and magnitude of displacement of the monopole and determined the configurations consistent with each dataset within 95 % confidence." (Results, p. 4)

**Internal evidence.** A configuration is accepted if, for every one of six observables, the simulation interval (numerical uncertainty) overlaps the experimental 95% interval (p. 3). The 95% applies to each experimental interval taken alone. The surviving set is the intersection of six acceptance sets and has no stated coverage: nothing says how often the true configuration would be retained. Overlap with an interval widens the accepted set beyond the experimental interval by the simulation tolerance. The experimental intervals of [15] come from raising χ² (df = 12) to its 95% point (C-001), which is wider than a one-parameter 95% interval if it is a profile interval, or narrower than the joint truth if it is conditional on the other parameters; [15] does not say which, and the five lever arms' correlations are not used. The sensor tolerance is unstated (A-05). The "95%" therefore does not carry over to the final region.

**Literature.** Coverage of regions built from several measured quantities, and propagation of distributions, are covered by JCGM 101 (C-013, not opened; unverified).

**Alternatives.** A likelihood or Bayesian combination of the six constraints would give a posterior region with a defined meaning.

**Standard practice.** An intersection rule is acceptable as a screening step if it is stated as such; a stated confidence for the final region needs a joint treatment (P-20, P-25).

**Strongest reading.** Each configuration in the final set is, for every observable, compatible with the experimental interval within the stated tolerance. No overall confidence level can be attached to the region.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3 acceptance rule; paper: p. 4; C-001
- **Would settle it:** the same set computed with a joint likelihood or with correlated intervals and the sensor tolerance stated, and how the region changes
- **Summary:** Each observable is matched at its own interval; the final region has no stated coverage.

### B-08: Independent constraints

**Claim (verbatim).** "These additional measurements provide independent constraints on the TLF response, enabling spatial triangulation rather than localization based on a single experimental signature." (Introduction, p. 2)

**Internal evidence.** Fig. 8 shows that adding gates narrows the allowed (orientation, dipole) cells (P alone: all; P and T2: fewer; all five: z at 3, 4, 6 eÅ). Different gates probe different geometric directions, so the constraints are distinct in the equations. They are not independent in the statistical sense: all five lever arms come from one joint fit of one time series with one fitted temperature model (C-001, A-06), and three of them (T1, S, SS2) have intervals containing zero, so they bound a coupling rather than measure it. The sensor shift is a separate observation of the same TLF but its calibration is shared with the others only through the model.

**Literature.** C-001.

**Alternatives.** None apply.

**Standard practice.** Independence should be stated as distinct geometric information, with correlations given (P-13, P-26).

**Strongest reading.** Five lever arms plus the sensor shift give six scalar constraints with different geometric weights; they are not independent measurements.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; paper: p. 3; C-001
- **Would settle it:** the covariance matrix of the five fitted lever arms
- **Summary:** The constraints carry distinct geometric information but come from one joint fit and three are consistent with zero.

## Group B summary

- Verdicts: 3 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05, B-06, B-07
- Registry changes made in this phase: none
