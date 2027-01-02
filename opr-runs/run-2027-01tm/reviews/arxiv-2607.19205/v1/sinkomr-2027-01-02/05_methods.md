# Methods deep-dive

## Topic 1: fitting the heat balance

**What the paper does.** Plots J_Q/0.5κ0 against T_M² − T0² and quotes the slope (p. 6).

**How it was checked.** Marker centres were read from the vector graphics of Figs. 2c,d, 3d,e and Supp. Figs. 6, 10–13; axes calibrated from gridlines; T0 taken as the median T_M of points below 0.15 fW; κ0 = 0.946 pW/K². Markers may be up to one marker width off where they overlap; legend markers were excluded.

**Standard practice.** State the range and any phonon term [C-003, C-004].

**Assessment.** Gap. The drawn lines equal free-intercept fits cut at 2.5×10⁻³ K². Neither choice is stated; the fit panels end there. Slope against cut:

| State (figure) | 1.5 | 2.5 | 3.5 | all |
|---|---|---|---|---|
| (−2,0) D1 | 3.91 | 4.12 | 4.42 | 4.87 |
| (−4,0) D1 | 8.02 | 8.09 | 8.33 | 8.90 |
| (−2,2) D1 | 3.62 | 4.01 | 4.43 | 5.00 |
| (−3,−2) D1 | 5.64 | 6.10 | 6.42 | 7.26 |
| (−4,−2) D1 | 7.64 | 8.01 | 8.38 | 9.16 |
| (−4,7/6) D1 | 7.75 | 8.04 | 8.39 | 9.12 |
| (−2,0) D2 | 3.71 | 4.12 | 4.51 | 5.10 |
| (−3,0) D2 | 5.68 | 6.09 | 6.55 | 7.18 |
| (−4,0) D2 | 7.75 | 8.09 | 8.36 | 8.81 |
| (−2,−3) D2 | 3.97 | 4.13 | 4.36 | 4.80 |
| (−4,−2) D2 | 7.41 | 7.94 | 8.06 | 8.89 |
| (−5,−5/6) D2 | 8.86 | 9.96 | 10.37 | 10.77 |
| (−5,−3) D1 | 9.05 | 9.79 | 10.22 | 11.66 |
| (−6,−2) D1 | 11.07 | 11.42 | 11.50 | 12.26 |
| (−8,0) D1 | 14.15 | 14.83 | 15.22 | 15.14 |

Columns are cuts in 10⁻³ K². (Values here are from the T_M panels; for (−3,−2) the fit panel's own points give 5.95 at 2.5.) Statistical errors are 0.06–0.4. The figure shows four of these states.

![Fitted slope divided by 2|t| against the upper fit limit](figures/window.png)

**Claims affected.** C-01, D-01 to D-05, F-01, F-06.

**What would close it.** State the window and intercept, show G_Q against cut, and fit y = a x + b(T_M^p − T0^p) with b and p pinned independently of the channel count.

## Topic 2: heat Coulomb blockade

**What the paper does.** Estimates C ≈ 40 fF and argues absence from the |t| = 4 bath series and integer slopes.

**Standard practice.** Compare with the crossover formula and obtain E_C independently [C-002].

**Assessment.** Gap. Expected deficit in the window (N = 2|t|) with C = 40 fF, T0 = 37 mK: 0.24, 0.32, 0.40, 0.47, 0.52, 0.61 for N = 4, 6, 8, 10, 12, 16. With 160 fF: 0.07–0.24. With 400 fF: ≤0.10. With 20 fF: 0.40–0.81. Neither the data at N ≤ 8 nor those at N = 12, 16 are matched by one value.

**Claims affected.** E-01, E-02, E-04, E-05.

**What would close it.** A measured E_C and one joint fit to all states.

## Topic 3: bath-temperature consistency

**What the paper does.** Fig. 2e: G_Q of (−4,0) at four bath temperatures.

**Standard practice.** Show the data and window for each.

**Assessment.** Gap. A smooth F(T) fitted to the base-temperature data (second- or third-order polynomial in T²) predicts slopes of 8.2 rising to about 9.1–9.2 from T0 = 37.6 to 56.1 mK for a fixed window width; Fig. 2e shows about 8.0.

**Claims affected.** E-03, E-01.

**What would close it.** The four T_M(J_Q) data sets.

## Topic 4: noise calibration and uncertainty

**What the paper does.** Gain from equilibrium noise against temperature at each plateau; T0 from the same line; three gains interpolated (Supp. Figs. 4, 5, 9).

**Standard practice.** Carry gain and T0 uncertainties into the result.

**Assessment.** Calibration sound: a check of the (−1,0) gain and T0 recomputes. Gap in the error budget: a 1% error in the voltage gain g gives about 2.5% in G_Q (2% in g about 5%); 1 mK in T0 about 2% or more; quoted bars are fit errors of 1–2%.

**Claims affected.** C-02, C-03, E-05.

**What would close it.** A combined uncertainty per state.

## Topic 5: state identification and edge transport

**What the paper does.** Fan maps, plateaus, partition check.

**Standard practice.** Quantized Rxy, vanishing Rxx, equal partition.

**Assessment.** Sound for plateaus and partition; fractional-s assignments lack fitted uncertainties.

**Claims affected.** B-01 to B-04.

**What would close it.** Fitted (t, s) with errors.

## Topic 6: samples, replication and availability

**What the paper does.** Two devices; data on request; no code.

**Standard practice.** Deposit raw noise data and analysis.

**Assessment.** Replication across two devices is a strength. Gap in availability, and in the wiring used at negative field.

**Claims affected.** D-04.

**What would close it.** A data deposit and the negative-field configuration.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data deposit | departs | Topic 6 |
| P-2 | analysis repeatable | departs | C-01; Topic 1 |
| P-3 | same values everywhere | departs (sign of 5/6) | B-02, D-03 |
| P-4 | numbers recompute | complies | A-01, C-02, Topic 1 |
| P-5 | figures match text | complies | B-01 |
| P-6 | separate noise data | complies (panels inspected by eye) | Topic 4 |
| P-7 | control states | complies | F-02 |
| P-8 | alternatives measured | departs | E-01 |
| P-9 | evidence proportionate | departs | F-01, F-06 |
| P-10 | conclusions match results | departs | F-03 |
| P-11 | values above limits | departs (high T_M, not discussed) | Topic 1 |
| P-12 | fit range stated | departs | C-01 |
| P-13 | robust to fit choices | departs | Topic 1 |
| P-14 | devices stated | complies | Topic 6 |
| P-15 | scatter fits errors | complies | C-03 |
| P-16 | uncertainty stated | complies (fit only) | C-03 |
| P-17 | calibration carried | departs | Topic 4 |
| P-18 | thermometer calibrated | complies | C-02 |
| P-19 | phonon loss bounded | departs | Topic 1 |
| P-20 | crossover formula | departs | Topic 2 |
| P-21 | E_C independent | departs | E-02 |
| P-22 | equal partition | complies | B-03 |
| P-23 | (t,s) over field range | not enough detail to tell | B-02 |

## Effect on verdicts

No verdict changed.
