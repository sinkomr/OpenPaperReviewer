# Phase 5: Methods deep-dive

## Topic 1: Fabrication and interface characterization

**What the paper does.** Dry etch, wet etch, angled Al; STEM and EDS on lamellae (pp. 2, 9; SM).

**What standard practice requires.** Images representative of the measured devices, sample count, and a comparison that isolates the new step.

**Assessment.** Sound: cross-section imaging of the actual contact, EDS, an annealing control (Fig. S14) and open reporting of Al-rich defects (Fig. S13). Gap: the headline image precedes the ALD step every gated device sees; lamella count not stated; no no-wet-etch control; sidewall statement conflicts with the SM.

**Claims affected.** A-01, A-03, A-04, A-05.

**What would close it.** Post-ALD EDS statistics and one control contact without the wet etch.

## Topic 2: Josephson-junction transport and transparency extraction

**What the paper does.** Isw·Rn, Rn·W, Iexc·Rn (OTBK with angle averaging) and MAR fit (pp. 2-4, 9-10).

**What standard practice requires.** Two or more independent extractions with model sensitivity [C-006, C-007] and uncertainties.

**Assessment.** Sound: three routes, a length series, stated models and a comparison of 1D and 2D treatments (Fig. S2). Gap: no uncertainties on Iexc, Rn or T, fit window for Iexc not given, near T = 1 the OTBK product is steep, and the routes give 0.8 to near 1.

**Claims affected.** B-08, B-10, B-11, B-13, B-14.

**What would close it.** Iexc fit range and errors; per-chip reporting; velocity-mismatch discrepancy tested with Hall density near contacts.

## Topic 3: Device selection, yield and replication

**What the paper does.** Table S1 lists about 60 devices with measured and working flags; 14 junctions are plotted.

**What standard practice requires.** Stated exclusion rules and yield.

**Assessment.** Sound: the full table is given, which lets the reader check. Gap: no rule or failure cause in the text; chips are pooled; QT2 trend not discussed; Fig. 4b cooldown and illumination state not stated in the main text.

**Claims affected.** A-05, B-10, B-14, B-16, D-04.

**What would close it.** A yield table, per-chip symbols in Fig. 2, measurement history per trace.

## Topic 4: QPC conductance and the Beenakker comparison

**What the paper does.** GS and GN at the same gate voltage at 0 and 50 mT; log-log comparison (Fig. 3c, S7, S8).

**What standard practice requires.** The comparison at matched gate voltage with residuals [C-004].

**Assessment.** Sound: hysteresis controlled, many devices, alternative GN definitions (S8). Gap: log-log axes over four decades hide factor-of-two offsets; D2 (with GN at 50 mT) and the S7b, c devices lie below the curve; electron temperature unknown.

**Claims affected.** C-05, C-06, C-08.

**What would close it.** Ratio plots, electron thermometry, temperature dependence.

## Topic 5: Switching current and field-resilience extraction

**What the paper does.** Threshold V ≥ 0.25 µV for Isw; guide-to-eye gap closing curves for Bc.

**What standard practice requires.** Threshold and fit robustness.

**Assessment.** Sound: thresholds stated, raw colour maps shown, guides labelled as guides. Gap: step heights not defined; Bc values are hand-set end points without uncertainty.

**Claims affected.** D-02, E-03, E-04.

**What would close it.** Per-mode Isw increments; a stated criterion for Bc.

## Topic 6: Consistency of derived numbers and availability

**What the paper does.** Quotes ℓ, ξ0, ξT, EJ, εg.

**What standard practice requires.** Numbers that recompute; data availability.

**Assessment.** ξ0, πΔ/e, eΔ/ħ, the Rn·W lines and the 30% mismatch estimate recompute. ξT, the EJ range and εg do not agree with the paper's own inputs; "all junction lengths" holds only for the junctions with supercurrent data. No data or code availability statement.

**Claims affected.** B-01, B-02, B-07, C-11.

**What would close it.** Corrected values and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | uncertainties on derived values | departs | Topic 2 |
| P-3 | series resistance, calibration | complies (series resistance stated) | Topic 4; D-05 |
| P-4 | control without the effect | complies for transport (field-on normal state); departs for wet etch | Topic 1; A-04 |
| P-5 | alternatives tested by measurement | departs for supercurrent steps and field anisotropy | D-04, E-02 |
| P-6 | fits, guides, thresholds | not enough detail to tell (Iexc window, Bc) | Topics 2, 5 |
| P-7 | independent lines of evidence | complies | Topic 2 |
| P-8 | conclusions no stronger than results | departs in part | B-14, D-04 |
| P-9 | values agree and recompute | departs | Topic 6 |
| P-10 | separate panels, separate data | complies (Fig. 4b and S9c appear to be one measurement; S9 caption calls it the same device) | D-04 |
| P-11 | device count, yield, exclusions | departs | Topic 3 |
| P-12 | representative devices typical | departs for εg; complies for plateau enhancement | C-11, C-02 |
| P-13 | transparency model sensitivity | complies in part | Topic 2 |
| P-14 | Beenakker at matched gate voltage | complies; agreement overstated | C-05, C-06 |
| P-15 | steps against eΔ/ħ and premature switching | complies | D-07 |

## Effect on verdicts

No verdict changed.
