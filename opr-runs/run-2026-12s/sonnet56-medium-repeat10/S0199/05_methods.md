# Methods deep-dive

## Topic 1: Composition and phase purity

**What the paper does.** PXRD with Le Bail fits; SEM-EDS described but not reported (pp. 3-5).

**What standard practice requires.** Measured composition per batch; quantitative phase analysis.

**Assessment.** Gap: no measured Cr content; purity visual only.

**Claims affected.** A-01, A-02, A-03

**What would close it.** Report EDS/ICP values and Rietveld fits with difference curves.

## Topic 2: Single-crystal refinement

**What the paper does.** Six doped crystals, R1 0.024-0.055; occupancies on Mn2, Mn3, Sb2 (Tables S1-S4).

**What standard practice requires.** Stated constraints; s.u. on derived distances; Cr/Mn treated explicitly.

**Assessment.** Sound for unit cell, coordinates and Mn2 deficiency (recomputed distances and volumes agree with the tables); gap: cannot separate Cr from Mn (the paper says so), constraints and absorption correction not stated, x = 13.3% wR2 printed as 0.512 (evidently 0.0512). Mn1 U33 is 5 times U11, which suggests split-site disorder not discussed. No CIF deposition is mentioned.

**Claims affected.** A-05, B-03, B-05

**What would close it.** Deposit CIFs; model the Mn1 split site; give s.u.

## Topic 3: STEM-EDS

**What the paper does.** One composition, two areas, line profiles without error bars (Fig. 2).

**What standard practice requires.** Background handling, counting errors, quantified site fractions.

**Assessment.** Gap: the Cr contrast is small and its background unstated; the maps do show the K, Sb and Mn framework clearly.

**Claims affected.** B-01, B-02, B-04

**What would close it.** Quantified EDS with uncertainty, or neutron diffraction.

## Topic 4: Oxidation states

**What the paper does.** XPS Mn 2p and Sb 3d for x = 0 and 25% (Fig. S2).

**What standard practice requires.** Charge balance, bond valence and a referenced valence probe [C-002, C-003].

**Assessment.** Gap: the paper's own distances give Sb near 5+ and Mn1, Mn2 near 2+.

**Claims affected.** C-01, C-02, D-01, D-03, D-06, E-04

**What would close it.** XANES or Mossbauer with standards.

## Topic 5: Magnetometry and AC

**What the paper does.** DC at 0.3 T, M(H), AC at 10 Oe (Figs. 4, S4).

**What standard practice requires.** Fit errors and range; consistent plots; quantified frequency shift.

**Assessment.** Gap: fit range stated two ways; x = 0 panels disagree; AC shift at or below plot resolution and not quantified. The DC data cover the whole series.

**Claims affected.** C-04, E-01, E-07

**What would close it.** Tabulated fits and peak temperatures.

## Topic 6: Heat capacity

**What the paper does.** Relaxation method to 100 K, single Debye background (Fig. 5).

**What standard practice requires.** Validated lattice background and sensitivity.

**Assessment.** Sound as raw data showing no sharp anomaly; gap in the entropy analysis.

**Claims affected.** E-06, E-08, E-09

**What would close it.** Non-magnetic analogue or several background models.

## Topic 7: Mechanism analysis

**What the paper does.** Crystal-field levels, bond lengths, one correlation (Fig. 3, Tables 1-2).

**What standard practice requires.** Quantitative comparison (for example DFT) and tests that could fail.

**Assessment.** Gap: factors not compared; CFSE arithmetic itself is sound.

**Claims affected.** D-01, D-03, D-05, D-06

**What would close it.** DFT substitution energies with correct charges.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and CIF availability | departs | Topic 2 |
| P-2 | uncertainties on derived values | departs | E-03, D-05; Topics 5-7 |
| P-3 | calibration and corrections described | not enough detail to tell | Topic 2 |
| P-4 | controls on equal footing | departs | D-04, F-02 |
| P-5 | raw data for absent features | not enough detail to tell | E-06 |
| P-6 | internal consistency | departs | B-08, C-04, E-01 |
| P-7 | citations say what is claimed | departs | F-03 |
| P-8 | composition measured | departs | A-03 |
| P-9 | phase purity quantified | departs | A-01 |
| P-10 | EDS statistics and background | departs | B-01, B-02 |
| P-11 | Cr/Mn contrast method | not enough detail to tell | B-01 |
| P-12 | replication | departs | B-01, B-07 |
| P-13 | refinement constraints | not enough detail to tell | Topic 2 |
| P-14 | charge balance and bond valence | departs | C-01 |
| P-15 | CW fit range and errors | departs | C-02, C-04 |
| P-16 | mechanisms compared quantitatively | departs | D-01 |
| P-17 | correlation versus cause | departs | D-06 |
| P-18 | scaled plots faithful | departs | E-01 |
| P-19 | spin-glass tests | departs | E-07 |
| P-20 | lattice background validated | departs | E-08 |

## Effect on verdicts

No verdict changed.
