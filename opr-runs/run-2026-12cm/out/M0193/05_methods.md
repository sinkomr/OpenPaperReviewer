# Phase 5: Methods deep-dive

## Topic 1: Hahn-echo measurement and fitting

**What the paper does.** Differential ±π/2 echo on ensembles, stretched-exponential fits (Fig. 3a,b).

**What standard practice requires.** A stated decay law, exponent and uncertainty method.

**Assessment.** Sound measurement. Refitting the points read from the PDF's vector graphics reproduces all four T2 values with n about 1.2–1.5. Gap: the exponent, field and uncertainty method are not stated; scatter exceeds the plotted error bars in two of the four data sets (reduced χ² about 4).

**Claims affected.** B-01, C-01, C-03 (all stand).

**What would close it.** List n, the field and the fit errors.

## Topic 2: Samples and the thickness comparison

**What the paper does.** One thick and one few-layer flake per crystal; AFM height about 3 nm.

**What standard practice requires.** Thickness of every flake compared, and several flakes per condition.

**Assessment.** Gap: no flake numbers, no thickness for the thick or S2 flakes, no spread. A positive point: two crystals of different dose give an internal contrast, and the S1 pair and S2 pair move as a finite electron-spin bath would predict.

**Claims affected.** A-01, B-03, B-04, C-05, C-09.

**What would close it.** A thickness series on several flakes of each crystal.

## Topic 3: Rate decomposition

**What the paper does.** Eq. (1) with Γ2,n = (220 ns)^-1 from calculation.

**What standard practice requires.** The nuclear rate for the same isotopes and field, with its uncertainty; all channels that can matter.

**Assessment.** Gap: the reference gives about 200–220 ns [C-003]; the few-layer Γ2,e changes from (0.9 µs)^-1 to (2 µs)^-1 for 220 to 194 ns; no lifetime term, although the thin flake's T1 is 1.3 µs; no upper limit on Γ2,s.

**Claims affected.** B-02, B-04, C-04.

**What would close it.** Table of rates against Γ2,n, and a bound on Γ2,s with its confidence level.

## Topic 4: CPMG and T1

**What the paper does.** CPMG at N = 1, 10, 50, 100; all-optical T1 (Fig. 4).

**What standard practice requires.** A statement of whether pulse time is included, the phase cycle, contrast against N, and T1 with matching uncertainty.

**Assessment.** The T1 value refits well. Gaps: the time axis excludes the π pulses (about 0.5 µs at N = 50, 1 µs at N = 100) without saying so; contrast loss is not shown; T1 uncertainty is ten times too small in the text; no thick-flake counterpart.

**Claims affected.** B-03, D-01, D-02, D-05.

**What would close it.** Total-time axis or a note, contrast against N, and thick-flake data.

## Topic 5: Cluster-expansion simulations

**What the paper does.** gCCE-2 at 10 mT, defect mid-slab, spin-1/2 bath (Fig. 3d).

**What standard practice requires.** Bath size, averaging over bath configurations, convergence, and positions through the slab.

**Assessment.** The computed trend is informative and the few-layer prediction is not fitted to the few-layer data. Gap: the SI that holds the details is not supplied; only the mid-slab position is shown.

**Claims affected.** C-06, C-07, C-08.

**What would close it.** Supply the SI and inputs.

## Topic 6: Availability

**What the paper does.** No data or code statement; the SI is cited but absent.

**What standard practice requires.** Data and simulation inputs, or a statement of how to get them.

**Assessment.** Gap.

**Claims affected.** C-06, C-07, C-08.

**What would close it.** Deposit data and inputs; post the SI.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data, code, SI available | departs | Topic 6 |
| P-2 | Uncertainties match the data | departs | D-05; C-04 |
| P-3 | Control for flake differences | departs | Topic 2; C-09 |
| P-4 | Fit functions and exponents stated | departs | Topic 1 |
| P-5 | Evidence matches claim's regime | departs | B-03, B-04 |
| P-6 | Values consistent across sources | departs | D-05; other values comply |
| P-7 | Number of flakes and spread | not enough detail to tell | Topic 2 |
| P-8 | Decay law and T1 contribution | departs | B-04, D-02 |
| P-9 | Pulse duration in CPMG time axis | departs | D-01; Topic 4 |
| P-10 | Nuclear rate and sensitivity | departs | C-04; Topic 3 |
| P-11 | Thickness of every flake | departs | A-01; Topic 2 |
| P-12 | Simulation specification | not enough detail to tell | Topic 5 |

## Effect on verdicts

No verdict changed.
