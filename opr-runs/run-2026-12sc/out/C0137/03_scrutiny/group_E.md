# Group E

### E-01: WL to WAL

**Check.** Fig. 4 shows a peak at V_FG = −0.4 V, both features at −0.2 V and a dip at 0 V.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown directly.

### E-02: Quasi-1D model

**Claim (verbatim).** "The use of this model is motivated by the narrow semiconductor channels, whose transverse width … is much smaller than the fitted phase-coherence length (lϕ ≳ 1 µm)" (p. 4)

**Internal evidence.** The fitted l_φ ≳ 1 µm exceeds not only the channel width but the 0.65 µm lattice period, so phase-coherent paths cross network nodes and encircle cells. A single-wire formula with a free prefactor is used. In Fig. 4(b) the data dip at B = 0 reaches about 0.3015 ρ_Q and the fit about 0.305 ρ_Q; the peak is about 0.309, so the fit has roughly half the depth.

**Literature.** Texier et al. [C-011] show that in networks with l_φ comparable to or larger than the loop size the correction depends on geometry and contains h/2e oscillations. Hansen et al. [C-012] (abstract only) use quasi-ballistic 1D theory for single nanowires.

**Alternatives.** h/2e oscillations would have a period of h/(2eA) = 2.07×10⁻¹⁵ Wb / (0.65 µm)² ≈ 4.9 mT. None are visible in Fig. 4 after three-point smoothing; the paper does not discuss this.

**Standard practice.** P-13: network theory or a check that l_φ is below the period.

**Strongest reading.** The narrow-width condition for quasi-1D behaviour is met; the single-wire description of a coherent network is approximate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b), p. 4; C-011
- **Would settle it:** Refit with network (Douçot–Rammal type) theory, or show unsmoothed data searched for h/2e oscillations.
- **Summary:** l_φ exceeds the lattice period, and the fit misses the central dip at −0.2 V.

### E-03: Dirty limit

**Check.** The written argument (l_e shorter than 180 nm) does not show l_e ≪ W = 120 nm. The paper's own effective mobility at V_TG = −4 V, about 0.5×10³ cm²/Vs, with an assumed density of 1×10¹² cm⁻², gives l_e = ħk_Fμ/e ≈ (1.05×10⁻³⁴ J s)(2.5×10⁸ m⁻¹)(0.05 m²/Vs)/(1.6×10⁻¹⁹ C) ≈ 8 nm, which supports the choice.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The choice is reasonable on the paper's own mobility data.

### E-04: l_SO/l_φ values

**Check.** No uncertainties or separate l_SO and l_φ are given. At −0.4 V no clear WAL feature is seen, and the Supplemental Material says that below −0.4 V l_SO is unreliable. The −0.2 V fit misses the dip (E-02). The decreasing order is credible; the numbers are not constrained as shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4; p. 10
- **Would settle it:** Fit parameters with confidence intervals.
- **Summary:** Trend yes, values unconstrained.

### E-05: Spin-orbit splitting with density

**Check.** Witt et al. [C-008] find the splitting constant at low density and rising linearly above second-subband onset.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited work reports the increase at higher density.

### E-06: WAL explains lost crossings

**Check.** The WAL dip in Fig. 4(c) is about 0.002 to 0.003 ρ_Q on 0.146 ρ_Q, about 2%, and is measured at V_TG = −4 V, away from the crossings. Lower resistance at higher density weakens all quantum corrections, which would also remove the T dependence. No calculation links the WAL term to the disappearance.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(c); p. 4
- **Would settle it:** Temperature dependence of ρ at the crossing voltages compared with the fitted WL/WAL and interaction corrections.
- **Summary:** An offered mechanism with no quantitative link.

## Group E summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02, E-03
- Registry changes made in this phase: none
