# Phase 5: Methods deep-dive

Eight topics, taken from how the paper's measurements and simulations were actually used. Figure readings are by eye from the PDF, with the uncertainties stated in `00_extraction.md`. Benchmarks are the sources opened in this run (C-001 to C-013).

## Topic 1: Interferometric extraction of the phase offset

**What the paper does.** An asymmetric SQUID is formed by opening the reference junction (switching-current ratio stated only as ISW^T > ISW^R, no value). Switching-current oscillations versus perpendicular field have a period of about 460 µT, and each trace is fitted with ISW(H⊥) = A sin(2πH⊥/δH⊥ + φ0) + I0. The phase offset φ0 is the fitted phase relative to a reference axial field, and a difference of two such offsets is reported (p. 2; SM p. 9; Figs. 2a-c). Raw oscillations are shown at two fields (Figs. 2a-b) and the fitted offsets as a continuous curve (Fig. 2c).

**What standard practice requires.** The interferometer method needs the reference junction to be shown to contribute no field-dependent phase, for example a pinched-off or reference-only trace over the same field range, a stated critical-current ratio, a justification of a sinusoidal fit for the real current-phase relation, and stated unwrapping [C-003]. The ratio matters because a ratio near 1 makes the oscillation insensitive to the target phase and a harmonic CPR distorts the extracted phase [C-003 SI].

**Assessment.** Gap, with sound parts. Sound: the period matches one flux quantum through the loop (A-02, High confidence), the raw oscillations are shown next to the fit (Figs. 2a-b), the fit function and the reference-axis definition are given, and the continuous, hysteretic φ0(H∥) curve has a scatter well below the effect and reappears in a second device (C-03, C-06). Gap: there is no reference-only or target-depleted trace versus H∥ (P-24), no stated ratio (my estimate from the modulation depth is about 2, unverified; P-25), no stated unwrapping or fit constraints; the Fig. 3 error bars do include the variation from the switching-current detection threshold (P-11), but Fig. 2c carries no stated uncertainty. A further internal inconsistency affects every gate and field claim: Fig. 2c reads about 2.55π-2.7π for the ±40 mT excursion at VBG = 10 V and VPG = 5 V, while the text says about 2π and Fig. 3a plots about 2.14π for the same gates (Q-1). The difference is large against the 0.03-0.08π error bars and is neither explained nor discussed.

**Claims affected.** A-01, A-03, C-01, C-02, C-04, E-01.

**What would close it.** A reference-only (target depleted) interference trace versus H∥ over the same range; the stated ratio and fit constraints; the threshold-dependence of Fig. 2c; and the reconciliation of the Fig. 2c and Fig. 3a excursions, including which datasets feed each.

## Topic 2: Field calibration and cross-talk between axes

**What the paper does.** The SM states that the perpendicular-field axis was corrected for a geometric cross-talk from an approximately 1° out-of-plane misalignment between chip and vector magnet (SM p. 9; main p. 2). No uncertainty on the angle, the method of finding it, or the size of the correction is given. At the +40 to +60 mT plateau of Fig. 2c the two sweep branches have slopes of opposite sign (about -0.014 and +0.015 rad/mT, my estimate), so the mean, which is what a common tilt would add, is close to zero and a residual common tilt appears small.

**What standard practice requires.** The perpendicular field must be controlled to the microtesla scale while tens to hundreds of millitesla are swept in plane; the tilt must be calibrated with an uncertainty that is then propagated [C-003 main text and SI].

**Assessment.** Gap in disclosure, partly mitigated by the data. At ±40 mT, 1° is about 0.7 mT, or about 1.5 flux periods of 460 µT, which exceeds the excursion being claimed. An angle error of 0.1° would shift δφ0 by about 0.6π (my arithmetic). The opposite-signed branch slopes at the +40 to +60 mT plateau bound a common residual tilt to under about 0.05° (my estimate), and because the error is the same at every gate setting it largely cancels in comparisons between gates (A-04 notes this). Yet the absolute excursion, and the comparison with the toy model and with the other device, still carry it. The EuS stray field through the loop and the trapped flux in Al are not bounded either (P-27; C-006 gives the stray-field distribution of such wires).

**Claims affected.** A-04, A-05, C-02, C-04, D-02, E-01, E-03.

**What would close it.** The calibration data for the tilt, with an uncertainty, and the propagated uncertainty on φ0 and δφ0; a bound on the stray flux of the EuS through the loop (calculation or a measurement with a nonmagnetic shell).

## Topic 3: Gate studies and junction-gate compensation

