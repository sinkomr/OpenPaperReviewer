# 05 Methods

## Topic 1: Split C-V integrity (frequency, contacts, capacitance)

**What the paper does.** Frequency series, 2T/4T overlay and EOT check, all at 300 K (Fig. 1); gate-leakage correction; all Hall-bar contacts shorted for C-V.

**What standard practice requires.** Freedom from frequency dispersion and series resistance checked where the data are taken; dispersion can grow at low temperature [C-001].

**Assessment.** Sound at 300 K; gap below it. The capacitance check against EOT is good.

**Claims affected.** A-04, A-05.

**What would close it.** Frequency series and 2T/4T at 20 K and 4 K.

## Topic 2: Hall measurement

**What the paper does.** Static-field Hall on Hall bars, 10 nA, lock-in (p. 3).

**What standard practice requires.** Field values, field-reversal and offset handling, number of devices, and the Hall factor; under two-channel conduction a single-carrier Hall analysis does not return the total density. This last point is the reviewer's judgement; [C-006] shows Hall-factor analysis is used in this context.

**Assessment.** Gap: field values, die count, Hall factor and two-carrier treatment are not stated. The forward-bias comparisons are where the single-carrier assumption is most doubtful.

**Claims affected.** C-04, D-01, F-02.

**What would close it.** Field sweeps at VB = 4 V and a statement of the analysis.

## Topic 3: Alignment and processing

**What the paper does.** V_GS shift up to 50 to 55 mV for Hall-bar C-V below 100 K; E_eff with eta = 0.4; linear fits of undefined range; 2 K extrapolation of N_inv.

**What standard practice requires.** Disclose each step and show the result does not depend on it.

**Assessment.** The shift is disclosed, which is good, but its size (about 7e11 cm-2) is not set against the 0.5 to 3e12 cm-2 claim. The extrapolation is not described.

**Claims affected.** C-05, E-03, E-04.

**What would close it.** Unshifted curves, fit ranges, the extrapolation formula with a hold-out test.

## Topic 4: Statistics, uncertainty, die matching

**What the paper does.** Wafer-level medians with +/- values; several die curves in Figs. 5, 6, 8a.

**What standard practice requires.** Die counts, the meaning of intervals, uncertainty on die-level values, comparison on the same dies.

**Assessment.** Wafer statistics are a strength (2 wafers, 56 dies at 300 K; 36 at 2 K). Die-level: number of dies, identity across methods and the "experimental error" used in the agreement claims are not stated.

**Claims affected.** C-04, C-05, F-01.

**What would close it.** A die table and an uncertainty budget.

## Topic 5: Matching conditions across methods

**What the paper does.** Compares Hall at 4 K with split C-V at 20 K (Fig. 7) and with 2 K estimates (Fig. 8).

**What standard practice requires.** Same temperature and bias, or a stated, measured correction.

**Assessment.** Gap. Under forward bias Hall exists only at 4 K and split C-V only down to 10 K; the 1.2x correction used does not follow from the cited figure.

**Claims affected.** D-01, D-03, F-03, F-04.

**What would close it.** Both methods at 20 K at VB = 2 and 4 V.

## Topic 6: Reporting and availability

**What the paper does.** No data or code statement.

**Assessment.** Gap. Labelling errors: Fig. 4 panels "4K" against 2 K in caption and text; V_TH axis in mV with values in V; mobility axes "10^3 cm2/V.s" in Figs. 5 and 7; Fig. 8 legend 2/1/0 V against 0/2/4 V data; Fig. 9 caption "(d) VB = 0 V" against panel 4 V; references [38] and [39] duplicate each other; [29] has no title.

**Claims affected.** B-03.

**What would close it.** Corrected labels and deposited curves.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and extrapolation reproducible | departs | E-03; Topics 3, 6 |
| P-2 | Uncertainties on mobilities | not enough detail to tell | Topic 4 |
| P-3 | Method effect separated from device | complies | B-02; F-06 departs |
| P-4 | Shifts and fits shown harmless | departs | C-05; Topic 3 |
| P-5 | Conclusions match result scope | departs | F-01, F-04, D-01 |
| P-6 | Values and labels consistent | departs | D-03; Topic 6 |
| P-7 | Die numbers and spread | departs | Topic 4 |
| P-8 | Cryogenic frequency check | departs | A-05 |
| P-9 | Contact resistance at temperature | departs | A-03, A-04 |
| P-10 | Hall factor, two-carrier analysis | departs | Topic 2 |
| P-11 | E_eff model regime | not enough detail to tell | D-02 |

## Effect on verdicts

No verdict changed.
