# Phase 5: Methods deep-dive

## Topic 1: Devices and longitudinal transport

**What the paper does.** Three exfoliated flakes (140, 110, 60 nm) with Hall-bar-like contacts; Fig. S4 resistance ratio, Fig. S5 magnetoresistance (p.6–9).

**What standard practice requires.** Several devices, stated geometry and uncertainties.

**Assessment.** Sound for the qualitative behaviour: the resistance peak at TN and the dome-shaped negative MR repeat in three devices and two field orientations. Gap: no thickness method, contact dimensions or uncertainties on ρ and n; the resistivities differ by 25 %.

**Claims affected.** A-02, B-05.

**What would close it.** Thickness measurement and geometry with uncertainties.

## Topic 2: Hall decomposition

**What the paper does.** ρxy(30 K) (ρxy(40 K) for the 60 nm flake) is subtracted as the ordinary part; αΔM, with M from a bulk crystal and α matched to the mean above 10 T for each temperature, is subtracted as the anomalous part; the remainder is called topological (p.4–5, SI C, Fig. S1).

**What standard practice requires.** A non-monotonic remainder alone does not establish a topological term; multicarrier effects and multiple anomalous-Hall channels must be excluded [C-002]; intrinsic anomalous Hall terms need not be linear in M in canted states [C-003][C-014].

**Assessment.** Gap. The background is assumed temperature independent although the paper's own two-band parameters vary severalfold (Fig. S2) and that below TN, where the background is used, is not bounded. α absorbs any high-field mismatch, which makes the residual vanish above 10 T by construction. No test of the α window or smoothing is shown. Above TN the background temperature matters little: residuals at 35 and 40 K (30 K background) stay within about 0.07 µΩ cm (Fig. S3), and the 60 nm flake uses 40 K (Fig. S6d). Sound: the steps are shown one by one (Fig. S1), and the sign reversal of Δρ30K near 2.5 T is visible before the magnetization is used.

**Claims affected.** B-07, C-01, C-02, C-05, C-08, C-10.

**What would close it.** An ordinary term constrained below TN (including a fitted two-band background), α with uncertainties, and a fit that includes a momentum-space term non-linear in M.

## Topic 3: Magnetometry used as reference

**What the paper does.** M(H∥c) of a 0.19 ± 0.02 mg bulk crystal, which shows a second plateau that the paper attributes to a secondary phase absent from flakes (p.3–4); used to scale the anomalous term.

**What standard practice requires.** A reference M representative of the measured sample.

**Assessment.** Gap: the reference contains a feature the paper says the flakes lack, and its amplitude is uncertain. The low-field residual is not sensitive to this at the level of its size; the fitted α and the high-field remainder are.

**Claims affected.** C-01, C-02, C-05, A-06.

**What would close it.** Magnetization of a crystal without the secondary phase, or the subtraction repeated with the second-plateau contribution removed.

## Topic 4: Processing, symmetrization and selection

**What the paper does.** Manual outlier removal (<10 points), interpolation, Savitzky-Golay or moving-average smoothing with unstated windows, edge cropping, (anti)symmetrization; fit windows for ρxx chosen "arbitrarily" (SI B, C). Figs. 2b and S7 show unsymmetrized MR.

**What standard practice requires.** Parameters stated; both sweep directions available.

**Assessment.** Gap: smoothing windows and α values are missing; no sweep-direction comparison supports "no hysteresis". The Hall feature is broad (a few tesla) and is unlikely to be made by smoothing.

**Claims affected.** C-14.

**What would close it.** Raw up and down sweeps and a parameter list.

## Topic 5: Replication

**What the paper does.** Residual analysed for the 110 nm and 60 nm flakes; 140 nm Hall shown but not analysed.

**Assessment.** Sound in part: the low-temperature peak repeats in sign and position, with 20–27 % lower amplitude in the 60 nm flake. A 0.065 µΩ cm residual remains at 27 K in the 60 nm flake.

**Claims affected.** A-01, C-06, C-07.

**What would close it.** Identical analysis for all devices.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**Assessment.** Gap: the residual cannot be recomputed without ρxy(H, T) and M(H, T).

**Claims affected.** C-08.

**What would close it.** Deposit of raw transport and magnetization data with the analysis script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis repeatable | departs | Topic 4 |
| P-3 | Uncertainties on values | departs | A-06, A-11, B-05 |
| P-4 | Geometry uncertainty | departs | Topic 1 |
| P-5 | Control where residual vanishes | departs | C-05, C-06 |
| P-6 | Alternatives measured | departs | C-08 |
| P-7 | Robustness to processing | departs | Topic 2 |
| P-8 | Sweep directions shown | departs | C-14 |
| P-9 | Evidence for tier-3 claim | departs | C-08, C-09 |
| P-10 | Conclusions within results | departs | D-01, D-03 |
| P-11 | Consistency of values | departs | B-07, A-06 |
| P-12 | Figures match text | departs | A-08 (legend), A-10 |
| P-13 | Number of devices | complies | A-01, Topic 5 |
| P-14 | Exclusions disclosed | not enough detail to tell | Topic 4 |
| P-15 | Multicarrier and multi-channel AHE | departs | C-08, C-10 |
| P-16 | Momentum-space AHE | departs | C-08 |
| P-17 | Independent chirality probe | departs | C-08, C-09 |

## Effect on verdicts

No verdict changed.
