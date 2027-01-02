# Group E: quantitative model and methods

### E-01: vacuum field

**Claim (verbatim).** "Using this fluence value, the electric field strength for the p-polarized pump is E = 4.8 × 108 V/m" (p.22)

**Internal evidence.** √(2·(41 J m⁻²/135 fs)·376.7 Ω) = 4.8×10⁸ V/m: the arithmetic is right. The fluence formula F = Pt/(fπD₁D₂) calls D₁, D₂ "major and minor axes". For full axes the ellipse area is πD₁D₂/4, and F would be 4 times larger than written; for semi-axes the formula gives the mean over that ellipse. Beam sizes and power are not given. Whether F is a peak or mean value is not stated. A Gaussian pulse of FWHM τ has peak intensity 0.94 F/τ.

**Literature.** None needed.

**Alternatives.** E could differ by up to about a factor of 2.

**Standard practice.** State beam sizes, their definition and power (P-5).

**Strongest reading.** 4.8×10⁸ V/m follows from the quoted F and τ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: eqs. (1), (2), p.22
- **Would settle it:** Pump power, beam diameters and their definition.
- **Summary:** Conversion is right; the fluence behind it is ambiguously defined.

### E-02: in-plane field

**Claim (verbatim).** "This yields an in-plane electric field Ei = 1.8 × 108 V/m." (p.22)

**Internal evidence.** t_s = 2cos θ/(cos θ + n cos θ_t) with n = 4.32 gives 0.376, as stated. But graphene is a 0.34 nm sheet, far thinner than the 2.5 µm wavelength. The tangential field is continuous across it and is set by the SiC substrate and the sheet conductivity: t ≈ 2/(1 + n_SiC + Z₀σ). With n_SiC ≈ 2.55 [C-006] and neglecting Z₀σ (order 0.02), t ≈ 0.56 and E_i ≈ 2.7×10⁸ V/m, 1.5 times the paper's value.

**Literature.** The cited source concerns the dielectric function of hydrogen-intercalated graphene on SiC (abstract only read) [C-007], so 4.32 is apparently graphene's index, which is the inference made here.

**Alternatives.** The fluence ambiguity (E-01) can compensate or worsen this.

**Standard practice.** Thin-film boundary conditions for the layer stack (P-26).

**Strongest reading.** For the quoted vacuum field the in-plane field is about 2.7×10⁸ V/m.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p.22; C-006
Severity note: the measured Δ (p.7), its √F scaling (p.10) and the conclusions (pp.11–13) do not rest on this estimate, which appears only in Methods and ED Table 1; correcting it changes no stated conclusion.

- **Would settle it:** The field computed for vacuum / graphene sheet / SiC, or the material that n = 4.32 belongs to.
- **Summary:** The substrate index, not 4.32, sets the field in the graphene sheet.

### E-03: calculated gap of 240 meV

**Claim (verbatim).** "The corresponding Floquet-induced band gap is therefore estimated by ∆ = β · h̄ω = 240 meV." (pp.22–23)

**Internal evidence.** β = e v_F E_i/(ħω²) = 10⁶·1.8×10⁸/(7.44×10¹⁴·0.49) = 0.49, and Δ = βħω = eE_i v_F/ω = 240 meV: right for a peak field and massless Dirac cone. With E_i from E-02, β ≈ 0.73 and Δ ≈ 360 meV, against 241 meV measured. Given the factor-2 ambiguity of E-01, the calculation neither confirms nor excludes the measured value.

**Literature.** Gap proportional to field amplitude [C-012].

**Alternatives.** Lower real fluence; probe averaging over the pump envelope.

**Standard practice.** Propagated uncertainty on the calculated value (P-4).

**Strongest reading.** The calculated gap is of order a few hundred meV.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: eqs. (1)–(3); C-006
Severity note: the main text never cites the 240 meV estimate as agreement; Δ is measured from the EDC fits (p.7), so the gap claims stand after a correction.

- **Would settle it:** Field calibration, for example from sideband or Volkov intensities.
- **Summary:** The match with experiment rests on a field value that does not hold.

### E-04: literature parameters

**Check.** Values for refs 19, 26 and 27 in ED Table 1 (photon energy, fluence, field, angle, durations, resolution, calculated gaps) agree with the preprint versions opened, within rounding [C-002, C-003, C-004]. Probe duration and some entries were not located. The Δ column holds calculated values, as labelled.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Checked entries match the preprints.

### E-05: simulation overlay

**Claim (verbatim).** "a direct comparison between TrARPES data and the simulated spectrum (Extended Data Fig. 8) also supports that such gap is well resolvable in our experiments." (p.21)

**Internal evidence.** ED Fig. 8 is a visual comparison. The simulation's broadening, field and matrix elements are not stated; its lines are much narrower than the data, and the model has no Dirac-point gap.

**Literature.** Merboldt et al. test resolvability with a broadened photoemission simulation [C-003].

**Alternatives.** Not applicable.

**Standard practice.** Simulate with measured linewidths and resolution (P-27).

**Strongest reading.** Calculated band positions are compatible with the data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 8
- **Would settle it:** A simulation convolved to the measured widths, refitted like the data.
- **Summary:** A visual overlay with narrower lines does not test resolvability.

### E-06: scattering timescale

**Claim (verbatim).** "before electron-phonon and other scatterings dominate16 , which typically occur on a longer timescale of a few hundred fs." (p.20)

**Internal evidence.** Asserted.

**Literature.** Gierz et al. report time constants of 13 ± 4 fs and 80 ± 10 fs (then 0.86 ps) and thermalization within about 130 fs (preprint version read) [C-008].

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Some cooling channels act on longer times; carrier scattering acts within tens of fs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.20; C-008
- **Would settle it:** A corrected statement with the timescale for each process.
- **Summary:** The cited work shows much faster scattering than stated.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
