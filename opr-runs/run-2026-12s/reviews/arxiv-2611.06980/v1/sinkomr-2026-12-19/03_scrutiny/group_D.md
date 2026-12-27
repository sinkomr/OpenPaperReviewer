# Group D: Comparison with the measurements

Values read from Figs. 7 and 8 are given with their reading uncertainty (±0.1 MA/m, ±0.03 T for Fig. 7; ±0.002 T for Fig. 8).

### D-01: The model reproduces the measured loops up to 30°

**Claim (verbatim).** "The model is compared to measurements taken from an NdFeB magnet and reproduces the measured loops for field inclinations of up to 30° from the easy axis." (Abstract; Sec. IV; Conclusion)

**Internal evidence.** Fig. 8 gives the RMSE of j as 0.039, 0.040 and 0.070 T at 0°, 15° and 30°, which is 3.0%, 3.0% and 5.3% of the easy-axis Js of 1.314 T (calculation: 0.039/1.314 = 2.97%, 0.040/1.314 = 3.04%, 0.070/1.314 = 5.33%). In Fig. 7 the model curves overlap the measured ones at 0° and 15° in the switching region and differ at high field by about +0.02 to +0.04 T; at 30° the model lies about 0.02–0.05 T above the measured branch in the high-field part. The B–H loops of Fig. 9 overlap at 0° and 30° on a ±4 T scale, in which μ0h reaches 2.5 T; that scale hides J differences of 0.05 T (D-04). The loops are of one magnet, one measurement per angle.

**Literature.** None is cited for the comparison.

**Alternatives.** (a) The agreement is the result of fitting: 14 free parameters (8 axis parameters, 4 exponents, 2 pinning values; C-03) describe seven loops, and the exponent n_Js = 0.2000 puts the saturation polarization at 1.42 T already at 15° (C-01). The paper says so in Sec. IV ("not how well it can predict conditions it has not encountered before") but the abstract and the conclusion do not. (b) The new elements are not isolated: with κ_hard/κ_easy = 0.9127 the effective pinning varies by 2.4% between 0° and 30° (κ_d = 989.7 to 965.8 kA/m; calculation), and the paper shows no fit with κx = κy. An ellipsoid with the ratio 0.9127 therefore cannot be shown, from these loops, to matter for the 0°–30° agreement. (c) Without a measurement uncertainty or a repeat, an RMSE of 0.04–0.07 T cannot be set against noise (P-3, P-21). (d) "Reproduces" has no acceptance criterion, and the RMSE rises steadily with angle with no step at 30° or 45° (0.070 → 0.113 T; the text says "above 45°" yet 45° is already 0.113 T).

**Standard practice.** A model claimed to reproduce data should be tested on data not used for the fit and compared with the simpler model it extends (P-6, P-19, AH-3), with measurement uncertainty shown (P-3). None of these is done; the first is acknowledged.

**Strongest reading.** A fitted model with 14 parameters describes the J–H loops of one NdFeB magnet at 0°, 15° and 30° to an RMSE of 0.04–0.07 T (3–5% of Js). That the anisotropic pinning or the update formula is responsible is not shown, and the agreement is a fit, not a prediction.

**Phase 7 re-rating (defence pass).** First rated Partially Supported / Major. The authors' reply: the claim is that the model "reproduces the measured loops" up to 30°, which Figs. 7 and 8 show (RMSE 0.039, 0.040, 0.070 T, 3–5% of Js, curves overlapping in the switching region), and which says nothing about prediction or about which ingredient is responsible; the paper itself states the limitation the review raises: "The model shows how well it can represent the measured behavior, not how well it can predict conditions it has not encountered before. This is because the same data are used for both fitting and comparison" (Sec. IV, p. 4), it counts the parameters ("12 parameters in total", Sec. IV, plus two pinning values, Table II), and it reports the failure above 45° (Fig. 8, Conclusion: "Deviations remain at larger angles"). A limitation the paper states is at most Minor unless the conclusions ignore it, and the Conclusion's "reproduces the measured loops up to 30°" does not claim prediction. The remaining points (no measurement uncertainty to set the RMSE against, no isotropic-pinning control, "reproduces" without an acceptance criterion) are a missing uncertainty and a missing optional control, which the rubric treats as notes or Minor, after which the claim stands as written. A headline claim that is established as written is Supported. The review's reading of the abstract and Conclusion (they omit the in-sample caveat) is kept as a Minor remark in the synthesis; the role of the ellipsoid is judged in D-05.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Figs. 7–9; Sec. IV, p. 4; Table II; calculation
- **Would settle it:** (the caveats) Fit the same loops with isotropic pinning (κx = κy) and with the ellipsoid, report both RMSEs with the measurement noise, and test the fitted model on loops at an angle or an excitation not used in the fit.
- **Summary:** A 14-parameter fit describes the 0°–30° loops to 3–5% of Js, as the paper says; it is a fit, and no noise level is given.

### D-02: The model deviates above 45°

**Check.** Fig. 8 shows the RMSE of j rising from 0.113 T at 45° to 0.163 T at 90°. Fig. 7 shows the 60°–90° model curves missing the measured steepening at |h| ≈ 1.2–1.9 MA/m and the coercive field at 90° (see C-09). The statement is honest and supported. The boundary is loose ("above 45°" while 45° itself is 0.113 T, close to the 60° value of 0.126 T).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 8 shows the RMSE growing with angle beyond 30°.

