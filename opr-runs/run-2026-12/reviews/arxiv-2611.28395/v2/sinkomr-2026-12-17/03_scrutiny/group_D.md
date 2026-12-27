# Group D: Magneto-structural coupling and criticality

Citation ids used: C-001 Vale et al. 2015 [25]; C-005 Ye et al. 2013 [18]; C-006 Sharma et al. 2021 [29] (full text read, arXiv 2008.00057); C-011 record of Wilson et al. 2009 [41] (metadata only: a neutron study of BaFe2As2).

### D-01: the Landau model and the relation between strain and magnetization

**Claim (verbatim).** "the equilibrium strain ϵ and magnetic order parameter M are obtained by minimizing the Landau free energy with respect to the corresponding thermodynamic variables [29]" (Sec. III, p. 3)

**Internal evidence.** Eqs. (1) and (2) follow from the free energy shown. SM Sec. II derives them "within a mean field Landau model" and states that the result is "β = 1/2", the mean-field exponent. The paper then fits β = 0.19 to 0.36 and reads these as the exponents of M in ε = N M². Within mean-field theory the model predicts β = 1/2, not these values. The free energy contains a term -M B that couples a field linearly to M, which a staggered order parameter does not have. The paper (p. 5) itself ties the bond's thermal expansion to the magnetic specific heat through the Ehrenfest relations, an energy-like quantity; outside mean field a strain coupled through ε M² follows that energy-like quantity, not the square of the mean order parameter (my reasoning, not an opened source).

**Literature.** The free energy and the sentence describing it appear almost word for word in C-006, which uses it for field-induced strain in a ferromagnet (AlFe2B2) with a Weiss mean-field magnetization. That source does not derive or test critical exponents.

**Alternatives.** None for the algebra. The question is what the exponent of the strain means.

**Standard practice.** State the regime in which ε ∝ M² is expected and test it directly (P-26).

**Strongest reading.** In Landau mean-field theory a coupling λεM² gives ε ∝ M²; the paper does not show that this relation fixes the critical exponent of the strain beyond mean field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SM Sec. II ("β = 1/2"); p. 5; Eqs. (1), (2); C-006
- **Would settle it:** plot the rotation (and c-strain) against the Bragg intensity I of (1 2 0) at the same temperatures and test linearity.
- **Summary:** a mean-field relation used to read non-mean-field exponents, copied from a ferromagnet.

### D-02: "supports a quadratic coupling"

**Claim (verbatim).** "This behavior supports a quadratic coupling between the octahedral distortion and the magnetic order parameter" (Sec. IV B 2, p. 6)

**Internal evidence.** The fit of Fig. 3(a) uses (TN - T)^(2β), assuming Δθ ∝ M², and then reads β. The result 2β = 0.372 ± 0.044 shows that Δθ follows a power law; it does not show that Δθ ∝ M² unless the exponent of M is known on the same sample. The paper's own M exponents (β1 = 0.25, β2 = 0.36 or 0.334; Table I) give Δθ ∝ M^n with n = 1.5 (using 0.25) or about 1.0 to 1.1 (using 0.334 to 0.36), not 2. With the literature value 0.195 (C-001), or 0.18(1) (C-005), n = 1.9 to 2.1, i.e. quadratic, but that value is not one the paper measured. A direct test is possible with the paper's own data: since I ∝ M², Δθ ∝ M² means Δθ ∝ I, and I(T) from (1 2 0) is available (Fig. 2a); a plot of Δθ against I is not shown. The rotation is from ground powder, the intensity from a crystal.

**Literature.** [41] and [42] (cited) were not opened; [41] is a neutron study of BaFe2As2 (record only). C-001 and C-005 give the exponent of the order parameter in Sr2IrO4.

**Alternatives.** Linear coupling to a different order parameter, or to a quantity such as the energy density (D-01).

**Standard practice.** Compare two measured quantities directly (P-26).

**Strongest reading.** The rotation anomaly follows a power law of exponent 0.37 ± 0.04, consistent with twice the 0.18 to 0.195 reported by others for the order parameter; quadratic coupling follows only with that borrowed exponent.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Fig. 3a; Table I; Table II; C-001; C-005
- **Would settle it:** Δθ plotted against the (1 2 0) integrated intensity on the same crystal.
- **Summary:** the exponent is fitted under the assumption it is meant to test; the direct comparison is not shown.

