# Methods deep-dive

## Topic 1: susceptometry and conversion to ρs

**What the paper does.** ρs = A·M′ with A from finite-element modelling of the alignment angle (SI S6–S7, Table S1).

**What standard practice requires.** A geometry-based conversion with stated uncertainty; checklist P-5.

**Assessment.** Sound. An analytic formula agrees, the uncertainty is carried onto the plots, and the main conclusions do not depend on the absolute value at the 20% level. Linearity is tested only in part.

**Claims affected.** A-02, A-03.

**What would close it.** Current series at the interpreted gate values.

## Topic 2: background subtraction and onset definitions

**What the paper does.** Subtracts an insulating-regime background after a phase rotation (S3–S5); Tc,φ and T* use absolute thresholds.

**What standard practice requires.** Disclosed parameters and robustness to them (P-8, P-9).

**Assessment.** Gap, limited. The background step is shown with raw data (Fig. S2); a residual out-of-phase offset remains for b = 300 nm. The released b = 300 nm script also rotates the background twice [C-010]; its effect on ρs was not quantified. Tc,φ uses 0.2 K for b = 400 nm. The exponent survives other definitions; the T* trend does not fully.

**Claims affected.** B-03, B-04, B-05.

**What would close it.** Relative-threshold versions of Figs. 3c and S15.

## Topic 3: the classical reference model

**What the paper does.** Wolff Monte Carlo of the XY model with EJ(T) from short-junction theory, checked against mutual-inductance simulations (Fig. S5).

**What standard practice requires.** Independent support for the single-junction EJ(T) when it carries an exclusion argument [C-001].

**Assessment.** The Monte Carlo step is sound and well cross-checked. The gap is EJ(T), which is assumed. γB = 2.75 is fitted to ρs0 of one array, so agreement or disagreement at T → 0 is not a test.

**Claims affected.** C-02, C-04, D-01.

**What would close it.** Single-junction IcRN(T) on the same wafer.

## Topic 4: fluctuation and causal attribution

**What the paper does.** Attributes the remainder to quantum fluctuations and phase slips.

**What standard practice requires.** A quantitative prediction and a knob that isolates the mechanism; charging-energy scales for arrays [C-002].

**Assessment.** Gap. No model or control; the standard-array estimate in claim D-01 gives 7–26% reductions for EJ/kB from 18.6 K down to 1 K, and larger ones close to depletion.

**Claims affected.** D-01, D-02, E-08, E-09.

**What would close it.** Variation of EC or shunting; phase-slip signatures.

## Topic 5: heating and transport

**What the paper does.** Filters the lines, states that electron temperature is not measured, and reports tests with the SQUID and scanner grounded (S9–S11).

**What standard practice requires.** Linear-response checks and thermometry [C-003, C-004].

**Assessment.** Partly sound: the limitation is stated plainly. The current dependence of transport is asserted and not shown.

**Claims affected.** E-01, E-08, E-11.

**What would close it.** Rs(I) and on-chip thermometry.

## Topic 6: sampling and data availability

**What the paper does.** Six arrays, one die, about 200 gate settings; transport on three; raw data and code released.

**What standard practice requires.** Public data and code (P-1, P-2).

**Assessment.** Sound on availability; the release allowed the reanalysis here. All arrays share one die, so wafer- or process-level causes are common to all. The structures in the maps share one orientation.

**Claims affected.** E-05, E-07.

**What would close it.** A second die or a rotated array.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | complies | Topic 6 |
| P-2 | Code available | complies | Topic 6 |
| P-3 | Uncertainty stated | complies | B-05, B-06 |
| P-4 | Systematics carried through | departs | B-05 |
| P-5 | Calibration described | complies | Topic 1 |
| P-6 | Nulls for maps | complies | E-02, E-03 |
| P-7 | Alternatives tested | departs | D-01, E-09 |
| P-8 | Processing described | departs | Topic 2 |
| P-9 | Robust to processing | departs | B-04, B-05 |
| P-10 | Evidence for tier 3 | departs | D-01, E-08 |
| P-11 | Conclusions match results | departs | C-04, E-09 |
| P-12 | Internal agreement | departs | C-01, B-03; Fig. S23 Vg,peak differs from Fig. 3a |
| P-13 | Independent units | complies | A-01, E-05 |
| P-14 | Selection disclosed | not enough detail to tell | E-03 |
| P-15 | Junction regime | departs | C-02, C-04 |
| P-16 | Quantum estimate | departs | D-01 |
| P-17 | Heating addressed | departs | Topic 5 |
| P-18 | Linearity | departs | A-03 |
| P-19 | Substrate inhomogeneity | departs | E-07 |

## Effect on verdicts

No verdict changed.
