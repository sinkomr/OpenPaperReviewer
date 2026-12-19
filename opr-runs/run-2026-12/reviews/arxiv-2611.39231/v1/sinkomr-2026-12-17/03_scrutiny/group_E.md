# Group E: Nonlocal inertia

Sources used: C-001 [19], C-003 [38], C-004 [9]. Items: P-3, P-4, P-7, P-11, P-12, P-13, P-15, P-16, P-33. Numbers are my recalculation from the fit of Fig. 2a (D-01).

### E-01: Current theory does not account for the enhancement

**Check.** [38] (C-003, full text) states that nutation waves have the exact group velocity of the precession waves, so the exchange baseline of the paper is what that theory gives. [39] to [42] were not opened; the statement is a negative about all of them. It is accurate for [38].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003
- **Summary:** [38] gives the exchange group velocity; the other four references were not read.

### E-02: Nonlocal inertia derived microscopically

**Check.** [9] (C-004, full text of the arXiv version) derives inertia with a time-dependent and spatially nonlocal prefactor for localized spins coupled to light-driven itinerant electrons in a one-dimensional tight-binding model; the nonlocality in the chain depends on |n − n′| through cos(2kF|n − n′|). That supports the existence of spatially nonlocal inertia derived from spin-electron coupling. It does not give an equilibrium film result, a form η0 + η2 k² with η2 < 0, or a length of 10 to 20 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004
- **Summary:** [9] derives nonlocal inertia in a light-driven chain model, not for a metal film at equilibrium.

### E-03: The enhancement points to a nonlocal contribution to spin inertia

**Claim (verbatim).** "pointing to a nonlocal contribution to spin inertia" (Abstract; "this enhancement can be captured by a nonlocal contribution to spin inertia", p. 5; Eq. 3)

**Internal evidence.** Eq. 3 follows from η(k) = η0 + η2 k² (checked algebraically: 2πf = 1/η → 1/η0 − η2 k²/η0² + Dω k², so vg = 2Dω k − 2η2 k/η0²). Fitting η2 to the one curvature of Fig. 2a gives η2 ≈ −3·10⁻²⁹ s m² with η0 = 0.31 ps by construction; one parameter reproduces one number, so there is no test of the nonlocal-inertia form. The data cannot separate it from any other k² contribution of the same size.

**Literature.** [9] (C-004) offers the existence of nonlocal inertia in a model (E-02). The paper itself gives nonlocal Gilbert damping as established ([45–47]) and in the convention of [19] the inertial coefficient is ατ (C-001, its Eq. 4), so a k-dependent α enters the inertial dispersion; the paper notes only that the gradient correction "need not have the same sign". No source reports such an effect in the inertial branch (C-003: no enhancement expected).

**Alternatives.** A dipolar contribution (D-03); k-dependent damping or relaxation time; hybridization with another mode; instrumental angle dependence (D-05). The paper rules out none.

**Standard practice.** An interpretation that rests on one fitted number needs either an independent determination of the nonlocal parameter, a second sample or material with a predicted dependence, or a discrimination from the alternatives (P-7, P-12).

**Strongest reading.** If the dispersion curvature of D-05 is real, a k-dependent inertial coefficient with η2 ≈ −3·10⁻²⁹ s m² (ℓη ≈ 10 nm) can describe it; it is one description among several that the data cannot separate, and the wording "pointing to" is close to this reading.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Eq. 3; C-004; C-001; C-003
- **Would settle it:** the dependence of the curvature on film thickness, damping or material (a predicted pattern for nonlocal inertia versus damping or dipolar effects), plus the control-sample dispersion.
- **Summary:** A negative η2 describes the curvature by construction; alternatives are not excluded.

### E-04: The extracted η2 is negative

**Check.** From Eq. 3, η2 < 0 exactly when the observed curvature exceeds the exchange value: −η2/η0² = 2πa − Dω = 3.1·10⁻⁴ m²/s, which is positive for a = 0.051 ± 0.007 GHz µm² (the exchange value 2πa would be 3.5·10⁻⁶ m²/s, 90 times smaller). The sign is a consequence of the observation (D-05) in this model, and it does not depend on Dω within the factor 1.8 of D-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The sign follows from the measured curvature within the model.

### E-05: ℓη of 10 to 20 nm

**Check.** ℓη = sqrt(|η2/η0|) = sqrt((2πa − Dω) η0) with η0 = 1/(2π · 508 GHz) = 0.31 ps gives 9.9 ± 0.7 nm (±1σ of a). The upper end of the stated range, 20 nm, would need about four times the curvature of Fig. 2a; η0 would also have to be about four times larger, which the frequency excludes. The value is given without uncertainty and its way of derivation is not shown (P-3, P-4). The Eq. 4 range is therefore about 10 nm on the figure's own data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Eq. 4
- **Would settle it:** the stated derivation and uncertainty of ℓη.
- **Summary:** The curvature gives about 10 nm; the upper end of 20 nm is not supported by Fig. 2a.

### E-06: A modest variation of the inertial parameter

**Check.** The relative change of η over the measured range is |η2| k²/η0 = ℓη² k² = (9.9 nm)² (23 rad/µm)² ≈ 0.05, a 5% change, which is "modest". The statement holds for ℓη near 10 nm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The recomputed variation is about 5%.

### E-07: Retarded and spatially nonlocal coupling to the environment

**Claim (verbatim).** "Our results point to spin inertia as part of a retarded and spatially nonlocal coupling between the magnetization and its environment." (p. 5)

**Check.** No measurement addresses retardation or the environment; the spatial nonlocality is the fit of E-03. The sentence follows from the theoretical discussion on p. 4 ([9], [43], [49], [50]) and not from a result. Also the statement that the dispersion "provides a benchmark for microscopic descriptions" depends on D-05 being established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4 to 5
- **Would settle it:** a measurement that tests the retardation (for example the frequency dependence of the inertial coefficient) or the nonlocality independently of the fit.
- **Summary:** The retarded, environment-coupling reading is a discussion point, not a result.

## Group E summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03 (E-07)
- Registry changes made in this phase: none
