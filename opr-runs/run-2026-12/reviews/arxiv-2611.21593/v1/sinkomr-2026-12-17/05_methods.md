# Phase 5: Methods deep-dive

Citation ids used here: C-001 Razmadze et al. [41]; C-002 Yokoyama et al. [14]; C-003 Reinhardt et al. [21]; C-004 Telkamp et al. [44]; C-005 Seoane Souto et al. [47]; C-010 Liu et al. [35] (abstract); C-015 Abay et al. (SM ref. [1]; opened in Phase 7); C-016 Escribano et al. 2019 [30] (opened in Phase 7).

## Topic 1: Phase extraction from the asymmetric interferometer

**What the paper does.** The reference junction is opened so that I_SW^R > I_SW^T; at each H_par the switching-current boundary I_SW(H_perp) (a threshold on R) is fitted with A sin(2 pi H_perp/dH_perp + phi_0) + I_0 (p. 2, Figs. 2(a,b)). The offset phi_0 is plotted against H_par (Fig. 2(c)) and differenced to dphi_0 between +-40 mT (Fig. 3). Error bars combine fit errors with threshold variations (Fig. 3 caption).

**What standard practice requires.** In an asymmetric SQUID with a nonsinusoidal CPR the position of the maximum depends on the harmonic content, the asymmetry ratio and screening; [21] (C-003) defines the shift through the zero-current crossing, models inductive screening and quotes only relative phases, and [41] (C-001) calibrated the zero-flux offset with a nonmagnetic loop.

**Assessment.** Gap. The raw maps and the fits are shown (Fig. 2(a,b)), the loop is of low inductance (about 4.5 um^2 and nanoampere currents, screening parameter well below 1 by my estimate of about 1e-4), and the fitted offset is clean. Not shown: A, I_0 and the asymmetry ratio along the sweep, the effect of the harmonics that the same junction exhibits (eta = -21%) on the fitted offset, and a check against the zero-crossing definition. The ratio in Fig. 2 is about 2, not much above 1.

**Claims affected.** B-01, B-04, B-05, B-06, C-02, C-03.

**What would close it.** A, I_0, I_R, I_T versus H_par; the offset recomputed with the zero-current-crossing definition of [21].

## Topic 2: Field alignment, flux-offset calibration and controls

**What the paper does.** The in-plane field is aligned with the wire axis; the perpendicular axis is "corrected for geometric cross-talk arising from an approximately 1 degree out-of-plane misalignment" (SM p. 2). Before each measurement the target wire is polarised at +-200 mT. No nonmagnetic control interferometer is reported.

**What standard practice requires.** [21] (C-003): absolute phi_0 requires B_z control to microtesla while the in-plane field is swept over tens to hundreds of mT; [41] (C-001): zero-flux offset calibrated with the CPR of a nonmagnetic loop, and drift of the CPR with H_par noted as chip tilt.

**Assessment.** Gap, partly mitigated. A phase excursion of 2 pi across 80 mT equals a perpendicular shift of 0.46 mT (one period), so a tilt of 0.33 degree produces the whole excursion; the stated correction is 1 degree, so its calibration must be accurate to a few per cent to leave the excursion unchanged, and the paper gives neither the method nor the uncertainty (Q-3), and may show panels (a,b) of Fig. 2 on the uncorrected axis (Q-4). Mitigations: a tilt gives a term linear in H_par and not hysteretic, and the plateaus of Fig. 2(c) are nearly flat (slope about 0.0016 pi/mT on the left, up to about 0.006 pi/mT on the right, equivalent to a residual tilt of about 0.02 to 0.08 degree, against 0.33 degree for the whole excursion); the gate dependence (Fig. 3(a)) cannot come from a tilt or a magnet offset. The paper only reports relative phases, as [21] does. Missing: a nonmagnetic control and a calibration of the magnet's remanent perpendicular field after the +-200 mT axial excursions (my estimate of the EuS stray flux is of order 0.01 Phi_0 or less, so it is not the main concern, but it is not measured).

