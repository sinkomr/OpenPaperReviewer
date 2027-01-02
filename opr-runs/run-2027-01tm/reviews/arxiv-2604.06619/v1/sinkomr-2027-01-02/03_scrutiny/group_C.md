# Phase 3: Group C, Hall transport data

### C-01: Ordinary Hall in the paramagnet

**Check.** Fig. 3e-h: all 400 K traces are linear with positive slope and no visible anomalous step.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III, Fig. 3e-h
- **Summary:** The 400 K traces are straight lines with positive slope.

### C-02: Carrier sign

**Check.** The 400 K slopes are positive. Below TC the 50 nm panels (C-04) would need a negative R0. In a multiband Pt-rich metal the sign of a single-band R0 does not identify one carrier type.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III
- **Would settle it:** Per-temperature R0 values with fit ranges.
- **Summary:** Positive in the paramagnet; the ferromagnetic 50 nm panels are inconsistent with a positive R0.

### C-03: Carrier density

**Check.** No 10 K rho_yx(H) and no R0 values are in the main text. At 10 K the ordinary term would be about 0.01-0.02 uOhm cm at 3 T, small against an anomalous 0.25-0.34 uOhm cm, so the value is sensitive to how the loop is saturated.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III
- **Would settle it:** Fig. S12 with the raw 10 K traces and fit windows.
- **Summary:** The 10 K Hall slopes are only in the missing supplement.

### C-04: Extraction of rho_A

**Claim (verbatim).** "The AHR ρAyx of MnPt3 films was extracted simply by subtracting the linear term." (Sec. III, Fig. 3e-l)

**Internal evidence.** Digitized at +2.9 T for 50 nm (+/-0.01 uOhm cm): total (Fig. 3g) 0.410 at 200 K and 0.159 at 300 K; anomalous (Fig. 3k) 0.470 and 0.196. Both total traces still rise with field, so subtracting that slope gives about 0.35 and 0.07, against 0.47 and 0.196 plotted. The 100 K pair is also inconsistent (0.442 total, about 0.455 anomalous). For 20, 30, 70 nm the totals exceed the anomalous values; 20 and 30 nm differ from a straight-line intercept by about 0.04 at 100-200 K. Fig. 4a repeats the Fig. 3k values (0.47 at 200 K, 0.19 at 300 K).

**Defence (Phase 7).** A negative R0 would not rescue it: the total traces rise at high field. Phase 7 re-read Fig. 3g and 3k at 600 dpi and obtained the same values within 0.005.

**Literature.** Tian et al. take rho_ah as the zero-field extrapolation of the high-field data (C-002).

**Alternatives.** A plotting or file mix-up in Fig. 3g, a different sample or run in one panel, or an undisclosed extra processing step. The preprint does not let a reader choose.

**Standard practice.** rho_A must follow from the raw rho_yx (P-9, P-4).

**Strongest reading.** The 50 nm Hall data as displayed are not self-consistent; whether the 10-60 K values used in the fits are affected cannot be told, since those traces are not in the main text.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3g, 3k, 4a; C-002
- **Would settle it:** The raw 50 nm rho_yx(H) at all temperatures and the subtraction applied to each.
- **Summary:** For 50 nm, the plotted anomalous resistivity exceeds the total one at 200 and 300 K, which the stated subtraction with positive R0 cannot give.

### C-05: Maximum of rho_A

**Check.** Fig. 4a: maxima at or near 150 K; for 20 and 30 nm the 100 and 150 K points are nearly equal.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III, Fig. 4a
- **Summary:** Fig. 4a shows a broad maximum between 100 and 200 K in all films.

### C-06: rho_A with thickness

**Check.** At 150 K the values 0.33, 0.42, 0.49, 0.51 uOhm cm rise with thickness. At 250 K 50 and 70 nm coincide; at 300 K 50 nm reads 0.19 and 70 nm 0.145.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III, Fig. 4a
- **Would settle it:** Restrict the statement to T below about 200 K.
- **Summary:** True up to about 200 K; at 300 K the 50 nm film exceeds the 70 nm film.

### C-07: Saturation of AHC

**Check.** Fig. 4b: 20 nm goes from about 215 at 100 K to 268 at 10 K (+25 %), 70 nm from 361 to 419 (+16 %). The rise is continuous; flattening is clear below about 40 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III, Fig. 4b
- **Would settle it:** Say saturation sets in below about 40 K.
- **Summary:** It still rises 16-25 % between 100 and 10 K and flattens only below about 40 K.

### C-08: AHC at 10 K

**Claim (verbatim).** "The σAxy reaches 268, 349, 371, and 419 Ω−1 cm−1 at T = 10 K for the 20-, 30-, 50-, and 70-nm-thick MnPt3 films, respectively." (Sec. III, Fig. 4b)

**Internal evidence.** a1/rho_xx0 + b1 gives 268.5, 349.8, 371.7, 419.1 S/cm, matching the text. No uncertainties from thickness or Hall-bar geometry are given, and the Pt cap is not discussed.

**Literature.** None needed.

**Alternatives.** Conduction in the 4 nm Pt cap would shunt more strongly in thinner films and could bias the thickness trend; it is not estimated.

**Standard practice.** Error bars including geometry (P-2).

**Strongest reading.** The values as extracted. The 50 nm panels at 100-300 K are inconsistent (C-04); the 10 K traces are not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Fig. 4b
- **Summary:** The values match Fig. 4b and close with Table I.

### C-09: Hall angle dependence

**Check.** Above about 150 K the two fall together. Below, Fig. 4c shows a broad maximum near 80-100 K while Fig. 4b rises monotonically.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III, Fig. 4c
- **Would settle it:** Reword.
- **Summary:** The angle has a maximum near 80-100 K; the conductivity does not.

### C-10: Largest Hall angle

**Check.** Fig. 4c: 70 nm reaches about 0.74 degrees. At 10 K, atan(419 x 28.47e-6) = 0.68 degrees, as plotted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III, Fig. 4c
- **Summary:** Fig. 4c shows about 0.74 degrees for 70 nm near 80-100 K.

### C-11: AHE tracks magnetism

**Claim (verbatim).** "All the anomalous Hall transport properties of MnPt3 films, including the resistivity, conductivity, and angle, exhibit a strong correlation with their magnetic properties." (Abstract; Sec. IV)

**Internal evidence.** Fig. 3: rho_yx^A(H) has the shape of M(H); Fig. 4: all three quantities go to zero between 300 and 400 K where the order is lost. The temperature dependence of rho_A also reflects resistivity, as the paper says. No quantitative scaling against Ms is in the main text.

**Literature.** Standard for ferromagnets.

**Alternatives.** None needed for a correlation statement.

**Standard practice.** A plot against Ms(T) would make it quantitative; optional.

**Strongest reading.** The claim as written, qualitatively. The 50 nm inconsistency (C-04) affects magnitudes, not this.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Abstract; Sec. IV
- **Summary:** The Hall loops follow M(H) and the anomalous signal vanishes above TC.

## Group C summary

- Verdicts: 5 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-04, C-08
- Registry changes made in this phase: none
