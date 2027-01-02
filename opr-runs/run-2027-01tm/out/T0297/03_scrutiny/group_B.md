# Phase 3: Group B, Electrical resistivity

### B-01: Metallic behaviour

**Check.** Fig. 2 shows dρ/dT > 0 except for the CoGe upturn below about 25 K, which the paper states.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a, b
- **Summary:** ρ rises with temperature over most of 2-300 K in both.

### B-02: RhGe RRR

**Check.** Fig. 2a gives ρ(300 K) ≈ 157 µΩ cm; n and μ at 2 K give ρ = 1/(neμ) = 5.9 µΩ cm; ratio 27.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a, 3e, 3f
- **Summary:** 157/5.9 µΩ cm gives about 27, consistent with the Hall-derived n and μ.

### B-03: CoGe RRR

**Claim (verbatim).** "RRR is about 27 and 2 for RhGe and CoGe, respectively" (Results, p. 6; Table 1)

**Internal evidence.** ρ(300 K) ≈ 137 µΩ cm and ρ(2 K) ≈ 49 µΩ cm (±2) give 2.8. Independently, 1/(neμ) with n = 3.5×10²⁰ cm⁻³, μ = 359 gives 49.7 µΩ cm, and n = 9.6×10²⁰, μ = 47 at 300 K gives 138 µΩ cm.

**Literature.** Nothing needed.

**Alternatives.** A different crystal or a different temperature definition for RRR; neither is stated.

**Standard practice.** Define RRR (P-2).

**Strongest reading.** CoGe RRR is about 3.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b, 3e, 3f
- **Would settle it:** The ρ(T) values used.
- **Summary:** Fig. 2b gives 137/49 ≈ 2.8 for CoGe, not 2.

### B-04: CoGe room-temperature resistivity

**Check.** Read from Fig. 2b at 300 K: 137 ± 2 µΩ cm; 1/(neμ) from Fig. 3e, f: 138 µΩ cm. CoGe is still below RhGe (157).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b, 3e, 3f
- **Summary:** Fig. 2b and the Hall-derived values both give about 137 µΩ cm.

### B-05: Fermi-liquid scaling

**Claim (verbatim).** "Transport measurements reveal metallic behavior with characteristic Fermi-liquid scaling at low temperatures" (Abstract, p. 2)

**Internal evidence.** RhGe: n = 2.05(2) for 20-70 K; CoGe: 2.06(4) for 40-70 K. Nothing below 20 K is tested for RhGe, where the curve is too flat on this scale to judge. CoGe rises on cooling below 25 K, and its plotted fit line departs from the data there.

**Literature.** The cited polycrystal work fits ρ0 + AT³ for 4.5-30 K in RhGe and attributes it to interband s-d scattering [C-001].

**Alternatives.** Between about Θ_D/18 and Θ_D/5 (here 20-70 K with Θ_D ≈ 360-400 K) electron-phonon scattering has an apparent exponent that falls from high values towards 1 and passes through 2; interband scattering adds further forms. No fit window variation, A/γ² discussion or low-temperature (< 10 K) fit excludes this. The A coefficients implied by Fig. 2 (about 4×10⁻³ and 3×10⁻³ µΩ cm K⁻²) are not discussed.

**Standard practice.** A T² law extending to the lowest temperatures, shown as ρ against T², with window dependence (P-5, P-9).

**Strongest reading.** Over 20-70 K (RhGe) and 40-70 K (CoGe) ρ(T) is well described by ρ0 + AT^n with n ≈ 2.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; paper: p. 6-7; C-001
- **Would settle it:** ρ against T² from 2 to 20 K, and n as a function of fit window.
- **Summary:** A T² power law fits an intermediate window; that does not identify electron-electron scattering, and CoGe has an upturn below 25 K.

### B-06: Fitted exponents

