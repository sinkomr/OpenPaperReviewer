# Methods deep-dive

## Topic 1: growth and structure
**What the paper does.** PLD on TiO2-terminated SrTiO3; XRD, XRR, one (103) map, AFM, XPS (pp. 2-5, S1-S4).
**What standard practice requires.** Structure shown at the thicknesses used, with widths explained.
**Assessment.** Sound for orientation, epitaxy and roughness. Gap: film θ-2θ reflections are broad while the quoted rocking width is narrow; map thickness not stated.
**Claims affected.** A-03, A-04, A-05, A-07.
**What would close it.** Maps at the thickness extremes; rocking curves with detector angle; SEM images.

## Topic 2: which layer conducts
**What the paper does.** Converts stack resistance to resistivity with the film thickness; grows at 3×10^-5 Torr, 750 °C.
**What standard practice requires.** Bare-substrate or insulating-substrate control [C-001, C-008, C-009].
**Assessment.** Gap. The paper acknowledges parallel channels (p. 5) but still reads film chemistry, Fermi-liquid coefficients and resistivities from the stack.
**Claims affected.** B-05 to B-08, B-12, C-12, D-04, D-07.
**What would close it.** STA on LSAT or GdScO3, and annealed bare SrTiO3, grown in the same runs.

## Topic 3: magnetoresistance and WAL fit
**What the paper does.** Symmetrizes, converts to conductivity, fits Eq. 2 with free α and a DB² term (pp. 7-8).
**What standard practice requires.** A correction of order e²/h after the classical background is removed [C-007].
**Assessment.** Gap, decisive. Δσ×t ≈ 11 S against e²/(πh) = 1.2×10^-5 S. Eq. 2's sign with α = -1 also gives the wrong sign at low field.
**Claims affected.** C-05 to C-12.
**What would close it.** Classical multiband fit of Rxx and Rxy together; look for a residual of order e²/h; parallel-field data.

## Topic 4: multicarrier Hall analysis
**What the paper does.** Three channels, three parameters fixed (p. 10), Rxy only.
**What standard practice requires.** Joint Rxx/Rxy fit, parameter table, uncertainties [C-001].
**Assessment.** Gap. The model's zero-field conductance (about 0.11 S, substrate thickness assumed 0.5 mm) is far below the measured ≈ 33 S; even without the substrate term the gap is larger. Rxy/Rxx at 9 T (about 20) also exceeds the bound µB ≈ 2.7. µSTA fixed at its 300 K value. Sheet and volume densities mixed in Eq. 4.
**Claims affected.** D-06 to D-10, E-01.
**What would close it.** Joint fit on one device; mobility spectrum; quantum oscillations or gating.

## Topic 5: scaling-law fits
**What the paper does.** ρ0 + AT² + BT³ and lφ ∝ T^-1/2 (pp. 6, 8).
**What standard practice requires.** Stated ranges, uncertainties, free exponents.
**Assessment.** Gap. Table S1 reproduces only three of its six curves (the other B values look 100 times too small); with that corrected T³ dominates above about 8-19 K in all six; lφ exponent is 0.8-1.0.
**Claims affected.** B-12, B-13, C-07.
**What would close it.** Refit and publish residuals and logarithmic derivatives.

## Topic 6: consistency, uncertainty, replication, availability
**What the paper does.** No replicate counts, few uncertainties; data on request.
**Assessment.** Gap. Thickness labels differ between places (8.3/8.6, 41.2/44.6, 56.2/56.8); pressure range differs between methods and results; "five-order" and "four-order" describe the same plot. Symmetrization and antisymmetrization are stated, which is sound.
**Claims affected.** B-05, D-02; all quantities for uncertainty.
**What would close it.** A sample table with identifiers, thickness, geometry and uncertainties; data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | substrate conduction excluded | departs | Topic 2; B-07 |
| P-2 | correction size against e²/h | departs | Topic 3; C-05 |
| P-3 | consistent multicarrier fit | departs | Topic 4; D-06 |
| P-4 | carrier location independent of fit | departs | D-07 |
| P-5 | classical background removed, stable fit | departs | Topic 3; C-06 |
| P-6 | mass and relaxation mechanism | departs | C-09 |
| P-7 | like-for-like comparisons | departs | C-10, E-01 |
| P-8 | control where effect absent | not enough detail to tell | C-04 |
| P-9 | samples, replicates, consistency | departs | Topic 6 |
| P-10 | derived numbers recomputable | departs | Topic 5; B-13 |
| P-11 | uncertainties | departs | Topic 6 |
| P-12 | data and code availability | departs | Topic 6 |
| P-13 | film quality evidence | departs | Topic 1; A-05 |
| P-14 | relaxation measured | not enough detail to tell | A-04 |
| P-15 | XPS constraints and uncertainty | departs | B-02 |
| P-16 | exponents and ranges tested | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
