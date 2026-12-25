# Phase 3: Group A, transduction and calibration

### A-01: splitting from a pump-induced mode

**Claim (verbatim).** "ferrimagnetic order in yttrium iron garnet supports coherent coupling from a pump-induced magnon mode, converting target-field amplitude into a spectral splitting with all-microwave readout" (abstract)

**Internal evidence.** Fig. 1b shows one resonance splitting into two branches as B rises; Fig. 2a shows fitted doublets at 240 and 302 nT. From Fig. 2a, 2g/2π ≈ 5.2 and 6.6 MHz (± 0.3).

**Literature.** A power-dependent anticrossing of Walker modes attributed to a pump-induced mode is reported in [C-001]. Its microscopic origin is debated: later work explains a similar anticrossing by three-magnon splitting and confluence [C-006].

**Alternatives.** Autler–Townes-type or three-magnon mechanisms would also give a drive-dependent splitting. The method needs only that the splitting depends reproducibly on the drive field, so the choice of mechanism does not undo this claim.

**Standard practice.** Power dependence and fits are shown (P-5).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b, 2a; C-001
- **Summary:** The drive-dependent doublet is shown directly and matches earlier work.

### A-02: square-root-with-threshold calibration law

**Claim (verbatim).** "The fitted coupling follows g(B) = 2πA√B − B0 , where A is field-to-splitting transduction coefficient and B0 is the fitted threshold for coherent splitting" (p.2)

**Internal evidence.** The dashed curve in Fig. 1b follows the dips. A check: Fig. 2a at 240 nT gives g/2π ≈ 2.6 MHz, so A ≈ 2.6/√124.3 = 0.23 MHz/nT^1/2; this predicts g/2π ≈ 3.2 MHz at 302 nT (read 3.3) and 5.1 MHz at 600 nT (Fig. 1b curve, about 5.3). The law is consistent to plot precision. No extracted g(B) points, residuals, value of A or uncertainty on A or B0 are shown, and B0 is quoted to 0.1 nT.

**Literature.** [C-001] finds g ∝ (pump power)^1/4, that is g ∝ √(field), without a threshold, and its coupling expression depends on detuning and linewidths. A threshold exists for parametric mechanisms [C-006], [C-007]. So the form is reasonable but empirical here.

**Alternatives.** A pure power law with a different exponent could fit a two-decade-narrow range nearly as well; the paper shows no comparison.

**Standard practice.** Data points with fit and residuals expected (P-14, P-2).

**Strongest reading.** The dashed curve g = 2πA√(B − B0) describes the splitting in Fig. 1b and 2a for this sphere, at zero detuning and 3 GHz, to roughly the reading precision of the plots.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1b, 2a; C-001
- **Would settle it:** Plot extracted g against B with residuals and give A, B0 and their uncertainties.
- **Summary:** The law matches the plots, but its parameters and goodness of fit are not shown.

### A-03: square-root scaling and steep low-field slope

**Claim (verbatim).** "The PIM-WM coupling strength g scales as the square root of the target field amplitude, providing a calibrated field-to-splitting transduction with a steep slope at low field amplitudes" (p.1)

**Internal evidence.** The paper's own fit is g ∝ √(B − B0) with B0 = 115.7 nT, not √B. Below B0 the fitted g is zero; the steep slope is just above B0, not at low field generally.

**Literature.** [C-001] supports √(field) well above any threshold.

**Alternatives.** None needed.

**Standard practice.** State the threshold where the scaling is stated (P-9).

**Strongest reading.** g grows as the square root of the field above a threshold, steeply just above it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.2; C-001
- **Would settle it:** Say "square root of the field above threshold".
- **Summary:** The fitted law has a threshold that the general statement omits.

### A-04: quantitative field reconstruction

**Claim (verbatim).** "Sampling the calibrated splitting over position and delay reconstructs spatiotemporal imaging of magnetic fields" / "allows the target-field amplitude B to be quantitatively reconstructed from spectral fitting" (abstract; Fig. 1 caption)

