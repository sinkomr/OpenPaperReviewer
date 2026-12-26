# Group B: Resistivity and magnetoresistance

### B-01: Semiconductor-like resistivity

**Check.** Fig. 2(a), zero field: ρ rises from 4.55 mΩ cm (300 K) to a maximum of 8.35 mΩ cm at ≈ 37 K, a factor of 1.8, then falls to ≈ 4.4 mΩ cm at 2 K, which is metallic-like. A factor 1.8 over 260 K is not an activated divergence, and no activation energy is extracted. The paper's own text (p. 4) describes a "crossover between thermally activated carriers … and metallic transport", so the abstract's "semiconductor-like behavior" holds only for the range from ≈ 40 K to 300 K. The text puts the maximum "around 30 K" and Fig. 5(a) the σdc minimum at 35 K; the plot shows ≈ 37 K.

**Strongest reading.** ρ increases on cooling from 300 to ≈ 37 K (by 1.8 times) and decreases below.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(a)
- **Would settle it:** an Arrhenius or power-law analysis of ρ(T) over 40-300 K.
- **Summary:** Resistivity rises on cooling only between about 40 and 300 K and falls at lower temperature.

### B-02: Crossover from thermally activated to metallic transport

**Check.** The statement is asserted as "commonly observed in low-carrier HH compounds" with no analysis. The drop of ρ below ≈ 20 K starts well above T_N = 2.2 K and the maximum shifts to higher temperature in field (Fig. 2(a), 55 K at 8 T), which is also what suppression of magnetic (spin-disorder) scattering by field would give; the paper itself names CEF scattering as another contributor (p. 4). The Hall densities of Fig. S3(f) are not monotonic with temperature (n_h ≈ 1.1, 1.25, 8, 4 × 10¹⁸ cm⁻³ at 4, 8, 30, 50 K), and Hall data above 50 K are not analysed, so the activated-carrier picture is not tested by the paper's own Hall fits. The claim is plausible but not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a), Fig. S3(f)
- **Would settle it:** Hall coefficient and ρ from 4 to 300 K in one dataset, with carrier density against 1/T.
- **Summary:** The activated-to-metallic reading is asserted without an activation or Hall analysis, and magnetic scattering is an equally plausible cause.

### B-03: Upturn of the magnetoresistance above about 4 T

**Internal evidence.** Read at 300 dpi from Fig. 2(b),(c): the 2 K TMR has its minimum (≈ −10.5%) at 4.2 ± 0.3 T and then rises to ≈ −2.5% at 9 T; the 2 K LMR has its minimum (≈ +1.5%) at 2.7 ± 0.3 T and rises to ≈ +27% at 9 T. The 2.5 K LMR minimum is at ≈ 3.3 T and the 3 K and 4 K LMR curves show no upturn. So the upturn "above approximately 4 T" is correct for the 2 K TMR; for the LMR it begins about 1.5 T lower and depends on temperature. The sentence states both configurations together ("both … initially increase … this trend changes above approximately 4 T").

**Strongest reading.** An upturn of the 2 K magnetoresistance follows the negative minimum; its onset is ≈ 4.2 T for TMR and ≈ 2.7 T for LMR.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(b),(c)
- **Would settle it:** the derivative d(MR)/dB of both configurations on a common field grid at 2, 2.5, 3 K.
- **Summary:** The upturn is at about 4.2 T for transverse and about 2.7 T for longitudinal magnetoresistance.

### B-04: Negative TMR and positive LMR at 2 K

**Check.** Fig. 2(b): TMR(2 K, 9 T) ≈ −2.5 ± 0.5%, negative, rising. Fig. 2(c): LMR(2 K) stays at or above +1.5% and reaches ≈ +27 ± 1% at 9 T ("nearly 30%"). Both statements read correctly. The positive LMR with B ∥ I ∥ [001] in a cubic crystal exceeds the TMR at the same field by ≈ 30 percentage points, which a purely orbital positive MR would not do (it would make the transverse larger). The paper does not comment on this.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The 2 K TMR stays negative and the LMR positive to 27% at 9 T, as stated.

### B-05: Low-field cusp attributed to weak antilocalization

