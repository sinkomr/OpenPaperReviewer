# Methods deep-dive

## Topic 1: Spatial calibration

**What the paper does.** Erf fits to chessboard edges for five objectives (Fig. 2); distortion quoted without data.
**What standard practice requires.** Shown calibration with realistic uncertainty (C-UNCERTAINTY).
**Assessment.** Sound for scale and spot size; gap for distortion. Error bars are much smaller than the scatter.
**Claims affected.** A-04, A-05, A-06.
**What would close it.** Distortion data; scatter-based uncertainties.

## Topic 2: Laser-heating thermometry

**What the paper does.** A Nb bridge, resistance against spot position at seven base temperatures (Fig. 3).
**What standard practice requires.** Calibration over the whole inversion range; power dependence.
**Assessment.** The threshold method is a neat and sound use of one junction near Tc. Gaps: inversion rule, flat 8.4 K curve, R(T) above 10 K, power series.
**Claims affected.** B-01 to B-04.
**What would close it.** R(T) to 100 K, a power sweep, a stated inversion procedure.

## Topic 3: Reconstruction and acquisition

**What the paper does.** Harmonics from SR830s, Hermitian extension, inverse FFT; mirror test (Fig. 4).
**What standard practice requires.** Stated convention and settings; known-signal test in the configuration used [C-001].
**Assessment.** The mirror test is a good validation. Gaps: transform convention, offsets, time constant, dwell, total time, three-instrument phase match.
**Claims affected.** C-02, C-03, C-06, C-08, C-12.
**What would close it.** Code or formulae; scan protocol; a test with all three lock-ins.

## Topic 4: Delay analysis (reviewer's forward calculation)

**What the paper does.** Fits delay against distance linearly (Fig. 6d) and sets the slope equal to 1/√(2Dω).
**What standard practice requires.** Fit the model's prediction of the measured quantity.
**Assessment.** Gap. Eq. 8 was summed for odd n = 1 to 599 with D = 41.7 mm²/s and f1 = 180 Hz; "delay" is the time of the temperature maximum after switch-off.

| r (µm) | delay of maximum, point source (ms) | line of sensitive points (ms) | phase delay of fundamental, point source (ms) |
|---|---|---|---|
| 25 | -0.002 | -0.001 | 0.081 |
| 50 | 0.001 | 0.001 | 0.163 |
| 100 | 0.006 | 0.010 | 0.326 |

Values near zero, including the small negative ones, are within the truncation and grid error (about ±0.005 ms). Analytic check: after switch-off the maximum of a point-source response at r ≪ λ falls at a few µs (of order r²/(4D) divided by a logarithm), here 6 µs at 100 µm.

Point source, other D (ms at r = 25, 50, 75, 100 µm): D = 1: 0.020, 0.117, 0.340, 0.705; D = 2: 0.009, 0.048, 0.137, 0.291; D = 5: 0.003, 0.015, 0.042, 0.088 (D in mm²/s). None is linear in r.

Core of the calculation (Python, numpy):

```python
n = np.arange(1, 601, 2); w = 2*np.pi*180.0; D = 41.7e-6
t = np.linspace(0, 1/180, 20000, endpoint=False)
H = np.exp(-np.sqrt(1j*n*w/D) * r)          # line geometry: 2*K0(sqrt(1j*n*w/D)*r)
y = sum(np.imag(h*np.exp(1j*k*w*t))/k for k, h in zip(n, H))
delay = t[np.argmax(y)] - 0.5/180
```

Checked in Phase 7 with an independent time-domain solution (superposed erfc step responses): the same delays (0.006 ms point, 0.010 ms line at 100 µm; 0.326 ms fundamental). A two-timescale saturating-exponential fit with a free time offset gives 0.018 ms for the 100 µm model waveform. The mid-level crossing of that waveform lags by 0.17 ms, but this is not the paper's definition of the delay and is not linear in r.

Limits: semi-infinite, uniform, no boundary resistance; the measured signal is weighted by the device's current distribution, and the paper's delay comes from a two-timescale fit.
**Claims affected.** E-04, E-05, E-06, F-05, D-14.
**What would close it.** Forward fit of the waveforms, or first-harmonic phase against distance.

## Topic 5: Thermal model of the resonator

**What the paper does.** COMSOL profile convolved with J², compared by eye with five frames.
**What standard practice requires.** Time-trace comparison with independently fixed parameters.
**Assessment.** The current-weighting idea is sound [C-003]. Gap: parameters tuned, Cv tied to D, no traces.
**Claims affected.** D-13, D-14, D-15.
**What would close it.** Simulated δ̄(t) and position traces; independent κ and Cv.

## Topic 6: Data, sample and replication

**What the paper does.** One resonator data set; no data or code statement; Supplementary animation not in the listing.
**What standard practice requires.** Sample characterization and availability.
**Assessment.** Gap.
**Claims affected.** D-01, F-07, F-08.
**What would close it.** Tc and R(T); deposit harmonic maps.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Known-signal test | complies | claims C-11, F-01 |
| P-2 | Periodicity, drift, synchronization | not enough detail to tell | Topic 3 |
| P-3 | Processing steps described | departs | claims C-02, C-08 |
| P-4 | Real time resolution measured | departs | claim C-12 |
| P-5 | Acquisition settings stated | departs | claim C-06 |
| P-6 | Realistic uncertainties | departs | claims A-02, E-04 |
| P-7 | Linearity and J² weighting | not enough detail to tell | claims D-04, F-03 |
| P-8 | Spatial calibration shown | departs | Topic 1 |
| P-9 | Thermometer calibration, power test | departs | Topic 2 |
| P-10 | Sample characterized | departs | claim D-01 |
| P-11 | Frequency or spot-size dependence | departs | claims D-08, D-15 |
| P-12 | Quantitative model comparison | departs | Topic 5 |
| P-13 | Fitted quantity matches formula | departs | Topic 4 |
| P-14 | Conclusions within results | departs | claims F-05, F-07 |
| P-15 | Data and code available | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
