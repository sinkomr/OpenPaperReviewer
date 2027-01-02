# Scrutiny, group F: topological Hall effect

### F-01: topological Hall effect observed

**Claim (verbatim).** "remains observable at 320 K, indicating that both the AHE and THE in Fe2Ge persist above room temperature" (Sec. III, p. 9-10; Abstract)

**Internal evidence.** At 2 K the raw ρxy is non-monotonic near zero field (Fig. 2c): negative at +0.4 T although M is positive there. That anomaly needs no model. At higher T the residual depends on how ρA is built from M(H); the formula, ρxx(B), and the specimen used for M are not given, and the in-plane magnetization curves disagree with each other (B-06). At 320 K the residual also has an offset of about ±0.05 µΩ cm at high field.

**Literature.** Multiple AHE channels of opposite sign or inhomogeneity give the same shapes [C-010, C-011].

**Alternatives.** Two-component AHE; multicarrier ordinary Hall effect; a mismatch between M(H) of the SQUID specimen and of the Hall bar (demagnetizing fields up to 0.57 T, comparable to the 0.7 T peak). Estimate: at the 0.7 T extremum at 320 K, dρA/dB ≈ 0.9 µΩ cm/T (Fig. 2e) and M ≈ 0.75 µB/f.u. (Fig. 6b, 300 K). A demagnetizing-factor difference of 0.2 then shifts the field by 0.2 × 0.24 T ≈ 0.05 T, an artefact of ≈0.04 µΩ cm, about an eighth of the signal; a difference of 0.5 would give about a third. Demagnetization alone is therefore unlikely to explain all of it. None of these causes is tested.

**Standard practice.** M and ρxy on the same specimen, antisymmetrized, minor loops (P-8, P-9).

**Strongest reading.** Fe2Ge crystals show an anomalous low-field Hall component, clearest in the raw data at low temperature.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c,f, Fig. 3a,d, Fig. 6a; C-010; C-011
- **Would settle it:** Same-specimen M(H) and ρxy(B) with antisymmetrization, and tests for two AHE channels.
- **Summary:** A low-field Hall residual exists in the decomposition shown; that it is a topological Hall effect is not established.

### F-02: topological Hall magnitude

**Claim (verbatim).** "the topological Hall resistivity in Fe2Ge gradually increases with rising temperature, reaching 0.34 μΩ cm (−0.7 T) at 320 K" (Abstract)

