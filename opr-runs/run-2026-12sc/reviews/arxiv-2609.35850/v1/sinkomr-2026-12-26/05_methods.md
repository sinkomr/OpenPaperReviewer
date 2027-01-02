# Phase 5: Methods

## Topic 1: NTD rate reference
**What the paper does.** High-energy NTD rate extrapolated with Geant4 (Supp. B).
**What standard practice requires.** A detector-referenced efficiency, preferably with coincidences [C-002].
**Assessment.** Sound for the total rate (spectrum integral agrees with A0 to about 2%); gap: no NTD spectrum, no time matching.
**Claims affected.** A-02, C-01, F-01.
**What would close it.** Matched NTD–qubit event lists.

## Topic 2: Trigger and selection
**What the paper does.** Four-zero trigger, P_S cut tuned on even events and evaluated on odd events (Supp. E, F), which is good practice; trace cuts on state population.
**What standard practice requires.** Quantified noise rate after selection, subtracted before rates are interpreted [C-001].
**Assessment.** Gap: constant term C far above the lab rate; efficiency of the trigger itself unmeasured; no source-off run analysed with this pipeline.
**Claims affected.** B-03, B-04, C-03.
**What would close it.** Source-decayed or source-free run through the identical pipeline.

## Topic 3: Threshold inversion
**What the paper does.** Matches a cumulative MC rate to a qubit rate (Sec. V).
**What standard practice requires.** A response model with event energies [C-003].
**Assessment.** Gap: results do not follow from the plotted spectra and quoted efficiencies; the MeV α fraction alone shows that no threshold near 70 keV can account for the loss.
**Claims affected.** D-01, D-02, D-04, F-01.
**What would close it.** Stated inputs and event-wise efficiency versus energy.

## Topic 4: Heater control
**What the paper does.** 15 ms pulses at 10 Hz; population and burst searches (Sec. V).
**What standard practice requires.** A control matched to the alternative, with a positive control.
**Assessment.** Gap: time structure unmatched, temperature not measured, no data for the population null.
**Claims affected.** E-01, E-03.
**What would close it.** Measured thermal transient and a known-positive thermal test.

## Topic 5: Statistics, uncertainty and availability
**What the paper does.** Poisson errors; systematic from analysis variations.
**What standard practice requires.** Goodness of fit, live times, counts, combined errors.
**Assessment.** Gap: poor χ², no live times or counts per point, no data or code statement.
**Claims affected.** C-01, C-02, D-03.
**What would close it.** A run table like that of [C-001] and released event lists.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 5 |
| P-2 | Uncertainties stated | departs | C-01, D-03 |
| P-3 | Propagation into thresholds | departs | D-01 |
| P-4 | Calibrations described | not enough detail to tell | A-03 |
| P-5 | Controls and false positives | departs | B-04, E-03 |
| P-6 | Alternatives tested | departs | E-03, D-03 |
| P-7 | Processing described, robust | not enough detail to tell | Topic 2 |
| P-8 | Claims proportionate to evidence | departs | F-01 |
| P-9 | Numbers recompute | departs | D-01, D-02, C-03 |
| P-10 | Figures match text | departs | D-01, E-01 |
| P-11 | Live time and counts | departs | Topic 5 |
| P-12 | Goodness of fit | departs | C-02 |
| P-13 | Coincidence-based efficiency | departs | C-01, F-01 |
| P-14 | Noise subtracted before spectrum comparison | not enough detail to tell | D-01 |
| P-15 | Event-level energy support | departs | D-07, F-01 |

## Effect on verdicts
No verdict changed.
