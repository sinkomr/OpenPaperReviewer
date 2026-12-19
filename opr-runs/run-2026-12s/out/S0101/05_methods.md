# Phase 5: Methods deep-dive

Sources used here: C-001 (opened in full). IEC 60404-5 (C-015) and Mörée and Leijon (C-011) are benchmark names for the ad hoc items; their full texts were not opened (for C-011 only the abstract was read in Phase 7), so statements resting on them are unverified judgement.

## Topic 1: Pulsed-field measurement and the sample

**What the paper does.** One "NdFeB magnet" is measured with a Metis HyMPulse pulsed-field magnetometer at seven inclinations of the field to the easy axis (0° to 90° in steps of 15°); before each measurement the sample is magnetized with a 7 T pulse along the measurement direction (Sec. IV, p. 4).

**What standard practice requires.** Measurements of hard magnetic materials report the grade or composition, the shape and size of the specimen, the temperature, the field correction for the specimen's self-demagnetization in an open circuit, the pulse duration or rate and its effect on the loop (eddy currents, magnetic viscosity), the calibration of field and polarization, and an uncertainty [C-015, unverified judgement].

**Assessment.** Gap. None of these is stated, so a reader cannot tell whether h in Figs. 6–9 is the applied or the internal field, whether the loops are quasi-static, how large the measurement uncertainty is, or whether the 7 T pre-pulse saturates the specimen along the hard axis. Two observations from the figures: the hard-axis anhysteresis reaches only about 1.1 T at 5000 kA/m (6.3 T) against 1.47 T for the fitted Js, so the hard-axis curve is not saturated within the data; and the measured and fitted Js values differ by direction (Topic 5). Speculation, with its assumption: if the anisotropy field of the magnet is of the order of 7 T (a recollection about this material class, not opened in this run), a 7 T pulse along the hard axis would not saturate it; the sensitivity of the conclusions to this is high for the hard-axis Js and zero for the 0°–30° loops.

**Claims affected.** C-04, D-01, D-02, D-05, C-09.

**What would close it.** The sample description, the field correction, the pulse length, a repeat measurement at one angle and the noise level, stated beside Fig. 7.

## Topic 2: Processing between the loops and the fitted quantities

**What the paper does.** The anhysteresis is "the mean of the ascending and descending branch fields at equal polarization" (p. 4). The RMSE of Fig. 8 is quoted without a definition.

**What standard practice requires.** Each step between raw data and plotted result is described, and the raw data are shown or available [C-001 is not a source for this; the general rule is in the core cards].

**Assessment.** Gap, small. The extraction rule is consistent with the single-particle model (C-06) but its field range is not stated (Fig. 6 runs to about 5000 kA/m, Figs. 7 and 9 only to 2000 kA/m); smoothing or filtering is not mentioned although the measured curves in Fig. 7 are smooth; the RMSE definition (points, branches, weights) is missing. The measured curves are shown, so raw and processed data are visible together in Fig. 7 for the J–H loops.

**Claims affected.** C-06, D-01, D-02.

**What would close it.** The loop range and weights of Eq. (18) and of the RMSE, and a statement on smoothing.

## Topic 3: Fitting, parameter count and validation

**What the paper does.** Two-stage nonlinear least squares on J (Eq. 18); 12 anhysteresis parameters (8 axis parameters plus four exponents) and 2 pinning parameters (14 in total) for seven loops; the same loops are used to compare (p. 4).

**What standard practice requires.** A fit is judged on data not used in it, or with parameter uncertainty and a simpler baseline [C-011 and C-001 are named benchmarks; C-001 identifies its parameters from first-order reversal curves; unverified judgement for the general rule].

**Assessment.** Gap, acknowledged in part. The paper says that the comparison is not a prediction (C-07). It does not give bounds, starting values, uncertainties, or any fit with a simpler model (isotropic pinning). The value n_Js = 0.2000 is round, and may be at a bound, which the paper does not say.

**Claims affected.** D-01, D-05, C-03.

**What would close it.** A fit with κx = κy and a fit leaving out one angle; the parameter uncertainties from the Jacobian; the bounds.

## Topic 4: Verification of the update rule

**What the paper does.** Derives (13) (Sec. III-A, Appendix A) and compares it with (8) in three figures for one unidirectional excitation (tilt 1°, κ ratio 0.1, Nt = 200, 2000), and Fig. 5 over the ratio.

**What standard practice requires.** A new explicit update of an energy-based model is compared with the variational solution or with a fine-step reference, and the time-step dependence is shown for the excitations where the rule matters [C-001: its Figs. 2–3 compare its scheme with the explicit approximation for rotating fields, with 200–400 steps per cycle].