**Claims affected.** B-03, B-04, B-05, B-06, B-07, C-02, C-03.

**What would close it.** Report how the tilt was determined and its uncertainty; show dphi_0 with and without the correction; a control loop with two nonmagnetic junctions measured under the same field protocol.

## Topic 3: Gate series and compensation of the target junction gate

**What the paper does.** The target junction gate is adjusted at each V_BG or V_PG to keep I_SW^R/I_SW^T approximately constant (p. 2); eight V_BG points and five V_PG points; error bars as above.

**What standard practice requires.** Report the gate settings and the quantity held constant for each point so that the effect of the compensation on the fitted offset can be judged (P-9, P-22).

**Assessment.** Gap. The junction-gate voltages and the ratios are not given; the I_SW colour scales differ by a factor of about 7 across the V_BG series (2 to 6 nA at -7 V; 10 to 40 nA at 10 V) and the 10 V inset (10 to 40 nA) differs from Fig. 2 (3 to 12.5 nA) at the same nominal V_BG and V_PG (Q-6). At the lowest V_BG the junction depletes and further compensation was not possible (p. 3). The strong V_BG trend (factor of about 4) is far larger than the error bars, so it is unlikely to be an artefact of the compensation alone.

**Claims affected.** C-01, C-02, C-03, C-04, C-05.

**What would close it.** A table of junction-gate voltages and ratios; a series at fixed junction conductance.

## Topic 4: Magnetic history protocols and remanent states

**What the paper does.** Polarisation at +-200 mT, sweeps over about +-70 mT (Fig. 2(c)), excursions H_D with zero-field readout (Fig. 5), the target polarised before each measurement. Hysteresis is shown in two devices.

**What standard practice requires.** A remanent-state or memory claim is normally accompanied by time-stability and repeatability data and a defined, repeated protocol (P-20, P-22); [44] (C-004) needed a controlled demagnetisation to reach a reproducible zero-field state.

**Assessment.** Gap. The protocols are clearly described; their repeatability, sweep rate, waiting time and the stability of the remanent states are not reported (Q-14). The two figures give different remanent separations (about 0.8 pi at H = 0 in Fig. 2(c); about 0.4 pi plateau in Fig. 5(b)) for nominally equivalent states (Q-9). The curves are smooth and show no sign of over-smoothing.

**Claims affected.** B-05, B-08, B-09, F-02.

**What would close it.** Repeat the protocols several times and after thermal cycling; state sweep rate and waiting times; reconcile Figs. 2(c) and 5(b).

## Topic 5: Zero-field diode measurement

**What the paper does.** With the reference depleted, repeated dc I-V sweeps at H = 0, offsets corrected as in [44], histograms of positive and negative switching currents, eta = (-21 +- 2)% (End Matter B, Fig. 6).

**What standard practice requires.** [44] (C-004): identify and subtract the instrumental current offset from dV/dI maps (175 pA there), state the magnetic history, and include a nonmagnetic control; [47] (C-005) shows that, absent a loop, the interferometer route to a diode effect does not apply.

**Assessment.** Largely sound for the claim made. The histograms are clearly separated and the arithmetic is right. Gaps: the offset value and the magnetic history before the run are not stated (Q-11), no nonmagnetic control, no dependence on history or sign of magnetisation is shown; a residual offset of 0.2 nA would change eta by about 3 points.

**Claims affected.** D-01, D-02.

**What would close it.** State the offset and the demagnetisation or polarisation sequence; repeat for both magnetisation signs.

## Topic 6: Gap from multiple Andreev reflections

**What the paper does.** Averages five R(I) traces near zero field from Fig. 1(c), converts to R(V), assigns peaks to n = 2 to 5 and fits |V_n| = 2 Delta/(e n) for Delta = (110 +- 3) ueV (SM Fig. S3); a tunnelling device from the same growth batch gives peaks near +-120 uV (SM Fig. S4).

