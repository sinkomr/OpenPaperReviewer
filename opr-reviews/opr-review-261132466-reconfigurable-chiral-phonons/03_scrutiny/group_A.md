# Group A: Samples, method validation and mode assignment

Re-read: p. 3 (text before Fig. 2), Fig. 1b, Fig. 2b,c, pp. 5 and 8 (sample definitions).

### A-01: 1LG check validates the HRRS setup

**Claim (verbatim).** "As shown in Supplementary Fig. S1, the G phonons in 1LG exhibit Raman signals exclusively under the σ+σ− and σ−σ+ configurations. This observation is fully consistent with PAM conservation ... confirming the validity of our experimental setup for probing phonon chirality." (p. 3)

**Internal evidence.** The only evidence is Supplementary Fig. S1, which was not supplied. The main text gives no extinction ratio, no σ+σ− : σ−σ+ ratio for 1LG, and does not say whether the check was repeated at each laser line (2.18–2.47 eV, 1.58 eV and the further energies in Fig. 5b1).

**Literature.** The selection rule itself is standard [C-004]. A null test on 1LG checks both helicity purity and equal throughput of the two cross configurations, which is what Eq. 1 needs.

**Alternatives.** An instrument with unequal σ+σ− and σ−σ+ throughput would produce a spurious DoCP. Within the main text this is partly excluded by t(2+2)LG (DoCP ≈ 0 for both C2,1 and G at 2.33 eV, Fig. 2d) and by the sign change between mirror-related samples (Fig. 3d), but neither replaces the stated calibration at the other energies.

**Standard practice.** P-36, P-38: calibrate helicity purity and a zero-DoCP reference at each wavelength. Done according to the text, but not shown.

**Strongest reading.** Cannot be judged; the main-text controls make a large instrumental artefact at 2.33 eV unlikely.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; Fig. 2d; Supplementary Fig. S1 not supplied
- **Would settle it:** Fig. S1 with the 1LG cross- and co-circular intensities at every laser energy used.

### A-02: prior report [38] for the 1LG selection rule

**Claim (verbatim).** "This observation is fully consistent with PAM conservation and prior reports[38]" (p. 3)

**Internal evidence.** Not applicable beyond A-01.

**Literature.** [38] is on monolayer MoS2, not graphene. Its abstract states the cross-circular selection rule for the in-plane E′ mode and reports an apparent breakdown at exciton resonance [C-006]. So it supports the general rule for doubly degenerate in-plane modes in a related hexagonal 2D crystal, not a prior 1LG result. Ref. [31] [C-004] would be the more direct theoretical support.

**Alternatives.** Not applicable.

**Standard practice.** Cite a source on the same material where one exists.

**Strongest reading.** The 1LG behaviour agrees with the selection rule and with helicity-resolved Raman of a related 2D crystal.

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-006
- **Would settle it:** A citation to a helicity-resolved Raman measurement of the graphene G mode.

### A-03: assignment of the ~31 and ~1580 cm⁻¹ peaks

**Check.** Fig. 2c shows Stokes and anti-Stokes peaks near ±31 cm⁻¹ and a peak near 1580 cm⁻¹ in both stacks. Ref. [24] reports a single C mode near 30 cm⁻¹ in t(1+2)LG, close to 32 cm⁻¹ in Bernal 2LG, and C modes in t(2+2)LG [C-001]; the assignment of the highest-frequency 2LG shear mode C2,1 is standard. The first-principles dispersion (Fig. S2) is not supplied but is not needed.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-04: D3 for t(n+n)LG, C3 for t(m+n)LG

**Check.** Ref. [37], read in full, states the same classification and that C modes belong to E [C-005]. The classification assumes commensurate structures with the stated rotation centre; this is the standard idealization.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-05: C2,1 localized in the 2LG constituent

**Check.** Fig. 1b shows linear-chain displacements; 1LG alone has no shear mode, and the twisted interface force constant is about five times weaker than the Bernal one [C-001], so the C2,1 mode lives mainly in the 2LG block, with a small 1LG amplitude visible in Fig. 1b. Standard and consistent.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-06: twist angles and twist senses of the samples

**Claim (verbatim).** "we prepared t(2+1)LG-CW samples with θ = 11.0°, 12.0°, and 13.2°" (p. 8), with CW defined as "a clockwise twist of the bottom 1LG relative to the top 2LG" (p. 5)

**Internal evidence.** The main text gives twist angles to 0.1° (8.0°, 11.0°, 12.0°, 12.5°, 13.2°) and labels each sample CW or CCW, t(2+1) or t(1+2), but says nothing about how angles, senses and layer numbers were determined, with what uncertainty, or how uniform they are over the probed spots. All sample and device preparation is deferred to the Supplementary Materials, which were not supplied.

**Literature.** Twist angles in twisted multilayer graphene are commonly obtained from the R/R′ modes or the resonance energy [C-001, C-002]; whether that was done here is not stated.

**Alternatives.** A twist-sense label taken from the fabrication sequence can be wrong if a flake was flipped; a twist angle from stacking intent can relax. Fig. 5b1 shows that a ~1° change shifts the DoCP profile by ~0.1 eV, so a few tenths of a degree between nominally equal samples would change the DoCP at fixed Eex substantially (relevant to D-04).

**Standard practice.** P-30, P-31: state the method and uncertainty for θ and stacking in the measured region. Not shown in the main text.

**Strongest reading.** Cannot be judged from the material supplied.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 5, 8, 9 (Methods deferred to the Supplementary Materials)
- **Would settle it:** The Methods: how θ and twist sense were set and then measured for each sample, with uncertainty and spatial variation.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: A-04 (C-02), A-06 (B-04, B-08, D-06, D-07)
- Registry changes made in this phase: none
