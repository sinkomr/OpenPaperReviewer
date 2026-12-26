# Phase 3: Group D, Fits and quasiparticle conductivities

### D-01: ρ(B) follows Eq. 1 with half saturation at 18 T

**Claim (verbatim).** "In the dense limit, the resistivity in Fig. 2C follows this form with Bσ ≈ 18 T at 2 K, so that, within the uncertainty of the fit, at 18 T it has reached about half of its predicted saturation value (fig. S5)." (p. 6)

**Internal evidence.** Fig. 2C: data and fit agree above about 7 T and differ between 4.4 and 7 T. The supplement says pinning 'clearly plays a dominant role up to high fields' and that at 20 K the curvature is largely imposed by the model; the main text calls saturation a postulate to be tested.

**Literature.** Koshelev's formula is for an infinite stack without pinning [C-002]; the formula as printed matches the source.

**Alternatives.** A field-dependent depinning correction could also give the curvature below Bσ.

**Standard practice.** Fit range, residuals and parameter correlation should be reported. (P-6, P-14)

**Strongest reading.** Eq. 1 is a consistent description above about 7 T; saturation and 1/σc ≈ 14 Ω cm are extrapolations.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: fig. S4 text, fig. S5; C-002
- **Would settle it:** Data to fields several times Bσ, or a fit including a pinning term.
- **Summary:** The curve is close to Eq. 1 above about 7 T, but no saturation is seen, Bσ sits at the edge of the range and the model omits the pinning the paper says is dominant.

### D-02: σab unchanged on cooling

**Claim (verbatim).** "As the temperature is lowered, σab remains essentially unchanged" (p. 6, Fig. 2D)

**Internal evidence.** On the log axis of Fig. 2D, σab changes by a factor of about 2.5 between 50 K and 2 K and about 5 between 70 K and 2 K. It looks flat only next to σc's factor of 18.

**Literature.** Microwave σ1 of Tl2201 has a broad peak near 30 K [C-010]; the fitted σab(T) shows none. This comparison is at different frequencies and a different sample (Tc = 78 K).

**Alternatives.** Comparing end points only (normal state about 2.2e4 just above Tc, 3.3e4 at 2 K) would look 'unchanged', but the fitted curve in between rises to about 1.6e5 and falls again. A γ that varies with temperature, or pinning, could shape it.

**Standard practice.** The extracted temperature dependence should be compared with microwave data, as Latyshev et al. did [C-001]. (P-10, P-15)

**Strongest reading.** σab changes much less than σc on cooling, but it is not constant.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2D; C-010
- **Would settle it:** A corrected sentence, and an overlay of σab(T) with microwave σ1(T) at matched Tc.
- **Summary:** Fig. 2D shows σab falling from about 1.6e5 at 70 K to 8e4 at 50 K and 3.3e4 at 2 K.

### D-03: σc falls to 0.07 (Ω cm)⁻¹

**Claim (verbatim).** "whereas σc drops to about 0.07 (Ω cm)⁻¹ at 2 K (Fig. 2D)" (p. 6, Fig. 2D)

**Internal evidence.** 1/0.07 = 14 Ω cm, twice the largest measured ρ. The fit's one-standard-deviation band does not include model error.

**Literature.** In BSCCO, σc from vortex flow agreed with independent mesa measurements [C-001]; no such check is given here.

**Alternatives.** Pinning lowers the measured ρ and distorts both parameters.

**Standard practice.** An independent σc (infrared, microwave or mesa I–V) would be the check (P-15). (P-2, P-15)

**Strongest reading.** Within Eq. 1, σc falls by more than ten times on cooling.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2D, fig. S5
- **Would settle it:** An independent measurement of the interlayer quasiparticle conductivity.
- **Summary:** The value is what the fit returns, but it is an extrapolation of a model that omits pinning, with no independent check.

### D-04: Anisotropy of dissipation reaches 4×10⁵

**Claim (verbatim).** "This unveils a strong enhancement of the conductivity anisotropy, which grows up to σab/σc ≈ 4 × 10⁵ at 2 K." (p. 6)

**Internal evidence.** Recomputed at γ = 110: 3.3e4/0.073 = 4.5e5. From Eq. 1, σab = σc (Bσ √2 π γ² s²/Φ0)². With Bσ(5 K) from fig. S5A: γ = 70 gives ×0.18 (σab ≈ 6e3, ratio ≈ 8e4); γ = 50 gives ×0.05 (σab ≈ 1.6e3, ratio ≈ 2e4); γ = 125 gives about ×1.6 (ratio ≈ 7e5). These are the reviewer's estimates.

**Literature.** The γ dependence is that of Koshelev's Bσ [C-002]. The supplement's 'about 12%' refers to Bσ, not to σab.

**Alternatives.** The paper's reply (p. 5; Fig. 2 caption) is that γ follows from direct λc measurements, 19 ± 2 µm. The 17.0 µm optical value gives γ ≈ 101, Katz's 12 µm about 71, and ref. 56 only γ > 50, so the direct values support γ ≈ 100–120. At γ ≤ 70, σab would fall below the normal-state value (about 2e4 near Tc), which would be unexpected and is a physical argument for larger γ; it is not a measurement.

**Standard practice.** The quoted anisotropy needs the γ uncertainty, which Fig. 2D limits to 100–125 (P-2). (P-2, P-9, P-12)

**Strongest reading.** The anisotropy of dissipation is large and grows on cooling within the model; its magnitude carries an unquoted γ uncertainty, reaching more than an order of magnitude if the lowest cited γ is admitted. No headline or concluding claim rests on the number.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2D, fig. S5D; C-002
- **Would settle it:** A measured γ for this device, or the result quoted over γ = 50–125.
- **Summary:** σab scales as γ⁴Bσ²σc, so γ = 70 gives about 8×10⁴ and γ = 125 about 7×10⁵; only enhancement by some factor above the normal state is robust.

## Group D summary

- Verdicts: 0 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03
- Registry changes made in this phase: none
