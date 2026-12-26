# Group E: multiplet calculations

The reviewer's check used a smaller model than CTM4XAS: the high-spin d6 ⁵D manifold with the paper's 10Dq, Ds, Dt, spin–orbit coupling (ζ = 0.05 eV), its 10 meV exchange field at 10 K, and the standard orbital and spin sum rules including ⟨Tz⟩ (code and output in `05_methods.md`, Topic 3). With the field along the C4 axis it gives |L2/L3| = 0.97 for F2-6 (table S1: 0.96) and ⟨Lz⟩ = 0.31 and 0.04 for F2-4 and F2-6 (table: 0.31, 0.04). For F2-4 its ratio is 0.54 against 0.42 in the table, so ratios carry about ±0.1 of model error. It gives integrated ratios and moments, not lineshapes.

### E-01: Fe2+ calculation reproduces the lineshape

**Claim (verbatim).** "Atomic multiplet calculations for Fe2+ in tetragonal symmetry reproduce the lineshape of this signal." (abstract)

**Internal evidence.** Fig. 7 shows close agreement at L3 and fair agreement at L2 for run F2-6, after a −1 eV shift. The run was chosen among nine by comparison with the data, and it is computed with the field along the local C4 axis only. In an amorphous film the axes point in all directions; for this site the field-perpendicular orbital moment is 0.82 ħ against 0.04 ħ along the axis, and the orientation average gives |L2/L3| ≈ 0.47, against 0.93 for ΔXMCD.

**Literature.** CTM4XAS [29] is the standard tool; its paper was not opened.

**Alternatives.** Fe2+ with a different distortion distribution; other valence mixtures.

**Standard practice.** Orientation and parameter averaging for a disordered solid (P-21), and a statement of how the shift was fixed (P-7).

**Strongest reading.** A single Fe2+ site oriented with its axis along the field reproduces ΔXMCD.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7, table S1, p.7
- **Would settle it:** powder-averaged CTM4XAS (or equivalent) spectra for the same parameters.
- **Summary:** Agreement holds for one special orientation that an amorphous film does not select.

### E-02: undistorted or compressed sites do not

**Claim (verbatim).** "Atomic multiplet calculations for Fe2+ in this geometry reproduce the lineshape of the low-temperature signal, whereas undistorted or compressed Fe2+ sites do not." (p.9)

**Internal evidence.** Table S1 and Fig. S2 show the rejection for axial fields. For undistorted sites it holds without any orientation assumption (orbital triplet, p.8; F2-1 averages to 0.34). For compressed sites it does not survive averaging in the reviewer's model: they give 0.52–0.79 (F2-3, F2-4, F2-5), against 0.47 for the chosen F2-6 and 0.83–0.85 for F2-7 and F2-8, which the ±0.1 model error barely separates.

**Literature.** Not applicable.

**Alternatives.** Larger distortions of either sign, lower symmetry, and distributions of parameters.

**Standard practice.** Compare candidates after averaging (P-21).

**Strongest reading.** Undistorted sites do not reproduce the signal. Along the C4 axis, only the dz2-lowest runs give a near spin-only spectrum; after orientation averaging, compressed sites are not excluded.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-05
- **Basis:** paper: table S1, p.7-8; reviewer calculation in 05_methods.md
- **Would settle it:** powder-averaged spectra for all nine runs.
- **Summary:** Undistorted sites are excluded; the exclusion of compressed sites rests on a single field orientation.

### E-03: distorted Fe3+ peaks about 2 eV higher

**Check.** Table S2 gives |L2/L3| ≈ 0.99 for all Fe3+ runs and Fig. S3 shows the L3 minima near 710 eV before the −1 eV shift, well above the Fe2+ runs. The separation is visible; it assumes one common shift for both valences from CTM4XAS, whose absolute scale the paper says is arbitrary.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Figs. S2 and S3 show the offset between the two valences.

### E-04: only dz2 lowest quenches the axial moment

**Check.** d_z2 has ml = 0 and lz connects it to nothing; with the usual tetragonal one-electron energies it is lowest when Ds + 10Dt > 10Dq. Table S1 agrees.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard ligand-field result, reproduced by the table.

### E-05: random ensemble stays close to spin-only

**Claim (verbatim).** "For field directions perpendicular to the axis, spin–orbit coupling to (dxz , dyz ) leaves a small residual moment, so a randomly oriented ensemble gives a ratio close to, but not necessarily equal to, unity." (p.8)

**Internal evidence.** No calculation is shown. For the fitted site the dxz,dyz pair lies only Δ ≈ 0.15 eV above dz2 (p.7). First-order perturbation theory for the single minority electron gives a perpendicular moment 6ζ s/Δ with s = 1/2: 3 × 0.05 / 0.15 = 1 ħ. That is three times the 0.31 ħ the paper calls only partly quenched. The reviewer's diagonalisation gives 0.82 ħ perpendicular, and an averaged |L2/L3| of 0.47 (0.33 with a 5 T Zeeman field instead of the exchange field).

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Compute the average (P-21).

**Strongest reading.** For much larger elongation (F2-7, F2-8) the average is about 0.84.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.7-8, table S1
- **Would settle it:** the same CTM4XAS run with the field perpendicular to C4, and a powder average.
- **Summary:** The perpendicular moment for the fitted site is large, so the average is far from unity.

### E-06: apical vacancy puts dz2 lowest

**Claim (verbatim).** "Removal of an apical oxygen leaves a strongly axially elongated five-coordinate site which produces the distortion and weak average crystal field inferred from the calculations, and places dz2 lowest." (p.8)

**Internal evidence.** Asserted.

**Literature.** Density-functional work finds dz2 lowest for high-spin Fe2+ in the square-planar SrFeO2, with both apical oxygens absent [C-003]. That is four-coordination, not five.

**Alternatives.** In the angular-overlap picture of a square pyramid, dz2 (energy about 2eσ) stays above the orbitals that only π-bond (3–4 eπ) for usual eσ well above 2eπ, leaving dxz, dyz or dxy lowest (reviewer's reasoning, not verified against a source).

**Standard practice.** A ligand-field or DFT estimate for the proposed site.

**Strongest reading.** Removing an apical oxygen lowers dz2; whether it becomes lowest is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.8; C-003
- **Would settle it:** a cluster or DFT calculation of the five-coordinate site.
- **Summary:** The proposed geometry is not shown to give the required orbital order.

### E-07: Fe3+ multiplet cannot change lineshape with temperature

**Check.** An orbital singlet 6A1 ion has no low-lying states whose thermal population would reshape its spectrum. The argument concerns one multiplet; it does not exclude a second Fe3+ population with its own temperature dependence, which the text treats separately.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Sound for a single high-spin Fe3+ site.

## Group E summary

- Verdicts: 3 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-05
- Registry changes made in this phase: none
