# Phase 5: Methods deep-dive

## Topic 1: Current-sourced I-V sweeps as the only electrical method

**What the paper does.** Every I-V curve is taken by forcing the anode current and reading the voltage ("current source mode", p. 12), either as a slow staircase (steps of 0.01 to 1 s, Fig. 2f) or with millisecond pulses (insets of Fig. 2a and 2c). The Methods give one sweep recipe (1 nA to 100 µA in steps of about 99 nA), which cannot have produced the panels that resolve currents below 10 nA (Fig. 1g, 2h, 3c). No voltage-sourced measurement with a load, and no waveform against time, is shown.

**What standard practice requires.** Current forcing is the right way to trace an S-shaped characteristic without destroying the device, and the paper says so. It cannot show bistability or latching: on such a curve each forced current has one voltage, so the state is set by the current and not by the device's history. Thyristors are devices that "can be switched between two different conductance states" [C-004]; showing that takes a fixed supply voltage and load, a trigger, and the state recorded before and after. The paper's own description of the latching test (p. 7) is of this kind.

**Assessment.** Gap. The method is sound for B-01, B-02, D-01, D-10, E-01 and F-01, which are statements about the swept curve. It does not reach D-06, D-07, D-08 or D-09.

**Claims affected.** D-06, D-07, D-08, D-09, G-01, G-05.

**What would close it.** Time traces at fixed anode voltage and load, with single gate and light pulses, and the sweep settings for each panel.

## Topic 2: Devices, replication and statistics

**What the paper does.** "Several" devices were made (p. 3). Box plots carry about 20 (Fig. 2d), 15 (2e), 10 (2g, 3e) and 6 or 7 (4c) points. The headline device (Fig. 1d) is called the maximum. Most trends (gate, sweep rate, temperature at CG = +2 V, light) have a representative curve and a box plot.

**What standard practice requires.** The number of independent devices, the unit behind each plotted point, and how the device shown was chosen (C-STATISTICS 1 and 3).

**Assessment.** Partly sound: showing distributions beside representative curves is more than many device papers do, and the trends in the medians are clear. Gap: the number of devices is never given, a point may be a device or a sweep, the same devices are not said to be followed across conditions, and the 183 V device lies outside every distribution shown, with a snapback current a thousand times larger. The one trend with the opposite sign (temperature at CG = 0 V, Fig. 1g) has no statistics.

**Claims affected.** B-02, B-04, D-01, D-14, C-06, E-06, G-06.

**What would close it.** A table of devices with their VBO, VH and snapback current, and which device each panel shows.

## Topic 3: Identity of data across panels

**What the paper does.** Fig. 2a (gate voltage), Fig. 2f (sweep rate) and Fig. 3a (temperature at CG = +2 V) are presented as three experiments. Their conducting branches sit at the same five voltages (19.1, 15.8, 10.8, 7.5, 5.6 V at 0.45 µA) and follow one another within 0.2 V down to 0.06 µA; their blocking branches differ. Fig. 3d agrees within 0.2 V with the curves of Fig. 3a read at the foot of the branch (0.028 µA), and does not say what its points and bars average. Fig. 4d differs from Fig. 4b by up to 4 V. Fig. 3c has a current axis a factor of ten below Fig. 3a and 3b. The fit of Fig. 1f spans voltages absent from the trace it is said to describe. Fig. 2i shows a breakover of 50 V at a gate voltage for which Fig. 2a and 2e show 7 to 25 V.

**What standard practice requires.** Panels presented as separate measurements show separate data, or say that they are replotted (C-CONSISTENCY 4); quantities carry one definition across panels.

**Assessment.** Gap, and the one that touches the most claims. The review describes what the figures show and cannot say which labels are right. Until the source of each curve is given, the on-state trends against gate voltage, sweep rate and temperature are not independently evidenced. The breakover trends are less affected, since the blocking branches differ and the box plots are separate.

**Claims affected.** D-03, D-11, E-03, C-03, D-09, F-04, E-02.

**What would close it.** The data file behind every curve in Fig. 1f, 2a, 2f, 2i, 3a, 3c, 3d, 4b and 4d, with device and conditions.

