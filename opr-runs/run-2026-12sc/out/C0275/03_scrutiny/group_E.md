# Phase 3: Group E, Fraunhofer analysis

### E-01: Fraunhofer pattern described by rounded profile

**Check.** Fig. 16a: model and data agree in minima and lobe positions, with small side-lobe differences; the deposited Fraunhofer file [C-004] gives first minima near ±3.8 mT. |I(B)| does not fix a unique profile and no other profile or fit uncertainty is shown, so the 800 nm edge width is illustrative.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Model follows the measured central lobe and minima; the profile is one possible choice.

### E-02: Profile similar to CMP-free junctions

**Claim (verbatim).** "resulted in similar critical current distributions, again indicating that the additional polishing step does not significantly alter the critical current density profile" (4.3, p.10)

**Internal evidence.** Fig. 16b: raised-cosine edges of 800 nm each, flat 1.4 µm out of 3 µm; one junction.

**Literature.** [10] Fig. 9d: 4.2 µm junction, flat about 3 µm with edges about 0.6 µm, described as almost rectangular [C-001].

**Alternatives.** Much of the difference in flat width follows from the smaller junction (3 vs 4.2 µm); edge widths are 0.8 vs about 0.6 µm (§4.3, Fig. 16b). The extra rounding could be an edge dead zone or a modelling choice.

**Standard practice.** Fit both junctions with one model and quote the edge width with uncertainty.

**Strongest reading.** Both profiles are flat-topped with smooth edges and no central dip; with one junction each and no fit uncertainty, a small effect of polishing is not excluded.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 16; C-001
- **Would settle it:** Same-model fits to CMP and CMP-free junctions of equal size.
- **Summary:** The profiles are broadly similar, but one junction each, fitted by hand without uncertainties, cannot show that polishing has no effect.

### E-03: Penetration depth 84 nm

**Claim (verbatim).** "we have deduced a value for the effective penetration depth of λNb ≈ 84 nm assuming the relation tB = 2λNb + dAl" (4.3, p.10)

**Internal evidence.** With Bmin = 3.8 mT: tB = Φ0/(Bmin·L) = 181 nm for L = 3 µm, giving λ = 84 nm (reproduced). The paper's own profile has a first zero set by its 2.2 µm half-maximum width, which needs tB ≈ 247 nm, λ ≈ 117 nm. Separately, for electrodes of finite thickness the magnetic thickness is dAl + λ·tanh(d1/2λ) + λ·tanh(d2/2λ) [C-003]; with d1 = 125 nm and d2 = 400 nm (top Nb plus the 200 nm contact layer) L = 3 µm gives λ ≈ 117 nm (111 nm for a very thick d2).

**Literature.** [24] reports about 80 nm for 300 nm films, longer for thinner films [C-005]; agreement with it is therefore not a check.

**Alternatives.** Flux focusing in the cross geometry and field alignment also change the period.

**Standard practice.** P-18.

**Strongest reading.** The pattern period is 3.8 mT for a nominal 3 µm junction; λ lies anywhere from about 80 to well above 110 nm depending on width and formula.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 16, p.10; C-003
- **Would settle it:** λ from the finite-thickness formula with a measured junction width.
- **Summary:** Uses the full 3 µm width although the fitted profile is 2.2 µm wide at half maximum, and omits finite electrode thickness; either raises λ.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
