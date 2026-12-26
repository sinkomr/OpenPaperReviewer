# Phase 5: Methods deep-dive

## Topic 1: Four-terminal AC and DC transport on a high-resistance sample in a pressure cell

**What the paper does.** PPMS DC resistivity option and ETO lock-in, van der Pauw contacts, one fixed configuration per loading (p9). Resistances, not resistivities, with a stated factor-of-two geometric uncertainty.

**What standard practice requires.** Contact resistances, a check of phase against a dummy load of the same impedance, permutation of current and voltage contacts, and polarity reversal of DC voltages. No outside benchmark was opened for this; it is the reviewer's judgement.

**Assessment.** Gap. None of the four is reported. The high-temperature phase bound on circuit capacitance is a sound, useful check.

**Claims affected.** B-05, B-07, D-03, D-08, F-04.

**What would close it.** Two-terminal resistances against T and P; dummy resistor-capacitor runs; contact permutation; drive-mode settings.

## Topic 2: Swept I-V hysteresis

**What the paper does.** Triangle-wave current, boxcar averaging, loop area from one branch and symmetrized, start offset subtracted in Fig 3a (p10, Fig 3).

**What standard practice requires.** A retention test (hold at zero current) when a zero-current voltage is called memory [C-010], and the raw loops with offsets.

**Assessment.** Sound for showing hysteresis and its T, f and H dependence: forward and reverse starts and ten cycles overlap. Gap: no hold or transient measurement.

**Claims affected.** C-05, F-07.

**What would close it.** V(t) after stopping the ramp at I = 0, and after a current step.

## Topic 3: Relaxation-time extraction

**What the paper does.** Eqs 1-4 (p10-11): an empirical roll-off fit to A(f) and tan|phi|/(2 pi f).

**What standard practice requires.** A model that reproduces the fitted observable, shown fits, and a frequency sweep for a Debye claim. Reviewer's judgement from linear response theory.

**Assessment.** Gap. Eq 1 is not the loop area of a Debye element; the phase formula is used at one unstated frequency; A0, p, fit ranges and uncertainties are absent; peak values come from where loops are nearly absent. The two extractions differ by factors of 2-8 over much of the range.

**Claims affected.** E-01 to E-07.

**What would close it.** Impedance spectra Z(f) at fixed T with Cole-Cole fits; current-step transients.

## Topic 4: Exclusion of heating and thermoelectric effects

**What the paper does.** DC R(I), power estimates, amplitude scaling, thermovoltage estimate (SI Note 1).

**What standard practice requires.** Quantitative bounds, ideally with thermometry.

**Assessment.** Sound for uniform self-heating and for thermoelectric voltage by size [C-001]. The fixed-delay-grows-with-frequency argument is wrong (D-04).

**Claims affected.** D-04 to D-07.

**What would close it.** Optional: a thermal-time estimate for the cell.

## Topic 5: Structure and pressure

**What the paper does.** Room-temperature synchrotron XRD in Ne and paraffin; ruby pressure; KBr in the transport cell (p9).

**What standard practice requires.** Low-temperature diffraction when a low-temperature effect is in question; a pressure uncertainty.

**Assessment.** Sound at 300 K; no pressure uncertainty or gradient is given.

**Claims affected.** A-02, A-03.

**What would close it.** Low-temperature XRD; ruby readings before and after each run.

## Topic 6: First-principles magnetic energetics

**What the paper does.** r2SCAN+U (4 eV), 2x2x2 supercell, 3x3x3 mesh, four collinear orders (p11).

**What standard practice requires.** Convergence and U dependence for sub-meV differences; a stated mapping to exchange constants.

**Assessment.** Qualitatively sound and consistent with [C-004] at ambient pressure; no convergence or U tests; plotted exchange constants do not reproduce the enthalpies.

**Claims affected.** A-04 to A-07.

**What would close it.** k-mesh and U sweep; the fit formula for J.

## Topic 7: Replication, uncertainty, consistency and availability

**What the paper does.** One sample described; no error bars on R, loop area, tau or pressure; data on request.

**What standard practice requires.** A second sample for an "intrinsic" claim; uncertainties; deposited data.

**Assessment.** Gap. Several values for nominally equal conditions disagree (S5 against Fig 2c at 39 K; S4a against S4b), and the S2d tau maximum lies where S2c shows no loop area. The S6a inset R(T), labelled as at 6 GPa, peaks near 150 kOhm at about 44 K and dips below zero near 27 K, which resembles the 0.5 T DC curve of Fig 4c rather than the zero-field one. Fig 5d labels both marker lines "Tpeak,tau".

**Claims affected.** B-06, E-06, D-01, F-04.

**What would close it.** A run table linking each figure to a loading and history; deposited raw data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and analysis available | departs | Topic 7: on request only |
| P-2 | uncertainties stated | departs | Topic 7; E-02 |
| P-3 | uncertainty carried into tau | departs | E-04, E-07 |
| P-4 | matched controls | departs | B-01, D-03 |
| P-5 | alternatives measured | departs | D-03, D-04 |
| P-6 | processing described and robust | not enough detail to tell | E-03; offsets described in Fig 3a |
| P-7 | evidence proportionate to intrinsic memory | departs | F-04, C-05 |
| P-8 | conclusions match results | departs | E-07, F-05 |
| P-9 | same conditions, same values | departs | B-06, E-06, D-01, A-07 |
| P-10 | independent samples | departs | F-04 |
| P-11 | contact resistances | departs | Topic 1; D-03 |
| P-12 | retention test | departs | C-05 |
| P-13 | relaxation model reproduces data | departs | Topic 3 |
| P-14 | heating and thermoelectric bounds | complies | D-05, D-07 |
| P-15 | DFT convergence and U | not enough detail to tell | Topic 6 |

## Effect on verdicts

No verdict changed.
