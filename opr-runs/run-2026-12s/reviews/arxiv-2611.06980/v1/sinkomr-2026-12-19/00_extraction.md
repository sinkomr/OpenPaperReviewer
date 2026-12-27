# Phase 0: Extraction

Scope check: the paper reports measurements (pulsed-field J–H loops of an NdFeB magnet at seven field inclinations, Sec. IV, Figs. 6–9) as well as a model, so it is in scope for this batch and was reviewed. The paper does not say in so many words that the authors made the measurements; the methods paragraph (Sec. IV, p. 4) describes the sample, the 7 T pulse and the instrument as part of the paper's own procedure, and this review treats them that way (see Q-12).

Date read from the system clock at the start of Phase 0: 2026-12-19.

## 1. Bibliographic header

- Title: Energy-Based Anisotropic Hysteresis Modeling for Permanent Magnets
- Authors as printed: Walter Friza, Manfred Kaltenbacher (Institute for Fundamentals and Theory in Electrical Engineering, Graz)
- Venue: arXiv preprint, cond-mat.mtrl-sci, submitted 4 Nov 2026; the arXiv comments field says "6 pages, 9 figures, 2 tables, submitted to the 22nd International IGTE Symposium 2026"
- Identifier: arXiv:2611.06980, version v1 (https://arxiv.org/abs/2611.06980v1); no DOI other than the arXiv-issued one
- Version reviewed: v1 (PDF downloaded 2026-12-19)
- Publicly available: yes
- Notices on the paper: none found. The arXiv abstract page (opened 2026-12-19) shows no correction, withdrawal or retraction notice and no ancillary files.

## 2. Abstract (verbatim)

"Modeling the anisotropic hysteresis behaviour of permanent magnets requires vector hysteresis models capable of representing preferred (easy) magnetization directions. This work extends the energy-based vector play model to anisotropic materials by replacing the spherical pinning region of each particle with an ellipsoid, whose semi-axes represent direction-dependent pinning forces. Special attention is paid to the geometrically consistent adaptation of the update formula for the vector play model. The anhysteretic part of the model is also given an angular dependency. The model is compared to measurements taken from an NdFeB magnet and reproduces the measured loops for field inclinations of up to 30° from the easy axis."

The abstract on the arXiv listing is the same text (it spells "a NdFeB magnet" instead of "an NdFeB magnet").

## 3. Figures, tables and equations

Pages are PDF pages (1 to 6). Values read from plots were read from panels rendered at 400 to 800 dpi; the stated uncertainty is the reading uncertainty only.

- **Eqs. (1)–(5), p. 1–2.** Energy-based model: b = μ0 h + j; h = h_rev + h_irr; vector play update (3) for a scalar pinning force κ; j = J_anh(|h_rev|) h_rev/|h_rev| (4); N superposed pinning particles (5).
- **Eqs. (6)–(8), p. 2.** κ becomes diag(κx, κy, κz); reversible field stays while ‖κ⁻¹(h − h_rev)‖ ≤ 1 (7); the "direct" update (8): h_rev,new = h − κ h_irr/‖h_irr‖ (attributed to [16]).
- **Eqs. (9)–(13), p. 2.** Derivation of the proposed update: (i) h on the ellipsoid surface, (ii) h_rev,new on the line through h_rev,old with direction h − h_rev,old. Result s = 1 − 1/‖κ⁻¹h_irr‖ (12) and h_rev,new = h − h_irr/‖κ⁻¹h_irr‖ (13). Appendix A (Eqs. 19–28, p. 5–6) repeats the algebra. I re-derived (13) from (9)–(10) and found it correct given (i) and (ii).
- **Fig. 1, p. 2.** Sketch of the pinning ellipsoid with semi-axes κx, κy, κz.
- **Fig. 2, p. 2.** One time step in the (hx, hy) plane in A/m, showing h_rev,old, h, and the new h_rev from (13) (green) and (8) (red). Numbers on axes: h ≈ (4, 4) A/m, h_rev,old ≈ (1, 1) A/m. The ellipsoid semi-axes are not stated.
- **Fig. 3, p. 3.** Locus of j (jx, jy in T) for a unidirectional excitation along the hard axis tilted 1° toward the easy axis, κhard/κeasy = 0.1, Nt = 200 and 2000, for (13) and (8). (13): a near-vertical line at jx ≈ +0.01 to +0.02 T (±0.01) up to jy ≈ 1.3 T for both Nt. (8): jx reaches ≈ −1.25 T (±0.05) at jy ≈ 0.1–0.3 T, different paths for Nt = 200 and 2000.
- **Fig. 4, p. 3.** First-quadrant J–H curves for the same excitation. (13): j reaches ≈ 1.2 T (±0.05) at h ≈ 700–1000 kA/m, the same for both Nt. (8): slower rise, different for the two Nt; inset shows steps at h ≈ 100–200 kA/m.
- **Fig. 5, p. 3.** jx at fixed h tilted 1° from the hard axis versus κhard/κeasy from 0 to 1. (13): constant at jx ≈ +0.02 T (±0.01). (8): jx ≈ −0.57 T (±0.02) for ratios from 0 to ≈ 0.95, rising to ≈ 0 at ratio 1. The value of the fixed h is not given.
- **Eqs. (14)–(17), p. 3–4.** Modified Pacejka anhysteresis J_anh(H) = Js sin(arctan(aH + b arctan(cH))) (14); weight w(t) = tⁿ with t = φ/(π/2) (15, 16); each parameter p(t) = p_easy^(1−w) · p_hard^w (17), described in the text as "a convex combination".
- **Table I, p. 4.** Anhysteresis parameters. Easy: Js = 1.314 T, a = 2.070·10⁻³ m/kA, b = 0.9349, c = 2.388·10⁻² m/kA. Hard: Js = 1.471 T, a = 2.246·10⁻⁴ m/kA, b = 7.160·10⁻², c = 9.949·10⁻⁵ m/kA. Exponents n: 0.2000 (Js), 0.2081 (a), 1.741 (b), 2.937 (c).
- **Table II, p. 4.** Pinning parameters: κx = 989.7 kA/m; κy = κz = 903.3 kA/m. Recomputed ratio κhard/κeasy = 903.3/989.7 = 0.9127, as stated in the text. No uncertainties are given for any fitted value.
- **Eq. (18), p. 4.** Least-squares objective summed over 7 angles and all points m of the loops, on polarization J only.
- **Fig. 6, p. 4.** Measured (light) and modelled (dashed) anhysteresis functions j(h), h up to ≈ 5000 kA/m, seven inclination angles. Measured easy-axis plateau ≈ 1.32 T (±0.02); measured 90° reaches ≈ 1.10 T (±0.03) at 5000 kA/m, not saturated. Recomputed from Tables I–II: J(5000 kA/m) = 1.309 T (easy), 1.113 T (hard), agreeing with the plot. Interpolated Js(φ) from Eq. (17) with n_Js = 0.2: 1.314 (0°), 1.422 (15°), 1.439 (30°), 1.450 (45°), 1.458 (60°), 1.465 (75°), 1.471 T (90°).
- **Fig. 7, p. 5.** Measured and modelled J–H major loops, h from −2000 to 2000 kA/m, seven angles. Reading (±0.1 MA/m, ±0.03 T): measured and model loops overlap closely at 0° and 15°; at 30° the model lies slightly above the measured curves in the high-field part (≈ +0.02 to +0.05 T); at 45° the model lies ≈ 0.1–0.2 T above the measured branch between −1000 and +1000 kA/m; at 60°, 75° and 90° the measured curves rise steeply at |h| ≈ 1.1–1.9 MA/m (60° ≈ 1.2, 75° ≈ 1.4, 90° ≈ 1.6 MA/m centre of the rise), whereas all model curves switch near ±0.90–1.0 MA/m or do not switch. Measured 90° curves cross j = 0 at h ≈ ±0.47 MA/m (±0.04, from pixel position of the curve at j = 0); the model's 90° curves cross j = 0 at ≈ ±0.90 MA/m (= κy; first version of this note: ±0.96 MA/m, corrected in Phase 7 by a pixel reading of ±0.88–0.92 MA/m).
- **Fig. 8, p. 5.** RMSE of the fitted j (T) versus φ, read as 0.039 (0°), 0.040 (15°), 0.070 (30°), 0.113 (45°), 0.126 (60°), 0.160 (75°), 0.163 (90°), each ± 0.002. The text does not say over which points of the loops it is computed.
- **Fig. 9, p. 5.** Measured and modelled B–H major loops for 0°, 30°, 60°, 90° with modelled recoil lines, h from −2000 to 2000 kA/m, b spanning ±4 T. At 60° the modelled loop is visibly different from the measured one; at 0° and 30° they overlap at this scale. No measured recoil data are shown.
- **Eqs. (19)–(28), p. 5–6 (Appendix A).** Step-by-step derivation of (13) from (11).

## 4. Methods

Stated in the paper, with pages:

- Sample: "an NdFeB magnet" (p. 4); one material; the number of samples, grade, shape, dimensions, density and temperature are not stated.
- Instrument: "Metis HyMPulse Pulsed Field Magnetometer" (p. 4). Pulse length, field rate, peak field of the measuring pulse, calibration and the way the polarization is obtained are not stated.
- Procedure: seven inclination angles of 0° (easy), 15°, 30°, 45°, 60°, 75°, 90° (hard) between applied field and easy axis. "Prior to each measurement, the sample was magnetized with a 7 T pulse along the measurement direction" (p. 4).
- Sample list: one NdFeB magnet; seven measurement directions; the data shown are J–H loops at all seven angles (Fig. 7), anhysteresis curves at all seven (Fig. 6), RMSE at all seven (Fig. 8) and B–H loops at four angles (0°, 30°, 60°, 90°; Fig. 9). The abstract, methods and conclusion all refer to "an NdFeB magnet" in the singular and are consistent.
- Fit: two stages, each nonlinear least squares on polarization (Eq. 18). Stage 1: anhysteresis, 12 parameters (Js, a, b, c on each axis, plus one exponent per parameter). The target is "the anhysteresis extracted from the measured loops as the mean of the ascending and descending branch fields at equal polarization". Stage 2: pinning ellipsoid semi-axes κx and κy with the anhysteresis fixed; single pinning cell because "the measurements only include the major loop and no inner loops". The same data are used for fitting and for the comparison (p. 4: "not how well it can predict conditions it has not encountered before").
- Numerical examples in Figs. 2–5: time step number Nt = 200 and 2000, κhard/κeasy = 0.1, tilt 1°.
- Statistics: none. No measurement uncertainty, no repeat measurements, no fit uncertainties.

Left unstated that a reader would need:

- Whether h in the plots is the applied field or the field inside the sample, and any demagnetization or shape correction (pulsed-field magnetometers are open-circuit); sample shape and dimensions.
- Pulse duration and eddy-current or viscosity effects in the loops; temperature.
- How the polarization along the field direction is measured, and whether a component of J perpendicular to the field exists and was recorded.
- The loop range used in the fit and in the RMSE (Fig. 6 shows h up to ≈ 5000 kA/m, Figs. 7 and 9 show ±2000 kA/m).
- Bounds, starting values and the optimizer for the fit; the reason for n_Js = 0.2000.
- Parameters used for Figs. 2–5 (absolute κ, anhysteresis, the fixed h of Fig. 5); the anhysteresis there differs from Table I (Fig. 4 reaches 1.2 T at about 1 MA/m at 89° to the easy axis, Fig. 6 and Table I give ≈ 0.3 T at 1 MA/m on the hard axis).
- Which solver or code produced the results.

## 5. Supplementary material

None supplied; none is referred to in the main text. The arXiv abstract page lists no ancillary files.

## 6. Data and code availability

The paper makes no statement about data or code availability.

## 7. Headline claims

1. The pinning region of the energy-based vector play model is replaced by an ellipsoid with direction-dependent semi-axes (Abstract; Sec. III-A). Tier 2.
2. The update formula (13) is "the geometrically consistent generalization" of the isotropic rule, and "only (13) satisfies both the boundary condition and the direction requirement" (Abstract; Sec. III-A, p. 2). Tier 2.
3. The direct replacement (8) gives a non-unidirectional locus, depends on Nt, and is "not physical", while (13) does not (Figs. 3–5, p. 2–3). Tier 2.
4. The anhysteresis function with an angular dependency (Eqs. 14–17) represents the anisotropic response (Abstract; Sec. III-B). Tier 2.
5. The model "reproduces the measured loops for field inclinations of up to 30° from the easy axis" (Abstract; Sec. IV; Conclusion; Figs. 7–9). Tier 2.
6. The model is "three-dimensional" and "should also be usable" in finite element formulations (Conclusion, p. 5). Tier 2.
7. Recoil lines are obtained inherently from the single-cell model (Conclusion; Fig. 9). Tier 1.
8. "No anisotropic EB model has been reported for hard magnetic materials" (Introduction, p. 1). Tier 2.

## 8. Open questions

- Q-1: Is requirement (ii) (h_rev,new on the line through h_rev,old with direction h − h_rev,old) a consequence of the energy balance for an ellipsoidal dissipation region, or only of the isotropic play model, and does (13) agree with the variational (energy-minimizing) update of [16]? (p. 2)
- Q-2: Does [16] use direct replacement (8), and does the direction used in [16]'s own numerical scheme coincide with (13)? (p. 2, ref. [16])
- Q-3: Is the VPM "exact" for unidirectional excitation when the pinning region is an ellipsoid and the field is tilted from its principal axes, or only for isotropic pinning as in [15]? (p. 2)
- Q-4: Do the results of (13) stay independent of Nt for non-proportional (for example rotating) fields, or only for the unidirectional case of Figs. 3–4? (p. 3)
- Q-5: What parameters (absolute κ, anhysteresis function, magnitude of h) were used for Figs. 2–5? The curve in Fig. 4 does not match the anhysteresis of Table I. (p. 2–3)
- Q-6: How much does the ellipsoid contribute to the fit with κhard/κeasy = 0.9127? Is there a fit with isotropic pinning (κx = κy) for comparison? (p. 4)
- Q-7: What is the measured coercivity (J = 0 crossing and switching field) as a function of angle? Fig. 7 appears to show the J = 0 crossing falling to ≈ 0.47 MA/m at 90°, and the steep switching of the 60°–90° loops occurring at higher |h| than at 0°, but the text says the coercivity is "only decreasing for high inclination angles". (p. 4–5)
- Q-8: How was the RMSE of Fig. 8 computed (which points, which loop branches), and what are the measurement uncertainty and the repeatability of the loops? Is 0.04–0.07 T at 0°–30° within or above measurement noise? (p. 5)
- Q-9: Why does Js differ between the easy and the hard axis (1.314 T and 1.471 T), and why does the interpolated Js reach 1.42 T already at 15° (n = 0.2000)? (p. 4)
- Q-10: Is "convex combination" the right description of Eq. (17), which is a weighted geometric mean? Is there one exponent n or four? (p. 3–4)
- Q-11: Were the J–H loops corrected for demagnetization (open-circuit pulsed-field measurement) and for eddy currents or rate effects? Is the sample the same piece at all seven angles? (p. 4)
- Q-12: Are the measurements new and the authors' own? The text describes the procedure but never says who measured. (p. 4)
- Q-13: Are the measured recoil behaviour and the model's recoil lines (Fig. 9) ever compared? No inner-loop data are shown. (p. 4–5)
- Q-14: Is a model with j always parallel to h_rev, and loops compared only for fixed-direction excitation, tested for its three-dimensional vector character at all? (p. 2–5)
- Q-15: Reference [17] (Sauseng et al., "A new anhysteresis curve for magnetic materials", IEEE Trans. Magn., 2025) and [13] (a 2026 book chapter) have no volume or page numbers or identifiers in the list; can they be located? (p. 6)
