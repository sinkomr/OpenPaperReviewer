# Phase 5: Methods

## Topic 1: field-dependent Raman measurement

**What the paper does.** Faraday-geometry magneto-Raman, 0–9 T, 4–125 K, maps in Fig. 3 and S1.

**What standard practice requires.** Stated instrumental resolution, calibration, and a bound on laser heating [C-010 is relevant only to linewidths].

**Assessment.** Sound in design: a full field and temperature series with the above-TN maps as a natural null. Gap: resolution (A-01), heating bound (A-02), no calibration statement, number of flakes or spots not given.

**Claims affected.** A-01, A-02.

**What would close it.** Calibration line width, power series, replicate on a second flake.

## Topic 2: peak extraction and linewidths

**What the paper does.** Reports mode energies (Figs. 4, 5); no extraction procedure.

**What standard practice requires.** Line shapes, widths, uncertainties; comparison of coupling with linewidth [C-010].

**Assessment.** Gap. This review's Lorentzian fits to the published maps give zero-field FWHM (magnon, P3) of about (2.3, 1.8), (3.0, 1.9), (6.6, 3.5), (7.4, 4.6), (6, 7) cm−1 at 4, 50, 75, 80, 85 K. These come from a rendered, interpolated color map and are indicative only. At 80–85 K widths exceed 2λ.

**Claims affected.** B-02, B-05, D-02.

**What would close it.** Damped coupled-oscillator line-shape fits to raw spectra.

## Topic 3: three-mode model and fit

**What the paper does.** Eq. 1, four parameters per temperature, equal λ for M±.

**What standard practice requires.** Parameter uncertainties and correlations, a test of neglected couplings, agreement between the stated and used matrix [C-001].

**Assessment.** Sound: physically motivated, fits well to 75 K, low-T λ agrees with independent work [C-002]. Gap: no uncertainties; λ–E0P3 correlation is 0.97 at 4 K in this review's refit; P1 and P2 are omitted although [C-001] couples them; Fig. 5b corresponds to the 3×3 form (C-01).

**Claims affected.** C-01, C-03, D-01, D-02.

**What would close it.** Code, covariance matrix, a fit including P1 and P2.

## Topic 4: reanalysis done in this review

**What the paper does.** Not applicable; this is the review's own check.

**What standard practice requires.** Independent reimplementation from stated information.

**Assessment.** Procedure: the Fig. 3 raster was extracted at native resolution; pixel colours were mapped to the color bar; 0.3 T row averages were fitted with Lorentzians plus a constant at 0.25 T steps; positions were fitted with Eq. 1's 3×3 block (soft-L1 loss). Errors are statistical from the fit covariance and ignore digitisation systematics. Reproduces a λ drop (2.68 to 2.17 cm−1, 50 to 80 K). Sensitivities are in D-02. At 4–80 K its g values (1.97–2.08) sit 0.04–0.10 below the paper's, which gauges the systematic level; at 85 K it gives 2.28 ± 0.17 against 2.08, so the 85 K refit is weakly constrained. The refit uses the 3×3 (rotating-wave) block, not the full Bogoliubov matrix. The damped and P1/P2 variants use zero-field widths and couplings of 3.6 and 2.4 cm−1 [C-001] with P1, P2 energies near 89 and 94 cm−1.

**Claims affected.** D-02.

**What would close it.** Raw spectra.

## Topic 5: parameter trends and functional forms

**What the paper does.** Eq. 3 with two free parameters for E0M and λ.

**What standard practice requires.** Uncertainties on inputs; a comparison that can fail.

**Assessment.** Sound as an empirical description; gap as evidence of a common mechanism (D-03, E-04). No M(T).

**Claims affected.** D-03, E-04.

**What would close it.** Normalised comparison with measured M(T).

## Topic 6: availability

**What the paper does.** No data or code statement; SI maps are provided.

**What standard practice requires.** Deposited data and code or a stated reason.

**Assessment.** Gap.

**Claims affected.** none directly.

**What would close it.** Deposit raw spectra, extracted positions and fit code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis repeatable | departs | Topics 2, 3 |
| P-3 | Uncertainties on quantities | departs | D-01, D-02 |
| P-4 | Uncertainty propagation | departs | B-02 |
| P-5 | Calibration described | departs | Topic 1 |
| P-6 | Null comparison | complies | A-06, Fig. S1 |
| P-7 | Alternatives for λ trend | departs | D-02, E-04 |
| P-8 | Processing described | departs | Topic 2 |
| P-9 | Evidence in proportion | departs | D-03, E-04 |
| P-10 | Conclusions match results | departs | B-05 |
| P-11 | Internal consistency | departs | C-04 |
| P-12 | Numbers recomputable | complies | B-04, D-05, D-06; exception C-01 |
| P-13 | Samples and replication | not enough detail to tell | Topic 1 |
| P-14 | Heating bound | departs | A-02 |
| P-15 | Linewidths versus coupling | departs | Topic 2 |
| P-16 | Crossing observed or extrapolated | departs | B-02 |
| P-17 | Other coupled phonons | departs | Topic 3, D-02 |
| P-18 | Correlations, model dependence | departs | Topic 3 |
| P-19 | Independent comparison | departs | D-01 (values agree; paper gives no comparison of λ) |

## Effect on verdicts

No verdict changed.
