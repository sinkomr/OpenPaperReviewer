# Phase 5: Methods deep-dive

## Topic 1: Lock-in Hall measurement under helicity switching

**What the paper does.** Switches a 5 GHz drive between LHCP and RHCP at 83.099 kHz, 1 mA dc bias, differential preamp and lock-in (Fig. 1C, p. 8).

**What standard practice requires.** A Hall signal shown to be odd in bias current and in helicity, with X and Y recorded; contacts able to see the voltage claimed [C-011].

**Assessment.** Sound: modulating helicity at constant nominal power is a good way to separate a field-odd signal from heating; the drive-off samples of each series are differential and filtered. Gap: no bias reversal, zero-bias, source-off, phase or port-balance data; only a magnitude is shown; a 0.25-0.9 nV signal independent of power is present in every series.

**Claims affected.** B-01, B-02, B-03.

**What would close it.** X and Y versus power at +I, −I and 0, and with the source terminated.

## Topic 2: Baseline referencing, zeroing and plotted range

**What the paper does.** Fig. 2B is A(−4.5 dBm) − A(P) (reproduced here to 0.002 nV), compared with an unreferenced simulation that is set to zero by hand above the threshold; the plot stops at +4 dBm.

**What standard practice requires.** One processing for data, controls and model, with propagated errors.

**Assessment.** Gap. The caption states the referencing and the manual zeroing, but not that the sign is reversed (baseline minus signal). The model is not referenced, the baseline error is not propagated, the controls are not treated the same way, and the range omits excursions at +5.5, +6.5 and +10 dBm comparable to the +1 dBm peak. Refits with consistent referencing give β² of 86 ± 40 (common baseline error carried) against 29.2: β is poorly constrained.

**Claims affected.** C-03, C-04, C-05, D-01, E-03, E-04, E-06.

**What would close it.** Signed voltages that need no reference, or identical referencing everywhere.

## Topic 3: Noise and statistics

**What the paper does.** 270 s per point, nine 30 s blocks, mean and SEM; one sweep on one film.

**What standard practice requires.** A noise figure consistent with the instrument settings, a stated test, replication.

**Assessment.** Partly sound: averaging and discard times are stated clearly, and the control series scatter as their bars predict (110 K chi2 24.8/28, linear 28.6/29). Gap: the SEMs are 1.6-2.6 times below the floor implied by 4 nV/√Hz over 270 s; no point of Fig. 2B reaches 2σ below the threshold; single sweep, order unstated.

**Claims affected.** B-05, C-01, C-04, C-05, E-04.

**What would close it.** Source-off noise record, raw blocks, repeated randomized sweeps.

## Topic 4: Magnetic environment and vortex diagnostics

**What the paper does.** Evacuated LN2 cryostat; no shielding, ambient field or cooling history given; Bc1(T) quoted without formula; four-probe measurement mentioned, not shown.

**What standard practice requires.** Control of residual field, given that wide films trap vortices at very small fields [C-012].

**Assessment.** Gap. The claimed entry field, 0.82 µT, is well below an ordinary unshielded laboratory field (tens of µT).

**Claims affected.** E-02, E-03, E-09, E-11, D-03.

**What would close it.** Zero-field cooling in a shield, applied-field test, longitudinal R versus power and T.

## Topic 5: Field calibration, simulation and screening

**What the paper does.** Computes intensity from source power, path loss and horn gain (arithmetic reproduces 0.468 µW/cm²); runs HFSS and COMSOL; multiplies the field by β.

**What standard practice requires.** The field at and inside the sample, with screening, and a measured or calibrated induced field.

**Assessment.** Partly sound: the free-space link budget is stated and reproducible. Gap: no in-film field; for an 18 mm sheet with a 3.2 µm Pearl length the in-film tangential E of an infinite-sheet estimate is 3.4e-4 of the incident value. Evaluating Eq. (1) with the incident field (ns from λ = 693.7 nm, m* = me) gives 10 nT, or 0.30 µT with the factor 29.2, within a factor 3 of the quoted 0.82 µT, which suggests (does not show) that screening was left out. Edges and contacts can raise local fields, but an average intensity factor near 1e7 would be needed. The cited 5 GHz horn's specified band was not confirmed.

**Claims affected.** A-02, D-01, D-02, D-03, D-04.

**What would close it.** The simulation files and in-film field maps.

## Topic 6: Sample and temperature characterization

**What the paper does.** One commercial M-type film; two temperatures (80, 110 K) with data.

**What standard practice requires.** Tc and R(T) of the measured device; a temperature series.

**Assessment.** Gap: no Tc, R(T), Jc or λ measured on the device; λab(80 K) = 693.7 nm has no source.

**Claims affected.** C-06, E-10, E-11.

**What would close it.** Device characterization and intermediate temperatures.

## Topic 7: Availability

**What the paper does.** Refers to a Supplementary Information with a placeholder URL; no data or code statement.

**What standard practice requires.** Supplement posted with the preprint.

**Assessment.** Gap.

**Claims affected.** A-02, A-03, C-03, D-01, E-02.

**What would close it.** Posting the supplement, raw data and simulation inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data, code, supplement | departs | Topic 7 |
| P-2 | Uncertainties propagated | departs | B-05; Topic 2 |
| P-3 | Artefact-sensitive controls | departs | B-01, B-03, B-04; Topic 1 |
| P-4 | Identical processing | departs | C-03, D-01; Topic 2 |
| P-5 | Evidence for a first observation | departs | C-08 |
| P-6 | Internal consistency | departs | C-01, E-08 |
| P-7 | Significance and replication | departs | C-01, C-04; Topic 3 |
| P-8 | Bias-odd Hall signal | departs | B-01; Topic 1 |
| P-9 | Contacts can read the voltage | not enough detail to tell (no demonstration) | B-02 |
| P-10 | Noise consistent with settings | departs | B-05; Topic 3 |
| P-11 | Ambient flux control | departs | E-02; Topic 4 |
| P-12 | Screened in-film field | departs | A-02, D-03; Topic 5 |
| P-13 | dc drift and ordered lattice | departs | E-05, E-09 |

## Effect on verdicts

No verdict changed.