**Check.** The fit line in Fig. 2a tracks the data to 70 K. The quoted ±0.02 is a fit error and does not include the window choice (see B-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Summary:** The fit follows the data over the stated window; window dependence is not shown.

### B-07: No superconductivity above 1.8 K

**Claim (verbatim).** "superconductivity is absent in present RhGe crystals when temperature above 1.8 K, consistent with our previous results [37]" (Results, p. 7)

**Internal evidence.** ρ stays finite to the lowest point; χ at 1 mT is flat with scatter about ±3×10⁻⁴ emu mol⁻¹ Oe⁻¹. Full shielding would be −V_m/4π = −17.3/12.57 = −1.4 emu mol⁻¹ Oe⁻¹ (demagnetisation neglected), so a shielding fraction of 0.1 % would be visible.

**Literature.** The authors' earlier RhGe crystals also showed no transition down to 2 K [C-002].

**Alternatives.** A transition below the lowest temperature measured; the plotted data begin near 2 K, not 1.8 K.

**Standard practice.** Two independent probes are used (P-6).

**Strongest reading.** No bulk superconductivity down to about 2 K in the crystals measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a, 2c; C-002
- **Summary:** No resistive drop, and a 1 mT susceptibility far below what even 0.1 % shielding would give.

### B-08: Why no superconductivity

**Claim (verbatim).** "the absence of superconductivity in our samples may be attributed to these subtle differences in composition and/or residual strain" (Results, p. 7)

**Internal evidence.** Only the EDX ratio (A-09). No strain measurement and no composition series.

**Literature.** Composition sensitivity is reported [C-001]. The earlier RhGe crystals, with EDX Rh:Ge of 1:1, also showed no superconductivity, and that work says the absence 'may be intrinsic and not due to Ge content variations' [C-002, preprint version]. The present paper does not mention this.

**Alternatives.** Impurity or secondary phase in the polycrystal; defects; intrinsic absence.

**Standard practice.** A composition or annealing series (P-5).

**Strongest reading.** The crystals differ in EDX composition from the superconducting polycrystals and are not superconducting.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-002
- **Would settle it:** Crystals of controlled composition near RhGe0.99, measured below 2 K.
- **Summary:** No test is made, and the authors' earlier work with 1:1 crystals concluded the absence was not due to Ge content.

### B-09: WL and Kondo excluded

**Claim (verbatim).** "WL and Kondo effect will lead to a negative MR when applying a magnetic field and are safely excluded here due to being inconsistent with the positive MR of CoGe" (Results, p. 7)

**Internal evidence.** Fig. 3b: MR at 9 T is about 0.7 % at 2 K, 2.7 % at 20 K, 2.1 % at 40 K. Fig. 3f inset: μ is 359 at 2 K and 373 at 20 K. An orbital MR scaling as (μB)² would give about 2.7×(359/373)² ≈ 2.5 % at 2 K. The shortfall of nearly 2 % appears exactly in the upturn region and is what a negative spin-scattering or interference term added to the orbital term would produce. The sample also has a Curie tail and excess Co (Fig. 2d, p. 5).

**Literature.** In CoSi crystals, low-RRR samples show an upturn below 50 K with small negative MR, which the authors take to suggest magnetic defects [C-004]. That is a different compound.

**Alternatives.** Kondo scattering from Co-derived moments; a change of carrier balance. Weak localisation is unlikely for a different reason than the one given: with k_F l near 110 it is too small for the 3-4 % change (B-10). The unsupported part is the Kondo exclusion.

**Standard practice.** Subtract the orbital MR, measure MR at several temperatures inside the upturn and with field direction varied (P-5).

**Strongest reading.** The net MR of CoGe is positive.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, 3b, 3f; C-004
- **Would settle it:** MR at 2, 5, 10 and 20 K with a Kohler analysis, and ρ(T) upturn measured in 9 T.
- **Summary:** A positive total MR does not exclude a negative contribution, and the MR at 2 K is well below that at 20 K although the mobility is nearly the same.

### B-10: Electron-electron interaction

**Claim (verbatim).** "the upturn part in conductivity curve follows a T1/2 dependence, suggest the existence of EEI in the presence of disorder" (Results, p. 7)

**Internal evidence.** The inset shows σ rising from about 20.4 to 21.0 mΩ⁻¹ cm⁻¹ between √T = 1.4 and 4-5, with a fit slope near 0.28 mΩ⁻¹ cm⁻¹ K^-1/2, or about 280 S cm⁻¹ K^-1/2 (±30 %). The data bend away from the line above √T ≈ 4.

**Size.** 3D correction [C-006]: Δσ = (e²/4π²ħ)(1.3/√2)(4/3 − 3F/2)√(k_B T/ħD). From n = 3.5×10²⁶ m⁻³, μ = 0.036 m²/Vs and a free-electron mass: k_F = 2.2×10⁹ m⁻¹, v_F = 2.5×10⁵ m/s, τ = μm/e = 2.0×10⁻¹³ s, D = v_F²τ/3 = 4.3×10⁻³ m²/s. With F = 0 (largest value) the coefficient is 0.42 S cm⁻¹ K^-1/2. Taking D instead from σ and γ (D = σ/e²N = 3.1×10⁻³ m²/s) gives 0.49. The observed slope is about 600 times larger; reaching it would need D smaller by about 10⁵. Also k_F l ≈ 110, so quantum corrections should be of order 10⁻⁴ of σ, against an observed change of about 3-4 %.

**Literature.** Formula as above; effective mass and multiple pockets change D by factors of a few, not of hundreds.

**Alternatives.** Kondo scattering; freeze-out of a carrier pocket; a temperature-dependent mobility from another impurity mechanism. A √T form over a factor of about 3 in √T does not discriminate.

**Standard practice.** Compare the fitted coefficient with theory (P-14).

**Strongest reading.** σ of CoGe falls on cooling below about 25 K, roughly linearly in √T over part of the range.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b inset, 3e, 3f; C-006
- **Would settle it:** Fit ln T and Kondo forms against √T, and quote the coefficient against the EEI value.
- **Summary:** The fitted √T slope is several hundred times the three-dimensional interaction correction expected for this resistivity.

### B-11: Origin of upturn in mobility

**Claim (verbatim).** "the upturn feature of ρxx(T) for CoGe at T ~ 25 K (Fig. 1(c)) originates from the non-monotonic behavior of μ not the evolution of na" (Results, p. 10)

**Internal evidence.** μ = 1/(n_a e ρ). With n_a flat below 40 K, the μ maximum is the ρ minimum by construction.

**Literature.** Nothing needed.

**Alternatives.** A two-band redistribution could keep R_H nearly constant while ρ changes.

**Standard practice.** An independent mobility estimate would be needed (P-5). The figure cited should be 2(b).

**Strongest reading.** In a one-band description the upturn is not accompanied by a change in Hall coefficient.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 10, Fig. 3e, f
- **Would settle it:** Two-band fit of σ_xy and σ_xx.
- **Summary:** μ is computed from ρ and a nearly constant n, so its maximum restates the resistivity minimum and explains nothing.

### B-12: RhGe high-temperature resistivity

**Check.** Fig. 2a is close to linear from 300 K to about 80 K, with slight curvature; ρ(300 K) ≈ 157 µΩ cm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** Near-linear ρ(T) in this range is the usual phonon behaviour.

## Group B summary

- Verdicts: 5 Supported, 1 Partially Supported, 3 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