**What standard practice requires.** Assignment of the MAR order with the n = 1 feature or an independent gap measurement (my judgement); C-015 (opened in Phase 7) reports that InAs-wire junctions also show subgap steps that are not MAR, so an assignment needs such a cross-check.

**Assessment.** Sound for the quantity used. The linear scaling with 1/n over 0.2 to 0.5 and the tunnelling cross-check (in another device) fix the gap scale; the stated error is the fit error only. The gap is used only as supporting background.

**Claims affected.** A-04, A-05.

**What would close it.** Gap spectroscopy on the measured device, or the n = 1 feature.

## Topic 7: Electrostatic simulations and the toy Josephson model

**What the paper does.** Self-consistent Schrodinger-Poisson (Thomas-Fermi) calculations of a scaled-down hexagonal cross-section with EuS, Al and dielectrics, with the Rashba coupling set by the local field in InAs only (Eq. S3), LDOS-weighted effective alpha, Delta and h_ex (Fig. 4, Fig. S5, Table I); orientation inferred from SEM (Fig. S1). A separate two-mode hard-wall Rashba strip with embedded Matsubara free energy gives phi_0 against alpha and W (Fig. 7).

**What standard practice requires.** Methods per [30] and [33] (cited; C-016 for [30], opened in Phase 7: Schrodinger-Poisson in the Thomas-Fermi approximation), parameter sensitivity, and comparison with device parameters on a common voltage scale (P-32).

**Assessment.** Gap. The formulation is documented and internally consistent, and the paper states that the voltage scales are not quantitative. Not shown: sensitivity to shell orientation, EuS exchange (Table I leaves h_ex as "see text"), geometric scaling and surface charge; the maps have unexplained step artefacts; the h_ex trend opposes the measured one and the simulated Delta (140 to 190 ueV) exceeds the measured 110 ueV. The toy model gives |phi_0| about 3e-3 pi at alpha = 10 meV nm (W = 100 nm), roughly 300 times smaller than the measured excursion, needs a y exchange component that is not supplied by the axial field ([14], C-002), and its width trend is mixed with lead mode count.

**Claims affected.** E-01 to E-08, B-06, C-05, C-08.

**What would close it.** A simulation for device 2; a sensitivity study to orientation and exchange; the toy model with a transverse component estimated from the noncollinearity; an independent measurement of spin-orbit strength.

## Topic 8: Samples, replication and statistics

**What the paper does.** One representative device in the main text, a second device in the SM (hysteretic phi_0; two gate values per panel), a tunnelling device from the same batch; one sweep per gate point; error bars from fit and threshold uncertainty.

**What standard practice requires.** The number of independent samples, with the unit of replication, and conclusions in proportion (P-20, P-21, P-22).

**Assessment.** Gap in proportion to the generality claimed. The strong back-gate dependence (factor 4 in device 1) is far above the error bars; the device-2 gate data have no error bars; the opposite plunger-gate sign in device 2 is a real difference; the paper does not say how many devices were measured in total, or whether device 1 was selected as representative.

**Claims affected.** C-02, C-04, C-05, C-06, C-07, F-02.

**What would close it.** State how many devices were measured and the selection rule; full gate series with errors for a second device.

## Topic 9: Data processing considered together

**What the paper does.** Switching-current detection by a threshold, sinusoidal fit, perpendicular-axis tilt correction, differencing to dphi_0, five-trace averaging of R(I) for the MAR analysis (SM p. 2), offset correction of dc data (End Matter B).

**What standard practice requires.** Each step described with its parameters, raw and processed side by side, and robustness to the parameters (C-PROCESSING 1 to 3).

