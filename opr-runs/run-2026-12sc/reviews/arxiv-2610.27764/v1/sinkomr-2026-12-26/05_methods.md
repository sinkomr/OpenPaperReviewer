# Phase 5: Methods

## Topic 1: SQUID readout and noise budget

**What the paper does.** Open- and closed-loop calibration (App. B), noise with parts removed or shorted (App. D).

**What standard practice requires.** A substitution noise budget, which is given.

**Assessment.** Sound. The floor is shown to be the SQUID readout's. Gaps: one labelled tick in Fig. 10; ferrite-noise inputs missing.

**Claims affected.** C-04, C-05, C-06.

**What would close it.** Label the axis; give μ″ at 7 mK.

## Topic 2: Gain and coupling calibration

**What the paper does.** G from mutual inductance plus finite element; η from inductances; an external-coil check with a finite-element factor ζ (App. A, C).

**What standard practice requires.** An end-to-end calibration with known field, with uncertainty; SHAFT used several loop positions [C-001].

**Assessment.** Gap. The model curve plotted is not GAη as labelled, data depart by up to about 1.5, B_e is printed without 1/2, ζ is a 4- to 7-fold correction without uncertainty, and no uncertainty is carried to the sensitivity or limit. Sound: the calibration was done under the search's temperature and shielding.

**Claims affected.** B-02, B-04, C-01, E-01.

**What would close it.** A calibration coil giving a nearly uniform field over the rods, so ζ ≈ 1, and an uncertainty budget.

## Topic 3: Signal model and normalization

**What the paper does.** Eq. 2, daily modulation (Fig. 13).

**What standard practice requires.** A normalization that follows from the Lagrangian [C-007], with ρ_DM, v_a, geometry and dispersion stated.

**Assessment.** Gap: factor 2√2; parameters unstated.

**Claims affected.** A-02, D-06, E-01.

**What would close it.** A derivation with all inputs.

## Topic 4: Spectral processing, candidates and limits

**What the paper does.** SG baseline, weighting, 3σ threshold, veto, Bayesian limit (App. E–G).

**What standard practice requires.** Stated filter parameters, injection tests, thresholds tied to miss rate [C-002], identification of persistent candidates.

**Assessment.** Gap in each. Sound: ten repeated runs, daily-modulation weighting, and per-bin limits that respond to local excess; the floor level is consistent with the noise and integration time.

**Claims affected.** D-02, D-03, D-04, D-05, D-07, E-01.

**What would close it.** Injection study, candidate table, combined-spectrum significance with look-elsewhere correction, a disconnected-input null.

## Topic 5: Projection

**What the paper does.** Lists improvements and draws a curve (p. 4, Fig. 4).

**What standard practice requires.** A scaling formula with inductance matching and noise floors (unverified judgement; derivation in F-01, F-02).

**Assessment.** Gap.

**Claims affected.** F-01, F-02, F-03.

**What would close it.** The formula and a design.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Limit curve and spectra deposited.

**Assessment.** Gap.

**Claims affected.** E-01.

**What would close it.** A repository with the limit curve, the combined spectrum and the code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Analysis repeatable | departs | D-02, D-07 |
| P-3 | Uncertainties on headlines | departs | C-01, E-01 |
| P-4 | Gain uncertainty propagated | departs | Topic 2 |
| P-5 | Calibration described and consistent | departs | B-04 |
| P-6 | Null measurement for signal | departs | D-05 |
| P-7 | Alternatives for excesses tested | departs | D-05, C-04 |
| P-8 | Thresholds fixed in advance | not enough detail to tell | D-04 |
| P-9 | Processing parameters given | departs | D-02, C-06 |
| P-10 | Raw data and robustness | departs | Figs. 11–12 show one group; no parameter variation (D-02) |
| P-11 | Evidence proportionate for tier 3 | departs | E-01, F-02 |
| P-12 | Abstract matches results | departs | F-03 |
| P-13 | Values beyond established bounds | complies | E-01 (limits are not beyond stellar bounds) |
| P-14 | One value per quantity | departs | D-08, F-03 |
| P-15 | Derived numbers recompute | departs | A-02, B-02, C-02 |
| P-16 | Figures match text | departs | B-02, B-04, C-05 |
| P-17 | Thresholds backed by effect sizes | departs | D-04 |
| P-18 | Scatter consistent with noise | departs | D-03, D-05 |
| P-19 | Veto set from miss rate | departs | D-04 |
| P-20 | Lineshape and filter loss | departs | D-02 |
| P-21 | Field normalization | departs | A-02 |
| P-22 | Inductance matching | departs | F-01, F-02 |
| P-23 | Model-independent gain check | departs | B-04 (check needs ζ from the model) |

## Effect on verdicts

No verdict changed.
