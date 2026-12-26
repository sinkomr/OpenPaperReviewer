# Methods deep-dive

## Topic 1: Loopback phase noise and the tone count

**What the paper does.** Median phase-noise spectra of 410 tones in front-panel loopback, raw and with three principal components removed (Sec. 2.2, Fig. 1).

**What standard practice requires.** The requirement and tone count beside the data, since noise per carrier rises as 10 log10(Ntones) in the design's own budget [C-001].

**Assessment.** Sound as a like-for-like comparison of the two modes; gap for requirement compliance. Calculation with the law of [C-001], levels read from Fig. 1 right (±0.2 dB), requirement -95 dBc/Hz:

| Ntones | FIRESS white (dBc/Hz) | PRIMAger white (dBc/Hz) | Margin, PRIMAger (dB) |
|---|---|---|---|
| 100 | -106.3 | -105.4 | 10.4 |
| 200 | -103.3 | -102.4 | 7.4 |
| 410 (measured) | -100.2 | -99.3 | 4.3 |
| 700 | -97.9 | -97.0 | 2.0 |
| 1008 | -96.3 | -95.4 | 0.4 |
| 1400 | -94.9 | -94.0 | -1.0 |

Scaling: NSD(N) = NSD(410) + 10 log10(N/410). It assumes fixed full-scale output shared among tones, fixed crest factor and a converter-noise floor; it fails where tone-independent noise (phase noise of the clock, drift) or intermodulation dominates. The 100-tone value of [C-001], -105 dBc/Hz, lies about 1.3 dB above this line (FIRESS).

**Claims affected.** B-07, B-08, B-09.

**What would close it.** Spectra at the flight tone count with the RF boards in the path.

## Topic 2: Spectral estimation and common-mode removal

**What the paper does.** Plots spectra; removes "the top three common modes" by principal component analysis (Fig. 1 caption).

**What standard practice requires.** Record length, segment length, window and averaging, and the lowest resolved frequency.

**Assessment.** Gap. None is stated. The bin spacing read from Fig. 1 right is about 0.145 Hz, so segments are about 7 s; in Fig. 2 about 0.018 Hz, about 55 s (calculation, ±10%). The flat common-mode-removed curves bound the knee at about 0.14 Hz or below, not below 0.1 Hz. Removing three modes is in line with the design's plan to do this on the ground [C-001]; its effect on a common-mode sky signal is not a readout question.

**Claims affected.** B-04, B-06, B-10.

**What would close it.** Longer records and a stated estimator.

## Topic 3: Cross-talk injection

**What the paper does.** Phase-modulates one of 512 tones at about 1.8 Hz and compares its peak with the other channels (Sec. 2.3, Fig. 2).

**What standard practice requires.** Known modulation depth, a margin above the noise floor, more than one aggressor, and a modulation-off control (unverified judgement).

**Assessment.** Largely sound. All victims, including both neighbours, are monitored. The ratio is noise-limited: bound (dB) = peak PSD − victim floor PSD in the same bin. Averaging M segments or restoring full tone power would deepen it. A faint rise at the modulation frequency in the envelope of the other channels may be real pickup at about -63 dB (visual reading; a spectrum of the worst victim would settle it). One aggressor was used.

**Claims affected.** C-01, C-03.

**What would close it.** Repeat for several aggressor frequencies; report the worst victim.

## Topic 4: Detector sweep

**What the paper does.** Sweeps a FIRESS prototype array in about 1 kHz steps (Sec. 3, Fig. 3).

**What standard practice requires.** RF chain, temperatures and drive power.

**Assessment.** Adequate for a demonstration; the conditions are not stated.

**Claims affected.** D-01, D-02.

**What would close it.** A sentence giving chain, stage temperature and tone power.

## Topic 5: Real-time glitch removal

**What the paper does.** Running mean, trigger and de-trigger thresholds, hold of last good mean, run on one channel twice with removal on and off (Sec. 3.1, Fig. 4).

**What standard practice requires.** Efficiency, false-trigger rate and dead fraction at the expected rate, with events identified [C-004].

**Assessment.** The twin-output test is a clean demonstration. Gaps: two events only; thresholds and mean length not given; no coincidence test. Dead-fraction estimate (calculation): f = R × t_hold, valid for f well below 1.

| R (per s per pixel) \ t_hold (ms) | 0.3 | 0.6 | 1 | 2.7 | 5 |
|---|---|---|---|---|---|
| 0.5 | 0.015% | 0.03% | 0.05% | 0.14% | 0.25% |
| 2 | 0.06% | 0.12% | 0.2% | 0.5% | 1.0% |
| 7.5 | 0.23% | 0.45% | 0.75% | 2.0% | 3.8% |
| 29 | 0.9% | 1.7% | 2.9% | 7.8% | 14.5% |
| 100 | 3% | 6% | 10% | 27% | 50% |

The rows 7.5 and 29 per second are the L2 projections of [C-004].

**Claims affected.** E-05 to E-12.

**What would close it.** Injected-pulse tests over amplitude and rate.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** A statement of where the traces and analysis can be had.

**Assessment.** Gap, of little weight for a proceedings report.

**Claims affected.** None.

**What would close it.** Release of the spectra and timestreams.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | analysis described | departs | Topic 2 |
| P-3 | uncertainties on levels | departs | Topics 1, 3 |
| P-4 | scale calibration described | not enough detail to tell | Topic 4 |
| P-5 | effect-absent comparison | complies | claims C-03, E-05 |
| P-6 | alternatives tested | departs | claims B-02, E-08 |
| P-7 | raw beside processed | complies | Figs. 1, 4 |
| P-8 | robustness to choices | departs | Topic 5 |
| P-9 | conclusions match results | departs | claim B-09 |
| P-10 | consistency of values | complies | claim B-03; "410" and "over 400" agree |
| P-11 | figures readable | complies | Fig. 3 ordinate is in arbitrary dB |
| P-12 | units and selection stated | not enough detail to tell | "randomly chosen" examples, one channel |
| P-13 | noise against requirement | departs | Topic 1 |
| P-14 | record reaches stated frequency | departs | Topic 2 |
| P-15 | more than one aggressor | departs | Topic 3 |
| P-16 | removal characterised | departs | Topic 5 |
| P-17 | events identified | departs | claim E-08 |

## Effect on verdicts

No verdict changed.
