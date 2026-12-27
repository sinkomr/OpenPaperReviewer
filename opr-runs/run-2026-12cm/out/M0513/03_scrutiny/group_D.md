# Phase 3: Group D, Transport measurements

### D-01: Fig. 2b keeps one sign and rises from 20 to 300 K

**Check.** At +2 T the values are -2.0, -2.6, -3.25, -4.0 µΩ cm at 20, 140, 220, 300 K and -2.15 at 400 K. The 2 K value (-2.2) is slightly above the 20 K one, within a small departure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Summary:** Fig. 2b keeps one sign and rises from 20 to 300 K.

### D-02: σxy is flat to 300 K but falls to about 32 S/cm at 350 K and 10 S/cm at 400 K

**Claim (verbatim).** "its intrinsic anomalous Hall conductivity (AHC) remains rigorously temperature-invariant up to the Curie temperature" (Abstract; Results p. 7)

**Internal evidence.** Fig. 3b: 38-40 S/cm from 2 to 300 K, then about 32 (350 K) and 10 (400 K). No uncertainties. The word intrinsic rests on the temperature independence alone (C-05).

**Literature.** Roy et al. report about 170 S/cm at 20 K in polycrystalline Co2TiGe, decreasing with temperature [C-004]; sample dependence this large is not discussed.

**Alternatives.** Scaling with magnetization explains the fall near TC.

**Standard practice.** P-3, P-17.

**Strongest reading.** In this crystal σxy is about 39 S/cm and nearly constant from 2 to 300 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b; C-004
- **Would settle it:** Repeat on further crystals with uncertainties.
- **Summary:** σxy is flat to 300 K but falls to about 32 S/cm at 350 K and 10 S/cm at 400 K.

### D-03: Sxy goes from positive to negative between about 228 and 247 K in the data shown

**Claim (verbatim).** "the anomalous Nernst signal undergoes a sharp polarity inversion across T ≈ 225 K" (Abstract; Fig. 2c,d)

**Internal evidence.** Fig. 2c: +0.02 µV/K at 220 K, -0.40 at 300 K. Fig. 2d crosses zero near 235 K, close to but above the quoted 225 K; the caption of Fig. 2c says between 220 and 250 K. The crossing is smooth, so 'sharp' adds little. One specimen, no error bars.

**Alternatives.** A thermocouple or field-even offset could move the zero; the odd-in-field loops argue against a pure offset.

**Standard practice.** P-5, P-12.

**Strongest reading.** The anomalous Nernst signal of this crystal changes sign between 220 and 250 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c,d
- **Summary:** Sxy goes from positive to negative between about 228 and 247 K in the data shown.

### D-04: The reviewer's recomputation reproduces the sign of αxy from the plotted ρ and S data

**Claim (verbatim).** "The sign-reversal trajectory persists unabated after this full tensor transformation, definitively ruling out spurious artifacts from longitudinal thermopower cross-coupling" (Results, p. 8)

**Internal evidence.** Calculation with αxy = Sxy/ρxx - ρxy Sxx/ρxx²: 140 K +0.023 (plotted +0.022); 220 K -0.041 (-0.031); 300 K -0.25 (-0.21); 400 K -0.21 (-0.16) A/(m K). Signs agree; magnitudes agree within about 30%, which reading errors may not fully cover. αxy changes sign near 210 K. The σxy Sxx term is as large as the first term (see D-07).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; Fig. 3d; Ext. Data Fig. 3b,d
- **Summary:** The reviewer's recomputation reproduces the sign of αxy from the plotted ρ and S data.

### D-05: Fig. 3d reaches about -0.78e-3 near 350 K

**Claim (verbatim).** "αxy/T undergoes a steep, monotonic escalation, peaking at ∼ −0.8 × 10−3 A m−1 K−2 near 350 K" (Results, p. 8)

**Internal evidence.** Read -0.78e-3 near 350 K; Ext. Data Fig. 3f gives about 0.83e-3 at 350 K. No uncertainties.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; Ext. Data Fig. 3f
- **Summary:** Fig. 3d reaches about -0.78e-3 near 350 K.

### D-06: Fig. 2d gives -0.63 near 350 K and -0.68 near 370 K

**Check.** Agrees to the one figure quoted; the minimum is nearer 370 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d
- **Summary:** Fig. 2d gives -0.63 near 350 K and -0.68 near 370 K.

### D-07: Sxy mixes two terms of opposite sign here, so its sign can change while ρxy does not, whatever the origin

**Claim (verbatim).** "they are fundamentally incapable of inducing an isolated sign reversal in Sxy without a concomitant sign flip in ρxy . Instead, this decoupling constitutes the smoking-gun experimental signature of the intrinsic Berry curvature mechanism" (Results, p. 7)

**Internal evidence.** From the paper's conversion, Sxy = ρxx αxy + (ρxy/ρxx) Sxx. With the plotted values the second term is comparable to the first; at 220 K Sxy is positive while αxy is negative. An extrinsic αxy is also an energy derivative and need not follow the sign of σxy.

**Literature.** Sign changes of ANE with no sign change of AHE are reported under doping [C-002]; that work also discusses extrinsic contributions.

**Alternatives.** Extrinsic αxy, magnon drag, or cancellation between the two terms.

**Standard practice.** P-11, P-16, P-17.

**Strongest reading.** The different temperature dependence of Sxy and ρxy is compatible with an intrinsic origin.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b,c; Fig. 3c; C-002
- **Would settle it:** Disorder-series scaling of αxy.
- **Summary:** Sxy mixes two terms of opposite sign here, so its sign can change while ρxy does not, whatever the origin.

## Group D summary

- Verdicts: 5 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03
- Registry changes made in this phase: none
