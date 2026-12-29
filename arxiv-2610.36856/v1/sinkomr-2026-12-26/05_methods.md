# Phase 5: Methods

## Topic 1: From junction voltage to magnetic field

**What the paper does.** Current-biases the junction, records voltage, and plots Bz (Figs. 2–4). The conversion is not described. Fig. 1e inset gives V(Bz) for probe 1 at 35 µA; nothing is given for probe 2 (p. 6).

**What standard practice requires.** A measured transfer curve for the probe in use, a stated operating point on a single-valued branch, and a check of the output against a known field. This is reviewer judgement; no outside benchmark was verified for it.

**Assessment.** Gap. The inset slope (about 11–19 mV/T at zero field) does not reproduce the stated 33 mV/T. The V(B) minimum of probe 1 is near −19 mT, Fig. 4 is taken at −10 mT and reports −17.5 to −30 mT, and the mean of Fig. 4d (−23 mT) is not the applied field. Fig. 3a backgrounds also do not follow the applied field one to one.

**Claims affected.** A-01, A-06, A-07, A-09, C-01, C-02.

**What would close it.** Publish V(B) for both probes, the inversion used, and a retracted-probe field sweep.

## Topic 2: Spatial resolution

**What the paper does.** Gaussian widths of vortex images (Fig. 2) and visibility of a 280 nm pitch wire array (Fig. 4).

**What standard practice requires.** A point, edge or two-object response; resolution is set by sensor size and standoff [C-001]; a vortex can be compared with a monopole λ below the surface [C-004].

**Assessment.** Sound for the vortex widths, which agree with a monopole estimate along y (0.57 µm predicted, 0.53 µm measured; λ = 90 nm assumed). Gap for 80 nm: a periodic pattern tests the response at its period, 280 nm.

**Claims affected.** B-02, B-04, C-01, C-02, D-01, D-02.

**What would close it.** An isolated NbN edge or two features 80 nm apart, imaged at a stated height, with the same probe's vortex width.

## Topic 3: Magnitude of the signals

**What the paper does.** Reports fields without any model comparison.

**What standard practice requires.** An order-of-magnitude check against the source [C-004].

**Assessment.** Gap. Estimates (reviewer's calculation):

- Vortex, ht = 39 nm: z = hJ + λ = 285 + 90 = 375 nm; peak Φ0/(2πz²) = 2.07e-15 Wb / (2π × (3.75e-7 m)²) = 2.3 mT, against about 5.3 mT measured (factor 2.3). With λ = 0 the estimate is 4.1 mT.
- Nanowires: Pearl length Λ = 2λ²/d. For d = 6 nm [C-005] and λ = 200–500 nm (assumed): Λ = 13–83 µm. Sheet current in a narrow strip is K(x) = −2B0x/(µ0Λ). The scale B0·w/Λ is 0.02–0.15 mT for w = 200 nm and B0 = 10 mT, and is only a loose upper bound: the 280 nm Fourier component of this current in an array gives (µ0/2)·K1 = 0.007–0.046 mT at the surface and, times e^(−2π·122/280) = 0.065, 0.0005–0.003 mT at z = 122 nm, against 2.3 mT seen. It scales as d/λ²: d = 20 nm with λ = 200 nm gives about 0.01 mT. It fails if the wires are thick (d near or above λ), which the paper does not say.

**Claims affected.** A-09, C-01.

**What would close it.** Wire thickness and λ, a London-model forward calculation, and the field dependence of the stripe contrast (linear in B0 if diamagnetic).

## Topic 4: Controls on the nanowire image

**What the paper does.** One image at one field.

**What standard practice requires.** A measurement where a magnetic signal should vanish or reverse.

**Assessment.** Gap. No image at zero or reversed field, above Tc, or at a second height, so topographic, force-related or thermal contrast at the wire pitch is not excluded.

**Claims affected.** C-01, C-02.

**What would close it.** Images at +10, 0 and −10 mT and above the wire Tc on the same area.

## Topic 5: Processing, statistics and uncertainty

**What the paper does.** Gaussian fits with error bars in Fig. 2c; straight-line fits. Two probes, one image per condition.

**What standard practice requires.** Stated processing steps, uncertainties on derived values, repeat measurements [C-004 compares fitted with set heights].

**Assessment.** Gap, mostly minor. No uncertainties on distances, tilt, heights or noise levels; no statement of line subtraction or filtering; no data or code statement. The fitted profiles in Fig. 2b show baseline misfit, expected since a monopole profile has longer tails than a Gaussian. The image scatter in Fig. 4d (1.5 mT rms) is about 150 times the value the in-system noise density implies for a 90 ms pixel (about 10 µT, or about 25 µT with the lower slope of A-06; pixel time assumed from 18 min over about 12,000 pixels).

**Claims affected.** A-04, A-07, B-07, C-01.

**What would close it.** Raw voltage maps, processing description, pixel bandwidth.

## Topic 6: Noise measurement

**What the paper does.** Voltage noise at zero field in a shielded room and in the scanner, divided by 33 mV/T.

**Assessment.** The voltage spectra are sound and the less favourable in-system value is reported; the field scale depends on the 33 mV/T slope, which the inset does not show (A-06). The 100 nT/Hz^1/2 value is a white floor above about 300 Hz and includes the preamplifier.

**Claims affected.** A-06, A-07, A-08.

**What would close it.** Spectra at the imaging bias points.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 5 |
| P-2 | Uncertainties on values | departs | Topic 5 |
| P-3 | Voltage-to-field calibration | departs | A-09; Topic 1 |
| P-4 | Control where contrast vanishes | departs | C-01; Topic 4 |
| P-5 | Non-magnetic contrast excluded | departs | C-01; Topic 4 |
| P-6 | Processing described | departs | A-04; Topic 5 |
| P-7 | Evidence in proportion | departs | C-02, A-10, D-01 |
| P-8 | Values consistent across paper | departs | B-03 |
| P-9 | Recomputed numbers agree | departs | A-06, B-07, A-08; A-07 arithmetic agrees |
| P-10 | Number of probes and scans | departs | A-11, B-04 |
| P-11 | Proper resolution criterion | departs | C-02; Topic 2 |
| P-12 | Resolution against size and standoff | departs | C-02; Topic 2 |
| P-13 | Vortex compared with monopole | departs | B-02, B-05; Topic 3 |
| P-14 | Single-valued operating branch stated | departs | A-01; Topic 1 |
| P-15 | Noise under imaging conditions | complies | A-07; Topic 6 |

## Effect on verdicts

No verdict changed in this phase. Phase 7 revised A-06, A-07, A-10 and B-13 (see 07_verification.md).
