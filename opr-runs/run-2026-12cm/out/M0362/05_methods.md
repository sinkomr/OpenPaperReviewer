# Methods deep-dive

## Topic 1: Absolute calibration against GaAs

**What the paper does.** Ratio to GaAs (111) measured before each sample; Eq. 1 with ellipsometry indices (pp. 2–3, 7).

**What standard practice requires.** Reference value with its uncertainty and convention [C-003]; indices reported.

**Assessment.** Sound in design: same-session reference and a correct reflection formula. Gap: the reference uncertainty (about 16%) and the indices are absent from the main text.

**Claims affected.** A-03, F-01.

**What would close it.** Full error budget and a table of n and k.

## Topic 2: Detection, power and objectives

**What the paper does.** 800 nm, 17 fs before dispersion, PMT, below 1 mW; 10x for bulk, 50x for flakes (p. 7); exponent 1.77 (Fig. 1c).

**What standard practice requires.** A detected spectrum or stated filtering, and an exponent near 2 or an account of the difference (unverified judgement).

**Assessment.** Gap: no spectrum, no filter, exponent unexplained. The symmetry of the polar pattern argues the signal is mostly SHG.

**Claims affected.** A-05, A-02.

**What would close it.** Spectrum, power series for both materials, and one bulk crystal measured with both objectives.

## Topic 3: Interference model

**What the paper does.** Green's-function model with 108 nm SiO2 and measured indices (p. 3).

**What standard practice requires.** Agreement with the boundary-condition result in the semi-infinite limit and with data.

**Assessment.** Sound. An independent rebuild reproduces the curve, Eq. 1, the 5.4-fold field factor and the phase factor (5.0 to 5.5%, paper 5.2%). Indices used in the rebuild were fitted to the paper's curve.

**Claims affected.** B-03, B-06, B-07, B-08.

**What would close it.** Code and indices.

## Topic 4: Surface fits

**What the paper does.** Two- and three-parameter fits with d_surf fixed or fitted; a 10 nm split (pp. 4–5, Fig. 3).

**What standard practice requires.** Residuals, uncertainties, and a sweep of fixed parameters.

**Assessment.** Gap: no uncertainties or goodness of fit; the 10 nm boundary depends on d_surf = 2 nm; Δχ and d_surf are not separately constrained for thick films.

**Claims affected.** C-01, C-02, C-03, C-04.

**What would close it.** Profile of fit quality against Δχ and d_surf.

## Topic 5: Statistics, controls and sample handling

**What the paper does.** 25 points (my count in Fig. 2a), five bulk crystals, four controls plotted (Fig. 5).

**What standard practice requires.** Stated numbers, defined error bars, correlation statistics, an environmental control.

**Assessment.** Gap: number of flakes and meaning of error bars not stated; no statistic for "no correlation"; no air-free control.

**Claims affected.** E-01, E-02, E-03.

**What would close it.** Residual analysis and protected-flake measurements.

## Topic 6: First-principles calculations

**What the paper does.** PBE with 0.50 eV scissor, slabs 2.0–9.8 nm (p. 7, Fig. 4).

**What standard practice requires.** Stated magnetic state and corrections, convergence, a defined effective thickness (unverified judgement).

**Assessment.** Gap: magnetic state, U, cutoffs, convergence and d_eff not stated; panels of Fig. 4 disagree; bulk value about twice the experiment.

**Claims affected.** D-02 to D-07.

**What would close it.** Input files and tabulated values.

## Topic 7: Availability

**What the paper does.** No data or code statement; SI referred to but not posted.

**What standard practice requires.** Posted SI and data.

**Assessment.** Gap.

**Claims affected.** A-04, B-03.

**What would close it.** Posting SI, data, code and DFT inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and SI present | departs | Topic 7; A-04 |
| P-2 | Code or full description | not enough detail to tell | Topic 7 |
| P-3 | Values agree across paper | departs | B-04, D-06 |
| P-4 | Derived numbers recompute | departs | A-03, B-07, D-06 |
| P-5 | Figures show what text says | departs | E-02, D-06 |
| P-6 | Separate panels, separate data | complies | Figs. 2, 3, 5 replot one data set, evidently |
| P-7 | Known-answer control | complies | A-01 |
| P-8 | Fit ranges fixed in advance | not enough detail to tell | B-04, C-01 |
| P-9 | Alternatives measured | departs | E-01, E-03 |
| P-10 | Conclusions matched to results | departs | C-04, D-03 |
| P-11 | Two independent methods | departs | A-03, D-03 |
| P-12 | Values beyond benchmarks | not enough detail to tell | F-01, D-04 |
| P-13 | Processing described | not enough detail to tell | Topic 2 |
| P-14 | Sample numbers stated | departs | Topic 5 |
| P-15 | Effect sizes with uncertainties | departs | C-01, E-01 |
| P-16 | Scatter against error bars | not enough detail to tell | B-06; error bars undefined |
| P-17 | Uncertainties propagated | departs | A-03 |
| P-18 | Reference χ uncertainty | departs | A-03 |
| P-19 | Signal shown to be SHG | departs | A-05 |
| P-20 | Model consistent with Eq. 1 | complies | Topic 3 |
| P-21 | Same convention and wavelength | departs | F-02 |
| P-22 | Effective thickness and scaling | departs | D-05, D-06 |
| P-23 | DFT settings stated | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
