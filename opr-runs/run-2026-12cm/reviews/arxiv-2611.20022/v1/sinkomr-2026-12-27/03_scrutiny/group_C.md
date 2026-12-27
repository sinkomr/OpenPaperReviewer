# Scrutiny, group C: Atomistic simulation and the 2D analogue

### C-01: Displacement amplitude

**Claim (verbatim).** "with u the root squared displacement with u = 0.1 Å as estimated from our atomistic simulations of a DWCNT bundle at 77 K. This value agrees well with the experimental values for graphene [46]." (§3.1, p.6)

**Assessment.** Only the record of [46] was confirmed. At Q ≈ 0.3 Å⁻¹, e^(−u²Q²/3) differs from 1 by 3×10⁻⁴, so no result depends on u.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** record only
- **Would settle it:** Quote the value from [46].
- **Summary:** The cited graphene values were not read.

### C-02: No H2 enters the atomistic bundle

**Check.** The null is reported plainly. No snapshot or density profile is shown. It matters for C-03 and E-08: the most realistic model offered does not reproduce uptake, up to 800 K, and the paper does not say why.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** Reported as a null; accepted as stated, though no data are shown.

### C-03: 2D analogue as a model

**Claim (verbatim).** "a two dimensional numerical analogue of the system helped us to clarify the microscopic origin of the hysteresis." (abstract)

**Assessment.** A disk model can show how narrow windows and flexibility give loops. It is not tied to the real system in the decisive parameter: σ is scanned until a loop appears (1.72 Å rigid, 2.26 Å flexible), well below the usual H2 Lennard-Jones diameter of about 3 Å (recalled, not checked in this run), and the rigid loop exists only within ±0.01 Å. The 3D atomistic runs let no H2 in. The disks also use 1800 Da where the stated tube cell is about 1200 Da. Narrower statement established: an illustrative 2D model shows how load-dependent barriers can produce hysteresis on nanosecond runs.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §2.5, §3.3, §3.4, Fig. 6
- **Would settle it:** 3D calculation of H2 transport barriers in the experimentally fitted geometry, with realistic interaction parameters.
- **Summary:** The 2D model produces loops, but with a molecular size tuned to do so and unlike the 3D simulation.

## Group C summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
