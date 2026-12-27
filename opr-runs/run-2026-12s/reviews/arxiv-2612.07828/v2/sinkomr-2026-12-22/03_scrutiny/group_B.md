# Phase 3: Group B, LCMO trilayer

### B-01: Where the symmetry breaking comes from

**Claim (verbatim).** "epitaxial La2/3Ca1/3MnO3 (LCMO) thin films and bulk hexagonal cobalt single crystals—where the symmetry breaking arises respectively from the epitaxial plane and from a simple choice of crystallographic cutting plane" (p. 2)

**Internal evidence.** The sample is a CaRuO3/LCMO/CaRuO3 trilayer (SI I). Only an out-of-plane 2θ scan is shown; layer thicknesses, in-plane symmetry and twinning are not given, and the film's point group is never stated.

**Literature.** The study the paper cites as [40] reports, for this trilayer family, a monoclinic P21/m LCMO layer and attributes the mirror breaking to the CaRuO3 buffer layers, not to the plane alone [C-002]. [34], cited at this sentence, concerns high-TC ferromagnetism in CaRuO3/LCMO superlattices; its abstract says nothing about symmetry breaking or cutting planes [C-006].

**Alternatives.** Not applicable.

**Standard practice.** The symmetry of the measured film should be established (P-27).

**Strongest reading.** The LCMO layer plausibly has low enough symmetry, on evidence that lies in another preprint.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI I; C-002; C-006
- **Would settle it:** Thicknesses, reciprocal-space maps and the point group of the measured trilayer, stated in this paper.
- **Summary:** The film's symmetry is not established here, and the related study credits the buffer layers.

### B-02: H-odd loop tracking M

**Check.** Fig. 2b shows a square loop, about +5.0 and −4.0 nV/K (±0.3), switching near the fields of the SQUID loop.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The hysteretic odd signal and its correspondence with M are plain in Fig. 2b.

### B-03: 4.5 nV/K at 95 K

**Claim (verbatim).** "the magnitude of the IPANE in LCMO at ∼ 95 K is estimated to be SIPANE = 4.5 nV/K" (p. 2)

**Internal evidence.** (5.0 − (−4.0))/2 = 4.5 nV/K, and Fig. 3d gives 4.5 at 95 K. No uncertainty is given, and the sample dimensions are absent. The stated definition S_xy = −V_y/ΔT_x (p. 2) lacks the width and length factor E_y/∇T_x = (V_y/w)/(ΔT_x/l); Fig. 2c, plotted as field against gradient, has a slope (102 nV/mm)/(15.2 K/mm) ≈ 6.7 nV/K that matches Fig. 3d, so the factor was probably applied.

**Literature.** None needed.

**Alternatives.** See B-04, B-05.

**Standard practice.** An uncertainty including geometry and thermometry is expected (P-3 to P-5).

**Strongest reading.** About 4.5 nV/K, uncertainty unstated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2, Fig. 2b-c
- **Would settle it:** Dimensions, the formula actually used and an uncertainty budget.
- **Summary:** The number follows from the loop but has no uncertainty, and the printed formula omits the geometry factor.

### B-04: No remanent Mz

**Claim (verbatim).** "since the out-of-plane direction is a hard axis[40], Mz shows no resolvable remanence at zero field (Fig. S3(c)), inconsistent with the H-odd hysteresis in Fig. 2b." (p. 3)

**Internal evidence.** Fig. S3c shows straight lines over ±300 Oe on a scale bar of 0.5 memu, against an in-plane remanence near 0.3 memu. No resolution is stated, and the out-of-plane ANE coefficient of this film is not reported, so the M_z needed to make 4.5 nV/K is unknown. Calculation: a tilt ψ gives M_z = M_s sin ψ; for ψ = 1°, about 0.005 memu, which this plot cannot show. Speculative: with an out-of-plane coefficient S⊥, the tilt needed is asin(4.5 nV/K / S⊥), e.g. 2.6° for S⊥ = 0.1 µV/K and 0.26° for 1 µV/K.

**Literature.** [40] reports negligible out-of-plane magnetization at 10 K [C-002].