**What the paper does.** The interferometer measurements are repeated at different VBG (-7 to 10 V) and VPG (-5 to 5 V), "compensating with the target junction gate" to keep the switching-current ratio roughly constant (p. 2-3; Fig. 3). The compensation voltages and the ratio are not given. Fig. 3 gives δφ0 with error bars; the ISW scales differ between Fig. 2 (about 3-14 nA), the Fig. 3a inset (10-40 nA) and Fig. 6 (5-8 nA), and Fig. 1 is at VPG = -5 V where the others use +5 V. The SM Fig. S2c caption states VBG = 5 V. A second device shows a plunger-gate trend of opposite sign, with two points per gate trace and no error bars.

**What standard practice requires.** The effect of the gate under study must be separated from that of the compensating gate by giving the compensation values and checking that the ratio stayed constant (P-28; judgement, no external benchmark). A trend claimed as systematic needs an effect size with an uncertainty and, ideally, a repeat sweep (P-21).

**Assessment.** Gap. The back-gate result (Fig. 3a, about 0.5π to 2.1π over 17 V, eight points) is a large effect against the error bars, and the plunger-gate result (Fig. 3b, about 10% over five points, roughly three error bars) is small but monotonic. Sound: the quantity δφ0 is defined by a fixed field excursion rather than by a plateau fit, and the first device shows monotonic dependence. Gap: the compensation voltages are not given, the ratio is not shown to be constant, the gate settings are not uniform across figures, and the second device does not reproduce the plunger-gate sign. The authors explain the difference after the fact from the inferred shell orientation (E-06), with no calculation for that geometry.

**Claims affected.** E-01, E-02, E-03, E-04, E-05, E-06, A-06.

**What would close it.** A table of compensation voltages and measured ratios for every point in Fig. 3; the same plunger sweep repeated, with error bars, on device 2 with more than two points; a simulation or a measurement of the shell orientation for device 2.

## Topic 4: Zero-field diode measurement

**What the paper does.** The zero-field diode efficiency η = (I+ - I-)/(I+ + I-) is measured on the isolated target junction with the reference junction depleted, giving about -21% (about 5.1 and 7.8 nA, which recompute to -0.21), with a ±2% statistical uncertainty (p. 6; Fig. 6). Repeated dc current-voltage sweeps (twenty or more, per the Fig. 6 histograms) are used, corrected for systematic offsets of the current source (End Matter B). The magnetic preparation before the zero-field measurement is not stated, and the control experiments are not shown.

**What standard practice requires.** A diode efficiency should be corrected for the instrumental offset and compared with a control, and the magnetic state should be stated and reproducible [C-001, which reports a zero-field diode only after a stated demagnetisation protocol and gives offset-correction controls in its appendices]. The claim that the nonreciprocity is not interferometric rests on the isolated-junction argument of [C-002].

**Assessment.** Gap in disclosure, with a sound core. Sound: the isolated-junction measurement, the arithmetic, and the argument from [47] that interference between reciprocal junctions cannot produce a diode in an isolated junction hold (F-02, Supported). Gap: the depleted reference junction leaves the loop in place, so a spurious pickup of flux from the EuS remanence is not excluded in P-31 (judgement); the ±2% is statistical only; no history dependence or repeat after a different preparation is given (P-30). The result supports the presence of symmetry breaking; it does not by itself identify its origin as the phase battery (F-03, F-04).

**Claims affected.** F-01 to F-05, H-02.

**What would close it.** The magnetic preparation protocol before Fig. 6; a repeat after a demagnetisation and after reversed saturation; the offset-correction and a control (a nonmagnetic or reference-only device) in the SM.

## Topic 5: Electrostatic and Rashba simulations against experiment

**What the paper does.** A self-consistent electrostatic calculation gives the Rashba coefficient α, the exchange field hex and the induced gap Δ versus VBG and VPG (Fig. 4, SM pp. 11-12, Table I). α changes from about 7.1 to 8.5 to 10.3 meV nm (about 20%), hex from about 97 to 83 to 79 µeV and Δ from about 190 to 140 to 170 µeV. The simulated gate window is VBG -1.5 to 0 V and VPG -1 to 0 V, against -7 to 10 V and -5 to 5 V in the experiment. The main text calls the method Schrödinger-Poisson; the SM describes a Thomas-Fermi charge model. Table I uses an Al shell of 10 nm and an EuS shell of 4 nm against 20 nm and 2 nm in the device.

**What standard practice requires.** The model should contain the quantity that sets φ0, which is the exchange component along the spin-orbit axis together with α, Δ and the geometry [C-004]. The simulated range, magnitude and trend should be compared with the measured ones for each device geometry (P-33), and the method should match the cited one [C-009, C-010, where the Thomas-Fermi approximation is stated as a replacement for a full Schrödinger-Poisson calculation].

