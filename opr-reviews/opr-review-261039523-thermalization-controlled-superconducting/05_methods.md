# Phase 5: Methods deep-dive

## Topic 1: What the I-V measurement compares (definition of asymmetry)

**What the paper does.** It sweeps the current +20 → −20 mA and back in 1 mA steps (§2) and labels the two sweeps I+ (forward) and I− (backward) (Figs. 1(b), 4). η (Eq. 1, p. 8) is computed from the superconducting-to-normal switching current and the normal-to-superconducting return current "during a negative to positive current sweep".

**What standard practice requires.** The diode efficiency compares the critical currents for the two current directions, each reached from the superconducting state [C-004]. Heating-limited return currents are kept separate [C-005].

**Assessment.** Gap. The comparison measures hysteresis width. Read with the standard definition, all four CCR data sets (Fig. 1(b), 1(c) at six fields, 4(a), 4(c)) are polarity-symmetric within the 1 mA step. This is the single issue that runs through the whole paper. The authors' own reasoning on p. 8 (that P = I²R is polarity-independent) is consistent with it.

**Claims affected.** B-02, B-03, B-05, B-06, C-03, C-06, D-02, D-04, E-04, F-01, F-02, F-04.

**What would close it.** Report Ic+ and abs(Ic−) from zero-start sweeps, and separately the return currents, with repeat statistics.

## Topic 2: Comparison of the two cryostats

**What the paper does.** It measures the same Mo film and the same NbN film in a CCR (conduction cooling) and a 14 T system with He vapour (Fig. 5). It states that the wiring and instruments are identical (§2).

**What standard practice requires.** To attribute a difference to thermalization, the comparison must hold everything else fixed and vary the thermal variable: same sample state, same contacts, same true temperature, and a sweep-rate or pulse test [T-CRYOGENICS 2, 7; T-SAMPLE-ENVIRONMENT 3; C-CONTROLS 3].

**Assessment.** Gap. For Mo, the switching current in the 14 T system is about three times lower and the resistive-branch resistance about a third of the CCR value (Fig. 4(a,b)). For NbN, the temperatures (10 vs 12 K) and current ranges (±20 vs ±4 mA) differ, and only one sweep is shown in the 14 T system (Fig. 4(d)). The order of the measurements, the time between them and the sample storage are not given. Each of these produces smaller hysteresis without any change in thermalization [C-006]. What the paper does well here: it measured the same physical films in both systems, which is the right basic design.

**Claims affected.** C-02, D-03, D-04, D-05, E-01, E-05, E-09, F-01, F-04.

**What would close it.** In both systems: R(T) on the same contacts, I-V at several bath temperatures and sweep rates, comparison at equal switching current, and NbN at the same temperature.

## Topic 3: Thermometry and sample temperature

**What the paper does.** The temperature is controlled by a Mercury iTC in the CCR; for the 14 T system the thermometry is not described. The sample is mounted on insulating tape in both (Fig. 5).

**What standard practice requires.** The thermometer position relative to the sample and evidence that the sample is at the sensor temperature [T-CRYOGENICS 2]; settling times [T-CRYOGENICS 7]; field corrections [T-CRYOGENICS 6].

**Assessment.** Gap. Since the headline depends on the sample temperature differing between set-ups under current, its absence is decisive. An insulating-tape mount in vacuum is a plausible cause of poor thermalization in the CCR, and the paper's picture is physically reasonable. It is not measured.

**Claims affected.** C-02, E-05.

**What would close it.** A thermometer on the substrate next to the film, or the film's own R(T) near Tc used as a thermometer at low current, in each system.

## Topic 4: Sample characterisation and the weak-link hypothesis

**What the paper does.** GI-XRD (beamline, no wavelength), Raman (one band), SEM plan view and cross-section, all for Mo. Nothing for NbN.

**What standard practice requires.** Indexed XRD with reference patterns [T-XRD 1]; Raman assignment against reference spectra [T-VIBRATIONAL 4]; the instrument configuration [T-LARGE-FACILITIES 7]; the same characterisation for the reference sample [T-REPRODUCIBILITY 3].

**Assessment.** Gap, though of limited consequence, because the paper itself sets the weak-link hypothesis aside. The text and the XRD figure disagree on which phase gives the prominent peaks (A-04). MoO₂ is metallic [C-009], which conflicts with the "insulating matrix" schematic. NbN is uncharacterised (D-01). The Tc measurement and SEM thickness are adequate for their purpose (A-01, A-07).

**Claims affected.** A-02–A-05, A-08, D-01.

**What would close it.** Wavelength and indexing; TEM/EDS of the film; NbN characterisation.

## Topic 5: Sample geometry, contacts and excitation

**What the paper does.** Four-probe measurement; "critical current JC" and "Jsw" (current densities) are named, but no width, length, patterning or contact layout is given. Keithley 6221 or 2400 as source, without saying which was used for which data; dc steps of 1 mA with no dwell time.

**What standard practice requires.** Contact layout and geometry [T-TRANSPORT 1, 2]; excitation and timing [T-TRANSPORT 6].

**Assessment.** Gap. Without geometry, current densities and power densities cannot be formed, so the heating argument cannot be made quantitative. Without timing, "finite thermal relaxation" cannot be tested. The 1 mA step limits every switching current to ±0.5 mA, which matters most for the small 14 T currents (C-04).