**Alternatives.** A small canting locked to the in-plane moment would be hysteretic with the same coercive field. Demagnetization of a thin film strongly opposes it.

**Standard practice.** A quantitative bound: resolution of M_z times S⊥ (P-8).

**Strongest reading.** No out-of-plane remanence is visible at the plot's resolution.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S3c; C-002
- **Would settle it:** The film's out-of-plane ANE coefficient and a numerical upper bound on remanent M_z.
- **Summary:** Large canting is unlikely, but no bound is given that excludes a sub-degree to degree tilt.

### B-05: Out-of-plane gradient negligible

**Check.** With M ∥ y, ∇T_z gives a field along x, orthogonal to the y probes (correct), and S_xx shows no odd switching on a 10 nV/K scale. For M ∥ x the same leakage would enter E_y, but it follows cos θ, and the signal peaks near θ = 100°; the fitted cos component is about 1.3 nV/K against 7 nV/K (calculation from Fig. 2d). So leakage cannot be the main signal at M ∥ y; "negligible" at the 1 nV/K level for all angles is less certain.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S3b,d; Fig. 2d
- **Summary:** Geometry and angular phase both rule out heat leakage as the source of the y-axis remanent signal.

### B-06: Ey against gradient

**Check.** Fig. 2c is linear over 1 to 15 K/mm. The sample warms by about 30 K across the series, over which Fig. 3d varies little.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Linearity is shown.

### B-07: 360° periodicity

**Check.** Fig. 2d has one maximum and one minimum per turn, and the rotating-field run (Fig. S2) separates a first harmonic from a larger second harmonic.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The dominant component of S_IPANE is first-harmonic, unlike the planar Nernst effect.

### B-08: "Well described by a sinusoid"

**Claim (verbatim).** "The angular data are well described by a sinusoidal fit (gray curve)" (p. 3)

**Internal evidence.** The 13 points of Fig. 2d were taken from the vector graphics (nV/K, θ = 0° to 360°: −2.2, 3.8, 6.4, 6.3, 5.6, 5.6, 3.0, −3.6, −6.0, −6.4, −5.8, −4.9, −2.9). Least squares with a constant and first harmonic gives amplitude 7.2, rms residual 1.0 nV/K. Adding a third harmonic gives amplitude 1.4 nV/K (20% of the first) and rms residual 0.33 nV/K. The plotted error bars are about ±0.7 nV/K. The data are flat-topped: the sinusoid overshoots at 90° and 120° and undershoots at 30° and 180°.

**Literature.** [40] reports that at 10 K the magnetization of this trilayer family does not follow a 2000 Oe field toward the hard axis [C-002].

**Alternatives.** M lagging the field toward the easy axis y, which would flatten the top while the response stays linear in M; a rank-three-in-M (octupolar) term; an extraction artefact. The paper excludes none. The data of Fig. S2 show no clear third harmonic, but their scatter is too large to exclude 20% with confidence.

**Standard practice.** Residuals or a higher-harmonic fit (P-11, P-23).

**Strongest reading.** A first harmonic dominates; a systematic departure of about 20% remains. The period, and the observation, stand; what it means for the mechanism is judged in B-11.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d
- **Would settle it:** Fig. 2d with residuals and M(θ) measured at the same field and temperature.
- **Summary:** A systematic third harmonic of about a fifth of the signal exceeds the error bars.

### B-09: IPANE observed in LCMO

**Claim (verbatim).** "we observe the in-plane ANE in two contrasting platforms whose conversion planes satisfy the required symmetry breaking." (Abstract; this block judges the LCMO half, C-05 the cobalt half)

**Internal evidence.** An odd, hysteretic transverse signal with in-plane field (Fig. 2b), loops at many temperatures that close near T_C (Fig. 3), linearity in gradient (Fig. 2c), a dominant first angular harmonic (Fig. 2d) distinct from a second harmonic (Fig. S2). The remanent-state difference removes M-even pickup.

**Literature.** The same trilayer family shows an in-plane anomalous Hall effect [C-002], and an independent group reports in-plane ANE in SrRuO3 [C-001].

