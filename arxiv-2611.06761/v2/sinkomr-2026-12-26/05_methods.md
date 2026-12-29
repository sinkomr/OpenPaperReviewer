# Methods deep-dive

## Topic 1: Noise calibration with a variable-temperature source in frequency-translating mode

**What the paper does.** Sweeps a 30 dB attenuator from 80 to 315 mK, fits idler power against input quanta per 5 kHz bin (Sec. IV; Figs. 2, 7).

**What standard practice requires.** A matched source of known temperature, the loss between source and device known or included, idler input cold, follow-on noise shown small at the gain used [C-007].

**Assessment.** Sound in design: many temperature points instead of two, reference plane stated at the source so that path loss counts against the amplifier, idler line attenuated, stage-residual photons estimated. Gaps: path loss not measured separately; signal gain at the noise operating points not given; thermometer–attenuator gradient not bounded.

**Claims affected.** C-01, C-05, C-06.

**What would close it.** An in-place loss measurement and the signal gain per pump setting.

## Topic 2: Uncertainty budget

**What the paper does.** Thermometry and power errors through orthogonal distance regression; 0.25–0.33 quanta (Sec. V B).

**What standard practice requires.** Common (correlated) calibration errors treated as such, sensor sensitivity applied, instrument linearity from a measurement of that instrument.

**Assessment.** Gap. χ² ≤ 10⁻³ shows the error bars are far larger than the scatter, as expected for systematic terms assigned point by point; analyzer term borrowed from network-analyzer drift.

**Claims affected.** D-01, D-02.

**What would close it.** Coherent variation of the calibration and refit; attenuator step test.

## Topic 3: True-gain measurement

**What the paper does.** Pumped transmission minus a through-line cooldown (Eq. 4).

**What standard practice requires.** A stated gain kind, with cabling and insertion losses referred out [C-003]; the repeatability of the reference should be known.

**Assessment.** Sound and stricter than on/off gain, which would overstate the gain. The through reference is from a separate cooldown; its repeatability is inferred from pumped-gain drift.

**Claims affected.** B-13.

**What would close it.** Repeated through-line cooldowns or a cold switch.

## Topic 4: Composites, binning and band statements

**What the paper does.** Composite curves choose among pump settings, binned to 1 MHz (Figs. 1, 3, 6); binning and pump sets are stated. The composite noise follows the lowest single-pump curve (median difference 0.01 quanta in the vector data).

**What standard practice requires.** Band statements that match the plotted composite.

**Assessment.** Processing is disclosed; the summary ranges are tighter than the plotted curves (gain below 380 MHz, noise at band edges and near 580 MHz, circulator case outside about 367–457 MHz).

**Claims affected.** B-01, B-02, C-01, E-08.

**What would close it.** Quote intervals and extrema read from the composites.

## Topic 5: Controls for temperature, field and circulator

**What the paper does.** Three temperatures, shield in and out with recooling, circulator in and out.

**What standard practice requires.** The matched comparison for each effect [C-004].

**Assessment.** Sound comparisons. Gaps: no spectra for the shield test, no field applied during noise measurements, circulator measured at two pump settings only.

**Claims affected.** E-04, E-05, E-08.

**What would close it.** Plot the shield residual; noise in an applied millitesla field; circulator data over the PXS band.

## Topic 6: Data and code availability

**What the paper does.** No statement; no ancillary files.

**What standard practice requires.** Data for the main results in a repository, or a stated reason.

**Assessment.** Gap. Gain and noise traces and the fit code would let the band statements be checked directly.

**Claims affected.** none.

**What would close it.** Deposit the composite and per-pump arrays and the fit script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Analysis described or shared | complies | Sec. V B; Topic 6 |
| P-3 | Uncertainty on quantities | departs | B-09; Topic 2 |
| P-4 | Correlated errors carried through | departs | D-01 |
| P-5 | Instrument calibration described | not enough detail to tell | B-03, D-02 |
| P-6 | Effect-absent comparisons | complies | Topic 5 |
| P-7 | Alternatives tested by measurement | departs | C-05, E-10 |
| P-8 | Processing described | complies | Topic 4 |
| P-9 | Raw data for headline results | complies | Figs. 1, 3, 7; not for drift or compression (B-09) |
| P-10 | Abstract matches results in scope | departs | B-01, C-01, E-08 |
| P-11 | Independent lines of evidence | departs | C-01 rests on one method; predecessor used another [C-001] |
| P-12 | Text, captions, figures agree | departs | B-02 |
| P-13 | Numbers recompute | complies | A-04, A-05, B-06, D-03, E-02 |
| P-14 | Figures show what text says | departs | B-01, B-02, E-08 |
| P-15 | Repetitions and devices stated | departs | B-10, B-12 |
| P-16 | Scatter fits uncertainty | departs | D-01 |
| P-17 | Input loss bounded | departs | C-05 |
| P-18 | Gain at noise operating points | departs | C-01 |
| P-19 | Source gradients and residual photons | not enough detail to tell | D-01, D-03 |
| P-20 | Gain reference and kind stated | complies | Topic 3 |
| P-21 | Field conditions stated, gain and noise | departs | E-05 |
| P-22 | Noise target derived | departs | E-08, E-09 |

## Effect on verdicts

No verdict changed.
