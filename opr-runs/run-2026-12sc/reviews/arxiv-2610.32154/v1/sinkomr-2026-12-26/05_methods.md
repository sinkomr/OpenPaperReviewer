# Phase 5: Methods deep-dive

## Topic 1: Devices and operation

**What the paper does.** Two 10 µm strips (3.2, 6.4 µm) from one 15 nm NbN film, 6 K, bias 0.8 Isw (Sec. II).

**What standard practice requires.** Geometry, film and bias stated; count rates, dark counts and efficiency where a detector is offered as a platform.

**Assessment.** Sound for description. Gap: no efficiency, dark-count or latching data, although Sec. V mentions latching.

**Claims affected.** F-01.

**What would close it.** Count-rate and dark-count against bias for both devices.

## Topic 2: Illumination and photon-number calibration

**What the paper does.** 515 nm pulses at 100 kHz, focused to an estimated w0 ≈ 0.3 µm; power varied; labels from temporal order and area-versus-power.

**What standard practice requires.** For a coherent source, one mean photon number proportional to power and Poisson-weighted components [C-001]; a stated power reference plane.

**Assessment.** Gap. ⟨n⟩ is not proportional to P, Device A areas disagree with Poisson weights, P implies about 5×10^6 photons per pulse, and the spot is neither measured nor located.

**Claims affected.** A-03, B-02, B-03, B-05, E-06, F-01.

**What would close it.** A global fit across a calibrated attenuation series; spot scan; tomography.

## Topic 3: Timing chain

**What the paper does.** Bias tee, 20 MHz-1 GHz amplifier, PicoHarp 300 CFD, laser sync, 4 ps bins; correctly notes the bin is not the timing response.

**What standard practice requires.** An instrument-response budget and a check for amplitude or rise-time walk [C-001].

**Assessment.** Partly sound (CFD, stated bin). Gap: no jitter budget, waveforms or walk control.

**Claims affected.** E-07, C-04.

**What would close it.** Instrument response with attenuated pulses; per-n waveforms; delay against fixed-threshold and CFD settings.

## Topic 4: Decomposition and fitting

**What the paper does.** EMG mixture plus constant; parameters averaged over power.

**What standard practice requires.** Stated constraints, shared parameters, cost function, residuals, uncertainties [C-001].

**Assessment.** The EMG form is a sound choice and the curves follow the data. Gap: none of the items above is given; σn and the Poisson fits are only in a supplement that is not available.

**Claims affected.** B-01, B-06, C-04, D-05.

**What would close it.** Fit description, residual panels, parameter table per power.

## Topic 5: Phenomenological models

**What the paper does.** Eq. (6) for τn, Eq. (10) for µn.

**What standard practice requires.** Stated fixed values that match the fits, validity range respected, all parameters listed.

**Assessment.** Gap: β differs between text and figure; barrier negative; τ0 and µc unlisted; uniform absorption assumed despite a focused spot. Eq. (6) with the quoted c, p follows the overall fall of τn but misses A at n=2 and lies above B at n=6-8.

**Claims affected.** E-01 to E-07, E-10.

**What would close it.** Refit and one parameter table; an out-of-sample prediction.

## Topic 6: Data and code availability

**What the paper does.** No statement; supplement referred to but not supplied.

**What standard practice requires.** Histograms and analysis code available or described enough to redo.

**Assessment.** Gap.

**Claims affected.** B-03, B-06, C-04.

**What would close it.** Deposit histograms per power and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | supplement available | departs | B-06, C-04 |
| P-3 | uncertainties and their meaning | departs | C-01, C-02, Topic 4 |
| P-4 | power, photon and spot calibration | departs | A-03, B-05 |
| P-5 | walk or rise-time control | departs | E-07 |
| P-6 | alternatives tested | departs | E-05, E-07 |
| P-7 | fitting described | departs | Topic 4, E-09 |
| P-8 | raw data with residuals | not enough detail to tell | Fig. 2 shows raw points, no residuals; B-01 |
| P-9 | independent line for n | departs | B-02, F-01 |
| P-10 | abstract and title match results | departs | D-01, D-04 |
| P-11 | values consistent | departs | E-01, E-03 |
| P-12 | derived numbers recompute | departs | E-01, E-02 |
| P-13 | figures readable | departs | Fig. 2b has no y ticks; B-03 |
| P-14 | counts, devices, choice of powers | departs | B-07 |
| P-15 | scatter against noise | not enough detail to tell | B-01 |
| P-16 | power scaling and Poisson weights | departs | B-03 |
| P-17 | top bin as Nmax or more | departs | B-02 |
| P-18 | resolvability criterion | complies | D-02, D-05 |
| P-19 | timing budget | departs | Topic 3 |
| P-20 | absorption sites against illumination | departs | E-06 |

## Effect on verdicts

No verdict changed in Phase 5.
