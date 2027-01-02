# Phase 5: methods

## Topic 1: electron energy measurement and stability statistics

**What the paper does.** Relative energy from BPMs in a dispersive area after the linac; 1 Hz record over 6 h (Fig. 5a) and a 20,000-shot record over 0.6 s (Fig. 6a).

**What standard practice requires.** A stated measurement band, feedback state, shot selection and BPM calibration; the RF goal in [47] is quoted for a band above 1 Hz [C-001].

**Assessment.** Sound in showing raw shot clouds and histograms. Gap: no dispersion value or calibration, no trip-shot rule, two records only.

**Claims affected.** E-01, E-02, E-03.

**What would close it.** σ per shift over the 2025 run with cuts stated; the BPM dispersion and its measurement.

## Topic 2: centroid–energy correlation and variance decomposition

**What the paper does.** Pearson R between spectral centroid and linac energy; adds a wakefield term from charge jitter (p.7, p.9).

**What standard practice requires.** For correlated regressors, a joint fit; the slope checked against the resonance condition, which gives 2 [C-008].

**Assessment.** Gap. The slope is about 3.8; R² is read as a causal share; 19% and 14% are added; 33% exceeds the 27% maximum that the paper's loss factor, charge jitter (at 75 pC) and a coefficient of 2 allow.

**Claims affected.** E-07, E-08, E-09, E-06.

**What would close it.** Joint regression of centroid on linac energy and charge; a commanded energy step to measure dω/dE.

## Topic 3: FEL pulse energy, power and XTCAV

**What the paper does.** Gas monitor energies (Figs. 4, 5b), power as energy × rate, XTCAV with a lasing-off reference (Fig. 3).

**What standard practice requires.** Detector calibration uncertainty and, for XTCAV, time resolution (reviewer's judgement; benchmarks not opened).

**Assessment.** Sound: lasing-off reference, two shifts that agree in their overlap, power arithmetic consistent (0.275 mJ × 66.3 kHz = 18.2 W). Gap: no calibration uncertainty; no trace at 93 or 71 kHz.

**Claims affected.** C-02, D-01, D-02.

**What would close it.** Calibration statement; a power record at the highest delivered rate.

## Topic 4: start-to-end simulation

**What the paper does.** Astra, Elegant, Genesis; injector emittance scaled to measurement, slice energy spread fitted (1.8 MeV against < 1.4 MeV measured).

**Assessment.** Sound as a disclosed benchmark; it is a fit, and misses the 1490 eV point.

**Claims affected.** D-03.

**What would close it.** A run with measured inputs only, with a stated misalignment and matching model.

## Topic 5: internal consistency of numbers

**What the paper does.** Parameters in Table 1, text and figures.

**Assessment.** Mostly consistent (timing divisors, 20 kW, 18–20 W, 296 cavities). Departures: "over 8,000" against 7,740; Table 1 SXR range extends below any shown lasing; 4.3 GeV (p.9) against 4 GeV (Fig. 2); 3.9 GHz amplifier statement.

**Claims affected.** A-06, B-05, C-04.

**What would close it.** Corrections to the text.

## Topic 6: availability of data

**What the paper does.** Data on request; no code; several key sources are technical notes or conference papers.

**Assessment.** Gap: the records behind Figs. 4–6 are small and could be deposited.

**Claims affected.** E-01, E-08.

**What would close it.** Deposit of the figure data with shot-level charge and energy.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis repeatable | not enough detail to tell | Topics 1, 2 |
| P-3 | Uncertainties stated | departs | Topic 3; B-01 |
| P-4 | Uncertainty propagation | departs | Topic 2 |
| P-5 | Calibrations described | departs | Topics 1, 3 |
| P-6 | Effect-absent comparison | complies | D-01 (lasing off) |
| P-7 | Alternatives measured | departs | E-05, E-08 |
| P-8 | Processing described | not enough detail to tell | E-10; Topic 1 |
| P-9 | Robust to processing choices | not enough detail to tell | E-02 |
| P-10 | Independent evidence | not enough detail to tell | C-01, C-02 |
| P-11 | Conclusions match results | departs | E-01 |
| P-12 | Values consistent | departs | Topic 5 |
| P-13 | Numbers recomputable | departs | A-06; A-07 complies |
| P-14 | Number of records adequate | departs | E-01 |
| P-15 | Exclusion rules disclosed | departs | E-01 |
| P-16 | Jitter window and like-for-like | departs | E-01, E-03 |
| P-17 | Slope against resonance | departs | E-07, E-08 |
| P-18 | RF errors against requirement | complies | B-03 (compared; wording overstated) |
| P-19 | XTCAV resolution and cross-check | departs | D-01 |
| P-20 | Gas monitor calibration | departs | D-02 |

## Effect on verdicts

No verdict changed.
