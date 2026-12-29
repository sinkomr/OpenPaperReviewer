# Phase 5: Methods deep-dive

## Topic 1: Interlayer geometry and samples

**What the paper does.** Ring-and-disc Au electrodes on both faces of exfoliated, side-cut flux-grown crystals (Methods; Fig. 1d inset). Panels are labelled with sample codes: interlayer data W079 (Figs. 1d, 2, 3d) and W111 (Figs. 3a, 3b, 3e, 4); in-plane data W050 (Fig. 1e) and S184 (Fig. 3c).

**What standard practice requires.** Stated dimensions and, for a strongly anisotropic conductor [C-002], a check that the current flows along the intended axis.

**Assessment.** Gap. The side-cutting and two-face contacts are sensible. No dimensions, electrode sizes or current-distribution estimate are given. In-plane and interlayer comparisons are made between different samples. The gaps of Fig. 2e (W079) and Fig. 4b (W111) differ by about a factor of 1.5 at 5 and 9 T, which indicates how large sample-to-sample or analysis differences are.

**Claims affected.** A-06, B-02, D-03, D-06, D-07.

**What would close it.** Dimensions, a finite-element current estimate, and both channels measured on one crystal or on several with the spread shown.

## Topic 2: Differential resistance, excitation and heating

**What the paper does.** dc plus ac lock-in differential resistance to 3 mA at 2 to 15 K (Fig. 2); pulsed-field data at 100 kHz and 0.2 mA.

**What standard practice requires.** Separation of field-driven conduction from self-heating, by pulsed current or thermometry, and power figures.

**Assessment.** Gap in the main text; the stated checks are in the SI. The reviewer's digitised collapse test (claim B-05) does not favour simple uniform heating, which counts somewhat in the paper's favour. It does not test hot electrons or current crowding. The 0.2 mA used in pulsed fields is comparable to the low-field onset current in Fig. 2a, and the low-temperature fall of the oscillation amplitude is shown only in pulsed data. Heating could shift the fitted activation gaps but cannot by itself create the fall.

**Claims affected.** B-05, B-06, E-02.

**What would close it.** Pulsed current-voltage curves; amplitude against temperature at two excitations.

## Topic 3: Activation-gap fits

**What the paper does.** Straight-line fits to ln R against 1/T over short windows (Fig. 2d); gaps in Figs. 2e and 4b.

**What standard practice requires.** A stated convention, window, and uncertainty including the choice of window.

**Assessment.** Gap. The plotted gaps match R proportional to exp(gap/2kT), which is not written. Curves are sigmoidal, so the value depends on the window. Error bars are drawn without a stated origin. A smooth activated-looking segment does not by itself identify an interaction gap [C-002].

**Claims affected.** B-03, B-08, E-05, E-06.

**What would close it.** Fit windows, convention, residuals and window-variation errors.

## Topic 4: Background subtraction and extremum analysis

**What the paper does.** A smoothed background, with a separate one at low field, is subtracted (Fig. 3a, b); extrema are labelled B1 to B4 (Fig. 3e). Raw curves are shown beside processed ones.

**What standard practice requires.** A described background, a check that features survive other choices, and an index or periodicity analysis [C-006].

**Assessment.** Showing raw data is sound. The procedure is deferred to Fig. S8. Two different backgrounds are joined near the B1 to B2 range. No periodicity analysis is given, and the markers move with temperature.

**Claims affected.** D-01, D-04, D-06, E-01, E-06.

**What would close it.** Derivative or multiple-background analysis and a Landau-index plot.

## Topic 5: Amplitude model

**What the paper does.** Fits Lifshitz-Kosevich at high temperature, an activated form at low temperature, and A exp(-gap/T - bT) over the whole range (Fig. 4a).

**What standard practice requires.** Use of an asymptotic formula within its conditions [C-001], with fitted parameters and residuals.

**Assessment.** Gap. The combined form misses the highest-temperature points by factors of 4 to 5; the legend prints +bT; masses and b are not reported; gap-oscillation theory assumes 1/B periodicity [C-001; C-005].

**Claims affected.** E-02, E-03, E-04, E-05, E-07.

**What would close it.** A parameter table with windows, and comparison with a spin-interference model [C-006].

## Topic 6: Availability

**What the paper does.** Refers to SI sections I to III, Figs. S1 to S10 and a Source Data file.

**What standard practice requires.** Material that claims rest on should be readable with the paper.

**Assessment.** Gap for this version: none of it was available to this review.

**Claims affected.** A-05, A-07, B-05, B-06, D-05.

**What would close it.** Posting the SI and data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available for main results | not enough detail to tell | A-07; Topic 6 |
| P-2 | Analysis described well enough | departs | E-01; Topics 3-5 |
| P-3 | Uncertainties with stated origin | departs | B-08, E-05; Topic 3 |
| P-4 | Fit choices carried into errors | departs | Topic 3 |
| P-5 | Thermometry, excitation, geometry described | departs | A-06; Topic 1 |
| P-6 | Comparison where effect absent | complies | B-02, D-02; different samples |
| P-7 | Choices fixed against expectation | not enough detail to tell | Topic 4 |
| P-8 | Heating, freeze-out, single-particle alternatives | departs | B-03, B-05, C-04 |
| P-9 | Every processing step described | not enough detail to tell | Topic 4 (Fig. S8) |
| P-10 | Raw data beside processed | complies | D-01; Topic 4 |
| P-11 | Features survive other processing | not enough detail to tell | D-06; Topic 4 |
| P-12 | Evidence strong enough for tier 3 | departs | C-04, E-07 |
| P-13 | Second independent line of evidence | departs | C-04 |
| P-14 | Conclusions match results | departs | E-08, F-01 |
| P-15 | Values beyond established limits | complies | C-06 (large exciton radius, no limit exceeded) |
| P-16 | Same samples and values throughout | departs | B-02, D-03; Topic 1 |
| P-17 | Derived numbers recomputable | departs | C-05 agrees; C-06 does not |
| P-18 | Figures show what text says | departs | D-04, E-04, E-06 |
| P-19 | Separate measurements show separate data | complies | Topic 1; Figs. 3a-e differ |
| P-20 | Number of samples stated | departs | D-05 |
| P-21 | Effect sizes with uncertainties | departs | E-05 (bars without origin) |
| P-22 | Exclusions and representative choices disclosed | not enough detail to tell | Topic 4 |
| P-23 | Scatter fits the measurement | not enough detail to tell | smooth curves; smoothing not described |
| P-24 | Nonlinearity separated from heating | not enough detail to tell | B-05; Topic 2 |
| P-25 | Freeze-out excluded | departs | B-03, C-04 |
| P-26 | Extrema indexed, periodicity tested | departs | D-06 |
| P-27 | Gap supported beyond transport | departs | C-04 |
| P-28 | Amplitude formula within derived range | departs | E-03; Topic 5 |

## Effect on verdicts

No verdict changed.

## Cosmetic points noted across the paper

- The Fig. 4 caption has two panels labelled "c", and the text cites Fig. 4c where Fig. 4a is meant.
- The Fig. 2f caption says -3 mA; the axis says 3 mA.
- The captions and text give 55 T and 60 T for the pulsed range, and 15 K and 20 K for the onset in Fig. 3d.
