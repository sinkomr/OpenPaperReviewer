# Group D: Temperature dependence and coherence

### D-01: Thermal suppression

**Check.** Fig 3A–C and D: visibility ≈0.3–0.8 % at 0.6 K, against 3–6 % at low temperature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Fourier visibility falls below 1 percent by 0.6 K in all three windows.

### D-02: Common thermal-averaging model

**Claim (verbatim).** "demonstrating that the temperature dependence of the three cavity sizes is quantitatively described by a common thermal-averaging model" (p.6)

**Internal evidence.** Data points were read off Fig 3D (± 0.15 %) and refitted in this run with A·x/sinh x, one free amplitude per cavity, equal weights. Joint fit: v = 4.9 (4.7–5.1) ×10⁴ m/s, reproducing the paper. Separate fits: large 5.5 (5.1–5.9), medium 5.9 (5.4–6.4), small 4.3 (4.1–4.6) ×10⁴ m/s. The small-cavity points lie above its curve at 0.15–0.25 K and at about half of it at 0.45–0.75 K. Low-temperature points scatter by ±1 % (large: 3.0 at 50 mK, 4.3 at 100 mK).

**Literature.** x/sinh x is the standard two-path result [C-005].

**Alternatives.** Temperature-dependent dephasing, a drifting operating point (the background G changes with T), or electron temperature saturation.

**Strongest reading.** All three decay on a scale of a few hundred mK, compatible with thermal averaging at v of roughly 4–6×10⁴ m/s for the assumed L. Also, the paper does not state which parameters were free.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3D
- **Would settle it:** Per-cavity fits with uncertainties on repeated temperature sweeps.
- **Summary:** A joint fit reproduces 4.9e4 m/s, but separate fits give 5.5, 5.9 and 4.3e4 and the small-cavity residuals are systematic.

### D-03: Velocity versus graphene

**Claim (verbatim).** "The extracted velocity at B = 12 T is approximately a factor of three lower than that reported for graphene QH FP interferometers26,27" (p.6)

[C-001] reports v = 1.4×10⁵ m/s (ratio 2.9). The text of [C-002] quotes 7.6×10⁴ m/s for the inner edge at ν_B = 2 (ratio 1.6), with other edges in its supplement, not read. Velocity depends on edge, filling and field; the comparison holds against [27] only as stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-002
- **Would settle it:** Quote the specific edge and field compared.
- **Summary:** One cited device gives 1.4e5 m/s (factor 2.9); the other gives 7.6e4 for an inner edge (factor 1.6).

### D-04: Thermal length at base temperature

**Check.** The paper defines L_T = hv/(2π²k_BT) (p.6) and writes the thermal factor as (2L/L_T)/sinh(2L/L_T). With v = 4.9×10⁴ m/s and T = 0.05 K: L_T = (6.626×10⁻³⁴)(4.9×10⁴)/(2π²·1.381×10⁻²³·0.05) = 2.38 µm. With 2L = 0.74–0.88 µm the factor is 0.978–0.984, the paper's ≈0.98. (The definition was read from the page image; the PDF text layer garbles it.)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.6, Eq. 1
- **Summary:** The paper's definition gives 2.38 um at 50 mK and a thermal factor of 0.98, as stated.

### D-05: Dephasing dominates the reduction

**Claim (verbatim).** "The reduction of the measured visibility below V0 is thus dominated by extrinsic dephasing rather than thermal averaging." (p.6)

Thermal averaging removes only ≈2 % at 50 mK, against a shortfall of a factor of five to twenty. The remainder is assigned to dephasing by construction: a wrong V0 (A-05, D-06), other scatterers, or excitation and noise heating are not separated from it. The effect on the headline length is carried by D-06.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.6
- **Would settle it:** Visibility versus excitation amplitude, and V0 from transmissions measured in situ.
- **Summary:** Thermal averaging is excluded as the main cause; that the rest is dephasing is assumed, not shown.

### D-06: Phase-coherence length

**Claim (verbatim).** "we obtain consistent values for Lϕ ≈ 280–310 nm (mean ≈ 290 nm)" (p.6)

**Internal evidence.** L_φ = 2L/ln(V0/V); the 50 mK values of Fig 3D reproduce 286, 280, 311 nm.

**Calculation.** For two scatterers [C-005], G(φ) ∝ 1/(1 + R_N R_S − 2√(R_N R_S) cos φ), so (G_max − G_min)/(G_max + G_min) = 2√(R_N R_S)/(1 + R_N R_S) = 0.355/1.0315 = 0.34. Eq. S4 divides by T_N + T_S − 1 = 0.56 instead and gives 0.63. With 0.34 the same data give L_φ ≈ 355, 354, 418 nm. Further, the FFT normalisation is not stated (a factor of 2 in V moves L_φ by ≈25–30 %), T_N and T_S are contradicted by G (A-05), and L is in question (B-09).

**The authors' reply from the paper.** p.6–7 says the precise L_φ may be subject to errors in V0; the conclusion (p.9) still quotes ≈300 nm without that caveat.

**Strongest reading.** Thermal averaging is weak at 50 mK. If the quoted transmissions and loop were right, the visibility would be far below the two-path ideal and L_φ would be of order a few hundred nm; A-05 leaves the ideal value itself open. The values 280–310 nm are not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: S4 Eq. S4; Fig. 2A; C-005
- **Would settle it:** Visibility versus L with in-situ transmissions and a stated FFT normalisation.
- **Summary:** The ideal visibility 0.63 is not the two-path value (0.34), and the transmissions and length that enter are themselves not established.

### D-07: Size-independent coherence length

**Claim (verbatim).** "a single, size-independent coherence length, comparable to but smaller than the cavity perimeter, consistently describes the observations in all three interferometers." (p.6–7)

Each cavity's L_φ is computed separately with the same V0 and a logarithm, which compresses differences. My refit at the common v gives amplitudes 4.35, 4.70, 6.66 % (separate-v fits 4.1, 4.3, 7.2). For L_φ = 290 nm the ratios medium/large and small/medium should both be exp(0.07/0.29) ≈ 1.27; observed 1.08 and 1.42. Fig 4 zero-bias values (3.0, 4.0, 3.1 %) order the cavities differently. S7 itself says the range of 2L is too narrow to resolve a size dependence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3D, p.6–7, S7
**The authors' reply from the paper.** S7 (p.23) says the range of 2L is too narrow to resolve a size dependence and quotes one value for that reason; the three values do fall within 280–311 nm. The narrower statement that one L_φ is compatible with the three cavities therefore holds. p.6–7 still presents size independence as the robust conclusion, so the finding stays Major.

- **Would settle it:** A wider range of L, or repeated measurements giving the scatter of V at each size.
- **Summary:** One coherence length is compatible with the three cavities, but size independence is not tested; fitted amplitudes (4.1, 4.3, 7.2 percent) do not follow one exponential closely.

## Group D summary

- Verdicts: 2 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-06
- Registry changes made in this phase: none
