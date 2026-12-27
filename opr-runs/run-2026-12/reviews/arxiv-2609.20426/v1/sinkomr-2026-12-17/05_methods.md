# Phase 5: Methods deep-dive

## Topic 1: Sample preparation and characterisation

**What the paper does.** Exfoliated MoS2 is transferred by PDMS dry transfer onto a (100) STO substrate of 500 µm after an HMDS spin-coat; Cr/Au source, drain and gates are defined by e-beam lithography; the back gate is silver epoxy (p. 4). AFM (Fig. 1c) gives 42 nm and Raman (Fig. 1d) gives a separation of 24.72 cm^-1 (p. 5). Three devices were made (SI-1).

**What standard practice requires.** The flake thickness and Raman are routine for exfoliated MoS2 and are given. A claim about the interface (F-02, F-03) needs a measure of it: trap density, hysteresis or noise compared with a reference (C-017 shows the kind of comparison made for HMDS on SiO2).

**Assessment.** Sound for thickness, layer number and the bulk-like lattice (A-02, A-03). Gap for the interface: HMDS on STO is justified by a result on SiO2 (A-05), no surface or residue characterisation is given, and the STO surface preparation, termination and domain state below 105 K are not stated. The flake is 42 nm thick, which is a different regime from the "atomically thin" motivation of the Abstract.

**Claims affected.** A-04, A-05, F-02, F-03.

**What would close it.** Matched flakes on STO and SiO2 compared for hysteresis, trap density and noise; the STO surface treatment stated.

## Topic 2: Electrical measurement and parameter extraction

**What the paper does.** Two-terminal I-V and transfer curves at VSD = 10 mV (p. 7); SS from the semi-log curve, Vth by ELR, mobility from mu = (L / (W Cg VSD)) dI/dVG with the calculated Cg (p. 7).

**What standard practice requires.** Mobility needs a known gate capacitance and a contact-independent measurement (four-probe or transfer-length), since gate-dependent contact resistance can make a two-terminal extraction wrong by a factor above 2 [C-009] and an assumed capacitance can overestimate it [C-008]. SS should be compared with the thermal limit through the ideality factor (P-23), and fit windows should be stated.

**Assessment.** Gap. The SS of 641 mV/dec is a faithful reading of the curve (B-06). The Vth fit window is unstated and the plotted curve extrapolates nearer -4.2 V than the quoted -3.39 V (B-08). The mobility has no uncertainty: the paper's calculated and simulated capacitances differ by 2-3 times at 300 K, giving 50 or 17 cm2/Vs (B-09), and the extraction is two-terminal on contacts that become Schottky below 60 K (D-02). The transfer curves below 60 K are taken at 10 mV, within the flat region of the I-V (Fig. 3a inset), so SS and Vth there may refer to the contacts.

**Claims affected.** B-01, B-06, B-08, B-09, E-01, E-02, E-03, D-04, D-10.

**What would close it.** Four-probe or transfer-length data over temperature; transfer curves at a bias inside the linear regime or analysis including the contact; the fit windows and uncertainties.

## Topic 3: Temperature dependence and its presentation

**What the paper does.** Transfer curves for 11 temperatures from 300 to 20 K (Fig. 3b), with "the traces between 300 K and 80 K ... offset by 500 pA", Vth, SS and mobility versus temperature (Fig. 3d-e), one device, one cool-down shown.

**What standard practice requires.** Thermometry and thermalisation stated, raw curves shown, extraction independent of presentational offsets, uncertainties on derived quantities (P-5, P-9, P-10).

**Assessment.** Gap. Sample thermometry and sweep conditions are not described. The offset on a log axis may affect the extracted SS if applied before the fit (Q-18). The Vth values are read from curves with a noise floor at 1 pA and with roll-over at 20-30 K. Values are plotted without error bars; the SS decrease (D-11) and the Vth maximum (D-04) are visible and are recorded as observed, but the 0.35 V turnaround has no uncertainty. The SS axis is labelled mV/dec for values in V/dec, SI-4 has axis labels of V_SD and µA for a back-gate curve in amperes, the lowest temperature is said to be 10 K (p. 5) but data stop at 20 K.

**Claims affected.** D-03, D-04, D-06, D-10, D-11, E-01.

**What would close it.** Raw curves, the extraction code or fit windows, and repeated cool-downs.

