# Phase 3: Group C, hcp cobalt crystals

### C-01: Crystal quality from XRD

**Claim (verbatim).** "High crystal quality is confirmed by XRD (Fig. 4b)." (p. 3)

**Internal evidence.** A single θ-2θ (0002) peak on a linear intensity scale.

**Literature.** None needed.

**Alternatives.** A mosaic or twinned crystal can give the same scan.

**Standard practice.** Rocking curve or pole figure.

**Strongest reading.** The surface is oriented along (0001).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Would settle it:** A rocking-curve width.
- **Summary:** The scan shows orientation, not crystal quality.

### C-02: S2 orientation by XRD

**Check.** Calculation with a = 2.507 Å, c = 4.069 Å (recalled hcp Co values): (01-12) has 2θ ≈ 62.5° (Cu Kα) and lies 43° from (0001); 62° − 43° ≈ 20°, matching the caption.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d,e
- **Summary:** Reflection and tilt are self-consistent.

### C-03: Order of magnitude below the out-of-plane ANE

**Check.** The high-field line of the H ∥ z trace in Fig. 4f extrapolates to about 0.27 µV/K, about 17 times the in-plane intercept.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The ratio of the two plotted intercepts agrees with the statement.

### C-04: S1 shows no in-plane odd signal

**Claim (verbatim).** "no H-odd signal is observed for in-plane fields (H ∥ x or y). This absence of IPANE is consistent with symmetry" (p. 3)

**Internal evidence.** The in-plane traces of Fig. 4c are raw, dominated by an even part of up to 0.1 µV/K, whereas the S2 H ∥ x trace of Fig. 4f is exactly odd (antisymmetrized). The S1 points were read from the vector graphics and antisymmetrized here. H ∥ x: odd part −0.007 µV/K at 3 T, +0.010 at 8.8 T; a line fitted above 3 T gives intercept −0.017 µV/K (−0.013 to −0.021 for other windows). H ∥ y: up to 0.022 µV/K at 8.8 T, intercept about −0.010. So the paper's own procedure, applied to the forbidden geometry, returns values as large as the S2 result (+0.016). The low-field behaviour does differ: S1 has no positive cusp.

**Literature.** None needed.

**Alternatives.** Drift and imperfect cancellation of the large even background; misalignment.

**Standard practice.** Null and signal samples processed alike, with the noise floor stated (P-6, P-24).

**Strongest reading.** S1 shows no S2-like cusp, and no odd signal larger than about 0.02 µV/K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c, Fig. 4f
- **Would settle it:** Antisymmetrized S1 data on an expanded scale, fitted like S2, with repeat scatter.
- **Summary:** The null is limited at the level of the claimed effect.

### C-05: IPANE present in cobalt

**Claim (verbatim).** "Crucially, for H ∥ x, an H-odd signal is also observed, indicating the presence of the IPANE in cobalt." (p. 3)

**Internal evidence.** The odd signal is real: a cusp near 0.75 T, a high-field line with intercept 0.016 and slope −0.011 µV/(K T), 360° angular dependence, reversal on flipping, survival under ±2° tilts, absence for H ∥ y. Reading it as IPANE assumes M, and ∇T, lie in the conversion plane.

*Canting.* The c axis (easy axis) is 62° from the normal and, because y ∥ [-2110], lies in the x-z plane, leaning toward +x in Fig. 4d. Anisotropy pulls M out of plane, giving M_z odd in H, falling roughly as 1/H, with the ordinary out-of-plane ANE along y. Single-domain model (this review): E = K1 sin²α + K2 sin⁴α + (μ0/2) M_s² N_z m_z² − μ0 H M_s m_x; α from c; K1 = 0.41, K2 = 0.14 MJ/m³ [C-013]; M_s = 1.42 MA/m [C-003]; signal = 0.266 µV/K × m_z (H ∥ z intercept, Fig. 4f). Thin plate (N_z = 1): M tilts 3° at 3 T; intercept of a line fitted above 3 T is 0.016 µV/K, as measured, same sign. N_z = 0: 0.024; halved constants: 0.009-0.013. The term vanishes for S1 and H ∥ y, follows cos θ and reverses on flipping.

