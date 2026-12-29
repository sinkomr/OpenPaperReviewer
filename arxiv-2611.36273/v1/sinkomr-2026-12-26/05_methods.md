# Phase 5: Methods deep-dive

## Topic 1: Sample preparation and residue characterization
**What the paper does.** CVD graphene (one supplier), PMMA transfer, I-line lithography, ~150 °C anneal; AFM, SEM, Raman, XPS (Figs. 1, 2, S2, S3).
**What standard practice requires.** Before/after imaging for a process-induced change; stated process parameters.
**Assessment.** The imaging of residue on real devices, including an AFM manipulation sequence, is a sound start. Gaps: no pre-anneal image, no anneal time or atmosphere, no dome statistics, XPS fit that misses the data.
**Claims affected.** A-01 to A-06, G-01.
**What would close it.** Same-area AFM before and after annealing on several devices; refit XPS with residuals.

## Topic 2: Raman and strain
**What the paper does.** Three point spectra (Fig. 2b, Table S1).
**What standard practice requires.** Stated laser and spot, baseline treatment, maps; D band needs a defect [C-010].
**Assessment.** Gap: quoted ratios disagree with Table S1; no strain measurement; edges not controlled.
**Claims affected.** B-01 to B-06.
**What would close it.** Raman maps with 2D-G correlation on several devices.

## Topic 3: Transport and RF measurement
**What the paper does.** Gate maps at six drive frequencies, I-V, S11.
**What standard practice requires.** A described and calibrated circuit; stability diagrams; charging energy against kT; independent R and C [C-008, C-009].
**Assessment.** Gap: there is no methods section. The I-V conductance and the stated C are both incompatible with blockade at 300 K; R is assumed; no capacitance data; map axes are gate voltages while the maps resemble the device outline.
**Claims affected.** C-01 to C-09, E-01 to E-04.
**What would close it.** Circuit diagram, calibration, raw data, temperature dependence.

## Topic 4: Pulsed coherence measurement
**What the paper does.** One trace against pulse duration (Fig. 4).
**What standard practice requires.** Pulse sequence, readout, power and detuning dependence, instrument control [C-006, C-007].
**Assessment.** Gap: none of these; stated period (66 ns) and decay times disagree with the figure; T2(f) panel absent.
**Claims affected.** D-01 to D-06.
**What would close it.** The above, plus raw data.

## Topic 5: Gas sensing: calibration and controls
**What the paper does.** S11 at nine concentrations in dry air, N2 purge, humidity series (Figs. 5d-f, S5, S6).
**What standard practice requires.** Calibrated dilution, blank noise, repeats, carrier-only and interferent controls.
**Assessment.** The humidity series and the reporting of the strong humidity loss are useful. Gaps: no noise or sigma, no repeats at each concentration, no carrier-only control, no dilution description, no Δf extraction method; the 3-sigma line behind the 20 ppb limit has no stated origin.
**Claims affected.** F-01 to F-12.
**What would close it.** Blank statistics and randomized, replicated, calibrated exposures.

## Topic 6: Statistics, data and code
**What the paper does.** "Data is available upon a reasonable request."; multiple devices said to be fabricated.
**What standard practice requires.** Number of devices per result; data for headline results.
**Assessment.** Gap: no device count or identification; no uncertainties except "±4 ppb" without origin; no code.
**Claims affected.** All headline claims.
**What would close it.** Device table and deposited raw data.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties with origin | departs | F-02, C-04 |
| P-3 | Calibration described | departs | Topic 3, 5 |
| P-4 | Controls where effect absent | departs | C-07, F-02 |
| P-5 | Alternatives tested | departs | C-02, B-05 |
| P-6 | Processing described, raw data | departs | C-08 |
| P-7 | Evidence matches claim size | departs | D-01, G-03 |
| P-8 | Values within established limits | departs | C-01, D-01 |
| P-9 | Internal consistency | departs | B-02, D-02, F-06 |
| P-10 | Figures show what is said | departs | E-03, F-08 |
| P-11 | Sample numbers, replication | departs | Topic 6 |
| P-12 | Scatter against noise | not enough detail to tell | F-02, C-07 |
| P-13 | Charging energy and resistance | departs | C-01 |
| P-14 | Rq measured independently | departs | C-03, C-04 |
| P-15 | Rabi tests | departs | D-05 |
| P-16 | D-band mechanism | departs | B-03 |
| P-17 | Gas controls | departs | F-02 |

## Effect on verdicts
No verdict changed.
