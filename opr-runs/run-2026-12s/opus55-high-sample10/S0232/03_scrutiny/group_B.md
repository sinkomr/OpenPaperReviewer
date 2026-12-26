# Group B: The reconstruction method as an observation of the sample

### B-01: SANS tomography gives "true uninhibited three-dimensional access"

**Claim (verbatim).** "True uninhibited three-dimensional access to bulk skyrmion systems was only recently achieved via a small angle neutron scattering tomography technique presented in [21, 51]." (Introduction, p. 2)

**Internal evidence.** The paper gives the reconstruction inputs (Supp. pp. 11–13) but not the algorithm's cost function, regularization weight, seed, iterations, χ², residuals or the number of reconstructions per state. No phantom test is reported. Two scale estimates follow from the paper's own numbers (calculation; assumptions stated).

*Depth (z) information.* The field is along the beam and the sample is rotated by θ ≤ 10° (tilt ≤ 5°). A reflection at in-plane wavevector q0 is then sampled up to qz ≈ q0 sin θ = 0.0052 Å⁻¹ × sin 10° = 9.0 × 10⁻⁴ Å⁻¹ = 9.0 µm⁻¹. Structure along z is constrained by the Bragg data only to half-periods of order π/qz,max ≈ 0.35 µm (0.69 µm for the ±5° tilt axis). Even at the detector edge, q = 64 dq = 211 µm⁻¹ ≈ 4 q0, the limit would be π/37 µm⁻¹ ≈ 85 nm, and the paper does not say that any signal is measured there. The Ewald-sphere curvature adds qz ≈ q0²/2k ≈ 0.2 µm⁻¹ at 10 Å, which is negligible. Assumptions: kinematic scattering dominated by the first-order ring; if the multislice forward model of [21] extracts more depth information than this, the paper does not show it.

*Statistical weight of single objects.* A 1.9 × 1.9 µm slice holds ≈ 3.6 µm² / (√3/2 × (0.140 µm)²) ≈ 210 skyrmions; the 4 mm aperture illuminates ≈ 7 × 10⁸ per layer. The intensity is averaged over all of them, so one rare object in a reconstruction carries a negligible fraction of the measured intensity.

**Literature.** The method paper [21], read in full in its arXiv version [C-001], states: "However, there is no portion of the sample which looks exactly like a MSFR, and there are a large number of possible MSFRs which would converge on a minimum of the objective function." It describes the result as a "mean scattering feature reconstruction" that "may be interpreted as containing the types of structures, and their densities, which are common within the sample", regularized by a free energy because of "the large degeneracy of possible solutions". It also reports that for one phantom the reconstruction overestimated the branching-defect density and that "hysteresis-like effects can impact the fidelity". [51] [C-009] (abstract) reports a resolution of ≈ 300 nm for the related double-crystal method.

**Alternatives.** That features below ≈ 0.3 µm in z, and individual rare objects, come from the free-energy regularizer and the seed and not from the data. Nothing in this paper excludes this.

**Standard practice.** P-23 to P-26: resolution stated, several seeds, phantoms containing the structures claimed, goodness of fit. [21] did phantoms; this paper does not report any.

**Strongest reading.** The technique gives bulk, statistically representative 3D reconstructions consistent with SANS data, as its source describes them; it does not give a unique real-space image of the sample.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; paper: Supp. p. 11 (±10°, ±5°, q0); paper: Supp. p. 13 (N, dq, volume)
- **Would settle it:** reconstructions of digital phantoms with and without skyrmioniums at the paper's angular range, plus several independent reconstructions of each measured state.
- **Summary:** The method's own source describes non-unique, representative reconstructions, not direct 3D access to the sample.

### B-02: Co-rotation ensures a static magnetic configuration

**Claim (verbatim).** "This procedure preserved the magnetic field orientation across tomographic rotations, thus ensuring a static internal magnetic configuration throughout the measurement sequence." (Supp. p. 11)

**Internal evidence.** Rotating sample and field together keeps the field fixed in the sample frame (Supp. Fig. 1), which removes field rotation as a perturbation. It does not by itself ensure that the state is static over the measurement: the paper describes the Q = 0 structures as metastable (F-03) in a disordered, pinned material, and reports no repeat of a reference projection at the end of a sequence or any time dependence.

**Literature.** None cited for it.

**Alternatives.** Slow relaxation of a metastable state, or small rotation-induced misalignment of field and sample, during the scans. Neither is tested.

**Standard practice.** A repeated reference projection (C-CONTROLS 1; P-6) is the usual check.

**Strongest reading.** The field orientation relative to the sample was held fixed; stability of the state was assumed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supp. p. 11; Supp. Fig. 1
- **Would settle it:** a repeated θ = 0 projection at the start and end of each scan.
- **Summary:** Field orientation was fixed relative to the sample; that the state stayed static is not checked.

## Group B summary

- Verdicts: 0 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01 (C-01, C-07, D-01)
- Registry changes made in this phase: none
