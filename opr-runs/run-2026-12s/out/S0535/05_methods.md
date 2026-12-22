# Phase 5: Methods

## Topic 1: Van der Pauw transverse measurement

**What the paper does.** Splits R_xy into odd and even parts (Eqs. 5, 6); applies no mixing or offset correction to the Van der Pauw data (p. 5, appendix).

**What standard practice requires.** A test of the even part against contact combination [C-004] and against longitudinal derivative terms [C-001]; reported or bounded mixing factor.

**Assessment.** Gap. No contact configurations, current reversal, reciprocity check or δ is given. The odd part, which is large and agrees between films, is on much firmer ground than the even part, which at 6 T is between about 1% and 12% of it.

**Claims affected.** D-03, D-04, D-05, D-08, E-01, E-02.

**What would close it.** Both reciprocal configurations, current reversal, δ from data above Tc, and repeat sweeps with the two currents interleaved.

## Topic 2: Consistency of the plotted data

**What the paper does.** Plots resistance (Figs. 3, 7), current estimate (Fig. 4) and derived values (Fig. 6); tabulates fields (Table II).

**What standard practice requires.** One data set behind all of them.

**Assessment.** Gap. Fig. 4 does not follow from Fig. 7 by Eq. (3); Table II does not follow from Fig. 7 by the 50% criterion; the text's mobility does not match Fig. 6; the lowest-temperature statement contradicts Table I; one even trace is exactly zero.

**Claims affected.** A-05, B-05, C-03, C-10, C-11, D-04.

**What would close it.** Deposit the raw ±H tables and the script that makes each figure.

## Topic 3: Critical-field extraction

**What the paper does.** Hc2 from a 50% criterion, Hc1 from a "slope change" without a threshold (p. 3, appendix).

**What standard practice requires.** A stated threshold, interpolation, and uncertainty. (Unverified judgement; no outside benchmark was opened.)

**Assessment.** Gap for Hc1; the 50% criterion is sound where applied. The paper does state that these are transport-defined and that the grid spacing is not a full uncertainty.

**Claims affected.** B-05, B-07, B-08, D-07.

**What would close it.** Numerical criteria applied by code, with the noise floor.

## Topic 4: Current partition and derived parameters

**What the paper does.** Eqs. (3), (7) to (10).

**What standard practice requires.** A derivation or an independent test; comparison with flux-flow expectations [C-005].

**Assessment.** Gap. I_S is 1 − ρ/ρref. The mobility reduces to R_xy/(R_xx·H), in units check: Ω/(Ω·T) = 1/T = m²/(V·s). The density carries the factor ρ/ρref and, at 5 K, a hand-chosen 2 T offset. The paper's statement that the partition is not a spatial separation is correct and is a limit it states.

**Claims affected.** C-01, C-06, C-09, C-12, E-06.

**What would close it.** Report ρxx, ρxy and tanθ directly; test any partition against an independent observable.

## Topic 5: Samples, thickness and replication

**What the paper does.** One film per substrate; 4 nm nominal with 3.3 nm target; two currents, two temperatures.

**What standard practice requires.** Measured thickness, repeat films, uncertainties.

**Assessment.** Gap for substrate comparisons and absolute ρ; sound growth description and a clear sample table.

**Claims affected.** A-01, A-03, D-05, F-01.

**What would close it.** X-ray reflectivity thickness, a second film per substrate, Hall-bar R(T).

## Topic 6: Hall-bar supplement

**What the paper does.** Calibrates δ above Tc and subtracts δ·R_sheet (Eqs. S1, S2).

**What standard practice requires.** The correction checked against its residuals [C-001].

**Assessment.** Stating δ and its calibration range is good practice. The Si residuals exceed the Hall signal, and the glass bar's abrupt switch at 0.3 T is unexplained. The supplement cites Eqs. (11) and (13), which do not exist, and the appendix quotes "0.63 Ω and 0.39 Ω" values of δR_xx that are otherwise not introduced (they equal δ times the 50 K sheet resistance). Figure numbering starts at 2, and Fig. 5 panels are labelled (c), (c), (f) in the lower row.

**Claims affected.** F-03, F-04.

**What would close it.** Reciprocal measurements, a lower current on glass, corrected labels.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 2; no statement |
| P-2 | uncertainties and calibration | departs | C-12; Topic 3 |
| P-3 | controls and measured alternatives | departs | E-01, D-08; Topic 1 |
| P-4 | processing described and robust | departs | C-09; Topic 4 |
| P-5 | conclusions match results | departs | B-08, D-07; Topic 4 |
| P-6 | internal consistency | departs | Topic 2 |
| P-7 | replication and scatter | departs | D-05; Topic 5 |
| P-8 | reciprocity or current reversal | not enough detail to tell | Topic 1 |
| P-9 | derivative terms from inhomogeneity | departs | E-01; Topic 1 |
| P-10 | critical fields follow criterion | departs | B-05, B-07; Topic 3 |
| P-11 | flux-flow Hall-angle comparison | departs | C-06, C-12; Topic 4 |

## Effect on verdicts

No verdict changed.
