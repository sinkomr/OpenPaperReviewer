# Group D: Tunnelling spectroscopy and gap map

Re-read: p. 4, Figs. 3(b,c) and 4 (pages 12–13). Reviewer calculation: thermally broadened Dynes conductance, dI/dV(V) ∝ ∫ N_Dynes(E; Δ, Γ) [−∂f(E−eV)/∂E] dE, normalized at 2.5 mV, evaluated for Δ = 0.33 meV at several Γ and T (script in the reviewer's scratch area, standard library and numpy only). Weak-coupling BCS Δ(T)/Δ0 solved from the gap equation.

### D-01: Very similar, well-defined gaps on both terminations (headline)

**Claim (verbatim).** "As shown in Figs. 3(b) and 3(c), the spectra acquired on the two surfaces reveal very similar, well-defined superconducting gaps." (p. 4; Abstract: "nearly identical superconducting gaps on both terminations")

**Internal evidence.** Figs. 3(b) and 3(c) show spectra with the same depth (zero-bias conductance ≈0.80), the same coherence-peak height (≈1.03) and the same width, measured at the same set point (−3 mV, 100 pA, Vmod 0.06 mV). The two panels have visibly different scatter in the data points (P-6), as independent measurements should. The similarity is visible in the raw normalized data and does not depend on the fit. The terminations are assigned soundly (B-03, B-04).

**Literature.** Not needed for the observation.

**Alternatives.** (i) Spectra dominated by a tip that is itself superconducting or contaminated: would make spectra identical everywhere; the tip was checked on Au(111) (Methods), but whether the same tip was used for both terminations and checked afterwards is not said (P-18). (ii) Thermal and broadening limits: at 2.0 K with only ≈20% gap depth, modest differences in Δ could be hidden (see D-02). Neither undermines "very similar spectra".

**Standard practice.** Several spectra per termination, more than one tip, set-point dependence (P-13, P-18). The number of spectra averaged and of locations is not stated; this weakens how representative the curves are but is not needed for the claim that the shown spectra are alike.

**Strongest reading.** As written, for the spectra shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(b), 3(c)

### D-02: Δ = 0.334 ± 0.012 and 0.331 ± 0.014 meV; no resolvable difference (headline)

**Claim (verbatim).** "We fit the spectra using the Dynes formula [21], which yields Δ = 0.334 ± 0.012 meV on the SnS termination and Δ = 0.331 ± 0.014 meV on the NbS2 termination. The fit results indicate no resolvable difference…" (p. 4)

**Internal evidence.** The fitted curves follow the data in Figs. 3(b,c). The paper does not give the other fit parameters (broadening Γ, the temperature used, any fixed parameters), the fitting range, or what the ± represents (P-20, P-21). Reviewer calculation: for Δ = 0.33 meV at T = 2.0 K, the zero-bias conductance would be ≈0.51 for Γ ≈ 0, ≈0.65 for Γ = 0.1 meV and ≈0.78 for Γ = 0.25 meV; matching the observed ≈0.80 with a coherence peak ≈1.03 needs Γ ≈ 0.25 meV (Γ/Δ ≈ 0.8) at 2.0 K, or an effective temperature of ≈2.5–3 K with Γ ≈ 0.1–0.2 meV. In this regime Δ, Γ and T are strongly correlated in a fit; the absolute Δ depends on which were fixed. The *equality* of the two gaps does not depend on this, because the two raw spectra are alike.

**Literature.** Dynes broadening is the standard phenomenological model [21] [C-011] (not opened in this run; nothing here turns on it).

**Alternatives.** A different effective temperature or broadening would shift both values together.

**Standard practice.** Report all fit parameters with uncertainties and which were fixed, and the junction temperature (P-20, P-21, P-30).

**Strongest reading.** The two terminations give the same fitted Δ within ≈0.02 meV; the absolute value ≈0.33 meV is conditional on unreported Γ and temperature choices.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(b,c), p. 4
- **Would settle it:** the full set of fit parameters (Δ, Γ, T, fixed or free) with their covariance for both spectra.

### D-03: Consistent with a weak-coupling BCS estimate

**Claim (verbatim).** "…for Tc = 2.7 K, the zero-temperature gap Δ0 = 1.76kBTc = 0.41 meV … and the BCS temperature dependence yields Δ(T = 0.75Tc) = 0.32 meV at 2.0 K." (p. 4)

**Internal evidence.** Recomputed: 1.76 × 0.08617 meV/K × 2.7 K = 0.410 meV; the weak-coupling gap equation gives Δ/Δ0 = 0.776 at t = 0.75, so 0.318 meV. The arithmetic is right. The comparison uses the onset Tc. With the midpoint (≈2.45 K, read from Fig. 3(a)) it gives t ≈ 0.82 and Δ ≈ 0.25 meV; with the zero-resistance Tc (2.25 K), t ≈ 0.89 and Δ ≈ 0.19 meV. The STM temperature is the nominal 2.0 K; the junction temperature is not independently known, and the spectral broadening (D-02) leaves room for it to be higher (P-30).

**Alternatives.** A strong-coupling ratio, or a different Tc at the surface, would give the same agreement for other choices.

**Standard practice.** State which Tc defines t and the uncertainty this introduces.

**Strongest reading.** With the onset Tc and the nominal 2.0 K, the measured Δ matches BCS; with other reasonable Tc criteria the expected gap is 25–40% smaller, so the check is not discriminating.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4, Fig. 3(a)
- **Would settle it:** Δ(T) measured at lower temperature, or a gap value at T ≪ Tc.

### D-04: Moderate nanoscale gap variations, no pattern following corrugation or defects

**Claim (verbatim).** "…which reveals moderate nanoscale variations of the superconducting gap around 0.33 meV. Although the fitted gap varies across the field of view, its spatial distribution does not show any pattern following the atomic corrugation or defects present in the topographic image Fig. 4(a)." (p. 4)

**Internal evidence.** Fig. 4(b) looks like pixel-to-pixel speckle over a 0.28–0.36 meV colour range; Fig. 4(c) has ≈3,300 counts (≈58 × 58 pixels, ≈0.07 nm per pixel), centred at ≈0.32 meV with a standard deviation of ≈0.02 meV read from the bars. That spread is comparable to the single-spectrum fit uncertainty quoted in D-02 (±0.012–0.014 meV, for spectra presumably less noisy than single map pixels). No per-pixel uncertainty, no noise analysis, no spatial autocorrelation and no cross-correlation with Fig. 4(a) are given (P-14). Hence the "variations" are not shown to exceed fit noise, and the absence of a pattern is a visual judgement.

**Alternatives.** The variation is fitting noise (most likely given its pixel-scale character); or real variation with correlation length below one pixel, which would be unusual.

**Standard practice.** A gap map normally reports per-pixel fit errors, the noise floor (e.g. from repeated spectra at one point), and the autocorrelation or FFT of the map and its cross-correlation with topography.

**Strongest reading.** In the map, the fitted gap scatters by ≈±0.02 meV around 0.32 meV with no visually evident correlation with topography; whether any of the scatter is physical is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 4(a–c), p. 4
- **Would settle it:** per-pixel fit uncertainties and the autocorrelation of the gap map compared with that of a noise-only map.

### D-05: No visible gap modulation corresponding to the misfit lattice (headline)

**Claim (verbatim).** "the spatial variation of the gap shows no visible modulation that corresponds to the misfit lattice." (Abstract; Results p. 4: "Within the spatial range and experimental resolution of the present measurements, we therefore find no clear evidence for a lattice-modulated superconducting gap on the SnS termination.")

**Internal evidence.** As a statement of what is visible in Fig. 4(b), it holds. Its information content is limited, which the body acknowledges but the abstract does not: (i) one 4 × 4 nm² map on one termination (SnS) only; the abstract does not say so. (ii) The misfit periods are long compared with the map: from the bulk parameters [C-001], the beat between the SnS (a/2 = 0.284 nm) and NbS2 (0.332 nm) rows is ≈2.0 nm, and the near-commensurate supercell 7 a(SnS) ≈ 12 a(NbS2) ≈ 4.0 nm, so the map spans one to two periods, too few for a Fourier test. (iii) The sensitivity (smallest detectable modulation amplitude) is not stated; with per-pixel scatter ≈0.02 meV (D-04), a modulation of a few percent of Δ could be hidden; averaging along the misfit direction could lower this but was not done. (iv) No Fourier transform of the gap map is shown. (v) On the paper's own account (B-08), the surface SnS is commensurate with NbS2, which would remove the misfit modulation at this surface and make the test moot; under the bulk-registry reading, the test is valid but weak.

**Literature.** C-001 for lattice parameters.

**Alternatives.** A real modulation below the noise floor or on a scale longer than the map.

**Standard practice.** Larger maps covering several misfit periods, an FFT of the gap map with the misfit wavevector marked, and a stated detection limit (P-7, P-14).

**Strongest reading.** In one 4 × 4 nm² map on the SnS termination at 2 K, no gap modulation is visible above a per-pixel scatter of ≈0.02 meV; the measurement does not test modulations below that level or with periods comparable to the map size.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, p. 4, Abstract; C-001
- **Would settle it:** a gap map spanning several misfit periods (≥15–20 nm) with its Fourier transform and an amplitude detection limit at the misfit wavevector.

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02 (E-01), D-05 (F-01)
- Registry changes made in this phase: none