### D-03: structural distortions scale quadratically with the magnetic order parameter

**Claim (verbatim).** "we observe that spontaneous structural distortions scale quadratically with the magnetic order parameter" (Abstract; Sec. IV B 2, p. 6)

**Internal evidence.** Two distortions are fitted: the rotation, 2β = 0.372 ± 0.044 over 150 to 270 K (C-07), and the c strain, 2β = 0.52 ± 0.22 (C-09, unreliable). No measured magnetic order parameter is plotted against either. The paper's own order-parameter exponents (Table I) do not match the distortion exponents: rotation 0.186 vs 0.25 ± 0.06 (1.0σ), vs 0.36 ± 0.08 and 0.334 ± 0.007 (2.1σ and 6.4σ). The word "observe" in the abstract is therefore not a direct observation of a ratio of exponents or of a linear relation between Δθ and I.

**Literature.** C-001 (0.195(4)) and C-005 (0.18(1)) give exponents for the order parameter that, doubled, are consistent with 0.372. This agreement comes from outside the paper.

**Alternatives.** The rotation could follow a different power of M; the relation is untested for the c strain; the powder and the crystal may differ in strain and TN.

**Standard practice.** Show the two measured quantities against each other (P-26) and carry uncertainties (P-4).

**Strongest reading.** The octahedral rotation grows below TN ≈ 243 K with an effective exponent 0.37 ± 0.04, about twice the 0.18 to 0.195 published for the order parameter, which is consistent with a quadratic relation; the c strain does not add evidence, and the paper's own order-parameter data are not compared.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Fig. 3a, 3c; Table I; Table II; C-001; C-005
- **Would settle it:** Δθ(T) against I(T) from (1 2 0) on one crystal, or both from one beamline run.
- **Summary:** a power law of the right size, but the quadratic relation to a measured order parameter is not shown.

### D-04: the lattice distortion inherits the 2D XY-like critical behaviour

**Claim (verbatim).** "the lattice distortion inherits the characteristic 2D XY -like critical behavior of the underlying antiferromagnetic order" (Abstract; Sec. IV B 2, p. 6)

**Internal evidence.** The "2D XY-like" component of the paper is the narrow, defect-prone Pk1 with β1 = 0.25 ± 0.06 (B-06), a component that carries 29 % of the weight in Fig. 2(a) and is a minority part of the order below T3D. The rotation (0.186 ± 0.022) differs from it by 1.0σ, and from the 3D term by 2.1σ (0.36 ± 0.08) or 6.4σ (0.334 ± 0.007). The c strain (0.258 ± 0.11) does not discriminate. Equality of exponents is the only evidence for "inherits"; for the 2D component it is within error, for the 3D term it fails. The rotation also tracks the exponent others report for the whole order parameter (C-001, C-005), which they relate to the 2D XY h4 class, so "inherits the order's exponent" is supported through the literature value and not through the paper's decomposition. The lattice is measured on ground powder and the magnet on a single crystal; TN agree (243 and 244 K).

**Literature.** C-001: β = 0.195(4) "in the range of the 2D XY h4 universality class"; C-005: β = 0.18(1).

**Alternatives.** The rotation may follow the bulk order parameter (the whole of the Bragg intensity), whatever its class; a coincidence of exponents between a powder and a crystal is also possible.

**Standard practice.** Compare exponents on the same sample with a common fitting window (P-24, P-25).

**Strongest reading.** The rotation anomaly onset near 243 K and its exponent 0.19 ± 0.03 match the exponent reported by others for the Sr2IrO4 order parameter; that this exponent is that of a "2D XY-like" component of the paper's own decomposition is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-06
- **Basis:** paper: Table I; Table II; Figs. 2a, 3a; C-001; C-005
- **Would settle it:** the (1 2 0) peak-resolved exponents and the rotation exponent from the same crystal with a common window.
- **Summary:** the lattice tracks the published order-parameter exponent; the paper's 2D/3D decomposition does not carry it.

## Group D summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-04 (F-06, F-07, F-08)
- Registry changes made in this phase: none
