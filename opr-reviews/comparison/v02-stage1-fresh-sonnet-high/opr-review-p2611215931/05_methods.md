# Phase 5: Methods deep-dive

## Topic 1: Interferometric extraction of the phase

**What the paper does.** Two adjacent nanowires (target with EuS, reference without) are joined by ex-situ Al contacts into a loop; the reference junction is opened so that I_SW(R) > I_SW(T); the switching current is recorded against H_perp (period 0.46 mT) at fixed H_par and the maxima are fitted with a sinusoid to give phi0; a common offset is subtracted and only differences are used (pp. 1-2, Figs. 1-2).

**What standard practice requires.** The benchmark asymmetric-SQUID work reads phi0 from the pattern, treats the kinetic and geometric inductance of the loop, analyses both current polarities and varies the field orientation (C-005).

**Assessment.** Sound for the existence and sign of the shift: the raw maps (Fig. 2a,b; Fig. 3 insets) show the displacement directly, the period matches a 4.5 um^2 loop (C-01), and the reference-referenced design cancels common-mode effects of the field. Gap for numerical values: the sinusoid fits a visibly skewed pattern (Fig. 2b), screening is not discussed, only the positive branch is analysed, and the fit window and uncertainty procedure are not given.

**Claims affected.** C-03, C-05, C-09, D-02, D-03.

**What would close it.** Excursion extracted by an alternative method, from both polarities, with an estimate of the loop inductance.

## Topic 2: Gate-series protocol

**What the paper does.** Back-gate series at VPG = 5 V and plunger-gate series at VBG = 10 V; the target-junction gate is adjusted to keep I_SW(R)/I_SW(T) approximately constant; delta-phi0 is defined between +/-40 mT, "approximately saturated" states, along one sweep direction; error bars combine fit uncertainty and detection-threshold variation (pp. 2-3, Fig. 3).

**What standard practice requires.** The series variable should be isolated from other settings that change with it (the compensating gate voltage), and the quantity at each point should be defined the same way (P-21).

**Assessment.** Gap. Ratios and junction-gate voltages are not reported; saturation at +/-40 mT is not shown at each gate point; Fig. 3(a) shows no visible error bars; the series ends where compensation fails.

**Claims affected.** D-01, D-02, D-03, D-04, D-05.

**What would close it.** Tabulated I_SW of both junctions and gate voltages for each point, with the full phi0(H_par) curve at the endpoints.

## Topic 3: Magnetic-state control and history

**What the paper does.** Polarization at +/-200 mT before each sweep (Fig. 1) and a protocol of saturation, excursion H_D and zero-field readout (Fig. 5); the field is aligned with the wire and the perpendicular axis corrected for about 1 degree of misalignment (p. 9).

**What standard practice requires.** The magnetic state at each measurement should be stated; repeat cycles shown; alignment errors bounded (P-5).

**Assessment.** Sound in design for hysteresis and for the saturation plateau (which also bounds linear cross-talk). Gap: no retention or repeated-cycle data for the programmed bias (Fig. 5b has a baseline of about 0.1 pi at H_D = 0), the uncertainty of the cross-talk correction is not given (an error of 0.1 degree at 40 mT corresponds to 0.15 flux quanta), and the magnetic state before the zero-field diode measurement is not stated.

**Claims affected.** C-05, C-07, C-08, E-01.

**What would close it.** Repeat write-read cycles and time series, and the alignment uncertainty.

## Topic 4: Alternatives for the origin of the shift

**What the paper does.** It argues for an anomalous phase from spin-orbit coupling and exchange (p. 3), mentions stray-field orbital effects as a possible additional contribution, and supports the intrinsic origin by the nonreciprocity of the isolated junction (p. 3, App. B) and by gating.

**What standard practice requires.** An estimate or control for flux through the loop from the magnetization and from the in-plane field, and a non-magnetic control interferometer under the same protocol (P-6, P-25; C-005).

**Assessment.** Partly sound: the gate dependence argues that most of the excursion is electronic. Gap: no stray-flux estimate for the loop, no control interferometer without EuS, no separately measured field response of the reference junction.

**Claims affected.** A-04, C-09, E-03, F-05.

**What would close it.** A stray-flux estimate (or SQUID magnetometry) for the loop, and the same protocol on an EuS-free interferometer.

## Topic 5: Diode-efficiency measurement

**What the paper does.** Repeated dc I-V sweeps at zero field with the reference depleted; offsets corrected as in [44]; histograms of I_SW+ (about 5 nA) and |I_SW-| (about 8 nA); eta = (-21 +/- 2)% (App. B, Fig. 6).

**What standard practice requires.** The benchmark states the size of the offset correction (175 pA), shows leakage tests and a non-magnetic control wire, and shows the dependence on field polarity and history (C-002).

**Assessment.** Sound for the measured asymmetry (an offset of 1.5 nA would be needed to account for it alone, 9 times the correction in [44]). Gap: the correction applied here, the residual critical current of the depleted reference, the magnetic state and the sign reversal with magnetization are not shown.

**Claims affected.** E-01, E-02, E-03.

**What would close it.** eta after saturation along both directions and the corrections listed.

## Topic 6: Transport characterization and gap

**What the paper does.** Four-terminal lock-in and dc measurements at 20 mK; the gap from multiple Andreev reflections n = 2-5 (Fig. S3) and a tunnelling device from the same batch (Fig. S4) (pp. 2, 10-11).

**What standard practice requires.** A gap from several consistent features with the fit uncertainty, and an independent check.

