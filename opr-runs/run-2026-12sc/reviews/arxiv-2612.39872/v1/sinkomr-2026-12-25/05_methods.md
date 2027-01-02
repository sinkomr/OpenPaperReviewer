# Methods deep-dive

## Topic 1: Coherent-tone phase-sensitive gain

**What the paper does.** Probe at -120 dBm, IQ demodulation at half the pump frequency, ±20 kHz integration, pump-on/off ratio (Sec. III B; Figs. 5-7), checked against variance-based gain (Fig. S.4).

**What standard practice requires.** A phase-stable source and a phase sweep; a statement of whether band results use one phase or one per frequency.

**Assessment.** Sound. Two extraction methods agree (Fig. S.4a). Band curves use a per-frequency optimum phase, which the captions state.

**Claims affected.** C-01, C-02, C-08.

**What would close it.** A deamplification spectrum at one fixed phase.

## Topic 2: Receiver calibration

**What the paper does.** Mesoscopic-resistor noise source at the squeezer output plane in a second cooldown; mean N_sys = 20.4 quanta (Sec. VI E, App. A).

**What standard practice requires.** A calibrated noise source with its uncertainty budget [C-006], and agreement with the measured gain.

**Assessment.** Gap. No systematic uncertainty (η_cal, cooldown changes), and the detected amplified levels in Fig. 8f exceed what N_sys = 20.4 and the VNA gain allow without large excess noise.

**Claims affected.** D-02, E-02.

**What would close it.** An uncertainty budget and a consistency check on the amplified quadrature, mode by mode.

## Topic 3: Vacuum acquisition, controls and drift

**What the paper does.** 2500 pump-on and 2500 pump-off periodograms; ratio of averages (Sec. VI E).

**What standard practice requires.** Interleaved on/off records against drift [C-001]; a phase sweep of the noise.

**Assessment.** Gap. Interleaving is not stated; no phase sweep, off-phase or idle-pump control is shown. The effect is about 0.06 dB, and values below the physical floor show that effects of about 0.03 dB beyond squeezing are present.

**Claims affected.** E-01, E-02, E-03, E-04.

**What would close it.** Interleaved records, a θ sweep, repeated runs.

## Topic 4: Processing and statistics

**What the paper does.** 800 kHz cubic Savitzky-Golay smoothing; omission of points below the floor; a single band mean (Fig. 8, App. C).

**What standard practice requires.** A stated averaging rule, exclusion fraction and combined uncertainty (GUM, not opened in this run).

**Assessment.** Gap. Smoothing is well described. The averaging rule for -4.8 dB is not; omission affects 6.5 % of the band (33 % below 200 MHz); counting statistics (6.9σ) do not cover systematics.

**Claims affected.** E-02, B-05.

**What would close it.** Linear-power band average with all points and a systematic budget.

## Topic 5: Modelling and cross-validation

**What the paper does.** Distributed-loss model with loss from a 3 K fit and interaction strength from VNA gain (Sec. IV, Fig. 8).

**What standard practice requires.** Comparison of both quadratures with residuals [C-007 for the model].

**Assessment.** Model algebra sound; validation gap. The curves do not follow the data.

**Claims affected.** E-05, E-06, E-07.

**What would close it.** A model with ripple and excess noise compared quantitatively.

## Topic 6: Devices, replication and availability

**What the paper does.** Initial 100 nm devices for coherent data; a new 150 nm device for vacuum data.

**What standard practice requires.** Device identifiers, counts, and data availability.

**Assessment.** Gap: identifiers and number of devices are not given; no data or code statement for the measurements.

**Claims affected.** D-01, C-07.

**What would close it.** A device table and deposited spectra.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties on headline values | departs | E-02; Topic 4 |
| P-3 | Calibration and its uncertainty | departs | D-02; Topic 2 |
| P-4 | Null control for squeezing | departs | E-01; Topic 3 |
| P-5 | Processing steps stated, harmless | departs | E-02; Topic 4 |
| P-6 | Evidence fits priority claims | departs | F-02, F-04 |
| P-7 | Consistency and limits | departs | A-03, B-06, E-02 |
| P-8 | Numbers of devices and repeats | departs | Topic 6 |
| P-9 | Interleaved on/off records | not enough detail to tell | Topic 3 |
| P-10 | Phase sweep of vacuum noise | departs | E-01, E-03 |
| P-11 | Both quadratures match gain, loss | departs | E-02, E-05 |
| P-12 | Fixed versus per-frequency phase | complies | C-01; Topic 1 |

## Effect on verdicts

No verdict changed.
