# Phase 3: Group A, Measurement and data handling

### A-01: Field sweeps and hysteresis

**Check.** Four sweeps are averaged and the hysteresis size is given. The separate branches are not shown, so the statement rests on the text; nothing in Figs. 3–6 conflicts with it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A routine statement about sweep reproducibility; the branches are not shown.

### A-02: Temperature and field sweeps agree

**Check.** In Fig. 3 (sample #2) the coloured field-sweep bars span the interval between the grey 0 T and 1.3 T temperature sweeps in all four panels, at six temperatures.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The field-sweep bars end on the temperature-sweep curves in all four panels.

### A-03: Sign of the plotted frequency shift

**Check.** With Δfr = fr(T,H) − fr(0,T) and Eq. 8b, ΔXs = −2G Δfr/fref. Fig. 5 shows ΔXs > 0 under field, so Δfr must be negative; Fig. 3(c,d) and the inset plot it positive and rising with field. The magnitude agrees (about 0.38×10⁻⁵ at 82.5 K, 26.5 GHz gives 2×2060 Ω×0.38×10⁻⁵ ≈ 16 mΩ, as in Fig. 5 for sample #2 at 1.3 T), so the plot shows −Δfr/fref or the definition is reversed. No result depends on it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c,d), Eq. 8b, Fig. 5
- **Would settle it:** Relabel the axis as −Δfr/fref or reverse the definition.
- **Summary:** The plotted shift is positive under field, opposite to Eq. 8b with the positive ΔXs of Fig. 5.

### A-04: Uncertainty procedure

**Claim (verbatim).** "The uncertainties on the derived vortex parameters were treated following a standard iterative Monte Carlo procedure" (Sec. III C, p.4)

**Internal evidence.** Inputs: Q 2.2 %, fr 6 ppm, G 1 %, then propagation through Eqs. 8 and the model. Taken as independent errors on the value and the reference, 6 ppm gives δΔXs = 2G·√2·6×10⁻⁶ ≈ 9.9 mΩ at 16.3 GHz (G = 581 Ω) and 35 mΩ at 26.5 GHz (G = 2060 Ω). The whole measured ΔXs is at most about 18 mΩ, and the bands in Fig. 5 are about ±0.3 mΩ (read). For Q: δΔRs = G·√2·0.022/Q ≈ 0.65 mΩ and 2.2 mΩ (Q ≈ 2.8–2.9×10⁴, Fig. 3). So the bands and error bars were not obtained from these numbers as described; a correlation between value and reference that cancels most of them may have been used, but is not stated.

**Literature.** The source of the three input values, [48], could not be opened; only its abstract was seen.

**Alternatives.** A correlated treatment of Q and fr within a sweep would explain narrow bands. The paper does not say this was done. The smooth curves and the agreement of three pieces (Figs. 4, 5) show the real random error is far below these estimates, so the parameters are not put in doubt; the description is.

**Standard practice.** P-2, P-3: λ0, Tc and Bc2 are fixed and not propagated. An independent re-inversion for this review shows λ0 = 120–180 nm moves kp by about +20/−14 % and η by about +16/−9 % at 76 K.

**Strongest reading.** A Monte Carlo was run; its error model is not reproducible from the text.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III C, Table I, Figs. 3, 5
- **Would settle it:** State which parts of the Q and fr uncertainties are correlated within a sweep, and add λ0, Tc and Bc2 to the Monte Carlo.
- **Summary:** As stated, the inputs would give ΔXs uncertainties far larger than the bands shown, and model-input uncertainties are absent.

### A-05: Identification of the field-dependent artefact

**Check.** Fig. 12 shows the feature near 0.6 T at 16.3 GHz (read ±0.05 T), so g = hf*/(μB B*) = 1.9 ± 0.2, as expected for a paramagnetic impurity. At 26.5 GHz the raw feature shows in the Fig. 3(b) inset near 0.95 T, again g ≈ 2.0. The fit residuals are not shown. The fit is said to use Eq. 13; the Lorentzian is Eq. 14.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A resonant line shape at a field proportional to frequency, with g near 2, fits EPR.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
