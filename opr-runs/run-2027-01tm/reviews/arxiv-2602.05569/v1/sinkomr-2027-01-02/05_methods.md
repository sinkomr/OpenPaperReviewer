# Phase 5: Methods deep-dive

## Topic 1: Thermal Hall measurement

**What the paper does.** Fig. 1b shows a one-heater, three-thermometer geometry. Results are in Figs. 2–4. There is no experimental section.

**What standard practice requires.** Sample dimensions, thermometry and its calibration in field, antisymmetrization of the transverse signal in ±B, temperature differences used and uncertainties. The same group's earlier paper states these [C-004].

**Assessment.** Gap. Two crystals giving ratios of 2.1–2.7% with smooth field dependence is reassuring; nothing else lets a reader judge the measurement. No error is shown by this gap.

**Claims affected.** B-01, B-03, A-06.

**What would close it.** A methods section with the items above and the raw ±B data for one temperature.

## Topic 2: Samples

**What the paper does.** Two crystals from different batches; ρxx, κxx, κxy and σxy measured on both.

**What standard practice requires.** Composition, crystal orientation and dimensions.

**Assessment.** Sound in using the same crystals for thermal and electrical measurements. Gap in characterization.

**Claims affected.** A-02, A-03.

**What would close it.** Composition analysis, orientation of heat current and field.

## Topic 3: Fitting and extraction of n and μ

**What the paper does.** Two-parameter fit of Eq. (1) at each temperature (Fig. 4); two-band fits of σxy and σxx (Fig. 10).

**What standard practice requires.** Parameter uncertainties, fit range, and a check against an independent determination.

**Assessment.** The curves are shown with the data and follow them well. Gap: no uncertainties, and the only checks are order-of-magnitude comparisons with other samples [C-002, C-003].

**Claims affected.** D-03, D-04, D-05, G-02, G-07.

**What would close it.** Optical conductivity or another probe of puddle n and μ on S1 and S2.

## Topic 4: Validity of the two-temperature model

**What the paper does.** Assumes Reff ≫ 1, κ_ph ≫ κ_ch and a space-independent κ_ph; uses the volume average (Eqs. (8), (9)).

**What standard practice requires.** Estimates showing that the fitted system lies in the assumed limits.

**Assessment.** The analytic small-field result is correct (E-02); the limits are clearly stated. Gap: Reff, the puddle volume fraction and κ_ch inside a puddle are never estimated. Eq. (A12) is misprinted (E-03).

**Claims affected.** D-06, E-01, E-03, G-01, G-02.

**What would close it.** Estimates of α, R and volume fraction against temperature.

## Topic 5: Consistency between channels

**What the paper does.** Compares κxy with σxyL0T, and Δκxx with the model prediction (Fig. 8).

**What standard practice requires.** Report where the comparison fails.

**Assessment.** Making the Δκxx test at all is good practice. It is met to order of magnitude: the estimate is 4–8 times too small at low T, and for S2 near 65–80 K the measured value is below the stated lower bound.

**Claims affected.** F-01, F-02, C-02.

**What would close it.** Δκxx with uncertainties, a two-population (electron and hole puddle) fit of κxy and κxx together, and a bipolar estimate.

## Topic 6: Data and code availability

**What the paper does.** Points to Zenodo [55].

**What standard practice requires.** A retrievable record.

**Assessment.** Gap: the DOI did not resolve [C-011].

**Claims affected.** H-01, E-04.

**What would close it.** Publishing the record.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data retrievable | departs | H-01; Topic 6 |
| P-2 | Analysis repeatable | not enough detail to tell | Topic 3 |
| P-3 | Uncertainties on quantities | departs | Topics 1, 3 |
| P-4 | Thermometer calibration | not enough detail to tell | Topic 1 |
| P-5 | Control without the effect | departs | G-01 |
| P-6 | Alternatives tested by measurement | departs | C-02, G-01 |
| P-7 | Processing steps and raw data | not enough detail to tell | Topic 1 |
| P-8 | Evidence proportional to claim | departs | G-01, G-08 |
| P-9 | Internal consistency of values | departs | A-04, B-06, A-06 |
| P-10 | Numbers recomputable | departs | C-01, E-03, G-03 |
| P-11 | Sample number and scatter | complies (two crystals, plausible scatter) | B-01, D-01 |
| P-12 | ±B antisymmetrization | not enough detail to tell | Topic 1 |
| P-13 | Independent n and μ | departs | Topic 3 |
| P-14 | Model assumptions hold | not enough detail to tell | Topic 4 |

## Effect on verdicts

No verdict changed.
