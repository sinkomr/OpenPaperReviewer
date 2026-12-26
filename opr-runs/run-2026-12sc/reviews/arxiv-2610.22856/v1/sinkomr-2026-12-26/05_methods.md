# Phase 5: Methods

## Topic 1: Film transport (RRR)
**What the paper does.** Four-wire R(300 K)/R(10 K) on three witness samples per recipe (Secs. 3.1, 7).
**What standard practice requires.** The same, with each value or the spread.
**Assessment.** Sound method; gap in spread, witness thickness and link to the device wafers.
**Claims affected.** A-02, A-05.
**What would close it.** A table of witness values; RRR on a structure from each device wafer.

## Topic 2: Morphology and grain size
**What the paper does.** One 20 x 20 um AFM scan of a 300 nm film per recipe; Rq and Ra.
**What standard practice requires.** A lateral grain-size measurement; AFM roughness and grain size need not track [C-004].
**Assessment.** The roughness measurement is reported clearly, with formulas and the thickness caveat. Gap: no grain size.
**Claims affected.** A-03, A-04, A-07.
**What would close it.** Grain statistics on the 600 nm films.

## Topic 3: TES characterization and comparability
**What the paper does.** Switching currents; Tc from a warming sweep (Secs. 5.1, 7).
**What standard practice requires.** IV curves, operating resistance, bias voltage and time constants, because pulse size and shape per unit energy depend on them [C-002, C-003].
**Assessment.** Gap, and the largest one: the sensors differ by a factor of two in bias current and by 8 mK in Tc.
**Claims affected.** B-04, D-01, D-02, D-03, D-05.
**What would close it.** IV sweeps and response to a known input for each channel; conversion to absorbed power.

## Topic 4: Trigger, selection and spectra
**What the paper does.** 30 mV threshold, templates, optimal filter, medians of "selected" distributions, one integral window.
**What standard practice requires.** Stated trigger channel and live time, cuts with counts, robustness to cuts and windows.
**Assessment.** Waveform record settings and templates are well documented. Gap: trigger channel, selection and pairing are unstated, and the quoted medians do not follow from Fig. 7.
**Claims affected.** C-02, C-03, C-04, C-05.
**What would close it.** Selection rule, per-channel self-triggered runs, ratio against threshold.

## Topic 5: Controls and replication
**What the paper does.** One device per recipe; an external 22Na source to raise the rate; a copper plate between detectors. The paper says plainly that the source gives no calibration.
**What standard practice requires.** Source-off data, a repeated or position-swapped run, more than one device per recipe.
**Assessment.** Gap; the position labels of Fig. 5 also conflict with the text.
**Claims affected.** A-01, A-08, C-02.
**What would close it.** A second cooldown with positions swapped.

## Topic 6: Availability
**What the paper does.** No data or code statement.
**What standard practice requires.** Waveforms or event tables and analysis code, or a reason they are withheld.
**Assessment.** Gap.
**Claims affected.** C-03, C-04.
**What would close it.** Deposit the per-event table with both channels' amplitudes.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data shown and available | departs | A-04; Topic 6 |
| P-2 | grain size measured directly | departs | A-03, A-07; Topic 2 |
| P-3 | uncertainties and calibration | departs | A-05, C-04, D-01; Topics 1, 4 |
| P-4 | trigger and processing described | departs | C-02, C-03; Topic 4 |
| P-5 | controls and replication | departs | A-01, B-03; Topic 5 |
| P-6 | TES response separated from collection | departs | B-04, D-02, D-05; Topic 3 |
| P-7 | transport measured, scaling derived | departs | D-04, E-01, E-02 |
| P-8 | unusual values commented | departs | A-06 |
| P-9 | internal consistency | departs | A-08, B-04, E-01 |
| P-10 | analysis choices and robustness | departs | C-03, C-04, C-05; Topic 4 |

## Effect on verdicts

No verdict changed.
