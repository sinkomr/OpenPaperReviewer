# Methods deep-dive

## Topic 1: Conductance-matrix measurement and sign convention

**What the paper does.** Two-sided lock-in measurement at 77 and 17 Hz through I-V converters with a grounded Al lead (Fig. S1, Sec. I).

**What standard practice requires.** A stated current direction and matrix symmetries checked against theory [C-004]; AC amplitude and base temperature stated.

**Assessment.** Gap. All four elements are measured, which is a strength. The nonlocal sign is opposite to Eq. (1); the AC amplitude is not given; no exchange of electronics tests the one-sided negative signal.

**Claims affected.** A-04, B-03, E-02.

**What would close it.** State the convention and amplitudes; swap frequencies and leads.

## Topic 2: Samples

**What the paper does.** One transport device (Figs. 1-4, S3-S5, S8) and a separate TEM device (Fig. S2).

**What standard practice requires.** The number of devices and whether features recur.

**Assessment.** Gap. No statement of how many devices were measured; interfaces of the measured device are not characterized; the Al lead is broken in the sister device.

**Claims affected.** F-01, F-02.

**What would close it.** Replicate devices with continuous leads; microscopy of the measured one.

## Topic 3: Transport and heating model

**What the paper does.** Three-terminal BTK with a phenomenological R_I(V_s), a local temperature law with cross-terms and BCS gap suppression (pp.6-7).

**What standard practice requires.** Parameters listed, comparison in physical units, sensitivity analysis.

**Assessment.** Sound in structure: self-consistent current conservation and the circuit reproduce the map topology, and a simple recomputation from Fig. 2i agrees with the sloped lines. Gap: no parameter values, arbitrary units, misprinted Eqs. (10)-(11), energy reference in A and B unstated.

**Claims affected.** C-01, C-02, C-03, C-05, C-06.

**What would close it.** Parameter table and overlay in mV and 2e²/h; released code.

## Topic 4: Heating exponent and temperature series

**What the paper does.** Fits dip positions to T = (T0^γ̃ + c|V_a|)^(1/γ̃) for data and simulation (Sec. III).

**What standard practice requires.** Exponent with uncertainty, ideally from measured dissipated power [C-005].

**Assessment.** Gap. Treating data and simulation alike is a sensible device, but no uncertainty or sensitivity is given, and the dip closing temperature (about 1.05 K) is not compared with any measured T_c.

**Claims affected.** C-06, C-07, C-11.

**What would close it.** T_c of the Al lead and induced gap; fit against I·V.

## Topic 5: Low-bias data and processing

**What the paper does.** Zoomed maps with clipped colour scales (Fig. 4, Fig. S4); guide lines drawn by eye.

**What standard practice requires.** Line cuts with noise, stated processing.

**Assessment.** Partly sound: the g_RL bands are well above pixel noise and follow temperature. Gap: no line cuts or noise figure for the weak patches; no processing description.

**Claims affected.** B-03, B-04.

**What would close it.** Unclipped line cuts from repeated scans.

## Topic 6: Availability

**What the paper does.** Zenodo DOI for data and code (p.6).

**What standard practice requires.** A deposit a reader can open.

**Assessment.** The DOI resolves; its contents could not be opened here, so completeness was not checked.

**Claims affected.** none.

**What would close it.** Not applicable.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code deposit | not enough detail to tell | Topic 6 |
| P-2 | Analysis reproducible from text | departs | C-01; Topic 3 |
| P-3 | Consistent samples and values | departs | Topic 2; A-02 |
| P-4 | Equations and numbers recompute | departs | C-01, A-04 |
| P-5 | Figures match text | departs | A-04, C-09 |
| P-6 | Separate panels, separate data | complies | S3a and S4a show one data set, presented as the same sweep type |
| P-7 | Controls for claimed effect | departs | B-03, E-01 |
| P-8 | Blinding or fixed analysis | not applicable | device physics |
| P-9 | Alternatives tested by measurement | departs | C-04, E-01 |
| P-10 | Processing described, raw data | not enough detail to tell | Topic 5 |
| P-11 | Features robust to scales | complies | Fig. S4 and Fig. 4 agree for g_RL |
| P-12 | Evidence fits tier-3 claims | departs | E-01, E-03 |
| P-13 | Independent lines of evidence | departs | A-02, F-01 |
| P-14 | Conclusions match results | departs | F-01, E-05 |
| P-15 | Values against limits | departs | E-04, C-09 |
| P-16 | Number of devices | departs | Topic 2 |
| P-17 | Effect sizes with noise | departs | B-04 |
| P-18 | Scatter fits measurement | complies | maps and cuts show ordinary noise |
| P-19 | Uncertainties | departs | C-05, C-06 |
| P-20 | Instrument calibration | not enough detail to tell | Topic 1 |
| P-21 | Sign convention | departs | A-04 |
| P-22 | Self-gating and division excluded | departs | E-01, E-05 |
| P-23 | Length dependence for CAR | departs | E-01 |
| P-24 | Exponent from measured power | departs | C-06 |

## Effect on verdicts

No verdict changed.
