# Phase 5: Methods deep-dive

## Topic 1: J-V efficiency and current calibration

**What the paper does.** J-V under "AM 1.5G, 100 mW cm-2" with a Keithley 2400 (p.5); window of about 2.5 mm set by tape (p.4).

**What standard practice requires.** Aperture mask, simulator calibration with a reference cell, agreement of Jsc with integrated EQE, replicates (benchmark C-015 not read: unverified judgement). The relation Jsc = q integral(EQE x photon flux) is elementary.

**Assessment.** Gap. Using Fig. 4a and ASTM G173 [C-016], EQE-integrated Jsc is 20.3 (Gr), 20.7 (PP), 21.0 (trilayer) mA/cm2 for 400-1100 nm, against 28.2, 28.9, 33.0. Ratios 1.39, 1.40, 1.57. A second, independent reading in Phase 7 gave 20.2, 20.6 and 21.2. Sensitivity: a +-2 point reading error in EQE moves each integral by about +-0.7 mA/cm2; 280-400 nm can add at most 1.4. Neither closes the gap.

**Claims affected.** B-01, B-02, B-04, B-05, C-05.

**What would close it.** Masked J-V on a calibrated simulator, EQE with stated calibration and bias light, several devices.

## Topic 2: Replication and statistics

**What the paper does.** One curve per device type; no device count.

**What standard practice requires.** Number of devices and spread.

**Assessment.** Gap. Differences of about 1 efficiency point (trilayer vs PP/n-Si) cannot be judged without spread. The large contrasts (FF gain over Gr/n-Si; 29 vs 90 % retention) are less exposed but still single cells.

**Claims affected.** B-02, B-03, B-04, E-01, E-02, E-03, F-04.

**What would close it.** At least several devices per type with mean, spread and best.

## Topic 3: Diode parameter extraction

**What the paper does.** ln J-V for n and barrier; dV/dlnJ for Rs; dashed "guides to the eye" (Fig. 2b,c).

**What standard practice requires.** Stated fit window, Richardson constant and temperature; the two Cheung plots consistent [C-008].

**Assessment.** Sound for Rs: slopes reproduce 5.3, 1.0 and 1.2 ohm cm2. Gap for n and barrier: the trilayer guide line gives n about 1.9 and barrier 0.79 V, not 1.51 and 0.84 V; as a consistency check (the paper uses dV/dlnJ only for Rs), the Cheung intercepts give n about 3.1 (Gr), 1.8 (PP), 3.7 (trilayer), a high-bias estimate whose ranking is the reverse of Table 1.

**Claims affected.** B-07, B-08, B-09, B-10, D-08.

**What would close it.** Fit windows, raw data, C-V barriers.

## Topic 4: Raman doping analysis

**What the paper does.** 2D peak position in two traces (Fig. 1f inset).

**What standard practice requires.** G and 2D together to separate strain from doping [C-005], on the same substrate.

**Assessment.** Gap.

**Claims affected.** C-01, B-11.

**What would close it.** Before and after maps of G and 2D, or Hall measurements.

## Topic 5: Transient photovoltage and photocurrent

**What the paper does.** 639 nm laser excitation; decay times read as lifetimes; no bias light, load or fit stated.

**What standard practice requires.** Exclude capacitive and RC discharge [C-007].

**Assessment.** Gap. The traces are useful as relative response times. The caption swaps panels (a) and (b).

**Claims affected.** C-05, D-01, D-02, D-03, D-05.

**What would close it.** Bias-light series and measured capacitance.

## Topic 6: Ageing test and barrier mechanism

**What the paper does.** Day 1 and day 75, room temperature, 20-30 % RH, unencapsulated, three cells.

**What standard practice requires.** Intermediate points, replicates, a humidity variable or water measurement if moisture and impermeability are claimed.

**Assessment.** Sound: conditions are stated and the day-75 parameters are tabulated, and the contrast is large. Gap: no measurement isolates water or graphene permeability; CVD graphene is known to fail as a long-term oxidation barrier on copper [C-004]. Table S1's trilayer Voc (0.48 V) disagrees with its own PCE (0.47 V fits).

**Claims affected.** D-07, E-02, E-03, E-04.

**What would close it.** Humidity-controlled ageing with replicates and a water-uptake measurement.

## Topic 7: Availability and reporting

**What the paper does.** Supplementary figures and a table are included. No data or code statement. Silicon doping, EQE calibration, PEDOT:PSS grade and mixing ratios are not given. Reflectance axis is unnumbered.

**What standard practice requires.** Enough to repeat the work.

**Assessment.** Gap.

**Claims affected.** C-03.

**What would close it.** A methods completion and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 7 |
| P-2 | uncertainties on numbers | departs | Topic 2 |
| P-3 | instrument calibrations described | departs | Topic 1; claim C-03 |
| P-4 | controls for effects | not enough detail to tell | claims E-03, F-04 |
| P-5 | alternatives tested by measurement | departs | claims C-01, E-03 |
| P-6 | fitting steps described | departs | Topics 3, 5 |
| P-7 | evidence matches claim size | departs | claims E-03, F-03 |
| P-8 | internal consistency | departs | claims D-03, E-02; Topics 3, 5 |
| P-9 | panels show separate data | complies | Figs. 1-5 compared; shared day-1 curves are stated as such |
| P-10 | device count and scatter | departs | Topic 2 |
| P-11 | J-V against EQE current | departs | Topic 1 |
| P-12 | aperture mask | not enough detail to tell | Topic 1 |
| P-13 | two diode plots consistent | departs | Topic 3 |
| P-14 | strain separated from doping | departs | Topic 4 |
| P-15 | TPV distinct from RC | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
