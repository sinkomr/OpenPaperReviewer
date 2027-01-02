# Group A: Surfaces, liquids and measurement

### A-01: Sinusoidal wrinkles and Eq. 1

**Check.** Substituting k = 2πA/d, Eq. 1 becomes (2/R²)∫x[1 + k² sin²(2πx/d)]^½ dx, the area ratio of a sinusoid averaged with radial weight; for R much larger than d this equals the 1D arc-length ratio. r → 1 as A → 0.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 1
- **Summary:** Eq. 1 reduces to the radial average of the sinusoid's arc-length factor and tends to 1 as A tends to 0.

### A-02: Geometry range and r values

**Check.** Recomputed from the arc-length ratio: A = 6 µm gives r = 1.36 (d = 28 µm), 1.29 (32 µm), 1.19 (40 µm). So the stated upper bounds do not by themselves give r ≤ 1.19 (A ≈ 4.8 µm at 32 µm would), and which A went with which d is not stated. Fig. 4 stops at A = 4.2 µm (r ≈ 1.15 at d = 32 µm), so it does not show where the r = 1.19 surface lies.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II A, Eq. 1, Fig. 4
- **Would settle it:** A table of A, d and r (with uncertainties) for every surface.
- **Summary:** The stated upper bounds would allow r up to 1.36, and the A, d pairs behind each r are not listed.

### A-03: Liquid surface-tension range

**Check.** Fig. 1(e) and Fig. S8 put silicone oil at γ ≈ 20 mN/m, below the stated minimum of 22.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 1(e), Fig. S8
- **Would settle it:** One corrected range.
- **Summary:** The data include silicone oil at about 20 mN/m; the conclusion gives 22–73.

### A-04: Surfactant surface tension at 100 s

**Check.** Fig. S1 labels t_m = 10 s 'the measurement time at which the surface tension reaches a steady value', while the text uses 100 s. The 0.002 v/v% curve reads about 43 mN/m at 10 s and 34 mN/m at 100 s. Only Silwet traces are shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S1
- **Would settle it:** CTAB γ(t) traces, one stated reading time, and the drift at that time.
- **Summary:** Fig. S1 marks 10 s as the time of steady value, one solution still drifts after that, and no CTAB traces are shown.

### A-05: Linear Π–γ relation

**Check.** The points follow the dashed line from about (20, 0) to (73, 100) mN/m. Both axes contain γ, which tightens the apparent correlation relative to a cos θY plot.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(f)
- **Summary:** Fig. 1(f) shows a clear linear trend reaching zero near 20 mN/m; no fit uncertainty is given.

### A-06: Zisman plot and critical surface tension

**Check.** A Zisman plot is cos θY against γ; Fig. 1(f) plots γ(1 − cos θY). The zero of that quantity is also where cos θY = 1, so the intercept idea holds. The liquid at γ ≈ 20 mN/m (silicone oil) is plotted with θY ≈ 12°, which is near but not at complete wetting.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(f), Fig. S3
- **Would settle it:** A conventional cos θY against γ plot with fit uncertainty.
- **Summary:** γ where Π extrapolates to zero is a valid estimate of γc, but the plot is not a Zisman plot and silicone oil at 20 mN/m still shows a finite angle.

### A-07: Contact-angle calibration curve

**Check.** A function aγ² + b is convex and rising for a > 0, or falling for a < 0. The plotted curve rises and flattens, so it is some other form. Points scatter about it by roughly ±15–20°. The caption says Silwet only, yet points at γ = 20 mN/m appear.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S3
- **Would settle it:** The fitted equation and coefficients, and a statement of whether analysis used measured or fitted θY.
- **Summary:** The labelled form aγ² + b cannot produce the plotted rising, flattening curve, and the scatter about it is large.

### A-08: Bond numbers of the 2 µL drops

**Check.** R = (3V/4π)^⅓ = 0.78 mm for 2 µL. Bo = ρgR²/γ = 997 × 9.81 × (7.8×10⁻⁴)² / 0.072 = 0.083 for water and 0.28 for silicone oil (950 kg/m³, 0.020 N/m). Replacing R by 2R gives 0.33 and 1.14, matching the quoted 0.3–1.1. Fig. 2(d) shows yet other values (0.2–0.65 and three points at 1.8). The drops are more capillary-dominated than stated, so the choice of 2 µL still holds.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II D definition of Bo, Fig. 2(d)
- **Would settle it:** Recomputed Bo with stated R and ρ, and corrected Figs. 1(g), 2(d) and 5(g).
- **Summary:** With the stated definition and radius, 2 µL gives Bo ≈ 0.08–0.29; the quoted range is what the diameter would give.

