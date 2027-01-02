## Group C

### C-01: high-field limit used for the fit

**Claim (verbatim).** "we utilize the high-field regime (𝜇𝐵 ≫ 1), where the Hall conductivity exhibits an approximately linear dependence on magnetic field with a positive slope" (p.8)

**Internal evidence.** The paper's expression, per carrier, is proportional to nμ²B/(1+(μB)²). For μB ≫ 1 this tends to n/B: it falls with field and no longer contains μ. A term linear in B with coefficient en_hμ_h² needs μ_hB ≪ 1, the opposite limit (at 6 T, μ_h well below about 1700 cm²/Vs). Any electron term must also be separated from the high-field data; Fig. 4b values give μ_eB ≈ 1.3–2.7 at 6 T, so it is not negligible in either limit.

**Literature.** The cited growth study states the linear contribution as that of pockets with μB ≪ 1 [C-001].

**Alternatives.** A typing slip for μ_hB ≪ 1 would make the formula right; the text then still needs to say how the electron term was removed.

**Standard practice.** Joint fit of σxx and σxy over the full range (P-21) [C-008].

**Strongest reading.** For low-mobility holes (μ_hB ≪ 1) and after subtracting the electron term, the high-field slope estimates en_hμ_h².

**Severity.** Minor: no value of en_hμ_h² is reported anywhere, and the abstract and conclusions (p.11) use nothing taken from this fit. The faults of the reported electron values are rated under C-02.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.8, two-band expression; C-001
- **Would settle it:** The actual fit function, range and constraints.
- **Summary:** In the limit μB ≫ 1 the two-band Hall conductivity falls as 1/B; a linear term needs μB ≪ 1.

### C-02: extracted mobilities and densities

**Claim (verbatim).** "The extracted electron mobilities for both 30 nm and 16 nm Bi films are shown in Fig. 4b whereas Fig. 4c displays the corresponding carrier densities." (p.9)

**Internal evidence.** Fig. 4c gives n_e ≈ 2.9–4.8×10¹⁴ cm⁻² (16 nm) and 3.0–9.2×10¹⁴ cm⁻² (30 nm); Fig. 4b gives μ_e ≈ 2100–2600 and 4300–4500 cm²/Vs. For 16 nm at 0 V the paper's own expression then gives a zero-field slope of the electron term of en μ² = 1.60×10⁻¹⁹ C × 4.28×10¹⁸ m⁻² × (0.237 m²/Vs)² = 3.9×10⁻² Ω⁻¹/T. The measured slope (Fig. 4d) is 9×10⁻⁷ Ω⁻¹/T, smaller by 4×10⁴. The electron sheet resistance would be 1/(enμ) ≈ 6 Ω. For 30 nm at 0 V, enμ² ≈ 0.19 Ω⁻¹/T against a measured slope of order 10⁻⁵ (Fig. 2b). Agreement would need a hole term cancelling the electron term to about one part in 10⁴, and no hole parameters are given. The text also says the four parameters are degenerate, yet plots n_e and μ_e separately without the constraint that separates them. No uncertainties, fit curves or fit ranges are shown.

**Literature.** The cited growth study gives n_e = 3.48×10¹¹ cm⁻² and μ_e = 4686 cm²/Vs for an ungated 16 nm film at 5 K, and 1.02×10¹² cm⁻² for 32 nm [C-001]: below Fig. 4c at 0 V by about 1200 times (16 nm) and 600 times (the 30 nm device against the 32 nm film). Photoemission gives a total electron sheet density of 5.5×10¹² cm⁻² for the Bi(111) surface [C-002], about 80 times below the 16 nm value.

**Alternatives.** An axis exponent error: with 10¹¹ in place of 10¹⁴ the densities would match [C-001] in order of magnitude, but enμ² would still be about 40 times the measured 16 nm slope. A unit error in σxy would change the comparison with the figures but not with [C-001] and [C-002].

**Standard practice.** P-3, P-4, P-10, P-15, P-21, P-22 are not met.

**Strongest reading.** The fitted numbers cannot be used as printed. Their ordering with Vg is not independently established.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2b, 4b, 4c, 4d; C-001; C-002
- **Would settle it:** Overlay of the fitted σxx(B) and σxy(B) on the data, with all parameters, units and constraints.
- **Summary:** The plotted densities and mobilities cannot reproduce the plotted Hall curves and far exceed the cited earlier values.

### C-03: electron weight highest at negative bias

**Check.** The net low-field slope is most negative at −0.4 V (Figs. 2b, 4d). In two-band form that slope is e(n_hμ_h² − n_eμ_e²), so it fixes the difference, not n_eμ_e² alone; a change of the hole term would move it too. At +0.4 V the 16 nm slope is positive, which cannot be an electron weight.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.9, Fig. 4d
- **Would settle it:** A constrained fit separating electron and hole terms with uncertainties.
- **Summary:** The net electron-hole balance is most electron-like at −0.4 V; the electron term alone is not isolated.

## Group C summary

- Verdicts: 0 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