**Assessment.** Gap in description, sound in display. Raw I_SW maps are shown beside the fits (Fig. 2(a,b); Fig. 3 insets). The interacting steps (threshold, tilt correction, fit range) are not parametrised, and the effect of the threshold is folded into the error bars without showing it. The two largest systematic risks (tilt correction, harmonics) both enter the extracted phase and are not shown to be small.

**Claims affected.** B-03 to B-07, C-02, C-03, D-01.

**What would close it.** State the threshold and fit range and show dphi_0 for a few values; show dphi_0 with and without the tilt correction.

## Topic 10: Availability of data and code

**What the paper does.** No data or code availability statement; the SM describes sample preparation, measurement and the calculation (SM pp. 1-5) in detail; the simulation package is cited (Zenodo, SM ref. [6]).

**What standard practice requires.** A repository or stated reason for data, and code or a precise description of the analysis (C-AVAILABILITY 1 and 2).

**Assessment.** Gap for data, partial for code. The fit function and the free-energy method are described; the measurement data and fit scripts are not offered.

**Claims affected.** none individually.

**What would close it.** A data and code statement with a repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability stated | departs | Topic 10 |
| P-2 | Code or precise analysis description | departs | Topics 1, 9, 10 |
| P-3 | Uncertainty on each quantity | departs | Topics 1, 6; C-02, A-04, D-01 |
| P-4 | Uncertainty carried through | departs | Topic 2; B-07 |
| P-5 | Calibration described | departs | Topic 2 |
| P-6 | Control where effect should be absent | departs | Topic 2; B-04, B-06 |
| P-7 | Protection against expectation effects | not enough detail to tell | Topic 3, Topic 9 |
| P-8 | Alternatives tested by measurement | departs | B-06, C-05, E-04 |
| P-9 | Processing steps described | departs | Topic 9; C-01 |
| P-10 | Unprocessed data shown | complies | Topic 9; Fig. 2(a,b) |
| P-11 | Robustness to processing choices | departs | Topic 9; B-07 |
| P-12 | Evidence in proportion (tier 2 headline) | departs | E-04, F-02 |
| P-13 | Independent lines of evidence | departs | C-05, D-02, E-04 |
| P-14 | Conclusions match results | departs | C-05, E-04, F-02 |
| P-15 | Values beyond established limits | complies | A-04, A-05 |
| P-16 | Same value everywhere | departs | C-03, B-08, C-01, Q-1, Q-18 |
| P-17 | Numbers recomputable | complies | A-04, B-02, D-01 |
| P-18 | Figures show what text says | complies | B-03; Q-4 (axis correction not stated) |
| P-19 | Separate measurements, separate data | complies | C-01 (I_SW scales differ, not duplicated) |
| P-20 | Independent samples stated | departs | Topic 8 |
| P-21 | Effect sizes with uncertainties | departs | C-07; Topic 8 |
| P-22 | Analysis choices disclosed | departs | Topics 3, 8 |
| P-23 | Scatter fits the measurement | complies | Topic 4; Fig. 2(c), Fig. 3 |
| P-24 | Zero-flux and tilt calibration with a nonmagnetic control | departs | Topic 2 |
| P-25 | First-harmonic offset against harmonics and ratio | departs | Topic 1; B-01 |
| P-26 | Sign of the first-harmonic amplitude tracked | not enough detail to tell | Topic 1; Q-5 |
| P-27 | Non-junction flux offsets excluded | departs | Topic 2; B-04, B-06 |
| P-28 | Diode offsets and magnetic history recorded | departs | Topic 5; D-01 |
| P-29 | Single-junction nonreciprocity excludes the interferometer route | complies | D-02; Topic 5 |
| P-30 | MAR assignment cross-checked | complies | Topic 6; A-04 |
| P-31 | Model size and exchange direction | departs | Topic 7; E-04, E-06 |
| P-32 | Simulation robust to assumptions | departs | Topic 7; E-01, E-02 |

## Effect on verdicts

No verdict changed.
