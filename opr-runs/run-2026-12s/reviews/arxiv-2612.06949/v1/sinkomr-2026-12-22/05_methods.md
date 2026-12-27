# Phase 5: Methods deep-dive

## Topic 1: film temperature under illumination

**What the paper does.** Records R(T) in a PPMS while a laser (spot radius 5.9 mm) shines on the chip (p. 3). The only stated check is ramp-rate variation (p. 6, Fig. S5, not supplied).

**What standard practice requires.** The temperature of the illuminated film measured or calibrated in place. Light on/off heating of about 1.5 K is reported for an illuminated YBCO-based superlattice [C-017].

**Assessment.** Gap, and it governs the headline. Calculation from values read off the figures: (a) wavelength sweep, 300 nm: ΔRn ≈ (0.0145 Ω/K)(−ΔT0.5), r = 0.995, seven points; (b) power sweep, 15 nm: Rn = 37.61 Ω + (0.249 Ω/K)(−ΔT0.5), r = 0.995, ten points, Figs. 3c–d; (c) 300 nm: R(90 K) of the Fig. 2e curves rises as the transition moves to lower readings, (about 0.012 Ω/K over all 14 curves, r ≈ 0.98; the 48 K curve corresponds to a 37 K offset). A film hotter than its thermometer by ΔT gives R_read(T) = R_dark(T + ΔT), hence both a lower apparent Tc and ΔR = (dR/dT)ΔT. The data fit this. They do not prove it: a real Tc change accompanied by a normal-state change in the same ratio is not excluded, and a constant thermal resistance with power proportional to the nominal value cannot give the recovery, so the delivered or absorbed power, or the thermal contact, would have to be non-monotonic (unexplained).

**Claims affected.** C-02, C-05, D-11, D-13, F-03, F-04, F-05, F-06.

**What would close it.** A thermometer film or second unbiased YBCO bridge on the same chip read under each laser setting; measured optical power at the sample for each setting; random-order repeats.

## Topic 2: consistency among figures

**What the paper does.** Presents several R–T data sets for one 300 nm and one 15 nm film.

**What standard practice requires.** One value per condition, or an explanation of differences.

**Assessment.** Gap. 300 nm dark: zero-resistance 81.3 K (Fig. 1g), 85.3 K (Fig. 2d), 84.1 K (Fig. 2g); 90 K resistance about 1.5 Ω (Fig. 1), 0.61 Ω (Fig. 2c), 1.43 Ω (Fig. 2f). 15 nm: about 165 Ω near 90 K (Fig. 1) against 37.5 Ω (Fig. 3), a factor of 4.4; dark zero 67.75 K (Fig. 1g) against 72.9 K (Fig. 3c). Different films, contacts or runs may explain each, but none is stated. At 172.9 mW/cm2 Fig. 4a and Fig. 2g differ by about 3.6 K. Figs. 2e–f and Fig. 2g assign curves to powers differently above about 164 mW/cm2. The text's 71.2 K is the zero value, not the onset.

**Claims affected.** D-01, D-03, D-04, D-12.

**What would close it.** A sample table giving, for each figure, the film, contacts, run and thermal history.

## Topic 3: replication, ordering and uncertainty

**What the paper does.** One sweep per film; no error bars, repeats or sweep order; Fig. 2g and Fig. 5 omit the 833 mW/cm2 point shown in Fig. 2e–f without saying so.

**What standard practice requires.** Repeats, dark measurements before and after, stated exclusions.

**Assessment.** Gap. Effects of 0.1–1 K (wavelength, low-power rise) are within the 1 K spread between the two dark 300 nm runs.

**Claims affected.** C-03, C-06, D-02, D-04, D-11, D-14.

**What would close it.** Repeated, randomized sweeps with dark returns.

## Topic 4: absorbed power and optics

**What the paper does.** Quotes incident power density (calibration in Fig. S2, not supplied); "constant power" for wavelengths; penetration depth taken from ref. 21 [C-007].

**What standard practice requires.** Absorbed power per wavelength and thickness from measured reflectance and transmission.

**Assessment.** Gap. Without it, wavelength and thickness comparisons mix photon energy with deposited heat.

**Claims affected.** B-05, C-03, C-05, D-10, D-14, E-06.

**What would close it.** Reflectance/transmission of the two films and power measured at the sample position.

## Topic 5: magnetotransport and processing

**What the paper does.** 0 and 9 T under light at one power; numerical dR/dT; Fig. 5 is a smooth curve through onset values.

**What standard practice requires.** Dark in-field controls; stated derivative smoothing; calculated or interpolated curves marked as such.

**Assessment.** Partly sound: the broadening and the shoulder are visible. Gap: no dark curves; field orientation unstated; Fig. 5's curve has no points and its second maximum (about 80.8 K near 195 mW/cm2) is interpolation.

**Claims affected.** E-02, E-04, E-06, F-02.

**What would close it.** Dark 9 T data and data points in Fig. 5.

## Topic 6: growth, structure and availability

**What the paper does.** PLD, XRD, STEM; data on request (p. 12).

**Assessment.** Sound in outline: the (00l) series and lattice images support predominantly c-axis films. Gaps: growth values given as ranges; Supplementary Note 1 and Figs. S1–S7 not available; doping not measured; data only on request.

**Claims affected.** A-04, A-05, A-07.

**What would close it.** The supplement and a data deposit with raw R(T) files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs (on request only) | Topic 6 |
| P-2 | analysis repeatable | not enough detail to tell | Topics 5, 6 |
| P-3 | uncertainties | departs | Topic 3 |
| P-4 | calibrations | not enough detail to tell | Topics 1, 4 |
| P-5 | null comparison | departs | D-13 |
| P-6 | ordering effects | not enough detail to tell | Topic 3 |
| P-7 | alternatives tested | departs | Topic 1; F-03 |
| P-8 | processing described | departs | Topic 5 |
| P-9 | raw curves shown | complies | Figs. 2e, 3b |
| P-10 | evidence for tier-3 | departs | D-11, F-03 |
| P-11 | conclusions match results | departs | A-10, F-05 |
| P-12 | values beyond limits | complies | none seen |
| P-13 | same values everywhere | departs | Topic 2 |
| P-14 | numbers recompute | departs | D-03, A-09 |
| P-15 | figures match text | departs | D-01, A-02 |
| P-16 | panels differ | complies | no duplicated traces seen |
| P-17 | replication | departs | Topic 3 |
| P-18 | effect against reproducibility | departs | Topic 3 |
| P-19 | exclusions disclosed | departs | Topic 3 |
| P-20 | film temperature | departs | Topic 1 |
| P-21 | absorbed power | departs | Topic 4 |
| P-22 | persistence test | departs | F-01 |
| P-23 | dark in-field curve | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
