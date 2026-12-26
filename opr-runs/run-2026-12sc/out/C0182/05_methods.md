# Phase 5: Methods deep-dive

## Topic 1: Flux-independent line finding and drive-artefact rejection

**What the paper does.** Maps flux against Stark detuning, post-selects on downward jumps, and repeats with different Stark-tone distances (Figs. 2, 8, 9, 10).

**What standard practice requires.** A way to separate real resonances from drive-induced ones; jump correlations as in Ref. [26] [C-006].

**Assessment.** Sound. Flux independence and dependence on the drive are both used.

**Claims affected.** B-01 to B-04, A-04.

**What would close it.** Nothing needed.

## Topic 2: Pump–probe lifetimes

**What the paper does.** Pumps through the qubit, waits at a chosen detuning, reads back; fits exponentials and then a Purcell curve (Figs. 3, 4).

**What standard practice requires.** Raw decays for the headline values, a no-pump reference at the same delays, stated background removal and repetition period.

**Assessment.** The design is sound: a measured lifetime is a lower bound on the intrinsic one, and the detuning dependence is a strong internal check. Gaps: decay curves only for the 0.3 s object; no no-pump trace at long delays; N, t_pump, shots, repetition period, background removal and error-bar definition unstated.

**Claims affected.** D-01, D-07.

**What would close it.** Decay curves with no-pump references for the 3.819 and 3.044 GHz objects, and the sequence parameters.

## Topic 3: Purcell model, linewidth and coupling

**What the paper does.** Eq. (1) with Γ fixed to assumed qubit T2 values of 15, 50 and 7 µs.

**What standard practice requires.** A linewidth taken from measurement and uncertainties on fitted parameters; the Lorentzian Purcell form [C-005].

**Assessment.** Gap. The measured linewidth (about 0.1 MHz) is several times the assumed one; 7 µs disagrees with Table I; no uncertainties. The kHz scale of g survives an area check.

**Claims affected.** D-02, D-03, D-05, D-06, E-03.

**What would close it.** Joint fit of linewidth, area and far-detuned tail, with T2 measured in the same cooldown.

## Topic 4: Frequency control and calibration

**What the paper does.** Two-tone calibration of the Stark shift; notes amplitude drift of about 1 part in 1000 (Supp. II).

**What standard practice requires.** Stability of the detuning better than the features resolved; Stark formula as in Ref. [37] [C-004].

**Assessment.** Calibration is empirical, which is sound. A 1e-3 amplitude drift is a 2e-3 change in shift, about 100 kHz at a 50 MHz shift (reviewer's estimate, assuming the quoted drift and that shift), comparable to the linewidth and to the smallest detunings used. Eq. (S.1) is low by a factor of 2.

**Claims affected.** A-03, D-04, D-05.

**What would close it.** Frequency-tracking record during the long scans.

## Topic 5: Sample description and consistency

**What the paper does.** Two devices, 11 cooldowns, Table I.

**What standard practice requires.** One value per quantity.

**Assessment.** Gap. E_J/E_c swapped; 3.819 against 3.824 GHz; T2 for the 3.044 GHz object; T1 in Table I against the p. 11 panel; qubit temperature; Refs. [32] and [40] duplicated; the unnumbered p. 11 panel has a cut-off "(c" label.

**Claims affected.** A-01, A-02, A-05, D-02.

**What would close it.** Correct the values and say which device carried each TLS.

## Topic 6: Statistics and availability

**What the paper does.** Reports three objects; no data or code statement.

**What standard practice requires.** The number of objects found and measured; data deposit.

**Assessment.** Gap. Three objects support existence, not distributions or scaling.

**Claims affected.** E-03, E-06.

**What would close it.** Report all long-lived lines seen and measured; deposit data and fit code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties on fitted quantities | departs | D-02; Topic 3 |
| P-3 | No-signal control at long delay | not enough detail to tell | D-01; Topic 2 |
| P-4 | Ordinary alternatives tested | complies | B-01, B-02; Topic 1 |
| P-5 | Processing steps stated | departs | Topic 2 |
| P-6 | Raw data for headline numbers | departs | D-01; Topic 2 |
| P-7 | Evidence proportional to claim | complies | D-01 |
| P-8 | Conclusions match results | departs | E-02, E-03 |
| P-9 | Same values everywhere | departs | A-01; Topic 5 |
| P-10 | Derived numbers recompute | departs | A-01, A-05, D-05 |
| P-11 | Number and selection of objects | departs | E-03; Topic 6 |
| P-12 | Stark-shift relation | departs | A-03; Topic 4 |
| P-13 | Stark calibration stability | not enough detail to tell | Topic 4 |
| P-14 | Purcell linewidth justified | departs | D-05; Topic 3 |
| P-15 | Extrapolation within conditions | departs | E-02 |

## Effect on verdicts

No verdict changed.
