# 05 Methods deep-dive

## Topic 1: Hall analysis and what "residual" means
**What the paper does.** Antisymmetrizes ρxy, fits a line at B > 12.5 T, takes the intercept as ρ^r_xy and calls it AHE (p. 5); fits slopes below 4 T and above 12.5 T (Fig. 3).
**What standard practice requires.** Multi-carrier fits of σxx(B) and σxy(B) with magnetoresistance before assigning an anomalous term when R_H changes sign (unverified judgement: standard practice); FeTe films have been analysed with a two-band model of ρ and R_H [C-004].
**Assessment.** Gap. Antisymmetrization is sound. No multi-carrier fit, no window variation, no uncertainties; the intercept equals (R_H^Low - R_H^High) × about 9 T and changes with the window for a smooth non-saturated curve (D-03).
**Claims affected.** C-03, C-05, C-07, D-02, D-03, G-04.
**What would close it.** Joint two- or three-carrier fit, fits over several windows, fields above 14 T.

## Topic 2: Thin-film magnetometry and RMCD
**What the paper does.** Subtracts a linear background and a bare-substrate measurement (Fig. 4); RMCD slope versus T.
**What standard practice requires.** Stated normalization and subtraction with uncertainties below the signal (unverified judgement).
**Assessment.** Gap. The film moment is comparable to its error bars, the panel scales do not connect, and the RMCD peak is not significant. The bare-substrate control is a strength.
**Claims affected.** C-06, D-01, E-01, E-02, E-03.
**What would close it.** Raw moments in emu, sample dimensions, subtraction procedure; higher signal-to-noise optics.

## Topic 3: Ordering temperature and temperature axis
**What the paper does.** Takes TN = 60 K from the ρxx maximum.
**What standard practice requires.** A thermodynamic or structural marker of the transition for the film; bulk values depend on composition [C-007].
**Assessment.** Gap. dρ/dT, R_H^Low = 0 and the RMCD maximum point to 47-48 K.
**Claims affected.** B-01, D-05, F-01, F-02, F-03.
**What would close it.** Temperature-dependent XRD or neutron order parameter.

## Topic 4: Symmetry and theory support
**What the paper does.** Symmetry argument for zero Berry curvature at zero field, field-induced Berry curvature asserted (p. 7).
**What standard practice requires.** A calculation of σxy for the claimed mechanism; symmetry analysis per configuration [C-003].
**Assessment.** The zero-field argument is sound; no calculation supports the field-induced term.
**Claims affected.** E-05, F-04, F-05, G-03.
**What would close it.** DFT or model Berry curvature in the canted BCAF state.

## Topic 5: Samples, replication and availability
**What the paper does.** MBE films, RBS, STM, XRD, STEM; one thickness (25 ML).
**What standard practice requires.** Number of films, repeat measurements, data availability.
**Assessment.** Structural characterization is broad. No film count, repeat, uncertainties, data statement; supplement S1-S7 not available; STM film differs from transport films.
**Claims affected.** A-02, A-03, A-08.
**What would close it.** Data deposit, sample table, second film.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and analysis available | departs | Topic 5 |
| P-2 | uncertainties stated | departs | Topic 1; E-02 |
| P-3 | control where effect absent | departs | Substrate control for M only; Topic 2 |
| P-4 | alternatives tested by measurement | departs | D-03 |
| P-5 | processing described and robust | departs | Topics 1, 2 |
| P-6 | conclusions matched to results | departs | F-05, G-04 |
| P-7 | values consistent | departs | D-05, C-04, C-06, C-10 |
| P-8 | films and replication stated | departs | Topic 5 |
| P-9 | features significant against noise | departs | C-06, E-03 |
| P-10 | multi-carrier model and MR | departs | D-02, D-03 |
| P-11 | scaling range and regime | departs | C-07, C-09 |
| P-12 | symmetry allows mechanism | departs | E-04 complies; G-03 departs |
| P-13 | film moment normalization | departs | Topic 2 |

## Effect on verdicts
No verdict changed.
