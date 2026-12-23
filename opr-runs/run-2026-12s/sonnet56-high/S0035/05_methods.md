# Phase 5: Methods deep-dive

## Topic 1: growth, structure and device preparation

**What the paper does.** Water-assisted CVD with carrier-gas switching, optical imaging, one HAADF-STEM interface image with diffraction, e-beam lithography, Ni/Au and Pd/Au contacts, vacuum anneal (pp. 3, 11-12).

**What standard practice requires.** The growth route is documented in the cited work [C-005]. For a transport claim, the polarity and contact behaviour of each segment in the measured devices should be shown.

**Assessment.** Sound for growth and interface structure. Gap: no Raman/PL map of a device, no dimensions of the measured channels, and no FET or junction data in the paper (they may be in supplementary files that were not available). An electrode on the n1 stripe in the Fig. 1d inset is not explained.

**Claims affected.** A-04, A-05, A-06, C-03.

**What would close it.** Per-segment transfer and output curves, junction I-V, channel width and lengths, the bias state of every electrode.

## Topic 2: current-sourced I-V, latching and holding

**What the paper does.** Keithley SMUs in current-source mode under ambient conditions; "current source sweeps ranging from 1nA to 100 uA in steps of ~99 nA"; 4 ms current pulses for latching (pp. 7, 12).

**What standard practice requires.** A step and range matched to the curves; settling time set against cable and probe capacitance; compliance; latching and holding currents measured by their definitions; a voltage-bias or load-line check of turn-on.

**Assessment.** Gap. With a 1 nA start and 99 nA steps the second point is at 100 nA, so this setting cannot have produced the curves that break over at about 0.1-25 nA (Figs. 1g, 2a, 2c, 2f, 2h, 3). The stated procedure therefore does not describe most of the data. Delay times, sweep direction and compliance are missing. No gate current is recorded. Settling: charging 100 pF to 50 V at 25 nA takes 0.2 s (assumed capacitance; 20 ms for 10 pF), against 4 ms pulses. The Fig. 2c timing inset gives a 0.2 uA pulse for curves that are plotted only to 2 nA.

**Claims affected.** B-02, B-06, C-03, D-04, D-06, D-07.

**What would close it.** The sweep parameters for each figure; a capacitance check (same sweep on a resistor or open probes, and at two ramp rates); voltage-pulse transients.

## Topic 3: consistency between panels and values

**What the paper does.** Presents gate, slew-rate and temperature series (Figs. 2a, 2f, 3a), device statistics (Figs. 2d, 2e, 2g, 3d, 3e, 4c) and one record trace (Fig. 1d).

**What standard practice requires.** Separate measurements show separate data; one value per quantity, or differences explained.

**Assessment.** Gap, and the most consequential one for the data.
- Five on-state branches coincide across Figs. 2a, 2f and 3a within about 0.3 V (group D).
- VBO at CG = 0 is 183 V (Fig. 1d), 19 V (Fig. 2c), 29 V (Fig. 1g), 54 V (Fig. 2a), 72 V (Fig. 4b), median 68 V (Fig. 2d).
- At CG = +2 V and room temperature the median is 27 V (Fig. 2e) and 57 V (Fig. 3e); if Fig. 3e is right, +2 V barely lowers VBO from the 68 V at 0 V.
- At CG = 8 V: 23.5 V (Fig. 2a), 7-23 V (Fig. 2e), 50 V (Fig. 2i).
- Breakover current: about 0.1 nA in Fig. 2c; 2.4 nA (Fig. 3c) against about 25 nA (Fig. 3a-b) for the same voltages; 15 uA in Fig. 1d.
- Spot size 0.1 um (Fig. 4 caption) against about 1 um (Methods).
- Delta-V in the Fig. 2f inset does not follow from the main panel.

**Claims affected.** B-02, B-04, B-07, D-03, D-12, E-02, F-01.

**What would close it.** A device table saying which device each trace and each statistical point is, and the raw files.

## Topic 4: avalanche analysis

**What the paper does.** Fits ln(1 - 1/M) against ln V and quotes n = 32 (Fig. 1f); quotes a threefold change under light; estimates E = VBO/W (p. 5).

**What standard practice requires.** M defined against a measured saturation or dark current, the fit made on the breakdown curve it describes over a useful voltage range [C-001]; uncertainty on n.

