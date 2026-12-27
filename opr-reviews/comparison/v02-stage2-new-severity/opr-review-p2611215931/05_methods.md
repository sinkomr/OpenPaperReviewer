# Phase 5: Methods deep-dive

## Topic 1: Interferometric phase extraction and the field-axis correction

**What the paper does.** The target junction (InAs/EuS/Al) is placed in an asymmetric SQUID with a nonmagnetic reference junction (p. 1-2, Fig. 1). The switching-current boundary I_SW(H_perp) is fitted by A sin(2 pi H_perp/dH_perp + phi_0) + I_0 (Fig. 2a,b, p. 2), a flux period of 460 uT is quoted, and phi_0 versus the axial field H_par is plotted with "An arbitrary common phase offset is subtracted" (Fig. 2c). A correction of H_perp for about 1 degree of out-of-plane misalignment (cross-coupling of the axial field) is stated in one sentence (SM p. 9). The excursion delta phi_0 is defined between -40 and +40 mT along one sweep direction.

**What standard practice requires.** The loop's response to the axial field is calibrated with a loop that has no magnetic junction, and the zero-flux offset is determined that way [C-002]. A phase extracted by a sinusoidal fit needs a stated fit window, threshold criterion and unwrapping rule, with the fit uncertainty carried forward. When the current-phase relation has higher harmonics, the sinusoid fit is a biased phase estimate [C-004].

**Assessment.** Gap. The scale of the correction is large against the signal: 1 degree of misalignment gives about 0.7 mT of spurious perpendicular field at 40 mT, about 1.5 flux periods, and about 19 rad over the 80 mT swing, against a measured excursion of about 8.5 rad (2.7 pi). A 0.1 degree error in the angle would move delta phi_0 by about 0.6 pi (0.1 x 80 mT x sin 1 degree = 0.14 mT = 0.30 flux periods = 1.9 rad). The angle, how it was determined and its uncertainty are not given, and Fig. 2c carries no error bars. The flux period itself (460 uT, 0.46-0.48 mT read from the panels) is consistent between text and figure, and the implied loop area (about 4.5 um^2) is plausible. The paper states the sinusoidal fit but also invokes higher harmonics for the diode (p. 3); Fig. 2b looks skewed, so a bias on phi_0 is possible.

**Claims affected.** C-04, C-05, D-01, D-02, E-01, E-02 (the excursion everywhere), F-04.

**What would close it.** The measured angle and its uncertainty, the correction applied in the raw data, the effect of varying the angle by its uncertainty on delta phi_0, and a comparison of the sinusoidal phase with a harmonic fit.

## Topic 2: Controls and alternative explanations for the interference shift

**What the paper does.** Attributes the shift of the interference pattern with H_par to an anomalous phase of the target junction. The reference junction is a nonmagnetic InAs/Al wire in the same loop, but no loop without a magnetic junction is shown, the reference junction's own response to the axial field and to the global back gate is not measured, and trapped flux and the EuS stray field through the loop are not estimated. The orbital contribution is mentioned (p. 3) with [35, 48] and not tested.

**What standard practice requires.** A phase-battery claim excludes trapped-flux phase shifts quantitatively (screening parameter, perpendicular-field limits, fluxon-jump onset) [C-012]; calibrates a nonmagnetic loop [C-002]; and checks the stray-field contribution [C-010]. The measured stray field penetrating the wire is minor [C-010], but the flux through a loop of about 4.5 um^2 differs from the field inside the wire. After a +-200 mT polarisation with 1 degree of tilt, a perpendicular component of about 3.5 mT exists, comparable to the roughly 3 mT above which fluxon jumps appear in [C-012].

**Assessment.** Gap. The paper supports the interferometer arithmetic, but each alternative (loop flux, reference-junction response, vortices, orbital effects) is untested, and the controls are those that the benchmark papers used.

**Claims affected.** C-04, C-05, C-06, D-01, E-01, H-01, H-02.

**What would close it.** A nonmagnetic control interferometer measured under the same sweeps and polarisation; the reference junction's response alone (target depleted); a loop-inductance and perpendicular-field estimate with a vortex-entry test; a field-in-plane misalignment series.

## Topic 3: Consistency of quoted values across figures and devices

**What the paper does.** Quotes an excursion "approximately 2 pi" at V_BG = 10 V, V_PG = 5 V (Fig. 3, p. 3) and remanent phase differences in Fig. 5b (End Matter).

**What standard practice requires.** The same quantity at the same settings has the same value, or the difference is explained.

**Assessment.** Gap. Reading the figures at high resolution: delta phi_0 is 2.5-2.65 pi in Fig. 2c but 2.13-2.14 pi in Fig. 3a,b at the same nominal gate settings (a difference of 0.3-0.5 pi, larger than the 0.21 pi plunger effect that Fig. 3b reports and well beyond the +-0.03 to 0.05 pi error bars). The zero-field branch separation is 0.78 pi in Fig. 2c but saturates at 0.42 pi in Fig. 5b at the same gates; the cross-talk correction cancels at H = 0, so this cannot be put down to the correction. The values are not reconciled. Other checks come out: eta from the histogram peaks is -22% against the stated (-21 +- 2)%; the flux period matches the loop area; the MAR peak sequence gives Delta = 110 +- 3 ueV. The Fig. S4 legend has no EuS entry.

