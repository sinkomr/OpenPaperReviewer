# Group D: Normal-state transport estimates

### D-01: Carrier density taken from [34]

**Check.** [34], read as a preprint, fits two carrier types in a bulk crystal [C-007]. The quoted number equals the average of the two, which is not a carrier density of either band or their sum.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007
- **Would settle it:** Say that the value is the mean of the electron and hole densities, or use a measured density.
- **Summary:** The opened preprint of [34] gives two-band densities 9.27e21 (electrons) and 8.47e21 (holes); 8.87e21 is their mean.

### D-02: Effective mass taken from [35]

**Check.** [35], read as a preprint, reports a spread of quasiparticle masses up to five times m_e [C-008]. τ and Δτ/ħ scale with this choice; the dirty-limit conclusion does not change.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-008
- **Would settle it:** State the range of band masses and carry it into τ.
- **Summary:** 2.4 m_e is one of several orbit masses (about 2.0, 2.4, 2.8 and up to 5 m_e).

### D-03: Mean free path

**Claim (verbatim).** "The carrier mean free path is resolved to be ≈ 19 nm and ≈ 36 nm" (Sec. II.A, p. 3)

**Internal evidence.** l = (h/e²)/(k_F R_s) with k_F = √(2π n d) reproduces 19 nm only with d = 10 nm: k_F = 2.4e10 m⁻¹. A 10 nm film with n = 8.87e27 m⁻³ is three-dimensional for transport: k_F = (3π²n)^(1/3) = 6.4e9 m⁻¹. Then l = ħk_F/(n e² R_s d) = 5.2 nm for R_s = 57 Ω and 10 nm for 29 Ω. The paper's τ (1.7e-14 s) with v_F = ħk_F/m* = 3.1e5 m/s gives the same 5 nm.

**Literature.** Standard Drude relations; no source needed.

**Alternatives.** None.

**Standard practice.** Consistent dimensionality (P-9).

**Strongest reading.** l is about 5 and 10 nm, shorter than quoted, which strengthens the dirty-limit statement.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II.A formula and τ values
- **Would settle it:** Use the three-dimensional Drude relation, or justify a two-dimensional one.
- **Summary:** A single-band 2D formula is applied to a 10 nm metal; the paper's own n, τ and m* give about 5 and 10 nm.

### D-04: Scattering times

**Check.** τ = m*/(n e² R_s d) gives 1.7e-14 s and 3.3e-14 s. They inherit the choices of D-01 and D-02 and carry no uncertainty.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II.A
- **Summary:** The values follow from n, m* and sheet resistance with a 10 nm thickness.

### D-05: Dirty regime

**Check.** 42 µeV × 1.7e-14 s / ħ = 1.1e-3; 83 µeV × 3e-14 s / ħ = 3.8e-3. Higher Tc (C-02) changes these by under a factor of 1.5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II.A
- **Summary:** Δτ/ħ is 0.001 and 0.004, far below 1 for any plausible m*.

### D-06: Dirtiness points to spin-orbit scattering

**Claim (verbatim).** "pointing to spin-orbit scattering effects" (Sec. II.A, p. 3)

**Internal evidence.** Only the momentum relaxation time is estimated.

**Literature.** [61] obtains τ_so from a fit of Hc2 data, separately from τ_tr [C-006].

**Alternatives.** Potential scattering with weak spin-orbit part.

**Standard practice.** A fitted τ_so (P-13).

**Strongest reading.** The films are dirty; spin-orbit scattering may act.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II.A
- **Would settle it:** Extract τ_so from a fit to Hc2(T) or Hc2(θ).
- **Summary:** Short momentum-scattering time does not by itself show spin-flip spin-orbit scattering.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