**Assessment.** Gap. Sound: the electrostatic and Rashba machinery follows the cited method [C-009, C-010], the trends are internally consistent, and the SM tabulates the parameters (G-02, G-03, G-04, G-07). Gap: the simulated range is a small subset of the measured one; α changes by about 20%, a small change next to a change of δφ0 of about a factor of four; the α·hex product I compute is 689, 706 and 814 (µeV meV nm), about 2% from panel (b) to (c); hex and Δ trend in the other direction or flat; the shell dimensions differ from the device; and nothing computes φ0 or δφ0 from these inputs. The correspondence of "calculated α with the measured gate dependence" (G-05) is therefore a same-sign comparison of two trends, not a derived match. The method label differs between the text and the SM (G-01).

**Claims affected.** G-01 to G-06, E-03, H-02.

**What would close it.** A calculation of φ0 or δφ0 along the same gate path as the measurement, with the shell dimensions of the device; the simulation extended to the measured gate window; and a consistent statement of the method.

## Topic 6: Two-mode toy model

**What the paper does.** End Matter C solves a two-mode Rashba-strip Josephson model and finds |φ0| of about 0.12π at α = 25 meV nm, increasing with α and depending on width (Fig. 7). A y-component of the exchange field is required. Setting the lead and junction chemical potentials equal (μS = μN) reduces φ0 from -0.12π to -0.02π.

**What standard practice requires.** A model offered in support of a mechanism should be compared in magnitude and premise with the measurement [C-004, which gives φ0 as proportional to the exchange component along the spin-orbit axis].

**Assessment.** Gap. Sound: the dependence on α and the need for the y-component of the exchange field are correct for this class of model (G-07, G-08, Supported). Gap: the model's magnitude (about 0.12π) is far below the measured excursion (about 2π), at a value of α (25 meV nm) about 2.4 times the largest simulated one (10.3 meV nm); the y-component of the exchange field is needed while the EuS is magnetised along the wire axis, with no argument for how the transverse component arises; and the model's strong dependence on μS versus μN (G-09) shows that a longitudinal band mismatch rather than a transverse state distribution can govern φ0, which weakens the use of the model for E-03.

**Claims affected.** G-06, G-07, G-08, G-09, E-03, H-02.

**What would close it.** A model or an experiment that gives a φ0 of the measured size with the stated axial magnetisation, for example with a texture in the EuS, and a calculation with μS = μN set separately from the transverse effect.

## Topic 7: Replication, uncertainty and statistics

**What the paper does.** Device 1 carries all the main-text results; device 2 appears in the SM (hysteresis, a gate trend with two points per trace, no error bars). Error bars of about 0.03-0.08π are given on Fig. 3, combining the propagated fit uncertainties with the variation from the switching-current detection threshold. No cooldown repeats, repeat sweeps or statistics beyond the fit uncertainty are reported. The ±2% on η is statistical only. The magnetic preparation, the sweep order and the exclusions are not stated beyond the definition of δφ0 at ±40 mT.

**What standard practice requires.** In a study of this size, at least a stated number of devices and a clear statement of what is a replicate; effect sizes with uncertainties; disclosure of selection (P-20 to P-23).

**Assessment.** Gap, in proportion. Sound: two devices show the hysteretic phase and the gate dependence of the first, in the SM, and the main hysteretic result has a scatter well below the effect size. Gap: the single device behind the quantitative claims, no repeat of a gate sweep, no measurement-to-measurement comparison for the remanent state or for the Fig. 5b programming range (about 0.43π at saturation, my reading), and the second device's plunger-gate trend, which is of the opposite sign, rests on two points.

**Claims affected.** C-06, D-01, D-04, E-02, E-05, E-06, H-02.

**What would close it.** A second device with a full gate sweep, repeat sweeps with the same preparation, and error bars on every plotted point.

## Topic 8: Sample characterisation, supporting spectroscopy and availability

**What the paper does.** The superconducting window is defined from the transport data (B-01); the superconducting gap is found from multiple Andreev reflections (B-03) and compared with tunnelling in a separate device (B-05, SM Fig. S4, whose legend lists no EuS). Fabrication and lock-in details are in the SM. The data statement does not give a place for data, and no code is mentioned. The simulation parameters are tabulated in Table I.

**What standard practice requires.** Data behind the figures, and the code or a description sufficient for repeating the analysis, should be available [P-1, P-2; no external benchmark].

**Assessment.** Mostly sound, with an availability gap. Sound: the MAR gap analysis and the characterisation support the claims made from them (B-03, Supported); the tunnelling-versus-MAR comparison is stated with its limits (B-05). Gap: the reduced-gap interpretation in B-04 is not tested against a control; the tunnelling device legend (Fig. S4) lists no EuS, so it is not shown to measure an EuS-covered gap; and no data or code is made available.

**Claims affected.** B-03, B-04, B-05, G-01.