**Internal evidence.** Fig. 2f extrema: ≈0.23 (2 K), ≈0.37 at intermediate T, ≈0.34 (320 K): it rises then levels off or falls slightly. In Fig. 3d (B//ab) it does rise steadily. The value depends on the ρA model and on M(H) (F-01); the 320 K curve has a high-field offset of about 0.05 µΩ cm, a fair lower bound on the systematic error.

**Literature.** Not needed.

**Alternatives.** As F-01.

**Standard practice.** Uncertainty from the subtraction.

**Strongest reading.** A residual of about 0.35 µΩ cm near 0.7 T at 320 K in this decomposition.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f
- **Would settle it:** Residual with uncertainty over alternative ρA models.
- **Summary:** The 0.34 µΩ cm residual matches Fig. 2f, but it is not monotonic in temperature and is model-dependent without uncertainty.

### F-03: field range of the residual

**Check.** Extrema near ∓0.7 T and return to baseline between about 3 T (320 K) and 4 T (2 K), as plotted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches Fig. 2f; at high temperature the signal vanishes nearer 3 T.

### F-04: spin reorientation from M(H)

**Claim (verbatim).** "the M(H) curves exhibit a weak kink at approximately B ≈ 0.7 T and a clear slope change near B ≈ 3.5 T, in good correspondence with the emergence and disappearance of the topological Hall signal" (Sec. III, p. 15)

**Internal evidence.** Fig. 6a B//c bends near 0.3-0.5 T and saturates near 3.6 T; Fig. 6b near 2.7 T. No derivative is shown. Saturation at the end of the Hall residual also follows if the residual is a mismatch between ρxy and an M-based model.

**Literature.** None.

**Alternatives.** Ordinary domain alignment and hard-axis rotation.

**Standard practice.** dM/dB plot.

**Strongest reading.** The residual lives in the unsaturated field range.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a,b
- **Would settle it:** dM/dB against ρT at several temperatures.
- **Summary:** The 3.5 T saturation is clear at 2 K; the low-field bend sits near 0.4 T and saturation at 300 K is near 2.7 T.

### F-05: DMI allowed on Fe–Ge–Fe paths

**Claim (verbatim).** "a finite Dzyaloshinskii-Moriya interaction (DMI) is allowed along this exchange path in the presence of spin-orbit coupling" (Sec. III, p. 16)

**Internal evidence.** The 2a–2d bond midpoint (1/6, 1/3, −1/8) is not an inversion centre, so a bond DMI vector is permitted. The paper itself states inversion symmetry is preserved (p. 5), so bond vectors cancel between inversion partners for long-wavelength textures. No magnitude is computed.

**Literature.** Positions from [C-012].

**Alternatives.** Frustrated exchange or thermal chirality would not need DMI.

**Standard practice.** Calculated D/J.

**Strongest reading.** Local staggered DMI may cause small canting.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II p. 5, Sec. III p. 16; C-012
- **Would settle it:** DFT estimate of the DMI vectors.
- **Summary:** Bond-level DMI is allowed, but the crystal is centrosymmetric so no uniform chiral DMI arises; its size is not estimated.

### F-06: neutron support

**Claim (verbatim).** "the earlier neutron diffraction study on Fe1.77Ge specimens reported a canted magnetic structure in the basal plane, further verifying that our above deductions are physically reasonable" (Sec. III, p. 16)

**Internal evidence.** The sentence is the only experimental support offered for non-collinearity.

**Literature.** [29] (doi 10.1016/0022-3697(65)90212-x) could not be opened; no abstract in OpenAlex [C-015].

**Alternatives.** —

**Standard practice.** —

**Strongest reading.** Not assessable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. III p. 16
- **Would settle it:** Read [29]; neutron data on these crystals.
- **Summary:** The 1965 source could not be read; a canting within the basal plane would in any case not be the out-of-plane canting proposed.

### F-07: frustration drives the texture

**Claim (verbatim).** "Owing to the constraint imposed by magnetic frustration, spins at different lattice sites cannot maintain a rigid synchronous rotation during their reorientation toward the field direction" (Sec. III, p. 17)

**Internal evidence.** No J values, spin model or simulation. M(H) is that of a soft easy-plane ferromagnet with Tc above 320 K.

**Literature.** Bulk β phase: ferromagnet, Tc 485 K [C-001].

**Alternatives.** Coherent rotation from the easy plane to c.

**Standard practice.** Spin-model or neutron evidence.

**Strongest reading.** A hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III p. 17; C-001
- **Would settle it:** Computed exchange constants and a spin-model simulation under field.
- **Summary:** No exchange constants, calculation or magnetic probe shows frustration; the compound is a strong ferromagnet.

### F-08: topological Hall mechanism

**Claim (verbatim).** "suggest that the THE arises from the field-induced noncoplanar spin texture with nonzero scalar spin chirality in real space" (Abstract)

**Internal evidence.** The phase diagram (Fig. 6c) is a contour plot of the residual itself, so it cannot support its origin. Fig. 6d is a schematic. Zero-field chirality is zero by the paper's account; the field-induced state rests on F-07. Size check: ordinary slope R0 ≈ 0.25 µΩ cm/9 T ≈ 0.028 µΩ cm/T (2 K, Fig. 2c; taken as typical); with unit polarization, 0.35 µΩ cm needs an emergent field of about 13 T, one flux quantum per about 330 nm² (period ~18 nm). That is possible, and observable, but not shown. The residual also appears for B in the easy plane (Fig. 3d), which the c-axis spin-reorientation picture does not explain.

**Literature.** Hall anomalies alone do not identify chiral textures [C-010, C-011].

**Alternatives.** See F-01: two-channel AHE, multicarrier effects, M/ρxy specimen mismatch.

**Standard practice.** Lorentz TEM, neutron or resonant scattering, or AC susceptibility in the field window.

**Strongest reading.** A noncoplanar state is a hypothesis compatible with the data.

**Defence.** The paper hedges ("suggest"; "likely", Sec. I and IV). The hedge narrows the wording, but none of the three kinds of evidence named discriminates this cause from others, so no form that attributes the signal to a texture is supported; "one untested candidate" is all that remains.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f, Fig. 3d, Fig. 6c,d; C-010; C-011
- **Would settle it:** Direct detection of the texture (SANS or Lorentz TEM at 0.7 T, 300 K) after excluding two-channel AHE.
- **Summary:** No measurement detects a noncoplanar texture, and ordinary sources of a Hall residual are not excluded.

### F-09: topological Hall record

**Claim (verbatim).** "exceeding those reported for most kagome topological materials above room temperature" (Sec. IV, p. 19)

**Internal evidence.** No table, figure or citation compares ρT. The headline numbers do not depend on this ranking.

**Literature.** None checked.

**Alternatives.** —

**Standard practice.** Comparison table with sources.

**Strongest reading.** None.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV
- **Would settle it:** A sourced comparison of ρT above 300 K.
- **Summary:** No topological Hall values of other materials are given anywhere in the paper.

## Group F summary

- Verdicts: 1 Supported, 4 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: F-08
- Registry changes made in this phase: none
