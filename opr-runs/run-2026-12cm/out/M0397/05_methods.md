# Methods deep-dive

## Topic 1: Flow curves and protocol
**What the paper does.** Rate- and stress-controlled rheometry with two sandblasted geometries, solvent trap (§II.B; Fig. 5; Fig. S5).
**What standard practice requires.** Stated waiting times, repeats, geometry per data range, and checks of slip and steadiness [C-001].
**Assessment.** Gap. Data reach ≈5×10⁴ s⁻¹ (Fig. 5A) although §II.B states a maximum of 10³ s⁻¹; no waiting time, repeat or geometry assignment; Fig. S5 and the stars of Fig. 5A disagree (E-05, rated Minor: both show the jump). §II.B calls "DG27" a single-gap geometry; DG usually denotes a double gap (recollection, not checked).
**Claims affected.** E-03, E-05, E-06.
**What would close it.** Protocol table, repeats on fresh loadings, and the geometry for each branch.

## Topic 2: µPIV velocimetry
**What the paper does.** Velocity profiles through the gap, seeded tracers, roughened plate, with a repulsive control (Figs. 5B, 5C, S4).
**What standard practice requires.** Several rates across the plateau, time resolution, lever-rule test [C-001].
**Assessment.** Sound for slip and the control; gap for banding (two rates, one concentration, no time series) and no data above 60 s⁻¹.
**Claims affected.** E-04, E-08, E-09, E-12.
**What would close it.** Time-resolved profiles at five or more rates.

## Topic 3: Linear and large-amplitude oscillatory rheology
**What the paper does.** SAOS with HN fits; LAOS at 0.02, 0.6, 25 rad/s at C = 8 mg/g.
**What standard practice requires.** Both yield steps identified from stress and G″ [C-011, C-012].
**Assessment.** SAOS sound with a matched repulsive control. LAOS has one frequency per regime and one concentration.
**Claims affected.** C-05, D-03, D-04.
**What would close it.** LAOS at several ω above ω0 and at C = 15.

## Topic 4: Constitutive model
**What the paper does.** Additive σe + σa, linearized Eq. 9, hand-set α (§III.F).
**What standard practice requires.** Numerical check of approximations and comparison with data [C-009 compares computed and measured flow curves].
**Assessment.** Gap: linearization used outside its range; σe plotted at the wrong rate; no data overlay. Recomputation (figures/model_recomputed.png) confirms that non-monotonicity survives both corrections.
**Claims affected.** F-01, F-03, F-04.
**What would close it.** Numerical solution, corrected plots, overlay.

## Topic 5: Samples, uncertainty and data availability
**What the paper does.** Matched synthesis with and without macromonomer; DLS and SAXS; data on request.
**What standard practice requires.** Sticker incorporation measured; uncertainties on fitted quantities.
**Assessment.** The matched control is a strength. Sticker content and location are not measured; uncertainties appear on Rh, Cm, α and τ0 but not on G+, E or plateau stress; the number of repeats is not given.
**Claims affected.** A-03, A-04, C-08, E-11.
**What would close it.** NMR or titration of incorporated sticker; repeats; data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Availability of data and supplement | departs | Topic 5; C-10 |
| P-2 | Uncertainties and calibration | departs | Topic 5 |
| P-3 | Controls isolating the cause | complies | repulsive control; E-12 |
| P-4 | Processing stated and justified | complies | C-02, E-11 |
| P-5 | Evidence in proportion | departs | C-05, F-04 |
| P-6 | Internal consistency | departs | E-05, E-06, F-03, Topic 1 |
| P-7 | Repeats and sample size | not enough detail to tell | Topic 1 |
| P-8 | Banding by velocimetry and lever rule | departs | E-09 |
| P-9 | Slip and homogeneity over range | departs | E-04 |
| P-10 | Two-step yielding identification | departs | D-03 |
| P-11 | Model solved and compared | departs | F-01, F-04 |

## Effect on verdicts

No verdict changed.
