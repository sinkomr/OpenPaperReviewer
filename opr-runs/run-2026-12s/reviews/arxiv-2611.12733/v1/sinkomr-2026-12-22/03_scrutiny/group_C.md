# Phase 3: Group C, replica bands

### C-01: Replica ratio rises with photon energy

**Check.** Fig. 5(f) rises from about 0.005-0.013 at 27 eV to 0.05-0.066 at 180 eV, but the −1.25 eV series falls from 0.073 (100 eV, artifact stated) to 0.064. Where I_R was integrated and whether background was removed is not stated; I_π falls by a factor of tens to about 100 in this range, so a constant offset in I_R would also raise the ratio.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(f)
- **Would settle it:** Replica MDC fits with fitted background at each energy.
- **Summary:** The overall rise is visible, but I_R and its background treatment are not defined and one series is not monotonic.

### C-02: Replica relative intensity scales with kinetic energy

**Claim (verbatim).** "We also demonstrate for the first time that the relative intensity of the replica bands induced by the (6√3 × 6√3)R30◦ reconstruction scales with the electron kinetic energy." (Abstract)

**Internal evidence.** Five photon energies, one sample. No functional form in kinetic energy is fitted.

**Literature.** Priority ('first time') is judged in C-03.

**Alternatives.** Changing sample angle (55° to 11°) changes polarization and emission geometry; undefined background in I_R; k-space window differences. None is excluded by a measurement.

**Standard practice.** Fixed-geometry check or deflector data at constant light incidence, and background-fitted replica intensities.

**Strongest reading.** I_R/I_π increases from 27 to 180 eV in this geometry.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(f); Sec. IV B
- **Would settle it:** I_R and I_π from fits with backgrounds at more photon energies, at two incidence geometries.
- **Summary:** An increase over five photon energies on one sample is shown; no scaling law, and not isolated from geometry or background.

### C-03: Scaling not previously reported

**Check.** The absence of earlier work cannot be established from the paper. The full text of Polley et al. [41] could not be opened; its abstract [C-002] does not mention photon-energy scaling.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. IV B
- **Would settle it:** A systematic literature search, including the full text of [41].
- **Summary:** A search in this run neither found a prior report nor could rule one out.

### C-04: Initial-state replicas would give a constant ratio

**Claim (verbatim).** "If the replica-bands were purely an initial-state effect, then we would expect that their intensity is coupled to that of the π band, maintaining a constant intensity ratio regardless of hν." (Sec. IV B)

**Internal evidence.** No derivation is given.

**Literature.** Huang et al., the initial-state side of the debate, take replica intensity patterns that change rapidly with momentum and binding energy, and intensity that persists with added layers, as signs of intrinsic origin [C-003]; a constant replica-to-main ratio is not part of that model as they describe it. Polley et al. argue for final-state diffraction from polarization-resolved maps [C-002].

**Alternatives.** A moiré-potential replica has a different wavefunction and momentum from the primary state, so its dipole matrix element may vary with hν differently.

**Standard practice.** A test that separates the models needs predictions of both, or replica line shape and dark-corridor orientation, as in [41].

**Strongest reading.** A changing ratio is compatible with either origin unless matrix elements are calculated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV B; C-003
- **Would settle it:** Calculate I_R/I_π(hν) for both models.
- **Summary:** Replica states have their own matrix elements, so an initial-state origin does not require a constant ratio.

### C-05: IMFP does not explain the trend

**Check.** Nguyen-Truong et al. report a nearly constant IMFP of about 1 nm from 6 to 100 eV [C-004]; Geelen et al. cover lower energies (abstract not opened). Primary and replica electrons of the same energy from the same layer also share attenuation to first order, which supports the authors' conclusion; 100-180 eV is not covered.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; paper: Sec. IV B
- **Summary:** The cited IMFP data stop near 100 eV while the ratio is followed to 180 eV.

### C-06: Polarization effects are minor

**Check.** The authors state the limitation. App. D computes polarization effects only for the primary bands of a freestanding layer.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV B; App. D
- **Would settle it:** Data at constant incidence angle.
- **Summary:** An expectation with no replica calculation or fixed-geometry data; the paper says the effect cannot be excluded.

### C-07: Scattering factor rises with energy

**Claim (verbatim).** "As shown by Heinz, the magnitude of the atomic scattering factor |t(k, θs )| (where k ∝ √E) increases with E [46]." (Sec. IV B)

**Internal evidence.** No plot or numbers are given.

**Literature.** [46] was not reached (C-011), so what it shows is unknown. Razado-Colambo et al. state that backscattering is weak at high kinetic energy and much more significant at low energy (the boundary they give is about 500 eV), and weak from C at 326.1 eV [C-001]. Judgement, not a verified curve: |t| of C is not expected to rise with E at large angles.

**Alternatives.** If |t| falls with E, the proposed mechanism predicts a decreasing ratio unless the angle dependence compensates.

**Standard practice.** Show |t(E, θs)| for the range used, from computed phase shifts.

**Strongest reading.** Scattering strength depends on both energy and angle; its net trend here is not shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** C-001; paper: Sec. IV B
- **Would settle it:** Plot |t(E, θs(E))|² for C along the experimental trajectory.
- **Summary:** The only support is a book chapter that could not be opened; general scattering behaviour gives reason to doubt the trend, and no values are shown.

### C-08: Scattering angle at 27 eV

**Check.** At 27 eV, k∥ = 1.703 Å⁻¹ and E_B = 1 eV: V0 = 15.95 eV gives θi = 32.7° and θs = 114.5°; V0 = 10 eV gives 36.1° and 107.8°. The qualitative trend toward 180° is unaffected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV A, IV B
- **Would settle it:** State the V0 used.
- **Summary:** With the paper's V0 = 15.95 eV the angle is about 115°; 108° requires V0 near 10 eV.

### C-09: Final-state scattering governs the replica scaling

**Claim (verbatim).** "Secondly, we provided evidence that the (6√3 × 6√3)R30◦ replica bands show intensity scaling governed by the final-state scattering dependence on hν." (Sec. V)

**Internal evidence.** The argument is C-04 (ratio test) plus C-07 (scattering factor); the first is unsupported and the second could not be checked. The authors state that initial-state contributions cannot be excluded.

**Literature.** Polley et al. attribute the replicas to final-state diffraction [C-002]; Huang et al. attribute them to a moiré potential [C-003].

**Alternatives.** Initial-state moiré replicas with their own matrix elements; geometry and background effects (C-02).

**Standard practice.** Quantitative calculation of the ratio under each model.

**Strongest reading.** The data are compatible with a final-state diffraction contribution, as reported before.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV B; C-002; C-003
- **Would settle it:** Compare measured I_R/I_π(hν) with a diffraction calculation and a moiré-potential calculation.
- **Summary:** A final-state contribution is plausible, but neither model is calculated and the two premises used to decide are not established.

## Group C summary

- Verdicts: 0 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