## Topic 4: Evidence for avalanche multiplication

**What the paper does.** A photocurrent map up to 3.9 V (Fig. 1e); a fit of ln(1-1/M) against ln(V) over 17 to 19 V (Fig. 1f); a temperature series at CG = 0 V on one device (Fig. 1g).

**What standard practice requires.** The fit needs M defined against a saturation current, "M = IDS/Isat" [C-001], with the range and device stated. The cited work combined the fit with a temperature series and spatially resolved light emission in a single-channel device [C-001]. A gain measurement near breakdown is the direct test.

**Assessment.** Gap. Field localization at one junction is shown, and the sign of one temperature trend fits. The fit cannot be tied to the device, M is undefined, the map stops a factor of ten below breakover, and the exponent is read as an efficiency although in the model a larger n means less multiplication below breakdown. Applying a single-junction formula to the terminal current of a four-layer device also folds the transistor gains into M.

**Claims affected.** C-02, C-03, C-04, C-05, C-07, C-10, F-02, F-03.

**What would close it.** Photocurrent gain against bias up to breakover at fixed power; the fit redone on the stated device with the baseline shown.

## Topic 5: Controls for the four-layer mechanism

**What the paper does.** Only the complete three-terminal device is measured. The device of Fig. 1d has a fourth electrode on the n1 band whose use is not described. No single band, single junction or three-layer segment is swept. Light is placed only at J2. The bias of the silicon substrate is not stated.

**What standard practice requires.** A comparison in which the effect should be absent (C-CONTROLS 1). It matters here because thyristor-like curves arise without junctions [C-004] and current-controlled negative resistance can come from Joule heating [C-005].

**Assessment.** Gap for regeneration and for the contrast with single junctions. The paper's data do rule out self-heating for the nanoampere devices: snapback occurs at about 1 µW and at a fixed current while the power changes by 40% (D-04). That is a real control by estimate, though the paper does not draw it. For the device of Fig. 1d, at 2.9 mW, the same estimate gives a rise of 4 to 60 K and heating is not excluded.

**Claims affected.** C-08, C-09, G-01, G-02, F-02.

**What would close it.** Sweeps of the p1-n1-p2 and n1-p2-n2 segments and of one junction with the existing electrodes; breakover against spot position; the substrate bias.

## Topic 6: KPFM and the field estimate

**What the paper does.** A surface-potential step of 70 mV and a depletion width of 1 µm are quoted from KPFM (pp. 3, 5) with no image, profile or description of the measurement. The width is divided into the breakover voltage to give a critical field.

**What standard practice requires.** The profile, the mode and the resolution; and, for a field at breakover, the width at that bias. In two dimensions the depletion width grows linearly with the potential across the junction [C-003].

**Assessment.** Gap. The arithmetic gives 1.8 MV/cm, not 1; the width at 183 V would exceed the device on either the two-dimensional or the bulk scaling; a 70 mV step is small for a junction between a p-type and an n-type semiconductor with gaps near 1.5 eV and is not discussed.

**Claims affected.** A-05, A-06, B-05.

**What would close it.** The KPFM data, and potential profiles under reverse bias.

## Topic 7: Environment, drift and order of measurements

**What the paper does.** All electrical measurements are in air (p. 12). Sweeps last seconds to minutes; temperature runs to 160 °C on a heating stage. The order of temperatures, powers and sweep rates is not given, and no curve is repeated at the end of a series.

**What standard practice requires.** A check that the device returns to its starting curve, since TMD devices show sweep-rate-dependent breakdown and recoverable threshold shifts from defect states [C-001], and adsorbates change on heating in air.

**Assessment.** Gap. The breakover voltage depends threefold on sweep rate at rates of nanoamperes per second, which points to a slow process in the sample; the estimate in D-12 puts the junction's own response about three hundred times faster. Without return sweeps the temperature trends (opposite in sign at CG = 0 V and +2 V) cannot be separated from changes of the sample.

**Claims affected.** C-07, D-10, D-12, E-02, E-05.

**What would close it.** Return sweeps, hold-time tests at fixed bias, and one series in vacuum.

