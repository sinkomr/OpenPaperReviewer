# Phase 5: Methods deep-dive

## Topic 1: Capacitor electrical characterization

**What the paper does.** PV loops and endurance on 30 µm capacitors, PUND switching peaks (Fig. 1c-e, ED Figs. 1-2; p. 16).

**What standard practice requires.** Stated number of devices and spread, a described extraction of Pr and width, matched pre-cycling states.

**Assessment.** Sound in part: pulsed switching peaks and endurance back the loop values. Gap: one device per condition shown, no uncertainty, no fit description, one loop carries two state labels, and RTA is still waking at 10^6 cycles.

**Claims affected.** B-06, B-07, B-08, B-12.

**What would close it.** Device counts and scatter; state of each plotted loop.

## Topic 2: Phase and orientation mapping (4D-STEM)

**What the paper does.** Precession-averaged nanobeam diffraction with kinematical template matching against four phases (p. 17).

**What standard practice requires.** Attention to the closeness of the candidate phases [C-009], overlap in projection, match confidence and grain-level statistics.

**Assessment.** Sound: precession averaging reduces dynamical effects and several lamella thicknesses were used. Gap: no confidence maps, grain counts, per-lamella scatter or RTA thicknesses; orientation histograms are not set against the random expectation (uniform in |cos θ|).

**Claims affected.** C-02, C-05, D-06, D-07.

**What would close it.** Grain-weighted histograms with N, a simulated-data test of the classifier.

## Topic 3: Synchrotron GIXRD texture

**What the paper does.** 59 keV GIXRD on capacitor rows, azimuthal profiles of selected rings (pp. 5-6, 17-18).

**What standard practice requires.** The same film state in the compared samples, intensity scales, and a pole-figure or orientation-distribution fit before a fiber axis is assigned (unverified judgement).

**Assessment.** Sound: as-deposited control and TiN reference rings. Gap: by the Methods' step order, RTA film outside the capacitors would crystallize uncapped while EFC film there stays unfielded (not stated for the GIXRD samples); no fit; no intensity scale on the profiles; (002) maxima split about 90°; beam geometry stated two ways; background subtraction and smoothing window not described.

**Claims affected.** D-02, D-03, D-04, D-06, D-08.

**What would close it.** Capped blanket films or large electrodes for RTA, and a quantitative texture fit.

## Topic 4: FeFET fabrication and pulsed readout

**What the paper does.** Bottom-gated IWO FeFETs, set pulse then read at 0.5 V (pp. 6-7, 16; Fig. 4f).

**What standard practice requires.** Both processes described, matched operating points and device populations.

**Assessment.** Sound: three sweeps per device and six EFC devices shown. Gap: no RTA FeFET process, very different read on/off ratios (1.1-1.3 against 5-8), one RTA device per width, reset amplitude not stated.

**Claims affected.** E-02, E-03, E-05, E-07, F-01, F-02.

**What would close it.** RTA process disclosure; threshold-offset-matched reads; statistics over many devices.

## Topic 5: Controls on the cause

**What the paper does.** Compares 500 °C RTA with 140 °C field crystallization.

**What standard practice requires.** Changing one variable at a time, or a budget for each.

**Assessment.** Gap: temperature, field, time and poling all differ; no field-amplitude series, no zero-field 140 °C hold, no sample separating texture from phase fraction.

**Claims affected.** B-02, C-03, D-07.

**What would close it.** Field series at fixed temperature and time with phase, texture and Pr on the same samples.

## Topic 6: Availability and statistics

**What the paper does.** No data or code statement; no uncertainties or sample sizes anywhere.

**What standard practice requires.** A data statement and stated sample sizes.

**Assessment.** Gap.

**Claims affected.** All quantitative claims.

**What would close it.** Deposited raw loops, 4D-STEM data, diffraction images and analysis scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties stated | departs | Topics 1, 6 |
| P-3 | Like-for-like controls | departs | D-06, Topic 5 |
| P-4 | Alternatives to texture tested | departs | D-07 |
| P-5 | Processing steps described | departs | Topic 3 |
| P-6 | Conclusions match results | departs | F-01, F-02 |
| P-7 | Methods agree quantitatively | departs | D-06 |
| P-8 | Consistent values and text | departs | B-12, D-03, D-08, E-08, A-04 |
| P-9 | Separate panels, separate data | departs | B-12 |
| P-10 | Sample sizes and selection | departs | C-05, E-07 |
| P-11 | Phase assignment validated | not enough detail to tell | C-02 |
| P-12 | Compared with random orientation | departs | C-05 |
| P-13 | Peaks where fiber axis predicts | departs | D-03, D-04 |
| P-14 | Same film state diffracts | departs | D-06 |
| P-15 | Matched FeFET operation and process | departs | E-03 |
| P-16 | Variability on a population | departs | E-07 |

## Effect on verdicts

No verdict changed.