**What would close it.** A deposited data set for Figs. 2-6 with the analysis scripts, and a tunnelling measurement on an EuS-covered wire.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available with a stated place | departs | Topic 8; Q-21 |
| P-2 | Analysis described well enough to repeat | departs | Topics 1, 2, 5; claims A-03, A-04 |
| P-3 | Uncertainty on headline quantities, with method | departs | Topics 1, 7; claims E-01, F-01; error bars on Fig. 3 only, none on Fig. 4 or device 2 |
| P-4 | Uncertainty propagated including cross-talk and compensation | departs | Topics 2, 3; claims A-04, A-06 |
| P-5 | Calibration of field axes and offsets described | departs | Topic 2; claim A-04 (angle given without uncertainty) |
| P-6 | A control where the shift should vanish | departs | Topic 1; claims A-01, C-04 |
| P-7 | Steps against expectation effects | not enough detail to tell | Topic 7; no statement on sweep order or blinding |
| P-8 | Each ordinary alternative tested by a measurement | departs | Topics 3, 5; claims C-04, E-03, E-04 |
| P-9 | Steps from raw maps to φ0 described | complies | Topic 1; claims A-03, C-01 (the fit is given; thresholds and unwrapping are not) |
| P-10 | Raw maps shown next to extracted values | complies | Topic 1; claims C-01, E-01 (Figs. 2a-b and the Fig. 3a insets) |
| P-11 | Results robust to threshold and fit window | complies | Topic 1; claim E-01; Fig. 3 error bars combine fit and threshold variation (Fig. 2c has none) |
| P-12 | Evidence proportionate to the tier-3 mechanism claim | departs | Topics 5, 6; claim G-06 |
| P-13 | Independent kinds of evidence for each headline claim | departs | Topics 3, 5, 6; claims E-03, G-05, G-06, H-02 (partly met for C-03, C-04, D-04, F-05) |
| P-14 | Abstract and conclusion sentences match results | departs | claims E-03, H-02 |
| P-15 | Values beyond established limits or others' values | not enough detail to tell | Topic 4; claims C-02, F-01; no limit is exceeded, but η of -21% is larger than the 8-9% in single junctions of C-001, and no control is shown |
| P-16 | Same quantity the same everywhere | departs | Topics 1, 3; Fig. 2c versus Fig. 3a; ISW scales; gate settings |
| P-17 | Derived numbers recomputable | complies | Topics 4, 5; η recomputes to -0.21; period consistent with loop flux (A-02); α·hex recomputed |
| P-18 | Figures show what the text says | departs | Topic 3; Fig. 3a inset annotation of about 0.9π against 0.5π plotted; Fig. S2c caption |
| P-19 | Separate measurements are separate data | not enough detail to tell | Topic 1; relation between Fig. 2c and Fig. 3a data not stated |
| P-20 | Number of devices, cooldowns and sweeps | departs | Topic 7; claims C-06, E-05 |
| P-21 | Effect sizes with uncertainties, not "systematic" | departs | Topics 3, 7; claim E-02 |
| P-22 | Choices disclosed (selection, ranges, δφ0 definition) | departs | Topics 3, 7; the ±40 mT definition is given, selection and ranges are not |
| P-23 | Scatter fits the measurement | complies | Topics 1, 7; Fig. 2c is smooth, Fig. 3 error bars are small |
| P-24 | Reference-only baseline versus H∥ and gates | departs | Topic 1; claims A-01, C-04 |
| P-25 | Ratio, fit function and unwrapping stated | departs | Topic 1; claims A-01, A-03 |
| P-26 | Cross-talk calibrated to microtesla with uncertainty | departs | Topic 2; claim A-04 |
| P-27 | Flux artefacts bounded | not enough detail to tell | Topic 2; claims C-04, I-04 |
| P-28 | Gate effect separated from compensation | departs | Topic 3; claims A-06, E-01 to E-03 |
| P-29 | Diode offset correction and control | not enough detail to tell | Topic 4; claim F-01 |
| P-30 | Magnetic state before the zero-field measurement | departs | Topic 4; claims F-01, F-05 |
| P-31 | Interferometric origin excluded for the depleted reference | not enough detail to tell | Topic 4; claim F-02 |
| P-32 | Model has the quantity that governs φ0 | departs | Topics 5, 6; claims G-05, G-06 |
| P-33 | Simulated range and trend compared with measured | departs | Topic 5; claims G-05, E-03 |
| P-34 | Simulation method and parameters appropriate and consistent | departs | Topic 5; claim G-01 (label and shell thicknesses) |
| P-35 | Toy-model magnitude and premise compared with the measurement | departs | Topic 6; claims G-06, G-08 |

## Effect on verdicts

No verdict changed. (Phase 7 lowered the severity of E-06 from Major to Minor; see 07_verification.md.)
