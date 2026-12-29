# Scrutiny, group A: rheology theory

### A-01: Framework for arbitrary load

**Claim (verbatim).** "A theoretical approach based on the Maxwell viscoelastic model is developed to describe high-temperature material deformation at arbitrary load." (Abstract; Sec. 6)

**Internal evidence.** Eqs. (2.9)-(2.19) give a linear Maxwell law for general stress, and the linear isostatic and uniaxial reductions recompute correctly. The porous bulk relaxation rates for the nonlinear (B9) and plastic (C9) cases come from a hollow sphere under external pressure only, so they depend on p alone. For uniaxial pressing, Eqs. (5.13)-(5.14) and (5.19)-(5.20) combine that result with the linear-theory shear scaling evaluated at the macroscopic shear stress. No relation is derived for a porous nonlinear body under combined pressure and shear. No experiment tests the tensor form: every run is uniaxial die pressing.

**Literature.** Not checked against outside sources; the judgement rests on the derivations.

**Alternatives.** A coupled porous creep potential, in which shear stress also changes the densification rate, is the ordinary alternative; nothing in the paper excludes it.

**Standard practice.** A constitutive law offered for arbitrary load is normally checked under at least two distinct stress states (P-7).

**Strongest reading.** A linear isotropic Maxwell sintering law for general load, and a nonlinear law written for any stress through its invariants (Sec. 5.5) whose porous bulk rate is derived under pressure only, so its behaviour under combined loading is assumed, not derived or tested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2; Sec. 5.5; App. B, C
- **Would settle it:** Solve the spherical cell (or a numerical unit cell) under combined pressure and shear, and compare with a sinter-forging or free-sintering test.
- **Summary:** Linear isotropic framework holds; porous nonlinear and plastic relations are derived only for isotropic compression.

### A-02: Thermodynamic restriction on W

**Check.** Eqs. (2.8) and (2.9) give sigma:D:W:sigma >= 0. The paper instead "multiplies" the scalar inequality (2.8) by the stiffness tensor to reach (2.11) and W:sigma:sigma >= 0, which is not a defined operation. For the isotropic D and W of Eq. (2.15) both conditions reduce to non-negative rates, so nothing downstream changes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. (2.8)-(2.13)
- **Would settle it:** State the condition as sigma:D:W:sigma >= 0.
- **Summary:** Condition follows from a tensor-times-scalar step that is not valid in general; it is right for isotropic media.

### A-03: Linear kinetic equations

**Check.** Recomputed: the bulk rate of (2.22) in (2.17) gives (2.25); the axial and lateral stresses give -sigma/p = 1 + theta(1-theta)^(2/3) and (2.26). The page images carry the theta factors that plain text extraction drops.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (2.17)-(2.27)
- **Summary:** Eqs. (2.25)-(2.27) recompute correctly from (2.17)-(2.22).

### A-04: Shear rate at any density

**Check.** The integration of Eq. (2.23) is correct. The equation itself is a differential (effective-medium) extrapolation of a low-porosity Mackenzie result with an incompressible matrix, so "exact" applies to the integral, not to the porous material. No comparison at high porosity is given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. (2.20)-(2.24)
- **Would settle it:** Compare (2.24) with a numerical unit cell or published shear-viscosity data at porosity 0.3-0.5.
- **Summary:** Eq. (2.24) exactly solves an approximate differential scheme; its accuracy at any density is not shown.

### A-05: Same exponent in shear and isotropic compression

**Check.** Recomputed Eqs. (B2)-(B9) and (5.12): the densification rate scales as p^n for a shear rate scaling as tau^(n-1), and reduces to (2.25) at n = 1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: App. B
- **Summary:** The hollow-sphere derivation (B1)-(B9) recomputes correctly.

### A-06: Low-porosity limit of the nonlinear model

**Claim (verbatim).** "If the right-hand side of this differential equation is a constant, it results in an exponential decay of porosity. To explain the observed time exponent of -1/2, one should assume that factor Ωn depends on porosity as θ squared." (Sec. 5.5, after Eq. (5.15))

**Internal evidence.** Eq. (5.15) drops terms of order theta^(1/n). For n = 3 and theta = 0.05-0.2 that term is 0.37-0.58, not small. Evaluating Eq. (5.13) as written over theta = 0.05-0.2 gives a log-log slope of the densification rate against porosity of 1.25 (n = 2), 1.52 (n = 3), 1.81 (n = 4); Eq. (5.12) gives 1.48, 1.89, 2.32. A slope above 1 gives power-law, not exponential, decay. The same approximation (phi proportional to theta) is made in Sec. 5.6.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** A limit should be checked against the range it is applied to (P-10).

**Strongest reading.** The nonlinear model still falls short of the observed cube, so it does not by itself explain the porosity dependence; it is not limited to exponential decay.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. (5.12), (5.13)
- **Would settle it:** Plot Eq. (5.13) for n = 3 against Fig. 6.
- **Summary:** The limit needs theta^(1/n) much below 1; in the measured range the model gives porosity exponents of about 1.2-1.9 for n = 2-3.

## Group A summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