**Assessment.** Sound in its algebra (I re-derived (13)) and in showing that (8) is badly wrong. Gap: no comparison with the variational update, only one unidirectional excitation, no non-proportional excitation, and the parameters of Figs. 2–5 are not stated (Fig. 4 reaches 1.2 T at about 1 MA/m at 89°, which Table I's hard-axis anhysteresis does not).

**Claims affected.** B-02, B-04, B-05, B-07, B-09, B-10, E-01.

**What would close it.** The three-way comparison (13), (8), variational, for tilted unidirectional and for rotating excitation, with the parameters listed.

## Topic 5: Physical plausibility of the fitted anhysteresis

**What the paper does.** Easy- and hard-axis fits of Js (1.314, 1.471 T) with a geometric interpolation and exponent 0.2000 (Table I).

**What standard practice requires.** Saturation polarization is a property of the material and not of the field direction; a model that lets it vary by direction should say so (P-13).

**Assessment.** Gap. The interpolated Js is 1.42 T at 15° and 1.47 T at 90° (calculation), and the hard-axis value is an extrapolation of an unsaturated curve (Fig. 6). The model's overshoot at 15° (Fig. 7, about +0.03 T) follows from it.

**Claims affected.** C-01, D-01.

**What would close it.** A fit with one Js for all angles, and the measured high-field curves with a saturation law.

## Topic 6: Consistency of the paper

**What the paper does.** Abstract, text, tables and figures refer to the same single magnet and the same seven angles. Checks: the ratio 0.9127 follows from Table II; Table I reproduces the model curves of Fig. 6 at 1000 and 5000 kA/m (C-01); (13) follows from (9)–(10).

**Assessment.** Sound, with small wording inconsistencies: "convex combination" for a geometric interpolation (C-02); "the exponent n" for four exponents (C-03); "above 45°" for deviations already present at 45° (D-02); "isotropic materal" (typo). The text says the coercivity is "only decreasing for high inclination angles" and Fig. 7 supports this for the J = 0 crossing but also shows the steep switching moving to higher fields at 60°–90° (C-09, D-05).

**Claims affected.** C-02, C-03, C-09, D-02.

**What would close it.** Correcting the wording, and tabulating the coercive and switching fields by angle.

## Topic 7: Controls, alternatives and independent evidence

**What the paper does.** No control fit (isotropic pinning, one Js, a different anhysteresis) and no second kind of measurement (rotational or inner-loop data).

**What standard practice requires.** The element that a paper introduces is shown to matter against its simpler version (P-6) and the headline conclusion is supported by more than one kind of evidence (P-11).

**Assessment.** Gap. The data are only major loops along fixed directions, where the ellipsoid acts as a scalar pinning κ_d(φ) and where the new update rule of the paper does not differ from a scalar play model (the fixed-direction case is the one in which (13) is trivially consistent).

**Claims affected.** D-01, D-05, E-01.

**What would close it.** Fits with κx = κy; non-proportional excitation measurements; inner loops.

## Topic 8: Availability of data and code

**What the paper does.** No statement on data or code.

**Assessment.** Gap. The measured loops are shown only as plots; no numerical data, code or parameter files for Figs. 2–5.

**Claims affected.** none directly.

**What would close it.** The loop data and the scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Code or enough analysis detail | departs | Topics 3, 4, 8; B-07, B-10 |
| P-3 | Uncertainty on reported quantities | departs | Topics 1, 3; D-01, C-08 |
| P-4 | Uncertainty carried through | departs | C-08, Topic 3 |
| P-5 | Calibration described | departs | Topic 1 |
| P-6 | Control comparison for the ellipsoid | departs | Topic 7; D-01, D-05 |
| P-7 | Alternatives tested | departs | D-03, B-04 |
| P-8 | Processing steps described | departs | Topic 2 |
| P-9 | Raw next to processed | complies | Topic 2 (J–H loops are shown) |
| P-10 | Robustness to processing choices | not enough detail to tell | Topic 2 |
| P-11 | Independent lines of evidence | departs | Topic 7; E-01 |
| P-12 | Conclusions match results | departs | D-01, E-01, E-02 |
| P-13 | Values beyond established limits | departs | Topic 5; C-01 |
| P-14 | Same samples and values everywhere | complies | Topic 6 |
| P-15 | Numbers can be recomputed | complies | Topic 6; C-01, C-08, B-02 |
| P-16 | Figures show what text says | departs | C-09, D-02, B-10 |
| P-17 | Separate measurements, separate data | complies | Topic 6 (Figs. 6, 7, 9 are re-plots of one data set and say so) |
| P-18 | Number of independent samples | departs | Topic 1 (one magnet, one loop per angle) |
| P-19 | Effect sizes with uncertainties | departs | D-01 |
| P-20 | Analysis choices disclosed | departs | Topic 3 |
| P-21 | Scatter fits the measurement | not enough detail to tell | Topic 2 |
| AH-1 | Update checked against variational solution | departs | Topic 4; B-02 |
| AH-2 | Time-step independence for non-proportional excitation | departs | Topic 4; B-09 |
| AH-3 | Fit tested on data not used | departs | Topic 3; D-01 |
| AH-4 | Sample, pulse, field-correction details | departs | Topic 1 |
| AH-5 | How polarization components are measured, loop range | departs | Topic 1 |

## Effect on verdicts

No verdict changed in Phase 5. The Phase 7 defence pass later re-rated B-02, D-01 and E-01 (to Supported) and the severity of B-04, B-05 and D-05 (to Minor); see 07_verification.md.
