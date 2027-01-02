# Group C: FMR, damping and Geff

### C-01: FMR fitted with Lorentzian derivatives

**Check.** Fig. 3a draws ΔB as the peak-to-peak separation (about 18 mT at 13 GHz) while Fig. 3c plots about 28 mT there, a ratio near √3, so the plotted and used width is evidently the full width at half maximum. The text should say so.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Summary:** Fits are shown and follow the data; the width definition is not stated.

### C-02: Kittel equation fits

**Check.** Reading Fig. 3b, the quoted μ0Meff values are recovered with γ/2π of 29-30 GHz/T, a normal value that the paper should state.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Summary:** The curves pass through the points; γ is not reported.

### C-03: Damping constants at 4 and 8 nm

**Check.** α = γ(dΔB/df)/4π with slopes of about 2.05, 1.07, 0.48 and 0.39 mT/GHz gives 0.029, 0.015, 0.0067 and 0.0055.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Summary:** Slopes read from Fig. 3c reproduce all four values within reading error.

### C-04: μ0Meff nearly independent of t

**Check.** No systematic thickness trend; IrO2-B scatters by about ±0.16 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** Read values: 0.90-1.22 T (B), 1.32-1.49 T (T).

### C-05: FMR and Hall anisotropy trends agree

**Check.** Hall: 7.0 and −9.1×10⁴; FMR: 2.6 and −19×10⁴ J/m³. μ0Meff of 1.39 T for IrO2-T is nearly twice μ0Ms = 0.74 T, so the Ms used for IrO2-T (an average over nominal thickness) is doubtful for the magnetic part of the film.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 6, p. 9
- **Summary:** Both methods give K(B) > K(T); the magnitudes differ by up to a factor near 3, as the paper notes.

### C-06: α increases with 1/t in both orders

**Check.** IrO2-T at 5 nm (0.0031) is below 15 nm (0.0037). An unweighted fit of the read points gives Geff(T) = 1.6 ± 1.2×10¹⁴; without the 4 nm point the unweighted slope is about zero (calculation).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Would settle it:** Repeat films and thinner IrO2-T samples.
- **Summary:** Clear for IrO2-B; the IrO2-T points are not monotonic and their trend rests on the 4 nm point.

### C-07: Geff of IrO2-B

**Claim (verbatim).** "Geff = (34.3 ± 0.4) × 1014 Ω−1m−2 for IrO2-B" (Abstract; p. 10, p. 11)

**Internal evidence.** Calculation from points read off Fig. 4b: a fit weighted by the drawn error bars gives about 32-36×10¹⁴ (depending on how the small bars are read) with reduced χ² of order 70 or more; scaling for that scatter gives about ± 5, not ± 0.4. An unweighted fit gives 27 ± 4×10¹⁴ with α0 ≈ 0.001. Fixing α0 = 0.002 to 0.004 gives 23-26×10¹⁴. The fitted α0 ≈ −0.004 is unphysical, which the paper states.

**Literature.** With backflow, Geff = G↑↓/(1 + 2G↑↓/GNM) with GNM = 1/(ρλ), so Geff ≤ 1/(2ρλ) however transparent the interface [C-004, C-005]. With λ = 1.7 nm [C-001] and ρ = 350 µΩ cm [C-003] for the authors' IrO2 films the limit is about 0.8×10¹⁴, some 40 times below 34.3×10¹⁴. Even λ = 0.2 nm would give only 7×10¹⁴. Zhu et al. show that neglecting two-magnon scattering and spin memory loss yields unphysically large apparent values [C-004].

**Alternatives.** Two-magnon scattering and spin memory loss at the interface; intermixing with IrO2 under CoFeB; a thickness-dependent Ms or dead layer; roughness differences of CoFeB grown on IrO2. None is measured. The paper names two-magnon scattering as possible (p. 10), but its abstract and conclusion quote 34.3 ± 0.4 without that caveat.

**Standard practice.** A reference without the spin sink, and separation of non-pumping damping (P-10). Needed for the value to be read as Geff.

**Strongest reading.** CoFeB on IrO2 has a much larger thickness-dependent damping than CoFeB under IrO2; its slope, written as an apparent Geff, is about 23-36×10¹⁴ depending on the fit.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, p. 10; C-001; C-003; C-004; C-005
- **Would settle it:** IrO2-free reference films, a Cu spacer or IrO2 thickness series, angle- or frequency-resolved two-magnon analysis, and a fit with α0 constrained.
- **Summary:** An apparent damping-slope parameter, not a demonstrated spin-mixing conductance: it far exceeds the backflow limit of IrO2, and its value and error depend on the fit.

### C-08: Geff of IrO2-T

**Claim (verbatim).** "Geff = (2.4 ± 0.3) × 1014 Ω−1m−2 for IrO2-T" (Abstract; p. 10, p. 11)

**Internal evidence.** Calculation from read points: weighted fit 2.4, scaled error ± 0.7; unweighted 1.6 ± 1.2; dropping t = 4 nm gives 1.3 (weighted) or about −0.2 (unweighted); dropping t = 5 nm gives 2.5. Using t − 1.1 nm with Ms = 814 kA/m changes the unweighted value to about 1.5.

**Literature.** The same backflow limit, about 0.8×10¹⁴, applies [C-001, C-003, C-004], so even this value contains damping that pumping into bulk IrO2 does not explain.

**Alternatives.** The slope may be zero, or may come from the oxidized layer itself (two-magnon or magnetic disorder) rather than pumping into IrO2.

**Standard practice.** Weighting and error definition stated (P-4).

**Strongest reading.** The thickness-dependent damping in IrO2-T is small: an upper bound near 4×10¹⁴ in apparent Geff.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; C-001; C-003; C-004
- **Would settle it:** More thicknesses below 5 nm with repeats, and Ms measured for each film.
- **Summary:** The data give a small slope, of order 0-4×10¹⁴; the value and ± 0.3 rest on the 4 nm point and the weighting.

### C-09: Negative α0 limits the model

**Check.** Correct, and ref. 50 supports two-magnon scattering as a cause [C-004]. The abstract and conclusion quote the values without this caveat.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b; C-004
- **Summary:** A negative intrinsic damping is unphysical.

### C-10: Tenfold lower Geff shows suppressed transmission

**Claim (verbatim).** "The Geff value for IrO2-T, more than one order of magnitude lower than that for IrO2-B, indicates strong suppression of spin transmission, in qualitative agreement with the SOT characterization." (Abstract; p. 10)

**Internal evidence.** At t = 4 nm α is 0.030 (B) and 0.0068 (T); at 15 nm 0.0091 and 0.0037. A large contrast is in the raw data. The ratio is about 14 as quoted, 17 unweighted, with a lower end of roughly 5 given the IrO2-T uncertainty (calculation).

**Literature.** Both values exceed what spin pumping into the authors' IrO2 can give [C-001, C-003, C-004].

**Alternatives.** The extra damping in IrO2-B may be non-pumping interfacial damping specific to CoFeB grown on IrO2; then the contrast does not measure transmission.

**Standard practice.** A reference without IrO2 in each growth order (P-3).

**Strongest reading.** Damping enhancement with thinning is several times to more than ten times larger when IrO2 is below CoFeB.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, p. 10; C-001; C-004
- **Would settle it:** The reference films and spacer series under C-07, for both stacking orders.
- **Summary:** The damping slope is far smaller in IrO2-T, but neither slope is shown to measure transmission into IrO2.

## Group C summary

- Verdicts: 6 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-10
- Registry changes made in this phase: none
