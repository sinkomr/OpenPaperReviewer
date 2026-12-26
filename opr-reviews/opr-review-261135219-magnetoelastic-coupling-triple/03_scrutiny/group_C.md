# Group C: Lattice and octahedral distortions versus temperature

Re-read for this group: Sec. III.B pp. 8–9, Table I, Figs. 4, 6, 7 (Figs. 6 and 7 rendered at 220 dpi). Bond lengths and uncertainties below were recomputed from Table I (Monte Carlo propagation of the quoted standard uncertainties, treating coordinates as independent); the calculation is listed in `07_verification.md`.

### C-01: Negative thermal expansion of c

**Check.** Fig. 4(b) shows (0,0,14) moving to lower angle on cooling; Fig. 6(a) shows c rising from ~28.56 Å at 300 K to ~28.60 Å at 1.5 K in both XRD and PND; Table I agrees (c = 28.581 Å at 250 K SCX, 28.597 Å at 1.5 K PND). The effect is consistent with [54], [55].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: Negative c expansion from the octahedron rotation

**Claim (verbatim).** "The negative thermal expansion of the c lattice parameter is anomalous but can be attributed to the generic impact of the octahedron rotation." (p. 8)

**Internal evidence.** c already grows on cooling from 300 K to 110 K, above TC (Fig. 6(a)), while the outer rotation β grows from ~5° to ~6° (Fig. 7(a)); rigid-octahedron rotation shrinks a and b, and c partly compensates. The correlation is shown; no quantitative estimate links Δβ to Δc.

**Literature.** The abstract of [34] (C-007) confirms that in Sr3Ru2O7 c and the rotation angle both increase on cooling down to ~50 K, as the paper says. [13], [96] not opened.

**Alternatives.** A magnetoelastic contribution (which the paper invokes below T*) cannot explain the expansion above TC; an electronic (orbital) contribution is possible and not separated.

**Standard practice.** An attribution of this kind normally rests on the correlation plus analogy, as here.

**Strongest reading.** The rise of c above TC coincides with the growth of the outer rotation, as in Sr3Ru2O7; the attribution is plausible and hedged ("can be attributed").

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 6(a), 7(a); C-007

### C-03: Anomalies in the derivatives at TC and T*

**Claim (verbatim).** "The negative temperature derivative of the c lattice-constant passes through a maximum at TC , and the average in-plane constant as well as the volume pass trough a minimum with vanishing derivatives around T ⋆ ." (p. 8)

**Internal evidence.** Fig. 6(b), (d), (f) show the derivatives as smooth curves, not point-by-point differences; how they were obtained (polynomial or spline fit, smoothing window) is not stated (P-14). dc/dT shows a broad maximum near 100 K. d((a+b)/2)/dT crosses zero near ~45–50 K and dV/dT near ~58 K. A zero crossing of a smooth derivative is the location of a minimum, not an anomaly in itself; no kink or step at T* is visible in panels (b), (d) or (f).

**Literature.** The abstract of [55] (C-005) reports an anisotropic magnetoelastic response but not the specific features; the paper itself says the agreement is only qualitative.

**Alternatives.** Smoothing can create or remove apparent maxima; nothing shows the TC maximum is robust to the smoothing choice (P-16).

**Strongest reading.** c(T) changes slope near TC; the volume and the mean in-plane parameter have minima near T*, below which V rises (C-04).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(b), (d), (f)
- **Would settle it:** the derivative procedure stated, with point-by-point finite differences shown alongside the smooth curves.

### C-04: Negative volume expansion below T*

**Check.** Fig. 6(e) shows V passing through a minimum near 50–60 K and rising by ~0.2–0.3 Å^3 to 5 K. Table I gives V = 865.00 Å^3 (PND 60 K) and 865.20 Å^3 (PND 1.5 K); the propagated uncertainty is ~0.02 Å^3, so the rise is significant. The coincidence with T* is shown; "coupled to the alignment of magnetic moments" is read as this coincidence in temperature.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-05: Stronger localization below T*

**Claim (verbatim).** "this invar-like effect or the associated lattice elongation indicates that at low temperature the character of magnetic moments changes towards stronger localization and that they more perfectly align vertical to the layers." (pp. 8–9)

**Internal evidence.** No measurement of localization is offered. The ordered moments in Fig. 12 grow smoothly through T* without a step; the in-plane resistivity remains metallic.

**Literature.** The analogy with the SrRuO3 invar effect [37] is cited (not opened).

**Alternatives.** The volume anomaly can arise from ordinary magnetostriction of an itinerant ferromagnet or from the orbital rearrangement the paper itself proposes (F-01), without any change in localization.

**Standard practice.** A localization claim would need e.g. a change in the moment size, in the effective moment, or in spectroscopic signatures.

