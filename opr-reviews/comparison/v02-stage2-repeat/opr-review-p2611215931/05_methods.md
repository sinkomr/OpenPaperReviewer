# Phase 5: Methods deep-dive

## Topic 1: Phase extraction from the interferometer

**What the paper does.** The target and reference wires form a loop; the reference junction is opened so that I_SW^R > I_SW^T; I_SW(H_perp) is fitted with A sin(2 pi H_perp/dH_perp + phi_0) + I_0; the fitted offset is plotted against H_par with an arbitrary common offset subtracted (p. 2, Fig. 2). The H_perp axis is corrected for a cross-talk from an approximately 1 degree out-of-plane misalignment (SM p. 9). The excursion delta-phi_0 = phi_0(-40 mT) - phi_0(40 mT) is used so that no absolute phase is needed (p. 2). Error bars for Fig. 3 combine the fit uncertainty and the variation from the detection threshold.

**What standard practice requires.** A fit made on a defined branch, with the same sign of phase shift on both current polarities as a check against transparency artefacts [C-006]; account for kinetic and geometric loop inductance [C-004]; calibrate the magnet's zero-flux offset with a non-magnetic loop on the same chip [C-002].

**Assessment.** Gap. The differencing in delta-phi_0 is a sound way of avoiding the absolute phase, and the fit is plotted over the data in Fig. 2(a,b). Missing: the cross-talk calibration and its uncertainty (about 3 flux quanta over the sweep for 1 degree, 2.3-2.9 times the signal; the plateau slopes of Fig. 2(c), about 0.004 pi per mT, limit the residual tilt to about 0.05 degree, or about 0.35 pi over the sweep); the fit window; use of one polarity only; inductance; the treatment of the sum phi_T - phi_R. The Fig. 2(c) and Fig. 3 values of delta-phi_0 at the same setting differ by 0.3-0.5 pi, larger than the error bars.

**Claims affected.** B-03, B-06, B-10, C-02, C-04.

**What would close it.** The calibration procedure and uncertainty for the angle, carried into delta-phi_0; the phase from both polarities; the fit window and threshold; the reason for the Fig. 2(c)/Fig. 3 difference.

## Topic 2: Samples, fabrication and device selection

**What the paper does.** Hybrid InAs/EuS/Al wires grown by MBE, EuS on two facets and Al on three; junctions by selective TMAH etch of Al (50 C, 23 s, "optimized to minimize the impact on the EuS layer") and Ar-ion cleaning (SM p. 9); one "representative" device in the main text, a second in the SM; shell orientation inferred from micrographs (SM p. 10).

**What standard practice requires.** Direct evidence that the magnetic layer survives processing in the junction, and a statement of how the representative device was chosen and how many devices were measured (P-19, P-21).

**Assessment.** Gap (mild). The process is described in detail and the EuS-linked hysteresis (Fig. 1b,c) is shown for the main device. Not shown: the EuS in the etched gap, the number of devices fabricated, and how device 1 was selected; the second device's data are thin.

**Claims affected.** A-05, B-09, C-06, F-02.

**What would close it.** An image or magnetic characterisation of the junction region; the number of measured devices.

## Topic 3: Controls and alternative explanations

**What the paper does.** No control interferometer, no non-magnetic reference measured with the same protocol, no field-angle scan, no stray-flux estimate; the reference junction is described as "nonmagnetic". Electrostatic dependence (Fig. 3) and the diode effect (Fig. 6) serve as indirect support.

**What standard practice requires.** A loop without the ferromagnetic junction, run with the same sweeps [C-002]; both current polarities [C-006]; field-direction dependence to test the symmetry requirement [C-001, C-006].

**Assessment.** Gap. The gate dependence at fixed field, magnet and geometry is real evidence against magnet and flux artefacts, and the second device shows the same type of hysteresis; but the contribution of the reference junction (also gated by the back gate), loop inductance, stray flux and magnet remanence through the residual tilt are argued against, not measured (P-6, P-7).

**Claims affected.** B-05, B-06, C-05, E-05, F-01, F-02.

**What would close it.** The control loop, with both polarities and an angle scan.

## Topic 4: Gate compensation and electrostatic tuning

**What the paper does.** The target junction gate is used to keep I_SW^R/I_SW^T approximately constant (p. 2); the back gate affects both wires (p. 1); at V_BG below about -7 V compensation fails.

**What standard practice requires.** The compensation values and ratios, so that changes in the CPR shape across the range can be assessed [C-004].

**Assessment.** Gap (mild). The insets show similar modulation depth at the two ends; the ratios, the gate voltages and any reference-junction response are not given.

**Claims affected.** C-01, C-02, C-04, C-05.

**What would close it.** A table of ratios and compensation voltages for the points of Fig. 3.

## Topic 5: Diode measurement

**What the paper does.** Repeated dc sweeps with the reference depleted, offsets corrected "following ... Ref. [44]", histograms of the two switching currents, eta = (-21 +- 2) percent (End Matter B).

**What standard practice requires.** Offsets measured and corrected, with the history and field stated; ideally a magnetisation reversal showing eta changes sign [C-003].

**Assessment.** Sound as far as it goes. The asymmetry (3 nA) is large against the offset of 175 pA in the related procedure [C-003]; the zero-field history is not stated and eta is not shown to flip with magnetisation.

**Claims affected.** D-01, D-02, D-04.

**What would close it.** The history for the zero-field state and the sign of eta after magnetisation reversal.

## Topic 6: Simulations and models

**What the paper does.** A Schrodinger-Poisson/BdG model of the cross section with a scaled-down geometry (InAs 80 nm against about 100 nm, Al 10 nm against 20 nm, EuS 4 nm against 2 nm, SiO2 20 nm; Table I) gives alpha, h_ex and Delta against V_BG and V_PG; a separate two-mode Rashba strip model gives phi_0 against alpha and W.