**Assessment.** Sound: the peak positions scale as 1/n within the reading error (110 uV at n = 2 down to 44 uV at n = 5), and the tunnelling gap (about 120 ueV) agrees approximately. The n = 1 feature is not identified and the shell stack of the tunnelling device is not stated (Q-15).

**Claims affected.** B-03, B-04.

**What would close it.** None needed for the gap; a same-batch EuS-free wire would settle the "reduced gap" attribution.

## Topic 7: Simulations and effective model

**What the paper does.** Poisson-Thomas-Fermi plus BdG in the transverse cross section (Eqs. S1-S5, Table I), shown at 3 labelled gate points on a 2D map, and an embedded Matsubara calculation in a two-subband Rashba strip (App. C, Fig. 7).

**What standard practice requires.** The calculated quantity should be compared with the measured one on equal terms, the field direction required by the model should match the experiment, and the code or procedure should be repeatable (C-007; P-30 is unverified judgement).

**Assessment.** Sound as methods that are described and documented (code package cited, equations and parameters given). Gap for the comparison: scaled-down geometry and different gate ranges, sign-only agreement, no phi0 computed in the actual geometry, magnitudes differing (0.12 pi against 2.1 pi), h_ex trend opposite to the measured, and a transverse exchange component that is assumed.

**Claims affected.** F-01 to F-09, G-04, G-05.

**What would close it.** Simulated phi0 on the experimental axes in the real geometry, for both devices.

## Topic 8: Replication, uncertainty and statistics

**What the paper does.** Two devices; one in the main text, one with two-point gate series and no error bars; error bars on Fig. 3(b) and 5(b) from fit uncertainty plus threshold variation; no stated number of repeat sweeps or cooldowns.

**What standard practice requires.** The number of independent samples stated for each result; uncertainties on every plotted quantity; effect sizes with intervals (P-19, P-20).

**Assessment.** Gap. Device-to-device differences are large (excursion 2.1 pi against 1.0 pi; opposite plunger trend), and the main gate conclusions come from one device.

**Claims affected.** D-05, G-02, G-03, H-02.

**What would close it.** More devices, full gate series with error bars.

## Topic 9: Availability

**What the paper does.** No data or code availability statement; the simulation package is cited (Zenodo); SM given in the PDF.

**What standard practice requires.** A repository or stated reason (P-1, P-2).

**Assessment.** Gap (not stated).

**Claims affected.** none directly.

**What would close it.** A data and code availability statement and the phase-fit and offset-correction scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9 |
| P-2 | Code and analysis detail | not enough detail to tell | Topics 1, 5, 9; C-03 |
| P-3 | Uncertainty on headline quantities | departs | Topics 2, 8; D-02, G-02 |
| P-4 | Uncertainty carried through | not enough detail to tell | Topic 8; D-04 |
| P-5 | Field and gate calibration | departs | Topic 3; G-05 |
| P-6 | Control comparison | departs | Topic 4; B-04, C-09 |
| P-7 | Alternatives tested | departs | Topic 4; C-09, D-05, F-05 |
| P-8 | Processing steps described | not enough detail to tell | Topics 1, 2; C-03 |
| P-9 | Raw data shown | complies | Topic 1; C-04 (raw maps in Fig. 2a,b and Fig. 3 insets) |
| P-10 | Robustness to processing | departs | Topic 1; C-03 |
| P-11 | Evidence proportionate | departs | Topic 7; F-04, F-05, H-02 |
| P-12 | Independent lines | complies | Topic 4; C-09 (gating, hysteresis, diode) |
| P-13 | Conclusions matched | departs | F-04, F-05, H-02 |
| P-14 | Values beyond limits | not applicable | Topic 6; none found: a 2.1-2.7 pi excursion is not beyond a theoretical limit (phase is periodic) |
| P-15 | Same value throughout | departs | Q-1, Q-2; D-03 |
| P-16 | Numbers recomputable | complies | C-01, B-03, E-01 |
| P-17 | Figures show what text says | departs | Q-1, Q-13; D-03 |
| P-18 | Separate data are separate | complies | Fig. 2a/2b and the Fig. 3 insets differ in field, current range and pattern; no repeated trace found at the resolution viewed |
| P-19 | Number of independent samples | departs | Topic 8; G-02, H-02 |
| P-20 | Effect sizes | departs | Topic 8; D-05, C-08 |
| P-21 | Analysis choices disclosed | departs | Topic 2; D-01 |
| P-22 | Scatter fits measurement | complies | Fig. 2(c) points lie on smooth curves with scatter of a few hundredths of pi, consistent with high-visibility fits; C-05 |
| P-23 | Screening and non-sinusoidal CPR | departs | Topic 1; C-03 |
| P-24 | Both current polarities | departs | Topic 1; C-03 |
| P-25 | Flux contribution separated | departs | Topic 4; A-04, C-09 |
| P-26 | Reference junction characterised | departs | Topic 2; C-02, D-01, E-02 |
| P-27 | Loop area and period check | complies | C-01 (area not stated, inferred 4.5 um^2) |
| P-28 | Instrumental artefacts excluded in diode | not enough detail to tell | Topic 5; E-01, E-02 |
| P-29 | Magnetic state and reversal of diode | departs | Topic 5; E-03 |
| P-30 | Simulated vs measured quantity (unverified judgement) | departs | Topic 7; F-04, G-04 |
| P-31 | Field direction in model vs experiment | departs | Topic 7; A-03, F-07, F-08 |

## Effect on verdicts

No verdict changed.