## Topic 4: Electrostatic simulation and the capacitance model

**What the paper does.** A 3D nonlinear Poisson model (FEniCSx, about 12 million elements, SI-3) with the Barrett permittivity of STO, a 42 nm MoS2 channel with a 2D donor density and a deep donor, and an analytic coplanar-strip capacitance (p. 7); the outputs shown are potential maps (Fig. 2d, 3c, SI-5) and the gate-channel capacitance (Fig. 3c).

**What standard practice requires.** A simulation is validated against a measurement that is not an input (P-29); the permittivity of STO includes its field dependence, which the authors' own ref 34 treats [C-007]; the model dimensions are those of the device.

**Assessment.** Gap. The modelling is carefully described (SI-3), and the capacitance does rise in proportion to the permittivity as it should. But the simulated and the analytic values both depend on the same Barrett input; the 507 runs over bias and gate voltage are not used to predict a transfer curve, Vth or SS; the model has a 100 µm substrate and 1 µm gaps against 500 µm and 1.5 µm in the experiment; the field dependence of the permittivity (20 kV/cm in the gaps) is not included; the 2D donor density and the 0.46 eV level come from monolayer or few-layer literature and are applied to a 42 nm flake; and the quoted channel potentials (0.056 and -0.031 V) are not defined and do not match the colour map. No simulation of the SiO2/Si control, or of any permittivity other than the STO temperature series, is shown.

**Claims affected.** C-01, C-02, C-03, C-04, D-06, D-08, D-09, G-03.

**What would close it.** A simulation of matched layouts with SiO2 and with STO at 300 K; simulated transfer curves against measured ones; a field-dependent permittivity.

## Topic 5: Controls and comparison devices

**What the paper does.** A SiO2/Si lateral-gate device at room temperature (SI-2); the STO back gate as the comparison for the lateral gates (Fig. 2a-b); a back-gate temperature series (SI-4); no low-temperature control on any other substrate.

**What standard practice requires.** A control changes one factor (P-6): for the permittivity claim, a substrate of low permittivity without a conducting plane near the channel; for the cooling claim, a conventional device measured over the same temperatures.

**Assessment.** Gap. The SiO2 control has a doped silicon plane 300 nm below the channel and an unstated flake and gap, so the missing response (C-05) is not attributable to permittivity (C-06). The STO back gate is compared with SiO2 back gates for which the paper's own SI-2 shows the opposite ordering (B-03). The temperature series has no conventional control (D-05, D-12). The alternatives for the Vth turnaround (freeze-out, contacts, STO structural transition and domains, field-dependent permittivity) are argued, not tested (P-7).

**Claims affected.** B-03, C-01, C-06, D-05, D-06, D-12.

**What would close it.** Matched flakes on STO and on an insulating low-permittivity substrate; a conventional-substrate temperature series; transfer curves at different biases and contact-gate settings in the cold.

## Topic 6: Replication, statistics and uncertainty

**What the paper does.** Three devices; all main-text data from one region of one device (p. 5); Devices 2 and 3 at room temperature only (SI-1); no uncertainties on SS, Vth, mobility, exponents, capacitance or simulated potentials.

**What standard practice requires.** The number of independent devices behind each result, effect sizes with uncertainties, and the criteria by which the shown device was chosen (P-3, P-19, P-20, P-21).

**Assessment.** Gap. The headline temperature results rest on one device. The room-temperature data of the other two show lateral-gate voltages of 10-30 V against 1.5-2.5 V (SI-1), which is not discussed. The exponents are fitted over 30-50 K ranges without errors (E-02, E-03).

**Claims affected.** A-06, D-04, D-06, G-03, G-04.

**What would close it.** Temperature series for at least three devices, uncertainties on every extracted number, and the statement of how Device 1 was chosen.

## Topic 7: Consistency between figures, text and Supporting Information

**What the paper does.** Reports the same quantities in the text, captions and SI.

**What standard practice requires.** One value per quantity, labelled axes (P-15, P-17, P-18).

