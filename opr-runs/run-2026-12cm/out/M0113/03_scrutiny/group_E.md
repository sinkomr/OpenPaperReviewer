# Group E: Theory and mechanism

### E-01: Missing plateau attributed to quantum fluctuations

**Claim (verbatim).** "The absence of the plateau in parallel with spin ice physics suggests a relative softening of the magnetic monopole excitation gap. This is naturally attributed to the transverse quadrupolar (orbital) components and their strong quantum fluctuations" (p.6)

**Internal evidence.** SI Eq. 10 only splits the spin-lattice Hamiltonian into terms; it gives no magnetization or gap. No calculation of M(B) for this model is in the paper.

**Literature.** Bojesen and Onoda (quantum Monte Carlo, J⊥ = −0.15J) find M pinned on the 2/3 plateau between about 0.4J and 1.4J despite quantum fluctuations [C-004]. Their model omits J±± and strain coupling, and a larger J⊥ might remove the plateau, so this does not exclude the paper's idea; it does not support it either.

**Alternatives.** A broad distribution of random transverse fields (width 0.27 meV reported for an earlier sample) [C-011] would smear the plateau; finite temperature relative to a small Jeff (0.06 K/0.6 K ≈ 0.1); misalignment.

**Strongest reading.** The plateau is absent; the cause is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; SI Eq. 10; C-004; C-011
- **Would settle it:** M(B) calculated for the fitted exchange and coupling parameters, against a disorder model.
- **Summary:** The cited calculation keeps the 2/3 plateau with transverse exchange; disorder is not excluded.

### E-02: Enhanced coupling reflects a linear quadrupole-strain term

**Claim (verbatim).** "the enhanced spin-lattice coupling reflects the relevance of a linear, on top of the usual quadratic, coupling between the low energy quadrupoles (orbitals) and lattice distortion" (p.8)

**Internal evidence.** Time-reversal symmetry allows linear strain coupling to the transverse components of a non-Kramers doublet (SI Eqs. 8-11); this part is established theory. The data are not fitted to extract the linear constant, and the largest anomaly is at Bc, where the dipole (quadratic, field-assisted) terms of SI Eq. 27 also act.

**Strongest reading.** A linear coupling exists and can contribute.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Eqs. 11, 24
- **Would settle it:** A fit of ∆v/v(T) giving the linear coupling constant.
- **Summary:** A linear coupling is symmetry allowed for this doublet; its size is not determined from data.

### E-03: Landau-Ginzburg theory reproduces the softening

**Claim (verbatim).** "the LG theory reproduces the strong softening as a renormalization of the elastic moduli in a magnetic field as seen in the experiment" (p.11)

**Internal evidence.** SI Eq. 35 gives c̃ = c − (couplings)² h²/r terms; Eqs. 39-40 are expressions with undetermined constants. The sign of the field-induced term is negative by construction, so softening is allowed; no magnitude, temperature dependence or field dependence is computed or compared. The large anomaly at Bc needs the order parameter jump, discussed only in words (Eq. 34 for length).

**Strongest reading.** Symmetry analysis permits field softening and direction dependence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI Eqs. 35, 39-40
- **Would settle it:** Calculated ∆v/v(B,T) with fitted parameters overlaid on Fig. 2c.
- **Summary:** The theory gives symmetry-allowed terms with free coefficients; no curve, fit or sign determination is shown.

### E-04: Lattice jump tracks monopole density

**Claim (verbatim).** "The sharp liquid-gas metamagnetic signatures in ∆L/L0 and ∆v/v (Figs. 2b-d) relative to the weak anomaly observed in M (Fig. 2a) stem from the sensitivity of the elastic properties to the jump in the magnetic monopole density" (p.10)

**Internal evidence.** Sharpness compared across quantities measured on different backgrounds is not quantitative: dM/dB also has a narrow peak (Fig. 2a inset). The monopole-density jump and the magnetization jump are related in the Ising basis (SI Table 1), so "almost smooth M" with a density jump needs explanation.

**Strongest reading.** Striction is a sensitive probe of the transition.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: SI Eq. 34; ED Fig. 2a
- **Would settle it:** Calculated monopole density and M across the transition.
- **Summary:** Plausible from the symmetry analysis but no independent measure of monopole density is given.

### E-05: Similar temperature dependence from shared susceptibilities

**Check.** SI Eqs. 37-48 express both through the same pseudospin correlators with independent coefficients, so a qualitative resemblance is allowed; it is not a test.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SI Eqs. 39-48; Fig. 4c,d
- **Summary:** Both quantities contain the same correlators in the expressions given.

### E-06: Upturn ascribed to quadrupole susceptibility

**Claim (verbatim).** "the gradual upturn below the smooth minimum in the temperature dependence of ∆v/v (Fig. 4c) is most naturally ascribed to the transverse (quadrupole) susceptibility" (p.9)

**Internal evidence.** The premise that the dipole susceptibility cannot change in a spin-ice manifold is for a classical equilibrium manifold; SI Eq. 40 has dipole correlators with 1/T weighting that can change.

**Alternatives.** Spin freezing on the ultrasound timescale [C-001]; a doublet split Δ of order a few hundred mK.

**Strongest reading.** A quadrupolar origin is possible.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; SI Eqs. 38-40; C-001
- **Would settle it:** Model fit separating dipolar and quadrupolar terms.
- **Summary:** Dipole freezing or a split doublet could also produce the upturn; no decomposition is made.

### E-07: Theoretical phase diagram matches experiment

**Claim (verbatim).** "In the material, the above energy-scales are expected to be further dressed by fluctuations and further smaller interactions, but has a similar structure as given in the experimental phase diagram" (p.68)

**Internal evidence.** SI p.68 expects the first-order line to end at T ∼ Jzz (about 1 K from p.5); observed Tc ≈ 0.06 K. The text does not discuss the factor of order ten. For comparison Dy2Ti2O7 has its end point near 0.36 K [C-010].

**Strongest reading.** Qualitative topology only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI p.68; Fig. 3b
- **Would settle it:** An estimate of Tc including the transverse and strain terms.
- **Summary:** The topology matches, but the theory places the end point at T of order Jzz, about ten times 60 mK.

### E-08: Gradual hardening explained by quantum spin ice phenomenology

**Claim (verbatim).** "The gradual hardening without the presence of sharp features in our high-quality samples can be naturally accounted for within a quantum spin ice (QSI) phenomenology" (p.12)

**Internal evidence.** No calculation of c(T) is shown; the argument is that transverse fluctuations dominate at low T and are suppressed by field.

**Alternatives.** A broad distribution of doublet splittings also gives smooth features (P-5).

**Strongest reading.** QSI phenomenology is compatible with the data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Eqs. 37-48; Fig. 4c
- **Would settle it:** Calculated c(T) for QSI and disorder models.
- **Summary:** The account is qualitative and is not compared with a disorder model.

## Group E summary

- Verdicts: 1 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
