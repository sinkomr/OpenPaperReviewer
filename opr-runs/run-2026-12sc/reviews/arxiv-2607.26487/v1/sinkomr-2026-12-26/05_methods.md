# Phase 5: Methods

## Topic 1: Spin-resolved non-local measurement

**What the paper does.** Gate-defined ν = 1 regions act as spin filters; contact D reads the spin-up output; the spin-down output is 2R_F − R_D (p. 2, Fig. 1a, S5).

**What standard practice requires.** A Landauer–Büttiker model of the layout and a check of it [C-012]; a measure of filter cross-talk.

**Assessment.** The conversion and subtraction are sound and are checked two ways (S6, S2). Gap: no check bounds spin leakage, and the S2 average test holds for any symmetric leakage.

**Claims affected.** A-02, B-03, B-06, D-11.

**What would close it.** Per-spin transmission through each filter in the main device.

## Topic 2: Mesoscopic ensemble, histograms and fits

**What the paper does.** Pools gate–field maps; fits exponential tails (Figs. 2e, 3a, S3).

**What standard practice requires.** Stated binning, fit windows, uncertainties and an effective sample size.

**Assessment.** The exponential tails are robust: a stretched-exponential fit to the deposited data gives exponents 0.90–1.09 [C-010]. Gaps: no uncertainties, fit windows not stated, effective sample size not given; adjacent points are strongly correlated.

**Claims affected.** C-01, C-02, C-08, C-09.

**What would close it.** Block-resampled intervals and at least two estimators of the scales.

## Topic 3: Comparisons between distributions

**What the paper does.** Judges "nearly identical" and "independent" by eye (Figs. 3b, 4b, 4d, S4).

**What standard practice requires.** A number with an interval: scale ratios, a correlation coefficient.

**Assessment.** Gap. Computed here [C-010]: ν = 1/ν = 2 electron-side scale ratio 0.25–0.93; up/down correlation 0.12.

**Claims affected.** D-05, D-06, D-11, B-06.

**What would close it.** Report the ratios and the coefficient for every field range.

## Topic 4: Data processing

**What the paper does.** Fig. 1c–e traces are 3-point moving averages; Fig. S6b removes an offset added by hand (2 × 1800 Ω); Fig. 4d multiplies the simulated ν = 1 values by 2 (deposited scripts [C-010]).

**What standard practice requires.** Every such step stated in the caption or methods.

**Assessment.** Gap. The smoothing is harmless to any claim; the offset is mentioned without its value; the factor of 2 changes what Fig. 4d shows.

**Claims affected.** A-03, E-02.

**What would close it.** Disclose each step; replot Fig. 4d.

## Topic 5: Tight-binding simulation

**What the paper does.** Three-terminal lossy geometry, 2000 disorder realizations per filling (Supplement 0.8) [C-013].

**What standard practice requires.** Parameters that match the stored output; code that regenerates it.

**Assessment.** The qualitative features are reproduced by the stored output (E-01, E-03). Gaps: scale factor, disorder amplitude and the spin–orbit strength differ from or are missing in the text; current script defaults do not match the stored metadata [C-011]. The simulation was not re-run.

**Claims affected.** E-02, E-04, E-05.

**What would close it.** The exact script and parameter file for the plotted data.

## Topic 6: Availability and missing experimental conditions

**What the paper does.** Deposits data and code [C-010], [C-011].

**What standard practice requires.** The above, plus measurement temperature, excitation and noise floor.

**Assessment.** Availability is good and made independent checks possible. Gap: no temperature, excitation amplitude or noise level is stated anywhere, although the zero-energy argument for ν = 1 depends on the first two.

**Claims affected.** D-04, D-08.

**What would close it.** State them.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code reproduce figures | complies for experiment; departs for simulation parameters | F-01, E-05 |
| P-2 | Uncertainties on derived quantities | departs | C-08, D-11 |
| P-3 | Control for same-spin holes | departs: none varies loss or superconductor; ν = 1 is a partial control for leakage | B-03, D-04, C-10 |
| P-4 | Ordinary alternatives measured | departs for filter leakage | A-02 |
| P-5 | Processing and rescaling disclosed | departs | Topic 4, E-02 |
| P-6 | Conclusions matched to results | departs | D-05, D-11 |
| P-7 | Text, captions, figures agree | departs in places | A-06, C-05, C-09 |
| P-8 | Independent sample count | departs | C-01 |
| P-9 | Conversion matches contact layout | complies | A-05 |
| P-10 | Shape compared with alternatives and earlier work | departs | C-02, C-03, B-07 |
| P-11 | No-go conditions stated and met | not enough detail to tell (temperature, bias) | D-04 |
| P-12 | Simulation parameters consistent | departs | E-05 |

## Effect on verdicts

No verdict changed.