**Assessment.** Gap, mostly minor. Recomputed and read values mostly agree: the Raman separation, the layer number, the 641 and 135.3 mV/dec, the capacitance ratio of 80 with the permittivity ratio of 77, and the 50 cm2/Vs with the calculated capacitance. Disagreements: Vth falls from 300 to 250 K against the text "an increase in the threshold voltage, Vth, as the temperature is reduced from 300 K till 70 K" (D-03); the Fig. 2a inset current corresponds to VSD = 0.5 V and not 10 mV; the permittivity is "relatively unaffected" above 110 K against a 3.4-fold rise in SI-3 (D-08); 25,000-30,000 against 23,000 (C-07); Tc about 30 K against T0 = 38.6 K (D-13); 100 µm against 500 µm STO and 1 µm against 1.5 µm gaps in the model; the conclusion's "approaching 50" against 71.44 and 50 in the text. Mislabelled axes: SS in mV/dec for V/dec values (Fig. 3d), V_SD and µA in SI-4.

**Claims affected.** C-03, C-07, D-03, D-08, D-13.

**What would close it.** A single consistent set of values and corrected labels.

## Topic 8: Availability of data, code and Supporting Information

**What the paper does.** "The data that support the findings of this study are available within the article and its supporting information." The SI describes the simulation but supplies no code, mesh, geometry file or output.

**What standard practice requires.** Raw data in a repository, code or a description sufficient to repeat the analysis (P-1, P-2).

**Assessment.** Gap. The simulation is described in enough detail to be re-implemented in principle (equations, parameters and solvers are given in SI-3), but neither the raw transfer curves, the extraction code nor the simulation files are available. All SI items the main text refers to are present in the PDF.

**Claims affected.** C-03, D-06.

**What would close it.** Raw sweeps for all temperatures and devices and the simulation inputs in a repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Code and analysis detail | departs | Topic 8; C-03 |
| P-3 | Uncertainties on quantities | departs | Topic 6; B-09, D-04 |
| P-4 | Cg uncertainty propagated | departs | Topic 2; B-09, B-11, E-01 |
| P-5 | Thermometry and calibration | not enough detail to tell | Topic 3 |
| P-6 | Matched control | departs | Topic 5; B-03, C-06, F-02 |
| P-7 | Alternatives tested | departs | Topic 5; D-05, D-06, D-10 |
| P-8 | Processing steps described | departs | Topic 2, 3; B-08 |
| P-9 | Raw (unoffset) curves shown | not enough detail to tell | Topic 3; D-04 |
| P-10 | Robustness to fit window | departs | Topic 2; B-08, E-02 |
| P-11 | Strength of evidence for tier-3 claims | departs | D-06, D-10, D-12, G-03 |
| P-12 | Independent lines of evidence | departs | D-06, F-02, G-03 |
| P-13 | Conclusions matched to results | departs | E-05, G-01, G-02, G-04, G-05 |
| P-14 | Values beyond established limits | complies | B-10, C-07, G-01 (no value beyond a limit; comparisons are the issue) |
| P-15 | Same quantity, same value | departs | Topic 7; D-03, D-08, D-13 |
| P-16 | Recomputed numbers | complies | Topic 7; B-04, B-09, D-08, D-10 (recomputed values agree except where noted) |
| P-17 | Figures show what the text says | departs | Topic 7; D-03, D-11 |
| P-18 | Separate panels, separate data | departs | Topic 7 (Fig. 2c against Fig. 3b room-temperature trace) |
| P-19 | Number of independent devices | departs | Topic 6; A-06, G-03 |
| P-20 | Effect sizes with uncertainties | departs | Topic 6; D-04 |
| P-21 | Choice of presented device | not enough detail to tell | Topic 6 |
| P-22 | Scatter fits the measurement | complies | Fig. 3b noise and traces look independent; Topic 3 |
| P-23 | SS against the thermal limit | departs | D-10, B-07, F-04 |
| P-24 | Benchmarking against comparable devices | departs | B-07, B-10, G-01, G-02 |
| P-25 | Gate capacitance and contact effects in mobility | departs | Topic 2; B-09, E-01 |
| P-26 | Linear-regime bias at low temperature | departs | Topic 2; D-02, D-04 |
| P-27 | Mobility exponent compared with theory | departs | E-02, E-03 |
| P-28 | Permittivity at the actual field and temperature | departs | Topic 4; D-06, C-07 |
| P-29 | Simulation validated against a non-input measurement | departs | Topic 4; C-04, D-09, G-03 |
| P-30 | SiO2 control screened by a conducting plane | departs | Topic 5; C-06 |

## Effect on verdicts

No verdict changed.
