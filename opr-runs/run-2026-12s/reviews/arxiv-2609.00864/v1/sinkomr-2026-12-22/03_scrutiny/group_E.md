# Phase 3: Group E, spin-wave tuning, mechanisms and significance

### E-01: Buffered samples equal group velocity

**Check.** The inference rests on Table 3, which has no stated method (E-02). Similar values of two numbers would in any case not identify a mechanism.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-02
- **Basis:** paper: Table 3
- **Would settle it:** Measured DE ω(k) for all three films with a model fit.
- **Summary:** Rests on undocumented group velocities.

### E-02: 34% group-velocity increase

**Claim (verbatim).** "increasing spin-wave group velocity by ~34%" (Abstract; Table 3; Conclusion)

**Internal evidence.** Table 3 gives 1534±126, 2055±120 and 2073±135 m/s. No ω(k) plot for any magnon, no formula, no field and no q are given; Figs. 5 and 6 are at q≈0 and Fig. 4 is one q. Estimate with the DE surface-mode relation ω² = γ²[H'(H'+4πM) + (2πM)²(1−e^(−2qd))], H' = H + 2Aq²/M, vg = dω/dq, q = 13.1 µm⁻¹, d = 47 nm, M = Meff, A from Table 2, H = 500-3000 Oe: S1 1477-993, S2 1397-927, S3 1512-1019 m/s. At equal field S2/S1 = 0.93-0.95 and S3/S1 = 1.02-1.03, against 1.34 and 1.35. Even at H = 0 the estimate is at most 1660, 1580 and 1690 m/s, below the S2 and S3 entries.

**Literature.** Popadiuk et al. [C-001] obtain Co2FeGe spin-wave dispersion from BLS ω(k) at a stated field fitted with Kalinikos-Slavin theory, and note that DE-PSSW hybridization flattens branches and changes group velocity.

**Alternatives.** Different fields between samples (vg falls by about a third from 500 to 3000 Oe), smaller wavevectors, hybridization with PSSW modes, or fit scatter on a sparse ω(k) could produce the tabulated differences. Nothing in the paper excludes any of them. The paper calls the values 'estimated' but does not say how.

**Standard practice.** A group velocity needs measured dispersion or a stated model and conditions (P-2, P-15).

**Strongest reading.** Nothing about a buffer-induced change in vg is shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Table 3; Sec. 2.2; Table 2; C-001
- **Would settle it:** Measure DE frequency against q at one field for S1-S3, fit it, and state how vg and its error follow.
- **Summary:** No DE dispersion data, field, wavevector or formula is given, and the paper's own parameters predict differences of only a few percent.

### E-03: Different interfacial mechanisms

**Claim (verbatim).** "these properties are governed by distinct interfacial mechanisms." (Conclusion (paraphrased in Abstract))

**Internal evidence.** The argument is that Cr and W give different SAW shifts but equal vg. vg is not established (E-02). Static and resonance parameters in Table 2 show no resolved buffer effect beyond marginal Ms differences.

**Literature.** No outside source is needed.

**Alternatives.** The acoustic shift follows from the elastic layer stack and needs no interfacial effect; magnetic differences could be thickness, roughness or field conditions.

**Standard practice.** Mechanisms need a measurement that discriminates them (P-7); the paper says spin-orbit effects cannot be isolated.

**Strongest reading.** The acoustic response depends on the buffer through the elastic stack; no magnetic mechanism is identified.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-02
- **Basis:** paper: Sec. 3.4; Table 2; Table 3
- **Would settle it:** Establish the magnetic change, then vary or measure interfacial anisotropy, pinning or damping.
- **Summary:** The magnetic change it explains is not established, and no magnetic interfacial mechanism is tested.

### E-04: PSSW differences and boundary conditions

**Check.** The fits use one Eq. (3) with fitted Aex and no pinning term, so the PSSW differences are absorbed by Aex (and Meff), which have no uncertainty, and depend on thickness. Popadiuk et al. [C-001] compare free and pinned Kalinikos-Slavin cases, which is the test that would be needed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; Eq. (3); C-001
- **Would settle it:** Fit free and pinned cases with measured thicknesses.
- **Summary:** Thickness or Aex differences explain PSSW shifts; pinning is not analysed.

### E-05: Independent tuning

**Claim (verbatim).** "These results establish that the elastic and magnetic properties of Heusler-based heterostructures can be tailored largely independent of one another." (Conclusion; title; Abstract)

**Internal evidence.** Three films give three fixed combinations. W changes the Rayleigh frequency by about 10-13% while Meff, γ and Ms change by at most about 4% (Table 2). No film changes a magnetic property while holding SAW frequencies, except through Table 3, which is not established (E-02). The discussion says 'partially independent', the conclusion 'largely independent', the title 'Independent Tuning'. The paper states no magnon-phonon coupling is measured.

**Literature.** No outside source is needed.

**Alternatives.** Acoustic shifts from a buried dense layer with unchanged magnetic film are expected for any heavy underlayer.

**Standard practice.** Independence needs both responses varied separately (P-9, P-10).

**Strongest reading.** A W underlayer shifts SAW frequencies without a resolved change in the uniform-mode parameters of the film.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 2; Fig. 8; Table 3
- **Would settle it:** Show a choice that changes a magnetic dispersion property while leaving SAW frequencies fixed, or vice versa, with both measured.
- **Summary:** Only one side is shown: W shifts SAW frequencies while resonance parameters barely change; no independent magnetic tuning is demonstrated.

### E-06: Coupling not claimed

**Check.** An accurate statement of scope.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 3.4
- **Summary:** Accurate statement of what was not measured.

### E-07: Data availability

**Check.** The article does not include the diffraction patterns (A-02), XRR curves (A-04), any magnon ω(k) behind Table 3 (E-02), or numerical spectra.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 7; Sec. 3.1; Table 3
- **Would settle it:** Deposit raw spectra, XRD/XRR and dispersion tables in a repository.
- **Summary:** Several data used in the analysis are absent from the article.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