**What standard practice requires.** A comparison of the calculated and measured quantity itself, with its magnitude and the voltage mapping; a calculation for each device's geometry; parameters and disorder given [C-012, C-013].

**Assessment.** Gap. The methods are standard and well documented (Eqs. S1-S5, Table I) and alpha is computed in the same manner as in the cited works. The correspondence is directional only; the simulated gate windows are about a tenth of the measured ones and no voltage mapping is given (the paper says the scales are not meant to match); the toy model's phi_0 is about 0.001-0.004 pi at the alpha of the electrostatic model against 0.5-2.1 pi measured; h_ex shifts opposite to the measured trend; the required transverse exchange component is not measured; alpha is computed in the proximitized leads, not at the junction.

**Claims affected.** C-05, C-07, E-04, E-05, E-08.

**What would close it.** Calculation of phi_0 for the device orientation(s) and a magnitude comparison.

## Topic 7: Statistics, replication and uncertainty

**What the paper does.** Error bars on Fig. 3 (phase fit and threshold), Fig. 5(b), Fig. 6 histograms; none on Fig. 2(c) or Fig. S2; one main device, one partial second device.

**What standard practice requires.** The number of independent samples and an uncertainty on each headline quantity [P-3, P-19, P-20].

**Assessment.** Gap (mild). Error bars exist for the main gate dependences and the diode efficiency. The cross-talk correction is not in them; device 2 has two points per gate and no uncertainty; the cooldown and device counts are not given.

**Claims affected.** B-10, C-02, C-03, C-06, F-02.

**What would close it.** Device and cooldown counts, uncertainties including the angle calibration, and fuller gate sweeps on a second device.

## Topic 8: Internal consistency

**What the paper does.** Gate settings and values are given in captions.

**Assessment.** Minor gaps: delta-phi_0 about 2.4-2.6 pi (Fig. 2c) against about 2.1 pi (Fig. 3) against "about 2 pi" (text); Fig. 1 states V_PG = -5 V while Figs. 2, 3, 5, 6 use +5 V; Fig. S2(c) is at V_BG = 5 V while the other plunger-gate sweep is at 10 V; the text gives V_BG = -7 V while the plotted lowest point is at about -7.5 V; the zero-field branch separation is about 0.8 pi in Fig. 2(c) and the plateau of Fig. 5(b) is about 0.4 pi. The recomputations that were possible agree: flux period and loop area (about 4.5 um^2) with the micrograph; eta from the quoted currents; the MAR fit.

**Claims affected.** C-02, B-08, A-02.

**What would close it.** A statement of the settings and of the analysis used for each figure.

## Topic 9: Data and code availability

**What the paper does.** No statement of data or code availability; the simulation package is cited (SM ref. [6], Zenodo).

**Assessment.** Gap. Neither the raw maps behind Figs. 2 and 3 nor the extraction code is available or described as available (P-1, P-2).

**Claims affected.** all quantitative claims.

**What would close it.** A deposit of the raw R(I, H_perp) maps and the analysis scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability stated | departs | Topic 9 |
| P-2 | Analysis described to repeat | departs | Topic 1; B-10 |
| P-3 | Uncertainty on headline quantities | departs | Topic 7; B-03 |
| P-4 | Uncertainty carried through | departs | Topic 1; B-10 |
| P-5 | Calibration of magnet axes and offsets | departs | Topic 1; B-10 |
| P-6 | Control where effect should be absent | departs | Topic 3; B-06 |
| P-7 | Alternatives excluded by measurement | departs | Topic 3; B-06; E-05 |
| P-8 | Processing steps described | departs | Topic 1; B-10 |
| P-9 | Raw data shown beside processed | complies | Figs. 2a,b, 3 insets, 5a; B-03 |
| P-10 | Robustness to processing choices | not enough detail to tell | Topic 1; B-10 |
| P-11 | Values beyond limits or theory | departs | E-05; Topic 6 |
| P-12 | Independent lines of evidence | complies | C-04; D-02 |
| P-13 | Conclusions matched to results | departs | F-01; F-02; B-08 |
| P-14 | Same delta-phi_0 across figures | departs | Topic 8; C-02 |
| P-15 | Gate settings consistent | departs | Topic 8; A-02 |
| P-16 | Derived numbers recomputed | complies | B-02; D-01; A-03 |
| P-17 | Figures show what text says | complies | A-01; E-02; C-03 |
| P-18 | Separate measurements, separate data | complies | no duplicated traces found |
| P-19 | Independent devices and cooldowns | departs | Topic 2; Topic 7; C-06 |
| P-20 | Effect sizes with uncertainties | departs | C-03; C-06 |
| P-21 | Analysis choices disclosed | departs | Topic 2; Topic 4 |
| P-22 | Scatter fits the measurement | not enough detail to tell | B-03; Fig. 2(c) has no error bars |
| P-23 | Both current polarities | departs | B-06; Topic 1 |
| P-24 | Reference-junction response and inductance | departs | B-06; C-01; Topic 3 |
| P-25 | Geometry allows phi_0; field-direction test | departs | B-06; E-05 |
| P-26 | Diode history and offsets | not enough detail to tell | D-01; Topic 5 |
| P-27 | Remanent state stable and EuS-set | not enough detail to tell | B-08 |
| P-28 | Quantitative correspondence with simulation | departs | E-04; Topic 6 |

## Effect on verdicts

Phase 6 left every verdict as written in Phase 3. Phase 7 changed one verdict (E-04, Partially Supported to Supported) and corrected several figure readings and one argument (the cross-talk alternative); see `07_verification.md`.