**Internal evidence.** Fig. S2 shows Δσ_xx^L negative and decreasing with field (−595 Ω⁻¹ m⁻¹ at 0.4 T and 2 K, −55 at 15 K; the axis label reads "Ω m⁻¹"), four points per temperature (0.1-0.4 T). A negative, cusp-like magnetoconductivity is the sign of weak antilocalization (the field suppresses the antilocalization correction, so σ falls; weak localization would give a rise), and it is also what a classical orbital MR gives. In the printed formula (S2, Eq. 1) the bracket is positive (0.48, 0.89, 1.19, 1.42 at 0.1-0.4 T for L_φ = 100 nm, close to the 1 : 2.0 : 2.7 : 3.1 shape of the 2 K data), so a negative Δσ means a negative α (the usual α = −1/2 per channel for WAL); the paper gives α only as "of the order of 10⁶", without sign or units. With e²/(2π²ħ) = 1.23 × 10⁻⁵ S the 2 K fit requires |α| ≈ 3 × 10⁷ m⁻¹, a thickness-like factor and not a count of channels. For a bulk crystal the natural scale of a quantum-interference correction with L_φ = 100 nm is e²/(2π²ħ L_φ) ≈ 120 Ω⁻¹ m⁻¹, about five times smaller than the 600 observed at 0.4 T. The field range (to 0.4 T) lies below the 0.8 T metamagnetic field and the positive MR maximum of 14% at 0.8 T, so magnetic and orbital contributions cannot be separated. The cited precedents [6, 29] were not read. (Correction made in Phase 7: the first draft said the negative sign was that of weak localization; that was wrong.)

**Alternatives.** Classical orbital MR; magnetic-moment (spin-disorder) scattering; the metamagnetic transition.

**Strongest reading.** The low-field magnetoconductivity is negative and cusp-like and can be fitted with the HLN function, as expected for weak antilocalization; the fitted amplitude and the sign and units of α are not credible as a bulk weak-antilocalization correction, so the assignment is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2, S2 text
- **Would settle it:** the sign and units of α, a 3D weak-antilocalization form on more field points, and the same analysis above T_N where the metamagnetic scattering is absent.
- **Summary:** The negative cusp has the shape and sign expected for weak antilocalization, but the fitted amplitude is five times a 3D quantum correction and α has no stated sign or units.

### B-06: Comparable negative MR argues against the chiral anomaly

**Check.** Transverse and longitudinal negative MR have the same sign and similar size at 2.5-8 K (for example 4 K: TMR ≈ −28%, LMR ≈ −15%). A chiral-anomaly contribution should be present in the longitudinal geometry and absent in the transverse, so a comparable negative TMR argues for an origin common to both, as the paper says; the argument is standard and the paper's own conclusion (trivial narrow-gap band structure, F-01) does not rely on a Weyl state. "Comparable" is a factor ≈ 1.9 at 4 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Negative MR in both geometries argues against a chiral-anomaly origin.

### B-07: The upturn above about 4 T is "unexpected"

**Internal evidence.** The premise is that spin-disorder scattering is "substantially reduced once the moments become polarized". Fig. 1(c) shows M(2 K) = 4.8 µB at 4 T and 5.7 µB at 7 T, still rising ≈ 0.3 µB T⁻¹ at 4 T, so the moments are not polarised at 4 T and the negative MR from suppression of magnetic scattering is expected to continue to saturate smoothly rather than stop. The paper says (p. 5) that the positive MR at high temperatures is semiclassical multiband orbital MR, and gives mobilities of order 10³ cm² V⁻¹ s⁻¹ (C-06), for which µB at 9 T is of order 1-4 and orbital MR is expected to be large; a smooth sum of a saturating negative term and a growing positive one has a minimum, with no change of Fermi surface required. The LMR/TMR difference of B-04 argues that the positive term is not purely orbital (an anisotropy of the scattering with the magnetisation direction relative to the current, as in the spin-orbit AMR of ferromagnets, is an ordinary alternative), but that also needs no band change. Nothing in the paper separates these.

**Alternatives.** Competition between a saturating negative MR and a positive orbital MR; magnetisation-direction-dependent scattering.

**Strongest reading.** A minimum of MR near 3-4 T is observed; whether it is unexpected is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c), Fig. 2(b),(c)
- **Would settle it:** a quantitative decomposition: fit the MR at 2-8 K with an orbital term (from the Hall mobilities) plus a term proportional to M(B), and compare the result at 2 K and 4 K.
- **Summary:** The upturn is expected from a saturating negative term plus a positive orbital or anisotropic term; "unexpected" is not shown.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04, B-07
- Registry changes made in this phase: none