*Thermal anisotropy.* In a tilted uniaxial crystal κ_xz ≠ 0, so heat along x also gives ∇T_z, and the ordinary ANE of M_x then appears along y. ∇T_z/∇T_x ≈ 0.06 would equal the signal. It too reverses on flipping, unlike the mounting leakage SI IV considers. Its size and sign depend on cobalt's κ anisotropy, not checked here; it could add or subtract.

**Authors' strongest reply.** (i) The inset shows M saturated along x: it measures M_x, which a 3° tilt changes by 0.1%. (ii) ±2° tilts move the intercept only −25%/+9%: the direction matches the model, but using their average size as calibration, canting is about two thirds of the intercept (one third to all, one side at a time). (iii) Above 3 T a line plus constant fits no worse. (iv) The intercept is −0.045 µV/K near 110 K (Fig. S6b): canting alone would need a large negative out-of-plane ANE there, which the paper does not report. None fixes how much is IPANE.

**Literature.** No cited source addresses anisotropy canting in this geometry.

**Alternatives.** Canting and ∇T_z (above): not excluded. Non-linear ordinary Nernst effect: not excluded. Misalignment (Fig. S4a) and mounting heat leakage (Fig. S4b): addressed.

**Standard practice.** Measure or compute M_z and ∇T_z and subtract their ordinary ANE (P-8, P-26).

**Strongest reading.** S2 shows an in-plane-field-odd Nernst signal that saturates with the sample, in addition to a linear term. That is a transverse signal from an in-plane field; it is not shown to come from in-plane magnetization.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 4d, Fig. 4f, SI IV, SI V; C-013
- **Would settle it:** M_z(H) for H ∥ x on S2 and κ anisotropy (or a second gradient sensor), with their ANE subtracted.
- **Summary:** An out-of-plane M component, and possibly an out-of-plane gradient, give terms comparable to the signal that the controls do not remove.

### C-06: Value 0.017 µV/K

**Claim (verbatim).** "we fit the odd-symmetrized Sxy in the saturated regime (above 3 T) and obtain SIPANE ≈ 0.017 µV/K from the zero-field intercept" (p. 3)

**Internal evidence.** Reproduced: 0.0158 µV/K above 3 T, 0.015-0.018 for windows starting at 1.5 T or higher. No uncertainty is quoted. The intercept is model-dependent (C-05) and the S1 null returns intercepts of like size (C-04).

**Literature.** [47] on Co domains was not read [C-012]; nothing rests on it.

**Alternatives.** As C-05.

**Standard practice.** Model uncertainty and a systematic floor (P-3, P-11, P-26).

**Strongest reading.** The high-field intercept of the odd trace is about 0.016-0.017 µV/K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-05
- **Basis:** paper: Fig. 4c, Fig. 4f
- **Would settle it:** As C-05.
- **Summary:** The intercept is reproducible, but its identification as S_IPANE is not established.

### C-07: Null for H along y in S2

**Check.** The antisymmetrized H ∥ y points of Fig. 4f give intercept about −0.001 µV/K, with a small linear term reaching −0.007 at high field; consistent with zero at the level of a tenth of the H ∥ x intercept. Figs. S5b shows flat 90° and 270° traces.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4f, Fig. S5b
- **Summary:** The symmetry-forbidden direction of S2 shows no saturating odd signal.

### C-08: In-plane ordinary Nernst effect

**Check.** The H ∥ x odd trace is linear above 3 T with slope −0.011 µV/(K T), reverses on flipping and follows cos θ (Fig. S5c). Anisotropy canting alone contributes only about −0.001 µV/(K T) of that slope.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4f, Fig. S5c
- **Summary:** A large field-linear odd term for in-plane field is clearly shown.

### C-09: Agreement with the anisotropy estimate

**Claim (verbatim).** "consistent with an estimate based on the anisotropy of Qij" (p. 3)

**Internal evidence.** 17857 G × (0.96 − 0.28)×10⁻¹¹ V/(K G) × sin 62° cos 62° = 0.050 µV/K, three times the measured value (stated on p. 12). Signs are not compared.