**Claims affected.** B-04, C-04, E-01–E-04.

**What would close it.** Sample dimensions and contact layout; sweep timing; finer steps near the transitions.

## Topic 6: Thermal simulation

**What the paper does.** Energy2D, two-dimensional stacks with room-temperature constants, an imposed gradient of a few tens of °C, no Joule source, with and without convection (§3.2.5, Fig. 6).

**What standard practice requires.** A model that bears on the experiment would use cryogenic material properties, the measured dissipation and the sweep time scale, and would predict an observable such as the return current (P-45; heat-balance approach of [C-006]).

**Assessment.** Gap. The paper is open about the limitations ("qualitative representation"; "does not explicitly model helium-vapor flow"). The simulation illustrates only that an added heat path speeds equilibration (E-08). It cannot support E-09 or E-10.

**Claims affected.** E-08, E-09, E-10.

**What would close it.** A steady-state hotspot or heat-balance estimate at 4–12 K with the measured I²R and an estimated or measured boundary conductance, predicting the return current in each set-up.

## Topic 7: Replication, uncertainty and data availability

**What the paper does.** One Mo film and one NbN film, one sweep pair each (as far as shown). No uncertainties, no data or code statement.

**What standard practice requires.** Number of samples and sweeps [C-STATISTICS 1; T-REPRODUCIBILITY 1]; uncertainties [C-UNCERTAINTY 1]; data availability [C-AVAILABILITY 1].

**Assessment.** Gap. Switching currents are stochastic and history-dependent. A single sweep per condition cannot show whether the η values or a 1 mA polarity difference are reproducible.

**Claims affected.** C-04, C-05, D-04, B-03.

**What would close it.** Repeated sweeps (tens to hundreds) with switching-current distributions; at least a second film of each material; deposited raw data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis and simulation detail | departs | Topics 1, 6; C-03, E-10 |
| P-3 | Uncertainties on η, Ic, Tc | departs | C-04; Topic 7 |
| P-4 | Thermometer calibration | not enough detail to tell | Topic 3 |
| P-5 | Control comparison | departs | Topic 2; D-05, F-01 |
| P-6 | Alternatives tested by measurement | departs | C-02; Topic 2 |
| P-7 | Independent evidence for heating | departs | E-01, E-05; Topic 2 |
| P-8 | Conclusions matched to results | departs | F-01, F-02, F-04 |
| P-9 | Same quantity, same value | departs | C-02 (R and Ic differ between set-ups) |
| P-10 | Figures show what text says | departs | A-04, D-03 |
| P-11 | Separate measurements, separate data | not enough detail to tell | Group B preamble (Fig. 1(b) = Fig. 4(a), unstated) |
| P-12 | Recomputed numbers | complies | C-04, C-05, D-04 |
| P-13 | Sample size | departs | Topic 7 |
| P-14 | Choice of representative curves | not enough detail to tell | Topic 7 |
| P-15 | Raman/XRD processing | not enough detail to tell | A-05; Topic 4 |
| P-16 | Contacts and terminal configuration | not enough detail to tell | Topic 5 |
| P-17 | Geometry for current density | departs | B-04; Topic 5 |
| P-18 | Excitation and heating dependence | departs | Topic 5; E-01 |
| P-19 | Zero resistance resolution | not enough detail to tell | A-01 |
| P-20 | Tc criterion | not enough detail to tell | A-01 |
| P-21 | Switching-current criterion | not enough detail to tell | C-03 |
| P-22 | Which phase superconducts | departs | A-02; Topic 4 |
| P-23 | XRD peak assignment | departs | A-03, A-04 |
| P-24 | Thin-film XRD geometry | not enough detail to tell | A-03 |
| P-25 | Beamline configuration | departs | A-03; Topic 4 |
| P-26 | Raman band assignment | departs | A-05 |
| P-27 | Raman background | not enough detail to tell | A-05 |
| P-28 | Laser power | not enough detail to tell | A-05 |
| P-29 | SEM conditions and area | complies | A-06, A-07 (voltage and detector given; area selection not) |
| P-30 | Growth conditions | departs | D-01 (NbN growth not described); Mo substrate temperature not given |
| P-31 | Film composition | departs | A-02, A-08 |
| P-32 | Sensor vs sample temperature | departs | Topic 3; C-02 |
| P-33 | Thermometers in field | not enough detail to tell | B-04 |
| P-34 | Dwell / settling time | departs | Topic 5 |
| P-35 | Remanent field | not enough detail to tell | C-02 alternatives |
| P-36 | Sweep rate and both directions | departs | D-03; E-04 |
| P-37 | Storage atmosphere | not enough detail to tell | Topic 2 |
| P-38 | Number of films | departs | D-05; Topic 7 |
| P-39 | Reference sample characterised | departs | D-01 |
| P-40 | Time between measurements | not enough detail to tell | C-02 |
| P-41 | η from opposite-polarity Ic | departs | C-03; Topic 1 |
| P-42 | Retrapping separated from Ic | departs | B-02, C-03 |
| P-43 | Field-polarity test | departs | B-05 |
| P-44 | Same temperature and range | departs | D-03 |
| P-45 | Simulation relevant to 4–12 K | departs | E-10; Topic 6 |

## Effect on verdicts

No verdict changed.
