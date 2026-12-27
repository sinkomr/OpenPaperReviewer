# Group D: Spatial dependence

### D-01: Nanoscale gap variations

**Claim (verbatim).** "reveals moderate nanoscale variations of the superconducting gap around 0.33 meV." (p. 4)

**Internal evidence.** The fitted values spread from about 0.25 to 0.385 meV; from the histogram bars, mean ≈0.32 and standard deviation ≈0.022 meV over about 3400 pixels. The tallest bin is 0.31–0.325 meV. No fit uncertainty, repeat map or noise estimate is shown, so the spread is not separated from fit noise. Given C-03, noise in Δ–Γ fits at 2 K can easily reach this size.

**Literature.** Not applicable.

**Alternatives.** Fit noise and Δ–Γ covariance; setpoint effects from topography (the latter disfavoured, D-02).

**Standard practice.** Show per-pixel fit errors or two independent maps (P-10, P-19).

**Strongest reading.** The fitted Δ scatters by about 7 % around 0.32 meV; whether the gap itself varies is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b),(c)
- **Would settle it:** Repeat maps of the same area and their pixel-by-pixel correlation.
- **Summary:** Scatter in fitted values is shown, not that it exceeds fit noise.

### D-02: No relation to topography

**Check.** Visual comparison of Fig. 4(a),(b) shows no correspondence. From the figure images I get a Pearson correlation of 0.04 between gap and height (rendered colours, approximate registration), in agreement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a),(b)
- **Summary:** No visible or computed correlation with topography.

### D-03: No misfit modulation

**Claim (verbatim).** "the spatial variation of the gap shows no visible modulation that corresponds to the misfit lattice." (Abstract)

**Internal evidence.** Fig. 4(b) shows no stripes. My FFT of the rendered map finds no peak above about five times the median amplitude. For the bulk subcells the lowest misfit beat along a is 1/0.3321 − 1/0.5673 = 1.25 nm⁻¹ (0.80 nm period), of which five fit into 4 nm; no map peak stands out there. The paper gives no searched wavevector or amplitude limit (P-20), and says "within the spatial range and experimental resolution".

**Literature.** A study of the TaS2 analogues also finds superconductivity insensitive to the misfit moiré [C-002].

**Alternatives.** A modulation below the noise of about 0.02 meV per pixel, or on scales above 4 nm.

**Standard practice.** Fourier analysis with an upper limit; optional for the claim as worded ("visible").

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-002
- **Summary:** No modulation is visible in the map, within an unquantified sensitivity.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
