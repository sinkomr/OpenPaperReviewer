# 05 Methods deep-dive

## Topic 1: Imaging signal and samples

**What the paper does.** p. 5: deoxycholate dispersion, 561 nm, 605/70 bandpass (short) and 700 long pass (long); longer tubes seen as elongated objects.

**What standard practice requires.** The tracked emission is identified [C-001].

**Assessment.** gap: no spectrum or blank; the short-tube filter excludes E11 near 985 nm.

**Claims affected.** B-01, C-03, F-01

**What would close it.** Emission spectrum of the tracked objects or a corrected filter list.

## Topic 2: Intensity calibration and comparison with FCS

**What the paper does.** p. 5-6: nominal power over the FWHM disc with 50% assumed transmission; FCS side P/(πw²).

**What standard practice requires.** Measured sample-plane power and equivalent definitions on both sides [C-001].

**Assessment.** gap: nominal value is 1.45 times the beam peak at the assumed transmission; transmission unmeasured; absorbance ratio nearer 1.3. The waist analysis itself is sound and chooses the conservative end.

**Claims affected.** B-05, E-02, E-04, E-05, E-07, F-03

**What would close it.** Power meter at the sample, beam map, local intensity per track, measured absorbance.

## Topic 3: Estimator and localisation error

**What the paper does.** Two-lag slope; σ = 0.12 µm measured on immobilised tubes; motion-blur term; lags chosen by simulation.

**What standard practice requires.** Handle static and dynamic error [C-007]; justify the number of lags [C-008].

**Assessment.** sound.

**Claims affected.** B-03, B-04

**What would close it.** Nothing needed.

## Topic 4: Selection and exclusion

**What the paper does.** ≥25 frames; slope window 1.0-1.4 (23% out); brightest 600.

**What standard practice requires.** Show sensitivity to each cut.

**Assessment.** gap: not shown. My simulation indicates the slope cut does not hide an 8% change. The ranking assumes equal sampling per setting. One Methods paragraph says all tracks were averaged, another the brightest 600.

**Claims affected.** B-06, C-04, C-05

**What would close it.** Table of s against cut values and video counts.

## Topic 5: Statistics and replication

**What the paper does.** Per-track ordinary least squares; longer tubes 13 tubes × 3 settings × 2 recordings.

**What standard practice requires.** Replicate unit is the video, preparation or tube; effect sizes with uncertainty.

**Assessment.** gap: no video or preparation count; no uncertainty for the longer-tube change. The paired, order-reversed design for longer tubes is sound.

**Claims affected.** C-03, D-02, E-05

**What would close it.** Clustered or bootstrap SE; per-tube slopes.

## Topic 6: Internal consistency

**What the paper does.** Ranges, captions, units.

**What standard practice requires.** One value and unit per quantity.

**Assessment.** gap: two-fold against 2.9-fold range; Fig. 2a caption intensities; Dr in µm² s⁻¹; "D = 0.96 kW cm-2" (p. 6); two Methods descriptions of the averaging.

**Claims affected.** D-01, D-03, D-08

**What would close it.** Corrected caption, units and text.

## Topic 7: Availability

**What the paper does.** Data DOI; no code statement.

**What standard practice requires.** Resolving repository and code or full description.

**Assessment.** gap: DOI not registered at review; no code.

**Claims affected.** B-08

**What would close it.** Publish the deposit with scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | B-08; Topic 7 |
| P-2 | Analysis reproducible | departs | Topic 7 |
| P-3 | Uncertainties stated | departs | C-03, D-02; Topic 5 |
| P-4 | Calibrations carried through | departs | B-05; Topic 2 |
| P-5 | Positive or negative control | departs | F-01, E-05 |
| P-6 | Order and blinding | complies | D-07 (order); no blinding stated |
| P-7 | Alternatives excluded | not enough detail to tell | B-01, F-01 |
| P-8 | Processing described | complies | Topic 3, Topic 4 |
| P-9 | Robust to cuts | departs | B-06, C-05 |
| P-10 | Conclusions match results | departs | F-01 |
| P-11 | Independent lines | departs | F-01: tracking only |
| P-12 | Values beyond limits | complies | D-05, stated and discussed |
| P-13 | Same values everywhere | departs | D-08; Topic 6 |
| P-14 | Derived numbers recompute | complies | E-01, E-04, B-04 |
| P-15 | Figures and units agree | departs | D-01, D-03; Topic 6 |
| P-16 | Unit of replication | departs | C-03; Topic 5 |
| P-17 | Null effect sizes | departs | D-02 |
| P-18 | Exclusions and scatter | departs | B-06, F-05 |
| P-19 | Localisation error and lags | complies | B-03, B-04 |
| P-20 | Same detected population | not enough detail to tell | C-05 |
| P-21 | Signal identified | departs | B-01 |
| P-22 | Intensity definitions equivalent | departs | B-05, E-05 |
| P-23 | Wall theory gives quantity | departs | D-06 |

## Effect on verdicts

No verdict changed.