**Strongest reading.** V rises below T*, as in an invar-like system.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(e), Fig. 12
- **Would settle it:** a measured change of a localization-sensitive quantity at T*.

### C-06: ΔV/V of 12·10^-4

**Claim (verbatim).** "In contrast for Sr2 RuO4 and Sr3 Ru2 O7 , much larger relative volume decrease between room and low temperature is reported of ∆V/V(295K) ∼ 20·10−4 [100] and ∼ 21·10−4 [34], respectively, compared to the value of ∼ 12 · 10−4 in Sr4 Ru3 O10 ." (p. 8)

**Internal evidence.** The paper's own data give a much larger value. From Table I, SCX alone gives V = 868.70 Å^3 at 250 K and 865.89 Å^3 at 90 K, ΔV/V = 32·10^-4 over 250→90 K. Fig. 6(e) shows V ≈ 868.3 Å^3 near 290 K and ≈ 865.0–865.2 Å^3 at low T, ΔV/V ≈ 37–38·10^-4. Neither matches ~12·10^-4, and with ~35·10^-4 the comparison is reversed: Sr4Ru3O10 contracts more, not less, than the two literature values.

**Literature.** The abstracts of [100] (C-006) and [34] (C-007) do not give the comparison numbers; this does not affect the Sr4Ru3O10 value.

**Alternatives.** The value might refer to a different quantity (e.g. the anomaly relative to the Debye fit), but the sentence says "relative volume decrease between room and low temperature".

**Standard practice.** A derived number should be reproducible from the values given (P-4).

**Strongest reading.** Sr4Ru3O10 shows a volume contraction of ~3–4·10^-3 from room temperature to ~60 K, followed by a small expansion below T*.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I (SCX 250 and 90 K); Fig. 6(e)
- **Would settle it:** the calculation behind ~12·10^-4, with the temperatures and data set used.

### C-07: Rotation angles at the two sites

**Claim (verbatim).** "The inner rotation is much larger and almost independent on temperature, α ∼ 10.5◦ , while the outer rotation increases from β ∼ 5◦ at room temperature to 7◦ at 1.5 K." (p. 9)

**Internal evidence.** Fig. 7(a), PND: α ≈ 10.0–10.6° at all temperatures, β ≈ 5.0° (300 K) rising monotonically to ≈ 7.05(9)° (1.5 K, Table I). SCX gives α = 11.06(6)° and 11.31(6)°, β = 5.67(5)° and 6.82(5)° at 250 and 90 K; the qualitative statement holds in both data sets. Two consistency points do not change the verdict: SCX α exceeds PND α by ~0.8–1° at similar temperatures, far outside the error bars and not discussed; and the SCN angles α = 11.49(1)°, β = 7.62(2)° carry uncertainties much smaller than the SCN O1/O2 coordinates (±0.005–0.007) allow, which correspond to roughly one to two degrees (P-20, P-58).

**Literature.** The abstract of [47] (C-003) reports 11.0° (inner) and 5.6° (outer) at ambient conditions, matching the SCX 250 K values.

**Alternatives.** None that would reverse the site difference or the β trend; the SCX–PND offset suggests a probe-dependent systematic error in absolute angles.

**Standard practice.** Two techniques agree on the trend (P-11).

**Strongest reading.** As claimed; absolute angles carry an unexplained ~1° systematic difference between SCX and PND.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7(a); Table I; C-003

### C-08: Outer octahedra elongated, inner slightly flattened

**Claim (verbatim).** "The octahedra in the outer layers are always elongated while the inner ones are only slightly flattened" (Abstract)

**Internal evidence.** Recomputed from Table I: Ru2 (outer) elongation 1.033 (SCX 250 K) and 1.030 (PND 1.5 K); Ru1 (inner) 0.990 (SCX 250 K), 0.9915(9) (SCX 90 K), 0.9921(18) (PND 60 K), 0.9968(17) (PND 1.5 K). These match Fig. 7(d) (Ru2 1.029–1.038; Ru1 0.989–0.997). Both techniques agree.

**Literature.** The paper relates outer-site elongation to Sr2RuO4 [14] (record checked, not opened); not needed for the observation.

**Alternatives.** None for the sign of the distortion: the inner flattening of ~1% is 5σ from unity even at PND precision.

**Standard practice.** Bond lengths from two probes at several temperatures (P-11, P-22).

**Strongest reading.** As claimed.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I; Fig. 7(d)

### C-09: Inner flattening decreases below T*

**Claim (verbatim).** "Upon cooling below T ⋆ , the flattening of the inner Ru decreases, which can be attributed to the enhancement of the c lattice parameter and which implies an increasing c-easy-axis anisotropy in total." (p. 9)

