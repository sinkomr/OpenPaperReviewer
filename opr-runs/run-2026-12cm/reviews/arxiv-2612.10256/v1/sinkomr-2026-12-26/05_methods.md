# Phase 5: Methods deep-dive

## Topic 1: Sensing the two layers

**What the paper does.** WSe2 2s resonance for incompressibility; WSe2 trions for monolayer doping; MoSe2 moiré trions for moiré filling (Figs. 2, 3, S5).

**What standard practice requires.** For a hybrid state, an indication of charge in each layer at the same gate point [C-001]; allowance for the 2s losing sensitivity once the sensor is doped [C-002].

**Assessment.** Sound for intralayer states and for locating the doping onset (two probes agree within about 2 mV/nm). Fig. S5(d) shows WSe2 electrons at points on the 1/3 and 2/3 ridges. Gap: nu_W and nu_m are not determined at any claimed hybrid state.

**Claims affected.** B-02, B-07, B-08.

**What would close it.** Trion weight calibrated to density, and moiré trion weight, at each labelled point.

## Topic 2: Gate, density and field calibration

**What the paper does.** Geometric capacitances for the axes; Landau-level spacing at 9 T for n0 = 2.7e12 cm^-2 (Notes 2, 3).

**What standard practice requires.** One calibration with uncertainty, used consistently.

**Assessment.** Gap: the two estimates differ by 32%; the Fig. 3(i) ridge spacing implies a third value (about 3.3e12); the x axis assumes all charge is in the moiré layer; no uncertainties.

**Claims affected.** A-03, E-06, and the nu_W scale of B-07.

**What would close it.** Capacitance calibrated from the Landau fan, with errors, and a two-layer electrostatic model.

## Topic 3: Data processing and thresholds

**What the paper does.** Second energy derivative; windowed integrals; a threshold of 0.011 for doping; background-window subtraction for trion weight.

**What standard practice requires.** Stated smoothing and derivative parameters; raw data for key results; threshold tests.

**Assessment.** Raw dR/R is shown for Fig. 2 and for two boundary points (Fig. S5(d)), not as gate cuts through the field-induced features (Fig. 3). Derivative parameters are not given. The threshold test is described but its boundary is not drawn (Fig. S5(c)).

**Claims affected.** B-03, B-05, B-07, D-02, D-03.

**What would close it.** Raw spectra and line cuts through each circle, and both boundaries.

## Topic 4: Optical pumping

**What the paper does.** 633 nm power series; four wavelengths; pump-on moiré spectra; temperature series.

**What standard practice requires.** Absorbed-power normalization, a moiré-free control, time resolution [C-004].

**Assessment.** The wavelength and power series are a good design and support a WSe2-excitation origin. Gap: no absorbed power per wavelength, no resonant 1s pumping, no dynamics, no moiré-free region.

**Claims affected.** D-06, D-07, D-08, E-02.

**What would close it.** Pump-probe decay against filling; a moiré-free region on the same spacer.

## Topic 5: Devices and replication

**What the paper does.** Four devices: 1 and 2 (3.4 nm), 3 (6 nm), 4 (2.5 nm).

**What standard practice requires.** State which device and how many spots support each result.

**Assessment.** The optical selectivity is replicated (Devices 1, 2, 4). The field-induced states are shown in Device 1 only. The thick-spacer control is one device without 2s data, whose WSe2 is electron-doped over the moiré filling range (Fig. S14). Several figures do not name their device.

**Claims affected.** B-07, E-03, E-04.

**What would close it.** A second device for Fig. 3; a 6 nm device with neutral WSe2 and 2s data.

## Topic 6: Uncertainty and availability

**What the paper does.** No uncertainties on extracted values; "no publicly available research data".

**What standard practice requires.** Uncertainties and accessible data.

**Assessment.** Gap. Margins of 1-10 mV/nm decide the field-induced result, so this matters.

**Claims affected.** B-07, D-02.

**What would close it.** Deposit maps and spectra; quote errors on the boundary and densities.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis availability | departs | Topic 6 |
| P-2 | Uncertainties carried through | departs | Topics 2, 6 |
| P-3 | Calibration self-consistency | departs | A-03, E-06 |
| P-4 | Controls where effect absent | departs | E-04, D-08 |
| P-5 | Alternatives excluded by measurement | departs | D-07, E-02 |
| P-6 | Analysis choices protected | not enough detail to tell | Topic 3; no blinding stated |
| P-7 | Processing described and robust | departs | B-05, Topic 3 |
| P-8 | Proportionate, independent evidence | departs | B-07, D-07 |
| P-9 | Conclusions match results | departs | B-07, D-07, F-03 |
| P-10 | Internal consistency | departs | A-03, D-03, E-06, B-03 |
| P-11 | Device and spot counts | departs | Topic 5 |
| P-12 | Scatter and visibility | not enough detail to tell | D-02, E-07 |
| P-13 | Both layer densities measured | departs | B-02, B-07 |
| P-14 | 2s sensitivity on doping | departs | B-07 |
| P-15 | Photodoping and charge transfer tested | departs | D-07, D-08 |
| P-16 | Heating and probe effects | complies | D-05, E-07; Note 12 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changes are logged in 07_verification.md.
