# Phase 5: Methods

## Topic 1: Resolving power

**What the paper does.** Fits carbon-tape elastic lines at four energies (Fig. 11, p. 11).

**What standard practice requires.** The number with its settings and calibration; ref 72 states its spectrometer's total resolution and functional form [C-004].

**Assessment.** Gap. Monochromator grating, slit, spectrometer order, repetition rate, count time, eV-per-pixel calibration and uncertainty are missing; the text names a Gaussian while the plotted lines have longer tails. The measurement itself, a diffuse elastic scatterer, is the right one, and all four values clear 10⁴ with either function.

**Claims affected.** E-04, E-05, F-04, G-01.

**What would close it.** A table of settings and widths with errors, at 33 kHz, including one at Cu L3 under science settings.

## Topic 2: Flux, throughput and normalisation

**What the paper does.** Table I quotes a flux figure; FIMs and a power meter are described (pp. 3–4).

**What standard practice requires.** Measured flux at the sample and count rates; the companion chemRIXS paper tabulates flux at its interaction point [C-006].

**Assessment.** Gap. No flux, FIM performance, efficiency or count rate per incident photon is reported; ref 21 is a design study [C-001].

**Claims affected.** B-03, E-01; caveat on A-01.

**What would close it.** Flux curve against energy; FIM linearity and noise; counts per incident photon for one benchmark.

## Topic 3: Timing

**What the paper does.** ATM by spatial encoding (Fig. 9); in-chamber cross-correlation at 1030 nm with 102 Hz undispersed beam (Fig. 10).

**What standard practice requires.** Time resolution for the configuration used in experiments, including grating stretching [C-001].

**Assessment.** Sound for the zero-order test, and the ATM correction visibly repairs a timing jump. Gap for monochromatic operation and for ultraviolet and mid-infrared pumps; the 2 fs figure is not derived.

**Claims affected.** D-06, E-03, G-02.

**What would close it.** Cross-correlations with the monochromator in place, for each pump class.

## Topic 4: Time-resolved processing and controls

**What the paper does.** Alternating pumped and unpumped bursts, difference spectra, 10 s per delay (p. 13).

**What standard practice requires.** Uncertainties on differences and a negative-delay null.

**Assessment.** Sound design: interleaved referencing and a negative delay. Gap: no error bars, a 7% structured residual at −2 ps, one positive delay, one momentum.

**Claims affected.** F-01, F-02, F-05, F-06.

**What would close it.** Errors, a delay trace and a momentum scan.

## Topic 5: Samples and benchmarks

**What the paper does.** Carbon tape, NiO, La2CuO4, LBCO (pp. 11–13).

**What standard practice requires.** Composition, orientation and conditions for each.

**Assessment.** Benchmarks are well chosen and the La2CuO4 momentum is consistent with the stated geometry. Gaps: LBCO doping, NiO count time, spot sizes.

**Claims affected.** E-06, E-08, F-06.

**What would close it.** A sample and conditions table.

## Topic 6: Data availability

**What the paper does.** Data on reasonable request (p. 14).

**What standard practice requires.** Deposited data for headline figures.

**Assessment.** Gap: the spectra behind Figs. 11–14 are not deposited and no analysis code is mentioned.

**Claims affected.** none directly.

**What would close it.** Deposit the spectra and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis availability | departs | Topic 6 |
| P-2 | Uncertainties and calibrations | departs | Topics 1, 3; D-02, D-06 |
| P-3 | References and null checks | complies | Topic 4; F-02 |
| P-4 | Fit models and figures agree | departs | E-04, C-03 |
| P-5 | Evidence matches claims | departs | B-03, G-02 |
| P-6 | Internal consistency | departs | E-01, E-02, D-04 |
| P-7 | Counting errors suffice | complies | E-08, F-05 |
| P-8 | Resolving-power settings stated | departs | Topic 1 |
| P-9 | Time resolution for RIXS beam | departs | E-03 |
| P-10 | Flux or efficiency reported | departs | Topic 2 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 later changed A-01, E-05 and G-01 (see 07_verification.md).
