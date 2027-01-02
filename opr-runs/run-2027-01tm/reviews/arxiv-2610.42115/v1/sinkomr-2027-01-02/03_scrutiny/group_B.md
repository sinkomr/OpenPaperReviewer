# Phase 3: Group B, Sample and pump conditions

### B-01: Gapless reference sample

**Claim (verbatim).** "We therefore use a large, highly uniform exfoliated monolayer graphene flake, enabling high-quality TrARPES data to reveal the sharp, gapless Dirac cone." (pp. 6-7)

**Internal evidence.** The K EDC at 200 fs is one peak at 0 eV (Fig. 3g). Size and uniformity of the flake are not documented, and the resolution that limits “gapless” is not stated (P-10).

**Literature.** Not needed.

**Alternatives.** A static gap below the linewidth (roughly 0.1-0.2 eV) could hide in one peak; it would be much smaller than needed to explain a polarization-dependent effect.

**Standard practice.** Sample characterization and resolution would normally be given.

**Strongest reading.** No static gap visible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,g
- **Summary:** Single peak at K at 200 fs shows a gapless cone within the resolution.

### B-02: Pump polarization purity

**Claim (verbatim).** "The degree of circular polarization was measured to be 95% ± 2%." (Methods, p. 16)

**Internal evidence.** Value and uncertainty stated; method not described.

**Literature.** Not needed.

**Alternatives.** Residual ellipticity of 5% cannot produce the contrast between circular and linear driving.

**Standard practice.** Adequate.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 16
- **Summary:** Stated measurement with uncertainty.

### B-03: Pump field at the sample

**Claim (verbatim).** "a typical pump fluence of 9.0 mJ/cm2 was applied to MLG, which corresponds to an electric field of 1.0 ± 0.2 × 108 V/m at the sample after accounting for Fresnel reflection" (Methods, p. 16)

**Internal evidence.** Recomputed with the formula of the preprint of ref. 29, E = sqrt(2F/tau x sqrt(mu0/eps0)): F = 90 J/m2, tau = 121 fs gives 7.5e8 V/m in vacuum (linear-equivalent), or 5.3e8 V/m as a rotating circular amplitude. Reaching 1.0e8 V/m needs a field transmission of 0.13 to 0.19. The substrate, its index and the transmission used are not stated.

**Literature.** The preprint of ref. 29 used transmission 0.38 (substrate index 4.32, SiC, 490 meV) [C-001]. That factor here would give 2.0e8 to 2.8e8 V/m; a gap at 2.0e8 V/m would be about 0.59 eV in the paper’s own Dirac model, against 0.203 eV measured. A metallic or other substrate could give a much smaller factor, so the stated value may be right.

**Alternatives.** A different substrate (a metal under the flake would lower the in-plane field strongly); a pump spot or fluence definition not described.

**Standard practice.** Fluence measurement, spot size, substrate optics and the Fresnel calculation (P-11).

**Strongest reading.** The stated field may be correct, but it cannot be checked from the paper and its cited method; the measured gap itself corresponds to about 0.96e8 V/m if Floquet theory is assumed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 16; C-001
- **Would settle it:** State the substrate and its index at 4 um, the pump spot size and the transmission factor, or calibrate the field in situ (e.g. from Volkov sideband intensities).
- **Summary:** The cited procedure gives 1.0e8 V/m only with a much lower transmission than ref. 29 used, and the substrate is not named.

### B-04: Time resolution

**Claim (verbatim).** "The resulting probe pulses had a duration of 66 fs, providing sufficient temporal resolution" (Methods, p. 15)

**Internal evidence.** sqrt(121^2 + 66^2) = 138 fs cross-correlation; the sideband trace in Fig. 2k has a similar width.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** Adequate.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2k
- **Summary:** The sideband trace is confined to the overlap region, consistent with 66 fs and 121 fs pulses.

## Group B summary

- Verdicts: 3 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