**Literature.** 0.96 and 0.28 are computed intrinsic-plus-side-jump values [C-003], not measurements; the same source's table gives measured Co values near 1.8 to 2.2 in the same units, about two to eight times the computed ones.

**Alternatives.** Order-of-magnitude agreement would also follow for canting (C-05).

**Standard practice.** An estimate should carry its uncertainty and sign (P-17).

**Strongest reading.** The value is of the order a computed anisotropy would allow.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI V; C-003
- **Would settle it:** Measured Q along c and in the basal plane on the same cobalt stock.
- **Summary:** A factor-of-three agreement with an uncertain theoretical input, without a sign check.

### C-10: Angular dependence in S2

**Claim (verbatim).** "The 360◦ angular dependence of the IPANE in S2 (Fig. S5(c)) further supports its dipolar origin." (p. 3)

**Internal evidence.** The period is clear. Read from Fig. S5c (±0.001): +0.014 at 0° and +0.011 at 360°, the same direction, differing by more than the error bars of about 0.001; −0.004 at 90°, where symmetry forbids a signal and the trace in S5b is flat.

**Literature.** An independent study treats one-fold in-plane signals as hard to tell from extrinsic out-of-plane contributions [C-001].

**Alternatives.** Canting toward c also follows cos θ (C-05).

**Standard practice.** Error bars that cover repeatability (P-23).

**Strongest reading.** The extracted intercept has a first-harmonic dependence with repeatability near 0.003-0.004 µV/K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S5b,c; C-001
- **Would settle it:** Repeat angle scans with realistic uncertainties.
- **Summary:** The period holds but does not discriminate, and the error bars understate the scatter.

### C-11: Tilt control

**Claim (verbatim).** "demonstrating that the conventional ANE from out-of-plane magnetization is not the dominant source of the signal." (SI IV)

**Internal evidence.** Same polarity at ±2° excludes a misalignment below about 2° as the sole source. It does not address M_z set by the crystal's anisotropy (3° at 3 T in the C-05 model), on which the field tilt is a perturbation. The intercept moves by −25% and +9% (Fig. S4a), in the direction the model predicts; calibrated on that change, canting could be most of the intercept.

**Literature.** None needed.

**Alternatives.** Anisotropy canting (C-05).

**Standard practice.** A control must be able to remove the alternative (P-8).

**Strongest reading.** Accidental misalignment within a few degrees is not the main source.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S4a, Fig. 4d
- **Would settle it:** As C-05.
- **Summary:** The test covers misalignment, not the out-of-plane magnetization from crystalline anisotropy.

### C-12: Flip control

**Claim (verbatim).** "indicating that the measured H-odd signal is dominated by IPANE rather than by a conventional ANE induced by out-of-plane heat leakage." (SI IV)

**Internal evidence.** Reversal on flipping (Fig. S4b) argues well against ∇T_z, which would keep its sign. It does not make the signal IPANE: most of it at high field is the linear term, and canting also reverses. Magnitudes at 7 T differ (0.058 and 0.078 µV/K).

**Literature.** None needed.

**Alternatives.** Canting (C-05); ordinary Nernst; ∇T_z from anisotropic thermal conductivity, which reverses on flipping (C-05).

**Standard practice.** P-25.

**Strongest reading.** Heat leakage set by the mounting is not the dominant source.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S4b
- **Would settle it:** As C-05.
- **Summary:** It excludes mounting heat leakage but not other contributions that reverse on flipping.

### C-13: Temperature dependence in S2

**Check.** Fig. S6b shows a sign change between 233 and 258 K, a minimum of −0.045 µV/K near 112 K and smaller magnitude below. These are intercepts from the C-05 model; the statement is about the extracted quantity. A canting explanation at low temperature would need the out-of-plane ANE to be negative there, which the paper does not report either way.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S6b
- **Summary:** The extracted intercept behaves as stated; its interpretation is judged in C-05.

## Group C summary

- Verdicts: 5 Supported, 6 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: none