## Topic 8: Growth and structural characterisation

**What the paper does.** Growth by gas switching over a mixed source, described with temperatures, flows and times (p. 11); an optical image of a multi-band flake; one HAADF-STEM image and a diffraction pattern (Fig. 1a, 1b).

**What standard practice requires.** The route is established for monolayers [C-002]. Composition maps and a thickness profile normally accompany it.

**Assessment.** Sound as far as shown: the growth recipe is specific enough to repeat and the lattice is continuous across the boundary imaged. Gap of presentation: Raman, PL and thickness data are referred to the Methods or the supplementary files and are not in the main text.

**Claims affected.** A-01, A-02, A-04.

**What would close it.** The maps and height profile in the main text or supplied files.

## Topic 9: Availability of data, code and supplementary material

**What the paper does.** "Supplementary files available online" (p. 13), with no location; none on the arXiv record. No data or code statement. The main text never names a supplementary figure.

**What standard practice requires.** Data for the main results in a repository, or a reason why not (C-AVAILABILITY 1).

**Assessment.** Gap. Nine claims could not be evaluated because their evidence is not in the main text, and the questions under Topic 3 can only be settled from the source data.

**Claims affected.** A-04 to A-10, F-03, G-07.

**What would close it.** The supplementary files as arXiv ancillary files, and the curve data in a repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9 |
| P-2 | Analysis repeatable | departs | C-03, D-07, D-11; Topic 4 |
| P-3 | Uncertainties stated | departs | B-05, C-03, A-04 to A-06; no headline value has an uncertainty |
| P-4 | Uncertainties propagated | departs | B-05 |
| P-5 | Instrument calibration | not enough detail to tell | A-05, A-06, F-01; Topic 6 |
| P-6 | Control comparisons | departs | C-08, G-02, F-02; Topic 5 |
| P-7 | Ordering and selection | not enough detail to tell | Topic 2, Topic 7 |
| P-8 | Alternatives tested | departs | C-07, C-08, C-10, D-12, F-02 |
| P-9 | Processing steps described | departs | C-03, D-05; Topic 1 |
| P-10 | Unprocessed data shown | departs | D-06, D-07, A-07 to A-09 |
| P-11 | Robustness to processing | departs | C-03 |
| P-12 | Evidence for tier-3 claims | departs | G-01, C-04 |
| P-13 | Independent lines of evidence | departs | C-10, D-06, D-08 |
| P-14 | Conclusions match results | departs | B-04, B-06, E-05, F-05, G-04, G-05, G-08 |
| P-15 | Values beyond usual limits | departs | C-04, C-09, B-02 |
| P-16 | Same values everywhere | departs | A-04, B-04, D-09; spot size in F-01 |
| P-17 | Numbers recomputable | departs | B-05 (1.8 against 1 MV/cm); complies for B-03 and F-01 |
| P-18 | Figures match text | departs | C-03, D-09, D-13, E-02 |
| P-19 | Separate panels, separate data | departs | D-03, D-11, E-03; Topic 3 |
| P-20 | Sample size stated | departs | D-14; Topic 2 |
| P-21 | Effect sizes with uncertainty | complies in part | box plots for D-01, D-10, E-01, F-01; none for C-06 |
| P-22 | Selection disclosed | complies in part | B-02: "maximum" stated in the text, not in the abstract or conclusion |
| P-23 | Scatter fits the measurement | departs | E-03 (Fig. 3d does not say what its points and bars average; they coincide with the curves of Fig. 3a) |
| P-24 | User concerns | not applicable | standard review |
| P-25 | Switching at fixed bias | departs | D-06, D-08; Topic 1 |
| P-26 | Fewer-junction controls | departs | C-08, G-02; Topic 5 |
| P-27 | On-state voltage against junction drops | departs | C-09 |
| P-28 | Multiplication fit defined | departs | C-03; Topic 4 |
| P-29 | Width at operating bias | departs | B-05; Topic 6 |
| P-30 | Drift checked | not enough detail to tell | C-07, D-12; Topic 7 |

## Effect on verdicts

No verdict changed.
