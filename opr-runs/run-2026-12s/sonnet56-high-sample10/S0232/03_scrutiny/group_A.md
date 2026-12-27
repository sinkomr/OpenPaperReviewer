# Group A: sample, measurement and reconstruction

Calculations used here and in later groups (from numbers stated in the paper): q0 = 0.0052 Å⁻¹ gives 2π/q0 = 121 nm and a hexagonal spacing 4π/(√3 q0) = 140 nm (agrees with p. 3). Rotation of ±10° and tilt of ±5° (p. 11) reach, at the lattice peak (in-plane q0), q_z ≈ q0 sin 10° = 9.0×10⁻⁴ Å⁻¹ (sin 5°: 4.5×10⁻⁴ Å⁻¹), a period along the beam of about 0.70 µm (tilt: 1.4 µm). Larger q_z is reached only at larger in-plane q: at the edge of the stated grid (64 dq = 0.021 Å⁻¹) q_z ≤ 3.7×10⁻³ Å⁻¹, a period of about 0.17 µm (rotation and tilt taken as separate scans). The reconstruction has 128 × 128 × 512 voxels with two angles each, about 1.7×10⁷ unknowns, against about 31 patterns × 128² ≈ 5×10⁵ measured pixels. A 4 mm beam through a 3 mm crystal (size from ref. 21) is about 4×10¹⁰ µm³, about 10⁹ times the 27 µm³ reconstruction volume.

### A-01: measurement conditions

**Check.** 310 K as the skyrmion-phase temperature and a field window of about 10–45 mT agree with the earlier characterization of this material [C-004]. That sample is polycrystalline with one dominant grain, which the present paper does not say.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 3, p. 13; C-004
- **Summary:** Conditions agree with the earlier characterization of the material.

### A-02: angular range captures the rocking curves

**Claim (verbatim).** "These ranges were chosen to capture the entire rocking curve peak and decay for each sample state." (SM p. 13)

**Internal evidence.** No rocking curve, width or fit is shown for any of the four states. The statement is asserted.

**Literature.** The method paper, with a 5.8° range, says the range was limited by the coil geometry and that part of the rocking curve was extrapolated, the rest being filled by ⟨mz⟩ and the free-energy term [C-001]. The range here is wider, but that does not show the decay was reached.

**Alternatives.** If the curves were truncated, depth structure is set by the regularizer. If they were fully captured, the data hold almost no intensity beyond q_z ≈ 9×10⁻⁴ Å⁻¹ at the lattice peak, so finer depth structure of the lattice is again not set by the data.

**Standard practice.** Show the rocking curves with their measured range (P-10, P-21).

**Strongest reading.** The ranges were intended to cover the curves.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 13, no rocking curve in the paper or SM; C-001
- **Would settle it:** the rocking curves of all four states against angle.
- **Summary:** No rocking curve is shown.

### A-03: Zeeman term tuned to magnetometry

**Check.** This is the procedure of the method paper [C-001]. The per-state values of h and ⟨mz⟩ are not tabulated, which would be needed to repeat it. ⟨mz⟩ is therefore an input, not an independent test of the reconstructions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 13; C-001
- **Summary:** A stated, standard procedure; the values used are not listed.

### A-04: voxel size

**Claim (verbatim).** "From this, dx was calculated according to dx = 2π/(dqN), yielding 14.8 nm." (SM p. 13)

**Internal evidence.** 2π/(3.3 µm⁻¹ × 128) = 14.9 nm, so the arithmetic holds to rounding. But the 21 vertices of the curves in Fig. 2c, measured against its axis ticks at 600 dpi, are spaced 14.3 ± 0.1 nm, not 14.8 nm. 14.3 nm is the voxel size quoted in the method paper for a different measurement (6 Å, 5.8° range) [C-001].

**Literature.** Nothing further.

**Alternatives.** A rounding choice cannot give 3.5 %. A different dq or reconstruction grid for Fig. 2 would; the paper does not say.

**Standard practice.** One voxel size per reconstruction, stated (P-5, P-15).

**Strongest reading.** The nominal voxel size of the stated grid is about 14.9 nm; Fig. 2c was evaluated on a 14.3 nm grid.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 13; Fig. 2c; C-001
- **Would settle it:** dq, grid and data set used for the volume in Figs. 2.
- **Summary:** Arithmetic holds, but Fig. 2c is sampled at 14.3 nm.

### A-05: neutron wavelength

**Claim (verbatim).** "Tomographic multi-projection small angle neutron scattering (SANS) measurements were performed on GP-SANS at the High Flux Isotope Reactor ... for a wavelength of 8 Å." (p. 3)

**Internal evidence.** The SM gives a triangular distribution "defined by a central wavelength of 10 Å" (p. 11) and says the instrument parameters were the same for all measurements. The two cannot both be right.

**Literature.** Not needed.

**Alternatives.** 8 Å might refer to another run; the text does not say so.

**Standard practice.** One value (P-15). The wavelength sets the q calibration and hence dq and dx.

**Strongest reading.** The measurement was on GP-SANS; the wavelength is 8 or 10 Å.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3 against p. 11
- **Would settle it:** the instrument log for proposal IPTS-26872.1.
- **Summary:** Main text says 8 Å, the SM says 10 Å.

### A-06: three-dimensional access to bulk skyrmion systems

**Claim (verbatim).** "True uninhibited three-dimensional access to bulk skyrmion systems was only recently achieved via a small angle neutron scattering tomography technique presented in [21, 51]." (p. 2)

**Internal evidence.** The claim is taken from the two references; the paper adds no validation.

**Literature.** Ref. 21 produces a "mean scattering feature reconstruction" and states: "there is no portion of the sample that looks exactly like a MSFR, and there are a large number of possible MSFRs that would converge on a minimum of the objective function" [C-001]. It also states that unknowns outnumber data and that a free-energy term resolves the degeneracy. Ref. 51 demonstrates phase-retrieval tomography on periodic silicon gratings, assuming the period and shape are uniform over the beam, at about 300 nm resolution [C-010].

**Alternatives.** Not applicable.

**Standard practice.** Say what a reconstructed volume represents (P-22); test uniqueness and validate on phantoms for the features claimed (P-23, P-24).

**Strongest reading.** SANS tomography with a micromagnetic regularizer gives volumes that are representative of the types and densities of structures in a bulk sample, to the extent validated. It does not give real-space access to particular structures.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; C-010
- **Would settle it:** phantom tests showing which individual and depth-dependent features the method recovers at this angular coverage.
- **Summary:** The method gives representative volumes, not a real-space image; the paper does not say so.

### A-07: static configuration during rotation

**Check.** Rotating sample and field together keeps the field direction fixed relative to the crystal; the method paper does the same [C-001]. No check that the state was unchanged at the end of a scan (for example a repeated zero-angle pattern) is reported.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 11; C-001
- **Summary:** Standard geometry; no drift check reported.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-06 (in substance)
- Registry changes made in this phase: none