**Internal evidence.** Maps in nT are shown in Figs. 3 and 4. Four limits bear on "quantitative". (i) The nT scale of the calibration comes from a power-to-field relation that the main text does not give (it is mentioned only in Author Contributions); no uncertainty is stated. (ii) g = 0 for B ≤ B0, so a pixel without a resolvable splitting cannot give a field below 115.7 nT. In Fig. 3k the drive-off reading is 0.17 of a plateau, while the drive itself is 0.09. With the plateau at (−37, 0) mm read as 650–800 nT from the colour scales of Fig. 3b,h, 0.17/0.96 of it is about 115–145 nT, which matches B0 rather than zero (calculation; assumes Fig. 3k is normalised from the same nT values). Background colours in Fig. 4 are at a similar level. (iii) The calibration curve ends near 630 nT; Fig. 3b,h and Fig. 4f show values up to about 650–800 nT. (iv) The law holds at zero detuning; [C-001] shows g depends on detuning and linewidth.

**Literature.** [C-001].

**Authors' reply considered.** The text states B0 and may give the power-to-field relation in Supplementary Note 1 or 3, which were not available. The stated threshold is not carried into the maps or the noise-floor wording, and no absolute field value is checked against an independent one (Fig. 3 compares normalised patterns).

**Alternatives.** The off-state level could be a true residual field (leakage of the source). The drive trace itself is at 0.09, not zero, so part may be real; the excess over it is unexplained in the paper.

**Standard practice.** Calibration reference, uncertainty, dynamic range and minimum detectable field per pixel (P-3, P-14).

**Strongest reading.** Above threshold and near 0.12–0.63 µT, the splitting gives a field estimate on a model-derived scale of unstated uncertainty; lower values in the maps are floor readings.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.2, Fig. 1b, 3b, 3k, 4
- **Would settle it:** Give the power-to-field model with uncertainty, mask or flag pixels below threshold, and extend the calibration to the largest mapped value.
- **Summary:** Quantitative only over a limited range; no uncertainty, and weak fields read as the threshold.

### A-05: spin number and damping

**Check.** A 1 mm sphere with Ms ≈ 140 kA/m holds M·V/µB ≈ 1.4×10^5 × 5.2×10^-10 / 9.27×10^-24 ≈ 8×10^18 Bohr magnetons, consistent with "approximately 10^19 spins"; 10^-5 is a textbook-order YIG damping value and was not measured here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Order-of-magnitude values are consistent.

### A-06: tunability to the target frequency

**Claim (verbatim).** "magnetic tunability matches the resonance to the target frequency" (p.1)

**Internal evidence.** All data are at about 3 GHz. No tuning range is given or shown.

**Literature.** The Walker mode tunes with bias field, but the splitting mechanism does not follow without limit: [C-001] states the pump-induced mode operates below a saturation frequency (S band) and closes above it; [C-006] finds the anticrossing disappears above a cutoff (3.6 GHz for the first mode of its sphere; higher modes up to 4.7 GHz).

**Alternatives.** Other Walker modes or other sphere shapes may extend the range; not shown.

**Standard practice.** State and show the operating band (P-7).

**Authors' reply considered.** The sentence speaks of tuning the resonance, which holds; every demonstration is stated to be at about 3 GHz (p.2, p.3) and the conclusion (p.6) claims no operating band. The missing frequency limit is a caveat after which the conclusions stand as written. Prior work reports the splitting works in the S band [C-001].

**Strongest reading.** The Walker resonance can be tuned to target frequencies within the few-GHz band where this splitting exists; only 3 GHz is demonstrated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001, C-006
- **Would settle it:** Measure g(B) at several frequencies and report where the splitting vanishes.
- **Summary:** Prior work shows the splitting has a frequency ceiling that the paper does not mention.

## Group A summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-04
- Registry changes made in this phase: none
