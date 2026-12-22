# 05 Methods

## Topic 1: Particle field and static texture

**What the paper does.** One 70 µm sphere, saturated at 2.1 T, on a needle; field gauged by GMR (data in the supplement); field profiles in Fig. 1(d) and a simulated texture in Fig. 1(c).

**What standard practice requires.** A shown field calibration, a stated definition and uncertainty of the height z, and a centring criterion.

**Assessment.** Gap. The Fig. 1(d) curves agree with a point dipole only if z is the gap between film and sphere bottom (calculation, this review), while p.4 says the sphere is "placed at z=80 µm above the YIG film". No z or lateral uncertainty. The 90° device shows different S11 and S22 peak frequencies.

**Claims affected.** A-01, A-02, B-05, B-07.

**What would close it.** The GMR map, the z definition and uncertainty, centring shown by S11/S22.

## Topic 2: VNA measurement and controls

**What the paper does.** S-parameters for two staggered-antenna devices, with and without the particle, at several heights.

**What standard practice requires.** Stated power, frequency step, span, bandwidth and background handling; a control that isolates the claimed cause.

**Assessment.** Sound for the existence of particle-dependent transmission: the particle-absent traces are flat and the signal tracks height in two devices. Gap: no uniform-field control, no particle reversal, no absorber on one arc; acquisition settings unstated.

**Claims affected.** A-03, B-01, C-01, B-08.

**What would close it.** Particle reversal (S12 and S21 should swap), an absorber on one arc, a uniform-field sweep.

## Topic 3: Frequency-to-time conversion and peak assignment

**What the paper does.** FFT of the transmission spectra (Figs. 2d, 3d), following [41]; peaks labelled by loop number.

**What standard practice requires.** Processing parameters, a noise floor and a rule for calling a peak [C-001].

**Assessment.** Sound for the first two arrivals at 90° (delay ratio near 3 at five heights). Gap for everything later: no noise floor or criterion, amplitudes inconsistent with the paper's attenuation length, labels away from the expected delays at 180°.

**Claims affected.** B-12, C-07, C-08, E-03.

**What would close it.** Repeated sweeps, stated window and frequency step, noise floor, predicted arrival times and amplitudes for every label.

## Topic 4: Micromagnetic simulation

**What the paper does.** MuMax3 with an ideal sphere and a CPW ending at 50 µm; step excitation and continuous wave.

**What standard practice requires.** Parameters including cell size, damping and boundary treatment; geometry matching the device [C-002].

**Assessment.** Sound as a qualitative demonstration of repeated passage and as an honest display that the wave pattern is not a simple circle. Gap: parameters not available; antenna position differs from both devices; no 180° S21 comparison.

**Claims affected.** D-01, D-02, D-08, D-09, D-12.

**What would close it.** Supplement, and runs for the two real geometries with simulated S21.

## Topic 5: Consistency between measurement, estimate and simulation

**What the paper does.** Compares delays with a DE estimate and with simulation.

**What standard practice requires.** The same comparison for every attributed arrival, with uncertainties.

**Assessment.** Gap. Quarter turn: estimate 42, simulation 46, measured ≈42 ns. Three-quarter: 126, 95, 120 ns. Half turn: 84, 67, ≈140 ns (estimates by the paper's scaling; calculation, this review). kM from the field model is highly sensitive to Bx (about −0.22 rad/µm per mT, or 0.15 to 0.2 rad/µm for 5 µm in height).

**Claims affected.** B-05, C-07, D-11, D-12.

**What would close it.** An uncertainty budget and a 180° simulation.

## Topic 6: Availability

**What the paper does.** No data or code statement; supplement URL is a placeholder.

**What standard practice requires.** Data and code location or a reason; the cited supplement supplied.

**Assessment.** Gap.

**Claims affected.** A-02, D-01, D-08.

**What would close it.** Post the supplement, raw S-parameters and the MuMax3 script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data, code, supplement | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | B-05; Topic 1 |
| P-3 | Effect-absent control | complies | B-01, C-01; A-03 |
| P-4 | Alternatives to looping tested | departs | B-10, C-07; Topic 2 |
| P-5 | Processing steps described | departs | B-09; Topic 3 |
| P-6 | Features above noise | departs | B-12, C-08; Topic 3 |
| P-7 | Evidence proportionate to tier 3 | departs | E-01, E-03 |
| P-8 | Conclusions match results | departs | E-03, E-04 |
| P-9 | Numbers and trends consistent | departs | B-06, C-02 |
| P-10 | Devices and repeats stated | not enough detail to tell | two devices; no repeats stated |
| P-11 | Delays against path over velocity | departs | B-10, B-11, C-07 |
| P-12 | Parasitics, sampling, window | not enough detail to tell | Topic 3 |
| P-13 | Late arrivals against damping | departs | B-12 |
| P-14 | Simulation parameters stated | not enough detail to tell | D-01; Topic 4 |
| P-15 | Simulated geometry matches devices | departs | D-01, D-12 |

## Effect on verdicts

No verdict changed.
