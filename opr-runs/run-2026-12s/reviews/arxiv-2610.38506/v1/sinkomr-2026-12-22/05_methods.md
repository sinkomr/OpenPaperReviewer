# Phase 5: Methods deep-dive

## Topic 1: Multi-terminal thermovoltage

**What the paper does.** 8 contacts, all 56 ordered pairs, one-cosine fit with offset (p. 3, Fig. 2).

**What standard practice requires.** Independent points counted as such; contact size and gradient direction in the error budget.

**Assessment.** Sound design, with many directions and a reversal check. Gap: errors assume 56 independent points; contacts of finite size and an assumed uniform gradient on an irregular crystal are not in the error.

**Claims affected.** B-02.

**What would close it.** Fit pair averages; give contact coordinates and gradient map with uncertainties.

## Topic 2: Temperature-gradient calibration

**What the paper does.** IR camera and black-body tape; gradient about -2.5 K/mm (p. 2-3).

**What standard practice requires.** The value used, its uncertainty, and camera calibration (checklist card C-UNCERTAINTY).

**Assessment.** Gap: only a rounded value; Fig. S1 unavailable.

**Claims affected.** B-04.

**What would close it.** State the value and uncertainty.

## Topic 3: Lock-in thermography

**What the paper does.** 0.02 Hz sine current, A cos φ maps at f and 2f (p. 2-5).

**What standard practice requires.** Stated phase reference, periods averaged, background at noise level (reviewer's judgement, not a checked source).

**Assessment.** The two-harmonic separation is sound. Gaps: structured background (C-03), phase convention at 2f (D-01), no camera, frame rate, period count or emissivity calibration given for this run.

**Claims affected.** C-03, C-04, D-01, D-04.

**What would close it.** Longer averaging, zero-current reference, stated demodulation.

## Topic 4: Fits and their statistics

**What the paper does.** Cosine fits (Figs. 2c, 3g), current-law fits (Fig. 4k, l), with R^2 and RMSE.

**What standard practice requires.** Errors and goodness of fit that follow from the plotted data (checklist card C-UNCERTAINTY).

**Assessment.** Central values reproduce. Gaps: Fig. 3g errors and R^2, Fig. 4k residuals.

**Claims affected.** C-04, D-05, D-04.

**What would close it.** Recompute and replot.

## Topic 5: Controls and alternatives

**What the paper does.** Current-parity separation; FEM with and without the transverse term.

**What standard practice requires.** A case where the effect vanishes (reviewer's judgement); boundary conditions examined [C-006].

**Assessment.** No sample with current or gradient along a principal axis. The interface-only model is only in the supplement. One crystal. These are notes rather than failures for an existence result.

**Claims affected.** C-07.

**What would close it.** An a-axis cut crystal in both setups; Fig. S6 in the main text.

## Topic 6: Availability

**What the paper does.** Data on request; supplement referred to but not in the arXiv posting.

**Assessment.** Gap.

**Claims affected.** C-07, C-08.

**What would close it.** Post the supplement and data with the preprint.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and supplement available | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | B-02, B-04, C-04; Topic 2 |
| P-3 | Vanishing-effect control | departs | Topic 5; C-07 |
| P-4 | Processing described | not enough detail to tell | Topic 3 |
| P-5 | Independent lines, matched conclusions | complies | E-01 |
| P-6 | Internal consistency | departs | B-04, C-04, D-01, D-05 |
| P-7 | Sample and reading counts | departs | B-02, D-04 |
| P-8 | Off-sample signal at noise | departs | C-03 |
| P-9 | Odd, linear, phased signal | departs | D-01, D-04 |
| P-10 | Contacts and gradient direction | departs | B-02 |
| P-11 | Thermal boundary conditions | complies | C-09; FEM states them |
| P-12 | FEM inputs stated | departs | C-09, D-03 |

## Effect on verdicts

No verdict changed.
