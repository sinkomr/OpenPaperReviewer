# Phase 3: Group B, Samples, model inputs and measurement

### B-01: handedness and yarn geometry prepared

**Check.** SEM and photographs show twisted yarns of the stated diameters and both hands (Figs. 1c,d, S6, S7). Pitch and eccentricity of each sample are not tabulated, which matters for E-07.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1, S6, S7
- **Summary:** SEM and photographs show twisted yarns of both hands embedded in PDMS.

### B-02: noise level

**Check.** Fig. S3 shows a zero-drive record with scatter within about ±1 nm and a small offset, small against 10–30 nm signals. It does not include drive-synchronous errors such as optical or electrical pickup.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S3
- **Summary:** Zero-drive record shows scatter of about 2 nm peak to peak.

### B-03: worked example consistency

**Claim (verbatim).** "The red dot corresponds to the displacement values shown in (c) and (d)." (Fig. S2 caption, p. 27)

**Internal evidence.** Fig. S2c states Δx = −12.7 ± 0.4 nm and S2d Δy = 25.4 ± 0.5 nm. The red dot in S2e reads x ≈ −6 ± 1 nm, y ≈ 28 ± 1 nm. The S2c colour bar is also positive (11–15 nm) where the stated value is negative.

**Literature.** Not applicable.

**Alternatives.** Panel e may be from another data set or use a different reference frame or offset; the caption says otherwise.

**Standard practice.** A worked example should reproduce its own numbers (P-5, P-8).

**Strongest reading.** Displacements of this size are extracted by DIC; the example's numbers do not match one another.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S2
- **Would settle it:** State the offsets or rotation applied between the DIC fields and the trajectory.
- **Summary:** Panel c gives Δx = -12.7 nm; the dot in panel e sits near x = -6 nm.

### B-04: PDMS modulus matched to wave speed

**Claim (verbatim).** "The modulus was selected within the reported range for this formulation so as to reproduce the measured transverse wave speed." (Table S1 caption, p. 26)

**Internal evidence.** Table S1 gives E = 2.4 MPa, ν = 0.499, ρ = 1030 kg m⁻³, so c_T = sqrt(E/(2(1+ν)ρ)) = sqrt(2.4e6 Pa / (2 × 1.499 × 1030 kg m⁻³)) = 27.9 m/s and λ(20 kHz) = 1.39 mm, matching the quoted 1.4 mm. The measured speed is not given.

**Literature.** Not applicable.

**Alternatives.** The speed may have been measured on the control pillar.

**Standard practice.** The calibration value and method should be shown (P-2).

**Strongest reading.** The model uses c_T ≈ 28 m/s.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S1
- **Would settle it:** Report the measured c_T(f) and how it was obtained.
- **Summary:** No measured wave speed appears anywhere in the paper.

### B-05: insensitivity to yarn modulus

**Claim (verbatim).** "the computed mode splitting is insensitive to the precise value of the yarn modulus; the isotropic approximation is therefore adequate" (Methods, p. 21)

**Internal evidence.** No sweep or transversely isotropic calculation is shown. The stiffness ratio is 10 GPa / 2.4 MPa = 4.2e3. Axial stiffness contrast does not by itself bound the effect of the yarn's shear modulus, which in a porous fiber bundle can be far below the isotropic value implied by E = 10 GPa, ν = 0.3.

**Literature.** Not applicable.

**Alternatives.** The splitting may depend on the yarn's torsional and shear stiffness.

**Standard practice.** Show the sensitivity (P-13).

**Strongest reading.** With the assumed isotropic yarn the simulation yields splitting.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods p. 21
- **Would settle it:** Simulated rotation versus E_yarn and shear modulus over a decade.
- **Summary:** No modulus sweep or anisotropic comparison is shown.

## Group B summary

- Verdicts: 2 Supported, 0 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
