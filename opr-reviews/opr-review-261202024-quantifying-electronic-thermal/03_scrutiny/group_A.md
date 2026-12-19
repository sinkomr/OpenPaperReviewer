# Group A: Samples and steady-state optical characterization

Re-read: Sec. II A-C, III A; Fig. 2 (rendered at 250 dpi); Table I; SM Fig. S1.

### A-01: Two films with distinct standing-wave patterns

**Check.** Fig. 2(a) shows R/T fringes for the 233 nm film, and SM Figs. S5-S6 show different fringe positions for the 355 nm film (ΔR/R peaks near 670 and 840 nm vs 620 and 830 nm). How the thickness was measured is not stated (P-44), and neither are substrate temperature or pressure (P-43). These are reporting gaps; the claim as written stands.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-02: Ellipsometric dielectric function validated by R/T

**Check.** In Fig. 2(a) the TMM curves follow the measured R, T and A of the 233 nm film over 500-1000 nm. Fig. S1 shows the ellipsometry fit. No figure of merit, layer model or parameter uncertainties are given (P-24), and the 355 nm film's linear R/T is not shown. The cross-check shown does support the claim.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-03: Eg = 1.72 eV and Eu = 0.05 eV, typical values

**Check.** Table I gives Eg = 1.7185 eV and Eu = 0.05 eV with no uncertainties (P-3). Eu is quoted to one significant figure, which suggests it may have been fixed (Q-7). Both lie within the range that Ferlauto et al. [C-006, abstract] describe for PECVD a-Si:H-based alloys (gaps of ~1.30-1.95 eV). The agreement with typical values holds; the missing uncertainties are a reporting gap.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-04: Mobility edge 0.04 eV above Eg

**Claim (verbatim).** "We find that the mobility edge is located 0.04 eV above Eg (Fig. 1(b))." (Sec. III A, p. 4)

**Internal evidence.** The number is Et − Eg = 1.7624 − 1.7185 = 0.0439 eV from Table I. In the Cody-Lorentz model Et is a fit parameter: the energy at which ε2 switches from the Cody-Lorentz form to the exponential Urbach form (Eq. 1d). The paper defines it as "the mobility edge between extended and localized states" (Sec. II B), but gives no argument or independent measurement for that identification. Nothing in the eTTM uses Et numerically. The mobility model (SM II C) depends on Te, not on Et.

**Literature.** The CL model [C-006, abstract] describes three optical regions (Urbach tail, near-gap parabolic bands, Lorentz oscillator). The abstract does not identify the transition energy with a transport mobility edge. Whether the full text does could not be checked.

**Alternatives.** Et may simply mark where the optical absorption crosses over between functional forms. That is set by the data's dynamic range and the model's continuity constraint, not by a change in carrier mobility. Nothing in the paper rules this out.

**Standard practice.** A mobility edge is normally placed using transport (e.g. drift mobility vs temperature, or photoconductivity spectra), not an optical-function fit parameter alone (P-22, P-25).

**Strongest reading.** The CL fit gives a transition energy Et lying 0.044 eV above the Cody gap. The paper uses it as a nominal mobility edge in its schematic.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; Sec. II B; Eq. (1d); C-006
- **Would settle it:** an independent transport or photoconductivity measurement on the same films locating the mobility edge, or a citation that justifies equating the CL Et with it.

### A-05: Generation profile = absorption decay convolved with standing wave

**Check.** Fig. 2(d) shows Qabs decaying from ~6.2e-3 to ~0.4e-3 nm⁻¹ across the film, with maxima at ~0, 50, 110, 175 and 235 nm. A spacing of ~60 nm agrees with λ/(2n) = 520/(2×4.2) ≈ 62 nm for ε1 ≈ 17.5 at 520 nm, read from Fig. 2(b). This is the standard TMM behaviour.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03 (dielectric function used in all modelling)
- Registry changes made in this phase: none