### D-03: A possible explanation of the deviation

**Claim (verbatim).** "A possible explanation is that the model does not represent the crystalline anisotropy explicitly: anisotropy enters only through the easy- and hard-axis anhysteretic fits and the pinning ellipsoid." (p. 4)

**Internal evidence.** No test: no calculation or fit isolates it.

**Alternatives.** (a) A single pinning strength per direction gives an effective pinning κ_d(φ) that decreases monotonically from 989.7 to 903.3 kA/m, while the measured switching of the 60°–90° loops occurs at higher |h| than at 0° (Fig. 7), so no single κ_d(φ) of this form can follow the data. (b) In the model j is always along h_rev; the measured polarization along the field may include a component of rotation that the model cannot represent. (c) The loop range used in the fit and the weighting in Eq. (18) are not stated. (d) The measured curves may include demagnetization and eddy-current effects that are not corrected (Topic 1 of the methods review). The paper does not weigh any of these.

**Strongest reading.** The authors suggest that the missing explicit crystalline anisotropy is behind the deviation; nothing shown tests it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, p. 4; Fig. 7
- **Would settle it:** Fit each loop with its own pinning strength and, separately, with a switching-field law that has a minimum; see which removes the 60°–90° misfit.
- **Summary:** A hedged explanation with no test, and alternatives are not considered.

### D-04: Deviations are less visible in b

**Check.** True and trivially so: b = μ0h + j and μ0h reaches 2.5 T at 2 MA/m while the J deviations are 0.1–0.2 T, so on the ±4 T axis of Fig. 9 they shrink; at 60° the difference remains visible. Fig. 9 is a re-plot of the same fit and is not independent evidence of agreement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The B–H plot hides J deviations because μ0h dominates.

### D-05: Angle-dependent switching is incorporated

**Claim (verbatim).** "Uniaxial anisotropy and angle-dependent switching are incorporated via the anhysteresis and geometrically consistent pinning description." (p. 1)

**Internal evidence.** By construction, yes: κ_d(φ) = (cos²φ/κx² + sin²φ/κy²)^(−1/2) gives angle-dependent pinning, and the anhysteresis depends on angle. The size of the effect in the fitted model is 2.4% by 30° and 8.7% at 90° (calculation). The measured loops (Fig. 7) show a much larger and non-monotonic angular dependence of switching: coercive field about ±0.95 MA/m up to 45°, ±0.47 MA/m at 90°, and a rise of the steep switching to |h| ≈ 1.2–1.9 MA/m at 60°–90°. The model does not follow either. No fit with isotropic pinning is shown, so the contribution of the ellipsoid to the angular behaviour of the data is not isolated.

**Literature.** None cited.

**Alternatives.** Most of the angle dependence in the fitted model's loops at 0°–45° comes from the anhysteresis (Fig. 6), not from the pinning ellipsoid.

**Strongest reading.** The model includes angle-dependent switching in its formulation. The fitted amount is small and the data do not show that it captures the measured angular dependence of switching.

**Phase 7 re-rating (defence pass).** First rated Major. The authors' reply: "incorporated via" describes the construction, which the review confirms (κ_d(φ) and Eqs. 15–17); Table II shows κx ≠ κy; and the paper says where the model fails: "For angles above 45°, however, it deviates from the measurements" (Sec. IV, p. 4) and "Deviations remain at larger angles, which calls for further model extensions" (Conclusion, p. 5). A limitation the paper states is at most Minor unless the conclusions ignore it, and they do not. The ellipsoid-versus-sphere control is missing, but the claim is not that the ellipsoid improves the fit, so no conclusion has to change; the caveat is that the fitted pinning effect is small (2.4% at 30°) and the data do not show that the pinning ellipsoid, rather than the anhysteresis, carries the angle dependence at 0°–45°: Minor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table II; Fig. 7; calculation
- **Would settle it:** Fits with κx = κy and with free κ per angle, with the coercive field and switching field of each measured loop tabulated.
- **Summary:** Included by construction; its contribution to the data is not shown, and the measured angle dependence is larger.

### D-06: Recoil lines come from the single-cell model

**Check.** True by construction: inside the ellipsoid h_rev does not move, so j is constant and the b–h slope on reversal is μ0 (calculation from Eqs. 3–4); the recoil lines in Fig. 9 are straight lines connecting the branches. They are a model property, not a result tested against measurement: no recoil or inner loop was measured (Sec. IV, C-05). That they are realistic is not shown; the permeability on recoil is exactly μ0 in this model, which the paper does not discuss.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (3)–(4); Fig. 9; Sec. IV
- **Summary:** True as a model property; not tested against recoil data.

### D-07: Other PM models need a separate recoil description

**Check.** The statement is about [4] (Westerberg et al., 2024), whose record matches [C-004] but whose full text could not be opened; its abstract says that the model "includes all four quadrants of hysteresis loops, recoil lines, and knee points" of the easy and hard directions, and that flowcharts of the modelling logic are given for both directions, which neither confirms nor refutes a switch between a major-loop and a recoil description. The word "many" is not supported by the one citation.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Conclusion, p. 5; C-004
- **Would settle it:** Reading [4] for how it treats recoil.
- **Summary:** The cited source could not be opened.

## Group D summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate (after the Phase 7 re-rating of D-01 and the severity change of D-05)
- Claims that other groups depend on: D-01 (E-01, D-05)
- Registry changes made in this phase: none