**Internal evidence.** Fig. 7(d) has two points below T* (35 K, 1.5 K). From Table I, the Ru1 elongation changes from 0.9921(18) at 60 K to 0.9968(17) at 1.5 K: a change of 0.0047 ± 0.0025, about 1.9σ. Fig. 7(d) shows no error bars large enough to see, and the caption says "some errorbars are smaller than the symbol size". Between 300 and 110 K the elongation already rises from 0.989 to 0.996 and then falls to 0.992 at 60 K, so the "decrease of flattening below T*" is a recovery from a dip at one temperature (60 K). SCX at 90 K gives 0.9915(9), lower than the PND points at 85 and 110 K.

**Literature.** None needed.

**Alternatives.** Statistical scatter between refinements at different temperatures; nothing in the paper excludes it.

**Standard practice.** A temperature-dependent change should be shown with its uncertainty and on more than two points (P-18, P-20, P-22).

**Strongest reading.** The inner octahedron stays slightly flattened at all temperatures; any change below T* is within ~2σ.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I (PND 60 and 1.5 K); Fig. 7(d)
- **Would settle it:** denser PND temperature points below 60 K with the elongation plotted with its propagated error bars.

### C-10: Additional inner deformation enhanced in the intermediate phase

**Claim (verbatim).** "the inner ones are only slightly flattened and exhibit an additional deformation that becomes significantly enhanced in the intermediate magnetic phase, where this site possesses a finite in-plane ordered moment." (Abstract)

**Internal evidence.** The "additional deformation" is the splitting of the four in-plane Ru1–O1 bonds into two pairs (Fig. 7(b)) and of the O1–O1 edges (Fig. 7(e)). It is fixed by x + y of O1: x + y = 1/2 gives equal bonds. Recomputed from Table I:

| Data set | T (K) | x + y | Ru1–O1 splitting (Å) |
|---|---|---|---|
| SCX | 250 | 0.4997 | −0.002(4) |
| SCX | 90 (intermediate phase) | 0.4998 | −0.002(4) |
| PND | 60 (intermediate phase) | 0.5062 | 0.048(11) |
| PND | 1.5 | 0.5024 | 0.019(11) |

Two observations cut against the claim. First, the SCX refinement at 90 K, inside the intermediate phase and with ~1250 unique reflections and coordinate uncertainties about three times smaller, shows no splitting; it differs from the PND value at 60 K by ~4σ, and from the PND value near 85 K plotted in Fig. 7(b) (~0.04 Å) similarly. Second, Fig. 7(b) shows the largest splitting at 35 K (~2.003 vs ~1.953 Å), below T* ≈ 58 K, where the paper's own model has no in-plane moment. The enhancement at 60 K over 1.5 K is 0.029 ± 0.016 Å, about 1.8σ. The paper does not discuss the SCX/PND disagreement.

**Literature.** No outside source bears on it.

**Alternatives.** (i) A probe-dependent systematic error in the O1 in-plane coordinates (the PND coordinates are refined from powder data with Uiso and correlated profile parameters; the SCX ones from single-crystal data with twin and extinction corrections). (ii) Scatter between independent PND refinements. Nothing in the paper excludes either.

**Standard practice.** A new distortion claimed from one probe is normally checked against the other probe at the same temperature (P-3, P-11, P-20).

**Strongest reading.** The PND refinements give an in-plane Ru1–O1 bond splitting at 35–85 K that is larger than at 110 K and 1.5 K; it is not reproduced by SCX at 90 K, and it is not confined to the intermediate phase.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I (SCX 90 K, PND 60 and 1.5 K O1 coordinates); Fig. 7(b), (e)
- **Would settle it:** a single-crystal refinement (neutron or X-ray) at a temperature between T* and TC and at ~30 K, compared with the same crystal at 110 K, reporting the O1 coordinates and the Ru1–O1 bond lengths with uncertainties.

### C-11: Splitting culminates near T* and vanishes at low T

**Claim (verbatim).** "In the intermediate phase the Ru1-O distances and the O1-O1 octahedron edge lengths exhibit significant splitting that culminates near the lower boundary of the intermediate phase and that becomes suppressed at low temperature." (p. 9)

**Internal evidence.** As in C-10: in Fig. 7(b) the splitting is ~0.015 Å at 110 K, ~0.04 Å at 85 K, ~0.045 Å at 60 K, ~0.05 Å at 35 K and ~0.02 Å at 1.5 K. The maximum is at 35 K, inside the low-temperature phase; suppression appears only at the 1.5 K point. SCX at 90 K shows none.

**Literature.** None.

**Alternatives.** As in C-10.

**Standard practice.** As in C-10.

**Strongest reading.** The PND splitting is larger between 35 and 85 K than at 110 and 1.5 K, with its maximum below T*.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(b), (e); Table I
- **Would settle it:** as for C-10, with additional temperatures between 1.5 and 35 K.

## Group C summary

- Verdicts: 5 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-07 (F-03), C-08, C-09, C-10 (F-01, F-02, F-07)
- Registry changes made in this phase: none