**Claims affected.** C-05, D-01, E-01, E-02, H-02.

**What would close it.** Statement of which figure used which sweep, correction, threshold and time, and a single table of delta phi_0 and the remanent difference per figure.

## Topic 4: Replication, uncertainty and statistics

**What the paper does.** One main device and one in the SM. Fig. 3 carries error bars (+-0.03 to 0.05 pi) combining phase-fit uncertainty and threshold variation. Device 2 (Fig. S2) shows two points per gate dependence with dashed guides and only small error bars, and the changes are about 0.2-0.26 pi; the plunger-gate trend in device 2 is opposite to device 1.

**What standard practice requires.** The number of independent samples and the unit of replication stated; effect sizes with uncertainties including systematic parts; replication across devices or cooldowns for a platform claim.

**Assessment.** Gap. The error bars of Fig. 3 are visible but cover fit and threshold scatter only; they omit the axis-correction and unwrapping uncertainty (Topic 1) and the 0.3-0.5 pi disagreement with Fig. 2c (Topic 3). Device 2 shows an effect about 8 times smaller than device 1 for the back gate, from two points, so replication of the gate dependence is by sign only.

**Claims affected.** C-06, E-01, E-02, E-03, E-04, E-05, E-06, H-02.

**What would close it.** Several back-gate and plunger settings in device 2 with error bars, repeated sweeps and cooldowns in device 1, and an uncertainty budget that includes the axis correction.

## Topic 5: Gate-dependence protocol and the reference junction

**What the paper does.** Changes V_BG and V_PG and adjusts the target-junction gate to hold I_R/I_T about constant (p. 3). The back gate is global and so also acts on the reference wire.

**What standard practice requires.** The reference junction's phase contribution is constant or measured under the same gate change [C-012]; the compensation settings and achieved ratios are reported.

**Assessment.** Gap. The switching-current scale changes from 10-40 nA to 2-6 nA between V_BG = 10 and -7 V (Fig. 3 insets), so the loop's screening and the interference contrast change with gate. The compensation voltages and the achieved I_R/I_T are not given. No measurement shows the reference junction's phase as a function of the back gate. The gate effect on the loop is therefore not separated from the effect on the target junction.

**Claims affected.** E-01, E-02, E-06, E-07.

**What would close it.** The reference junction's own phase versus V_BG with the target depleted, and a table of compensation voltages and I_R/I_T.

## Topic 6: Josephson diode measurement

**What the paper does.** Repeated dc I-V sweeps at zero field with an instrument offset corrected "following the procedure described in Ref. [44]"; switching-current histograms (Fig. 6b) and eta = (-21 +- 2)% (End Matter B).

**What standard practice requires.** Offset determination and removal stated; a polarity test against magnetisation reversal and a nonmagnetic control junction; the zero-field preparation stated [C-003]. The phi_0 link with the diode effect needs higher harmonics [C-004, C-005].

**Assessment.** Partly sound, partly gap. The efficiency recomputes from the histogram peaks and the Appendix B uncertainty is stated. The offset value, the preparation of the zero-field state and the polarity test are not given, and the nonmagnetic reference junction is not measured. [C-003] found the diode polarity unchanged under global magnetisation reversal and a suppressed diode in a nonmagnetic junction, which are the checks that would show the effect is intrinsic here. The link between phi_0 and the diode (F-04) matches [C-004, C-005].

**Claims affected.** F-01, F-02, F-03; F-04 not affected.

**What would close it.** Offset data, diode polarity after reversing the polarisation, and the reference junction's I-V at zero field.

## Topic 7: Simulations and the effective model

**What the paper does.** Poisson with a Thomas-Fermi mobile charge, then a BdG cross-section Hamiltonian, with LDOS-weighted alpha, Delta and h_ex (Fig. 4, S5, Table I, Eqs. S1-S5); the effective alpha formula of [33] is used. The geometry is scaled (InAs 80 nm, Al 10 nm, EuS 4 nm against about 100, 20 and 2 nm), the gate ranges differ from the experiment (-1.6 to 0 V against -7 to 10 V) and the paper says they "are not intended to match experiment quantitatively". An effective two-mode Rashba model (End Matter C, Fig. 7) gives phi_0 versus alpha and width.

**What standard practice requires.** All gate-dependent quantities entering phi_0 are compared with the measurement [C-007]; the model reproduces the size, not only the sign [C-001]; the method is described as it was done [C-008, C-009].

**Assessment.** Gap. Only alpha is compared; h_ex moves opposite to the measured trend and Delta is non-monotonic. The model's phi_0 is 0.01-0.12 pi against the measured 2.1-2.65 pi and the paper does not discuss the factor of order 10 to 90. A change of lead chemical potential changes the model phi_0 six-fold. The model needs a transverse exchange component (acknowledged) that is not shown in the experiment. The main text says "coupled Schrodinger-Poisson", the SM describes Poisson with Thomas-Fermi charge, as in [C-008]. The scale of alpha along the gate path is 45%, against a fourfold measured change. Sound: the method follows published sources, the main limitations on scaling and gate range are disclosed, and the symmetry statement is consistent with [C-001].