**Alternatives.** Planar Nernst and magneto-Seebeck: excluded by parity. ∇T_z: excluded as the main source (B-05). Canted M_z: not quantitatively bounded (B-04), unlikely to be large in a thin film with in-plane easy axis. Conversion of the Seebeck voltage by an in-plane Hall angle is part of the thermopower tensor and counts as the effect.

**Standard practice.** One film is shown; a reference plane where the effect is forbidden is absent for LCMO (P-6, optional given the parity and angle tests).

**Strongest reading.** As written for LCMO.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3, S2, S3
- **Summary:** An in-plane-magnetization-odd Nernst signal is convincingly shown in the trilayer.

### B-10: Coercive fields

**Claim (verbatim).** "The coercive fields extracted from these loops show excellent agreement (Fig. 3c), confirming the in-plane M ⃗ origin of the IPANE signal." (p. 3)

**Internal evidence.** Fig. 3c: both fall from about 105-110 Oe to 30 Oe; the transport values lie 5 to 10 Oe higher over much of 70-190 K. Loop temperatures differ by a few kelvin between the two sets.

**Literature.** None needed.

**Alternatives.** Any moment component that reverses with the in-plane moment, a canted M_z included, has the same H_c.

**Standard practice.** Agreement of H_c shows the signal follows the magnetic reversal (P-17).

**Strongest reading.** The signal is magnetic and follows the reversal of the film.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Would settle it:** The bound asked for in B-04.
- **Summary:** Matching coercivity shows magnetic origin, not which component of M is responsible.

### B-11: Dipolar-anisotropy origin

**Claim (verbatim).** "The angular dependence of SIPANE exhibits a periodicity of 360◦ , consistent with a dipolar-anisotropy origin of the IPANE response." (Fig. 2 caption)

**Internal evidence.** The paper means the symmetric Q_ij. A 360° period is also given by the antisymmetric (toroidal) part of p. 5. There is also a third harmonic (B-08).

**Literature.** [40] reports monoclinic P21/m for the LCMO layer, with the two-fold axis along [001] = x [C-002]. That point group has one axis and one mirror, which by the paper's p. 5 criterion [C-004] allows d along x, in the conversion plane; its contribution M_x d_y − M_y d_x = −M_y d_x enters the same channel as Q_yz M_y.

**Alternatives.** Symmetric dipole, toroidal dipole and octupole are not separated by anything measured. The authors can reply that the caption says only "consistent with" and p. 5 that the experiments concern the symmetric part; the latter is stated, not tested, and p. 3 concludes that the effect was observed guided by the symmetric-dipole rules.

**Standard practice.** Separating tensor parts needs other planes or current directions (P-27, P-8).

**Strongest reading.** The dominant response is linear in the direction of M (rank one), of symmetric or toroidal type.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; p. 5; C-002; C-004
- **Would settle it:** Angular scans with ∇T along both in-plane axes and on a second orientation, with harmonic analysis.
- **Summary:** First-harmonic dependence does not single out the symmetric dipole in this monoclinic film.

### B-12: Second harmonic twice the first

**Check.** The curves of Fig. S2 give 0.54 µV and 0.265 µV, ratio 2.0.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced from the figure.

### B-13: Maximum and low-temperature decrease

**Check.** Fig. 3d rises from 0.6 nV/K near 237 K to about 6.4 near 158 K and falls to 2.8 at 72 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown directly in Fig. 3d.

### B-14: Consistency with Mott relation

**Claim (verbatim).** "consistent with the behavior expected from the Mott relation" (p. 3)

**Internal evidence.** No resistivity, Hall data or fit is given. The Mott relation links the ANE to the energy derivative of the conductivity; it implies vanishing as T → 0 but does not predict a turnover near 158 K without those data.

**Literature.** [44]-[46] were not opened and nothing here rests on them.

**Alternatives.** Changes of resistivity, anisotropy or M reorientation with temperature.

**Standard practice.** A Mott-relation analysis uses measured ρ_xx and the anomalous Hall response (P-14).

**Strongest reading.** A decrease toward low temperature is not surprising.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Would settle it:** Mott analysis with measured resistivity and in-plane Hall data.
- **Summary:** No quantitative comparison is made.

## Group B summary

- Verdicts: 7 Supported, 6 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-09
- Registry changes made in this phase: none