### A-09: Evaporation over 100 s

**Check.** Fig. S4 starts at 2 µL; the two curves end near 1.85 and 1.7 µL (8–15%). The caption names θY = 70° and 90°; the legend names 70° and 110°.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. S4
- **Would settle it:** Matching legend and caption, and the loss for both curves.
- **Summary:** The window limits evaporation, but the SI gives 0.2 µL while one curve loses about 0.3 µL, and its angle labels disagree.

### A-10: Anisotropy read at steady R⊥

**Claim (verbatim).** "Therefore, we evaluate αR at the point where R⊥ reaches steady state (see Fig. S5 - Fig. S8)." (Sec. II D, p. 3)

**Internal evidence.** Fig. S8 shows 2R⊥ rising from about 13 to 18 mm and αR from 2.0 to 2.3 between 5 and 25 s, with no plateau. Glycerol (S6) and PEG (S7) are steady. The S8 caption says the record covers 'the initial spreading stage' and Sec. II D allows up to 100 s, so a later plateau is possible but not shown; no read-off time is given.

**Literature.** No outside source is needed.

**Alternatives.** Continued spreading of a low-γ oil, or slow swelling of PDMS by the liquid, would each give a time-dependent footprint; the paper tests neither.

**Standard practice.** A stated steadiness criterion and read-off time are needed (P-12).

**Strongest reading.** Glycerol and PEG footprints are steady. For silicone oil steadiness is not shown; the drift seen (αR 2.0 to 2.3) is small against its elongation, so no trend changes.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S8 and caption, Sec. II D
- **Would settle it:** Longer records with a stated steadiness criterion and the read-off time for every liquid.
- **Summary:** The cited figures do not show a steady state for silicone oil: R⊥ and αR still rise at 25 s, within the initial spreading stage, and no read-off time is given.

### A-11: Droplet footprint size

**Claim (verbatim).** "Due to the large droplet size (radii varying from 3 to 7 mm) compared to the size of the microwrinkles characteristic (A, d)" (SI p. 1)

**Internal evidence.** The wetting drops are stated to be 2 µL. Figs. S6 and S7 give footprint diameters of 7.8–9.5 mm (glycerol) and 10.5–12.8 mm (PEG); Fig. S8 gives 13–41 mm (silicone oil). Fig. 2(a), with its 500 µm bar, shows a water footprint of about 1.7 mm. The 111° drop in Fig. S5 measures about 2.9 mm against its 1 mm bar.

**Literature.** Geometry only.

**Alternatives.** A spherical cap of 2 µL has base diameter 1.6 mm at θ = 110°, 2.0 mm at 90°, 2.9 mm at 45° and 4.6 mm at 12°. A 9.5 mm footprint at 2 µL would need a mean height near 0.03 mm and an angle of a few degrees, unlike glycerol on PDMS (θY near 95° in Fig. 2(f)). Wrong spatial calibration, or a much larger dispensed volume, would explain it; a ratio αR survives the first; a larger volume would affect Bo and the capillary-regime argument, but the micrographs of Figs. 2(a) and S5 have sizes consistent with about 2 µL.

**Standard practice.** Calibrated scale and volume are basic for this measurement (P-4).

**Strongest reading.** Fig. 2(a–c) and its scale bar are consistent with 2 µL. The SI radii and diameters are not. The error does not carry into αR, a ratio, and even a 1.6 mm footprint spans about 50 wrinkle periods, so the averaging argument of SI p. 1 holds.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI p. 1, Figs. 2(a), S5–S8
- **Would settle it:** The image scale calibration and dispensed volume, and corrected diameters.
- **Summary:** A 2 µL cap at 12–111° is 1.6–4.6 mm across, not the 6–14 mm stated; Figs. S6–S8 show 8–41 mm. Ratios and conclusions are unaffected.

### A-12: Replicates and ±0.1 uncertainty

**Check.** The figures plot means only, and the origin of ±0.1 is not given.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 caption
- **Would settle it:** The three replicate values per condition, or error bars.
- **Summary:** No individual values, error bars or derivation of ±0.1 are shown.

## Group A summary

- Verdicts: 2 Supported, 6 Partially Supported, 1 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-08
- Registry changes made in this phase: none
