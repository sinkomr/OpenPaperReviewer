# Group E: Modelling

### E-01: Simulated stable configurations

**Check.** Fig. 4a,c shows ordered states with the expected vortex number. Annealing schedule, lattice size and boundary conditions are not fully given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,c
- **Summary:** Ordered configurations at f = 1, 2 are as expected for Eq. (1).

### E-02: Simulated reduction of critical current

**Claim (verbatim).** "Applying an in-plane field causes a φ0 effect that reduces the critical current, which aligns with the experimental dependence of the critical current on the magnitude of the applied in-plane field." (p. 2)

**Internal evidence.** No figure or number gives a calculated critical current. Fig. 4 shows vortex snapshots at an unitless B∥ = 0.6.

Derivation: for equal junction lengths L and equal bond length a, φ0_ij = κL sin θ_ij = (κL/a) ŷ·(r_j − r_i), a lattice gradient. Substituting φ'_i = φ_i + (κL/a) ŷ·r_i removes it from Eq. (1) and from the RCSJ equations, so ground state and bulk Ic are unchanged at any f. Every effect in the model therefore comes from the assumed random lengths, whose distribution width is not given.

**Literature.** Eq. (2) has the form of the ϕ0 shift in [C-009].

**Alternatives.** The measured decay can come from gap suppression, Zeeman and orbital effects, none in the model.

**Standard practice.** P-6.

**Strongest reading.** Length disorder combined with φ0 shifts can rearrange vortices; agreement with the measured Ic(B∥) is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (1), (2), Fig. 4
- **Would settle it:** Simulated Ic against B∥ with disorder width, α, EZ scale and disorder averaging stated, overlaid on Fig. 3c,e,f.
- **Summary:** No simulated Ic(B∥) is shown; uniform φ0 has no effect in this model.

### E-03: Disorder stronger at f = 1

**Claim (verbatim).** "The number of vortices shifted in the f = 1 case is larger than the induced number of vortices / anti-vortices in the f = 0 case. Indicating that the inplane field-induced disorder is larger for f = 1 than for f = 0." (p. 5)

**Internal evidence.** Fig. 4b shows many more displaced vortices than Fig. 4d's three defects. Disorder width, number of realisations and field units are not given, and at f = 0 the ground state has no vortex to move.

**Literature.** Not needed.

**Alternatives.** Another disorder draw or an unconverged anneal could change the count.

**Standard practice.** Disorder averaging (P-6).

**Strongest reading.** In one simulated realisation the f = 1 lattice is rearranged more than the f = 0 state.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b,d
- **Would settle it:** A disorder-averaged count or order parameter against B∥ and disorder width.
- **Summary:** True for the snapshots shown; one realisation with unstated parameters.

### E-04: XY model does not explain the minimum

**Check.** The model as given contains no mechanism that singles out about 100 mT; see the derivation under E-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. (1), p. 5
- **Summary:** The paper reports no reproduction, and the gauge argument supports this for identical junctions.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04
- Registry changes made in this phase: none
