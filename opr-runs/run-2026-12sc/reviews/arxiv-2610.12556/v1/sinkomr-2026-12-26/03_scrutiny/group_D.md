# Group D: participation-ratio estimate

### D-01: control metal-substrate loss tangent

**Claim (verbatim).** "we extract an estimated δM S of 5.67 × 10−3" (Sec. III.C, p. 7)

**Internal evidence.** The arithmetic holds: (3.43e-6 − 1.50e-6 − 0.003e-6)/3.4e-4 = 5.7e-3. SA accounts for 44% of the total. The SA thickness and FEM geometry are not given.

**Literature.** The mask paper lists participations for its 3 µm gap, 100 nm trench simulation that, read as percentages (units are not printed), are pMS 2.6e-3, pSA 1.3e-3, pMA 8e-5, with MS twice SA [C-003]. The paper has 3.4e-4, 1.0e-3, 3.1e-6, with SA three times MS. The mask paper states no interface thickness or permittivity, so the two sets are not a like-for-like comparison. The δSA of 1.5e-3 is Read's value for EFG sapphire with a 3 nm layer [C-002]; permittivity 10 follows [C-008].

**Alternatives.** Trench depth, substrate and thickness or permittivity conventions could explain the gap, wholly or in part. If the mask-paper participations did apply, with the same δSA and δMA, δMS would be about 5e-4, about ten times lower.

**Standard practice.** Constrain interface losses with several geometries, state all thicknesses, propagate uncertainty (P-4, P-17, P-18). The paper states that isolating a materials loss from CPW data is difficult (Sec. III.C, p. 7), and neither the abstract nor Sec. IV uses δMS.

**Strongest reading.** Under the paper's unstated geometry and assumed inputs, δMS ≈ 6e-3; its real uncertainty is at least a factor of several.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.C; C-003; C-002
- **Would settle it:** Publish the FEM geometry, thicknesses and mesh convergence, and reconcile with Ref. [45].
- **Summary:** A model-dependent estimate from partly unstated inputs; the paper's caveat covers it and no conclusion uses it.

### D-02: hBN-interface loss tangent

**Claim (verbatim).** "The estimated δM S of the hBN interfaces and thin film was 5.69×10−3 ." (Sec. III.C, p. 7)

**Internal evidence.** (5.54e-6 − 1.50e-6)/7.1e-4 = 5.7e-3, as stated. Its near equality with D-01 follows from the inputs: the added Fδ (2.1e-6) is matched by doubling the modeled MS thickness from 3 to 6 nm.

**Literature.** As for D-01 [C-003].

**Alternatives.** A different assumed thickness for either interface changes the result roughly in inverse proportion.

**Standard practice.** As for D-01 (P-18). The control MS thickness of 3 nm is an assumption.

**Strongest reading.** An effective value for an assumed 6 nm lumped layer; not a loss tangent of hBN.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.C; C-003
- **Would settle it:** Parallel-plate or multi-geometry devices that isolate the film.
- **Summary:** Same model dependence as D-01; the equality with the control is set by the assumed thicknesses.

## Group D summary

- Verdicts: 0 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
