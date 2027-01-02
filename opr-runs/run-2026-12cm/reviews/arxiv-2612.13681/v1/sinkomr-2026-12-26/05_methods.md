# Methods deep-dive

## Topic 1: TDO measurement in pulsed field

**What the paper does.** f_TDO at about 25 MHz, down-sweep, 1.5-10 K, to 91 T (pp.3, 28).

**What standard practice requires.** The relation between signal and conductivity tensor stated, and self-heating or sweep-direction checks.

**Assessment.** Sound for frequencies: oscillations are visible in raw traces (Fig. 2a,d insets) and the down-sweep is chosen for thermalization. Gap: no up/down comparison of amplitudes, no count of crystals or pulses, and the sign mapping from f_TDO to sigma_xx is not stated.

**Claims affected.** E-01, E-02, G-01.

**What would close it.** State the mapping; show up and down sweeps at base temperature.

## Topic 2: Background subtraction, FFT windows, filtering

**What the paper does.** 3rd-order (YVS) and 4th-order (SVS) polynomials; different field windows for slow and fast components; band-pass filters for fans (pp.6, 13-15, 28-29).

**What standard practice requires.** Features shown to be robust to order and window.

**Assessment.** The background upturn above 80 T in SVS is disclosed and handled. Gap: no robustness test of amplitudes against order or window, and the beta' fan uses data above 80 T that the supplement excludes for the same oscillation.

**Claims affected.** C-01, E-01.

**What would close it.** Amplitudes and intercepts for two or three polynomial orders and windows.

## Topic 3: LK mass and Dingle fits

**What the paper does.** Effective field stated as the harmonic mean (p.6); Dingle plots with quoted errors (Fig. 5).

**What standard practice requires.** Fits that follow from the stated parameters, with uncertainties [C-007].

**Assessment.** Gap, the most consequential one. Digitized curves reproduce alpha, beta and beta' masses at the stated field, but the gamma curve corresponds to B near Bmin (mass 3.7 at the stated field), gamma' to 1.68, the 178 T harmonic to 0.34 not 0.47, and all four quoted Dingle temperatures differ from the plotted slopes.

| Orbit | m* quoted | m* from plot at stated <B> | T_D quoted (K) | T_D from plot (K) |
|---|---|---|---|---|
| YVS beta | 0.39 | 0.41 | 4.0 | 5.4 |
| YVS gamma | 2.78 | 3.7 | 15.3 | 6.5 |
| SVS beta' | 0.25 | 0.25 | 3.2 | 4.3 |
| SVS gamma' | 1.52 | 1.68 | 6.0 | 25 |

T_D from the plot uses the quoted m*.

**Claims affected.** B-03, C-02, C-03, D-01, D-03, D-04.

**What would close it.** Refit all amplitudes with one stated convention and publish the amplitude tables.

## Topic 4: Phase analysis

**What the paper does.** Filtered fans with delta = -1/8 for both (pp.13-15).

**What standard practice requires.** Correction sign from carrier type and extremum [C-006]; intercept uncertainty.

**Assessment.** Low Landau indices are reached for SVS beta', which shortens the extrapolation. Gap: the YVS beta sign contradicts Table I; no uncertainties.

**Claims affected.** E-01, E-02, E-03, E-04.

**What would close it.** Corrected delta, uncertainties, direct LK fits of the unfiltered signal.

## Topic 5: DFT and orbit assignment

**What the paper does.** PBEsol with SOC, three compounds, hR cell for SVS; a -10 meV shift for YVS (pp.3-4, 7).

**What standard practice requires.** Competing structures compared with numbers; structure inputs given.

**Assessment.** Methods settings are stated and the large orbits are reproduced to 1-8%. Gap: no hP-SVS frequencies, no CDW-cell coordinates, no shift criterion, no convergence test of small pockets.

**Claims affected.** C-04, C-06, D-01, D-02.

**What would close it.** A full frequency table for hP and hR SVS and the input structures.

## Topic 6: Samples, characterization, data availability

**What the paper does.** Full XRD refinement tables, transport and magnetization on both compounds (Fig. 1, Tables 1-2).

**What standard practice requires.** Sample identity, number of crystals, data access.

**Assessment.** Characterization is sound. Gap: no residual resistivity ratio comparison for the measured TDO crystals, no sample count, no data or code statement.

**Claims affected.** F-07, G-01.

**What would close it.** A data deposit with raw f_TDO(B) traces.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 6 |
| P-2 | uncertainties given | departs | Topics 3, 4 |
| P-3 | alternatives tested by measurement | departs | claims C-04, F-06 |
| P-4 | processing described and robust | not enough detail to tell | Topic 2 |
| P-5 | evidence proportional | departs | claims C-05, F-06, E-04 |
| P-6 | internal consistency | departs | claims B-04, D-03, E-02 |
| P-7 | sample numbers and scatter | not enough detail to tell | Topic 6 |
| P-8 | effective field consistent with fits | departs | Topic 3 |
| P-9 | Dingle values follow from plots | departs | claim D-03 |
| P-10 | fan convention and delta sign | departs | Topic 4 |
| P-11 | competing structures compared | departs | claim C-04 |
| P-12 | shift criterion stated | departs | claim D-02 |

## Effect on verdicts

No verdict changed in Phase 5. Later changes are logged in 07_verification.md.