**Assessment.** Gap. The data plotted diverge near 19 V while the curve named breaks over at 183 V. M is not defined, the fit window is 1.6 V, no uncertainty is given, and the illuminated fits are absent. E = VBO/W gives 1.8 MV/cm from the paper's inputs, not 1.

**Claims affected.** B-03, B-05, C-01, C-02, C-07, C-08, F-04.

**What would close it.** Raw data and definition behind Fig. 1f; fits for several devices; potential profile under bias.

## Topic 5: controls for the thyristor interpretation

**What the paper does.** Varies CG, current ramp, temperature and light on multijunction devices.

**What standard practice requires.** A structure in which the effect should be absent (single junction, three segments), a test of the alternatives (contacts, traps, capacitance, heating), and the defining thyristor tests.

**Assessment.** Gap. No control structure, no reverse characteristics, no transient turn-on, no repeat or recovery test. Self-heating is unlikely at nA breakover (about 1 uW) but is open for the 2.7 mW point of Fig. 1d.

**Claims affected.** C-03, C-07, D-04, G-02.

**What would close it.** Single-junction and n-p-n / p-n-p controls from the same growth; gate-pulse transients.

## Topic 6: optical measurements

**What the paper does.** 532 nm illumination at J2 at 0.74, 6.04 and 70 uW; box plots of VBO with six points per power (Fig. 4c); a low-bias scanning photocurrent map (Fig. 1e).

**What standard practice requires.** Stated spot size and power at the sample, position controls, time-resolved response under voltage bias.

**Assessment.** Sound for the observation that breakover falls monotonically with power in the trace and in the six-point statistics. Gap in the mechanism: spot size contradictory, position controls and transients absent, map lines unlabelled.

**Claims affected.** C-05, F-01, F-03, F-05.

**What would close it.** Position-resolved, pulsed-light turn-on measurements.

## Topic 7: statistics, uncertainty and availability

**What the paper does.** Box plots over devices (about 6 to 20 points); no data or code statement; "Supplementary files available online" (p. 12) with no link, and no arXiv ancillary files.

**What standard practice requires.** The number of distinct devices and what a point is; definitions of VBO, VH, IH, IL, delta-V and error bars; data available.

**Assessment.** Device-to-device statistics are a strength: they carry the CG, ramp-rate, temperature and light trends. Gaps: the unit of a point is not stated, the groups may not be the same devices, headline numbers come from one trace outside the statistics, and nothing is available to recheck.

**Claims affected.** A-07, B-02, B-04, B-07, E-04.

**What would close it.** Device identifiers, definitions, raw data in a repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and supplement available | departs | Topic 7; A-03 to A-06 |
| P-2 | Uncertainties on headline values | departs | B-02, C-01 |
| P-3 | Propagation into derived values | departs | B-03; Topic 4 |
| P-4 | Calibration of optics and temperature | not enough detail to tell | Topic 6; F-02 |
| P-5 | Control without the effect | departs | Topic 5; A-05 |
| P-6 | Ordinary alternatives tested | departs | C-03, C-09 |
| P-7 | Processing steps described | departs | Topic 4; D-12 |
| P-8 | Robustness of fit window | departs | C-01 |
| P-9 | Strength for exceptional claims | departs | B-02, C-01, G-02 |
| P-10 | Independent lines of evidence | departs | C-07 |
| P-11 | Conclusions matched to results | departs | C-02, G-04 |
| P-12 | Values beyond limits | departs | F-01 (spot size); C-01 |
| P-13 | Same values everywhere | departs | Topic 3 |
| P-14 | Derived numbers recomputable | departs | B-03, D-12; F-02 complies |
| P-15 | Figures show what text says | departs | C-05, D-09 |
| P-16 | Separate measurements, separate data | departs | group D header; D-03 |
| P-17 | Number of devices stated | not enough detail to tell | Topic 7 |
| P-18 | Effect sizes with spread | complies | Figs. 2d, 2e, 2g, 3e, 4c; D-01, D-08, E-04 |
| P-19 | Choice of shown trace disclosed | departs | B-02 |
| P-20 | Scatter fits measurement | departs | group D header |
| P-21 | Miller analysis made properly | departs | C-01 |
| P-22 | IL and IH measured by definition | departs | D-06 |
| P-23 | Trigger changes breakover | departs | D-04; D-01 |
| P-24 | Source settings match current scale | departs | Topic 2 |
| P-25 | Spot, power and position control | departs | F-01 |
| P-26 | KPFM shown and W justified | departs | A-03, B-05 |

## Effect on verdicts

No verdict changed.