**Claims affected.** G-02, G-05, G-06, G-07, G-10, G-12; G-01, G-08, G-11 not affected.

**What would close it.** A phi_0 calculation with all the gate-dependent inputs, for both devices and at the experimental gate ranges, with the transverse exchange component justified.

## Topic 8: Superconducting characterisation (gap, window, subgap structure)

**What the paper does.** The superconducting window of about +-110 mT (Fig. 1b,c) and Delta = (110 +- 3) ueV from multiple Andreev reflections, n = 2-5 (Fig. S3), taken to show magnetic proximity.

**What standard practice requires.** The MAR peak positions follow |V_n| = 2 Delta/(e n); a comparison device without EuS is needed for a statement on the effect of the ferromagnet.

**Assessment.** Sound for the extraction of Delta and the window; gap for the attribution to proximity, since the comparison tunnelling device in Fig. S4 does not list EuS in its legend and a gap of about 230 ueV is reported for a non-overlapping device in [C-010].

**Claims affected.** B-01, B-02 sound; B-03 partly.

**What would close it.** A statement of whether the Fig. S4 device contains EuS and a same-batch device without it.

## Topic 9: Availability of data, code and supplementary material

**What the paper does.** The SM is in the PDF (pp. 9-14). No data or code statement.

**What standard practice requires.** A statement of where raw interference maps and the analysis and simulation code can be had.

**Assessment.** Gap. The cross-talk correction, unwrapping and simulation details cannot be reproduced.

**Claims affected.** C-04, E-01, G-05.

**What would close it.** Deposit of the raw maps for Figs. 2, 3, 5 and 6 and the processing and simulation scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9 |
| P-2 | Analysis reproducible | departs | Topics 1, 9 |
| P-3 | Uncertainty with method | departs | Topics 1, 4; C-05, E-01 |
| P-4 | Axis-correction uncertainty carried | departs | Topic 1; C-04 |
| P-5 | Field axes and misalignment calibrated | not enough detail to tell | Topic 1 |
| P-6 | Control where effect absent | departs | Topic 2; C-04 |
| P-7 | Alternatives each tested | departs | Topic 2; G-07 |
| P-8 | Processing steps described | not enough detail to tell | Topic 1 |
| P-9 | Raw maps at saturated and gate extremes | complies | Fig. 2a,b and Fig. 3 insets; the -40 mT saturated state and the axis correction applied are not shown; Topic 1 |
| P-10 | Robustness to processing choices | departs | Topic 1 |
| P-11 | More than one independent measurement | departs | Topic 4; H-02 |
| P-12 | Abstract matches results | departs | H-01, H-02, G-07 |
| P-13 | Values against limits or comparable work | departs | Topic 7 (model 10-90 times too small); F-02 (8-9% in [44]) |
| P-14 | Same value in text, figures, SM | departs | Topic 3; E-01, D-01 |
| P-15 | Quoted numbers recomputable | complies | Topic 3; F-01, B-01, C-01 |
| P-16 | Figures show what text says | departs | Topic 3 (Fig. S4 legend; gate ranges) |
| P-17 | Separate panels show separate data | complies | Figs. 1b,c; 2a,b; none found duplicated |
| P-18 | Number of samples stated | departs | Topic 4 |
| P-19 | Effect sizes with uncertainty | departs | Topic 4; E-02 |
| P-20 | Analysis choices disclosed | departs | Topics 1, 5 |
| P-21 | Scatter consistent with noise | not enough detail to tell | Topic 4; Fig. 5b points, no repeats |
| P-22 | Trapped flux excluded | departs | Topic 2; C-04 |
| P-23 | Nonmagnetic-loop calibration | departs | Topic 2; C-03 |
| P-24 | Reference junction response measured | departs | Topics 2, 5 |
| P-25 | Stray-field flux through loop | departs | Topic 2 |
| P-26 | Sinusoidal fit valid with harmonics | departs | Topic 1; F-04 |
| P-27 | Diode offset and eta uncertainty | not enough detail to tell | Topic 6; F-01 |
| P-28 | Diode polarity and control tests | departs | Topic 6; F-02, F-03 |
| P-29 | phi_0 and diode link consistent | complies | F-04; [C-004, C-005] |
| P-30 | All gate-dependent inputs compared | departs | Topic 7; G-05, G-06 |
| P-31 | Model reproduces size | departs | Topic 7; G-07 |
| P-32 | Simulated section and scaling disclosed | complies | SM Table I; G-02 (relevance of lead alpha argued only by analogy) |
| P-33 | Model symmetry allows axial response | departs | Topic 7; G-08, G-09 |
| P-34 | SM method matches main text | departs | Topic 7; G-12 |

## Effect on verdicts

No verdict changed.
