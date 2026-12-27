# Group A: Samples and linear characterization

Re-read before judging: Sec. II.A–B, Fig. 1(b), S1–S2, Figs. S1–S4.

### A-01: Heterostructure layers

**Check.** The layer sequence is given consistently in Sec. II.A, Fig. 1(a) and S1.A, with growth conditions. No TEM, XRD or SIMS confirms thicknesses or composition; for a standard RPCVD stack this is ordinary practice and no claim hinges on a few-nm difference.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-02: Density and mobility

**Check.** p from the low-field Hall slope (S3) and from the SdH period agree at 1.54×10¹¹ cm⁻² (S2.B); µ = S_H/ρxx(0) = 68.8 m²/Vs = 6.88×10⁵ cm²/Vs, consistent with "68.8×10⁴" in the main text. No uncertainties are given (P-3), and the gate voltage is not stated; neither affects later claims.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-03: Dingle ratio 48.1

**Claim (verbatim).** "The large Dingle ratio (τt /τq = 48.1, where τt and τq are the transport and quantum lifetimes, respectively)" (Sec. II.B; S2.D)

**Internal evidence.** τt = µm*/e = 68.8 × 0.065 × 9.109×10⁻³¹ / 1.602×10⁻¹⁹ = 2.54×10⁻¹¹ s ≈ 25.4 ps, agreeing with 25.5 ps. ℏ/(2τq) = 6.582×10⁻¹⁶ eV s / 1.06×10⁻¹² s = 0.62 meV, as stated. 25.5/0.53 = 48.1. But τq is only "stated" from Eq. (S5): no Dingle plot, field window, background subtraction or fit uncertainty is shown, and m* = 0.065 m0 is assumed without a source or a temperature-dependence fit (P-32, P-33). τq enters through the same m* in ωc, so the ratio inherits the assumption.

**Literature.** No outside source was opened for this value; none is needed for the arithmetic.

**Alternatives.** Density inhomogeneity reduces the apparent τq (it damps SdH oscillations), which inflates the Dingle ratio. Nothing in the paper estimates this.

**Standard practice.** A Dingle plot of ln[Δρ/(4ρ0X(T))] vs 1/B with its linear fit and range, and m* from the temperature dependence (P-30, P-32, P-33). Only the extraction formula is given.

**Strongest reading.** τt ≈ 25 ps follows from the stated mobility and assumed mass; τq ≈ 0.5 ps and a Dingle ratio of order 50 are plausible but not documented.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S2.D, Eq. (S5); Table I
- **Would settle it:** the Dingle plot with fit range and uncertainty, and m* from the temperature damping of SdH amplitudes.

### A-04: Remote charged impurities dominate (small-angle scattering)

**Claim (verbatim).** "together with the mobility-density scaling (µ ∝ p^α with α = 1.52) reveals that small-angle scattering induced by remote charged impurities constitutes the dominant transport mechanism" (Sec. II.B)

**Internal evidence.** Fig. S4 shows a power-law fit over 1.0–2.2×10¹¹ cm⁻²; the slope by eye is consistent with ≈1.5. kF = (2πp)^½ = (9.68×10¹⁵ m⁻²)^½ = 9.84×10⁷ m⁻¹, and d = (1/2kF)(τt/τq)^½ = 5.08 nm × 6.94 = 35.2 nm, as stated; this is close to the 34 nm barrier plus 2 nm cap. The main text calls this the separation to "the Si cap layer", S2.D to "the dielectric layer"; these coincide. No uncertainty on α.

**Literature.** Das Sarma and Hwang predict α = 3/2 for remote impurities when 2kF d ≫ 1 [C-003]; here 2kF d ≈ 7. The same source gives α = 3/2 for weakly screened 3D background impurities, so the exponent alone does not discriminate; the large Dingle ratio (small-angle scattering) is the second criterion, which the paper uses.

**Alternatives.** Background impurities with weak screening (excluded mainly by the Dingle ratio, itself only partly documented, A-03); interface roughness (would lower α, not seen).

**Standard practice.** Two independent indicators are given, as is usual in Ge/SiGe work (P-44 and P-46 departures: no residuals or uncertainty).

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S4, S2.C–D; C-003

### A-05: Single band occupancy

**Check.** Hall and SdH densities agree and Fig. S3 shows a single oscillation period. This is the standard test.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-06: Identical geometry for different orientations

**Check.** Equal geometry removes geometric factors from the [100]/[110] comparison, as stated. It does not address device-to-device variation, which is taken up under C-04. The number of devices is not stated (P-20, P-47).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group A summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03, A-04 (D-05)
- Registry changes made in this phase: none
