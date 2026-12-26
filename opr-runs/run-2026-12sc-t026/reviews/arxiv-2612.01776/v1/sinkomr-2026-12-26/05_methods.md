# Phase 5: Methods deep-dive

## Topic 1: Tracking and fiducial selection

**What the paper does.** Five MIMOSA26 planes, one track per event, χ² < 10, MCP-PMT MIP signal (§4); 500 × 60 µm² fiducial region; resolution 12.3 µm at an LGAD, 14.5 µm at the sensor edges (§3).

**What standard practice requires.** Resolution at the device plane, and a fiducial margin or smearing correction [C-001].

**Assessment.** Sound: the ±30 µm region keeps about 2σ to the pixel edge. Gap: the abstract quotes the smaller, off-plane resolution.

**Claims affected.** A-04, C-03.

**What would close it.** Quote the sensor-plane value.

## Topic 2: Off-sensor floor and event selection

**What the paper does.** Δt window from a Gaussian or EMG fit (2.7–7.7 ns), 5 mV time crossing, per-bias amplitude cut of unstated value (§4.1–4.2).

**What standard practice requires.** Stated thresholds and a measured accidental or off-sensor rate (unverified judgement).

**Assessment.** Gap. Fig. 7 has a floor of 0.9–1.0 % outside the pixel in all four sensors. Dark counts give about 4×10^-5. The floor is not discussed. If it is also present inside the pixel, raw efficiencies are about 1 point high (about 4–7 % of their value). Amplitude cuts are unstated and the 5 mV level lies in the noise of Fig. 5.

**Claims affected.** B-07, C-02, E-05.

**What would close it.** Efficiency with shuffled event pairing and with an out-of-time window; the cut values; efficiency against cut.

## Topic 3: Bias scans, plateaus and maxima

**What the paper does.** Inclusive efficiency against current with statistical errors (Fig. 8); DCR for one pixel per sensor (Fig. 9).

**What standard practice requires.** A plateau shown over a range with a criterion [C-004]; DCR at each quoted operating point [C-002].

**Assessment.** Gap. No criterion or fit; the 0.72 µm data rise and then fall; the maxima and 24.4 % are not traceable to plotted points; DCR is absent above 34.8 µA for 10 nm. The full scan with per-pixel points is a sound and informative presentation.

**Claims affected.** D-01 to D-05.

**What would close it.** A per-pixel table of current, efficiency, DCR; a stated plateau estimator.

## Topic 4: Consistency of text and figures

**What the paper does.** Quotes efficiencies in §4.2 and §5 and plots them in Figs. 7–9.

**What standard practice requires.** One value per quantity.

**Assessment.** Gap: text values differ from the Fig. 8 markers by about 1 point, upward at the map biases and downward at the maxima. Table 2 currents and DCRs agree with Fig. 9.

**Claims affected.** C-05, C-06, D-03, D-05.

**What would close it.** Regenerate from one analysis.

## Topic 5: Comparing geometries

**What the paper does.** One chip per geometry, 2–4 pixels each, equal fill factor, one run.

**What standard practice requires.** Matched operating conditions and spread among devices in the uncertainty (unverified judgement).

**Assessment.** Sound: four geometries measured together on one carrier with one telescope removes run-to-run differences. Gap: no I/I_sw or T_c, one chip per geometry, and pixel spread comparable to the 0.72–1 µm difference. The earlier 75 % at 4.7 nm and 1 µm [C-002] is not discussed.

**Claims affected.** D-04, E-01, E-03.

**What would close it.** Switching currents, T_c, a second chip per geometry.

## Topic 6: Uncertainties and availability

**What the paper does.** Statistical errors on efficiency, a current systematic, Garwood intervals on DCR; no data or code statement.

**What standard practice requires.** A systematic budget [C-001]; available data.

**Assessment.** Gap: no efficiency systematics, no track counts, no data statement. DCR intervals and current systematics are handled well.

**Claims affected.** E-05.

**What would close it.** A budget table, event counts per point, a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available | departs | Topic 6 |
| P-2 | code or analysis detail | departs | Topics 2, 6 |
| P-3 | same values everywhere | departs | Topic 4 |
| P-4 | derived numbers recompute | complies | A-05, C-01; fill-factor ratios and wire lengths check |
| P-5 | figures match text | departs | C-06, D-03 |
| P-6 | separate measurements separate data | complies | Figs. 4–9 show distinct data |
| P-7 | off-sensor control region | departs | Topic 2 |
| P-8 | blinding or fixed analysis | not enough detail to tell | Topic 2 |
| P-9 | alternatives tested | departs | E-01, E-03 |
| P-10 | evidence proportionate | departs | D-01, D-04 |
| P-11 | independent lines of evidence | departs | E-03 |
| P-12 | conclusions match results | departs | D-01, D-04 |
| P-13 | values beyond prior best | complies | none exceeds the earlier 75 % [C-002]; difference not discussed, D-04 |
| P-14 | processing steps described | departs | Topic 2 |
| P-15 | unprocessed data | departs | Topic 6 |
| P-16 | robustness to cuts | departs | Topic 2 |
| P-17 | sample sizes stated | departs | Topic 6 |
| P-18 | effect sizes with uncertainty | complies | §4.2 quotes ± values |
| P-19 | choice of pixel or point disclosed | departs | D-03, D-05 |
| P-20 | scatter fits errors | departs | D-01, C-04 |
| P-21 | uncertainty origin stated | complies | Figs. 8, 9 captions (statistical only; see E-05) |
| P-22 | carried into derived values | departs | D-03, D-04 |
| P-23 | calibration described | complies | current from IV curves; telescope from edges |
| P-24 | resolution at sensor plane | complies | measured, 14.5 µm; A-04 |
| P-25 | accidentals bounded | departs | Topic 2 |
| P-26 | plateau criterion | departs | Topic 3 |
| P-27 | matched conditions | departs | Topic 5 |
| P-28 | DCR at quoted efficiencies | departs | D-05 |

## Effect on verdicts

No verdict changed.
