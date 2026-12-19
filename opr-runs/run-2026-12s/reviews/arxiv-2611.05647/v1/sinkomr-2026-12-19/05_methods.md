# Phase 5: Methods deep-dive

## Topic 1: FDTR measurement and thermal model

**What the paper does.** FDTR with 515 nm pump and 532 nm probe, 100 kHz–5 MHz, on films with a 5 nm Cr / 65 nm Au transducer (pp. 2–3). Parameters: C_Ga2O3 and r_spot with Gaussian priors, k_Ga2O3,eff and G12 with uniform priors, others fixed (p. 3). The phase-vs-frequency data and fits for six films are shown (Fig. 2c) and the sensitivity of the 159 nm film (Fig. 2b).

**What standard practice requires.** Every parameter to which the phase is sensitive is either fitted or carried with its uncertainty, and a reference sample checks the apparatus. [C-014] (abstract) gives an uncertainty analysis that includes the uncertainty of the controlled model parameters; [C-010] (abstract) shows that FDTR can measure cross-plane k and interface conductance.

**Assessment.** Sound in design (sensitivity analysis shown, laser spot measured on a reference sample, Au-Cr conductivity measured by four-point probe and Wiedemann-Franz). Gap: k_sapphire, L_Au-Cr and k_Au-Cr have sensitivities comparable to the fitted k (Fig. 2b) and are fixed (B-02); film thickness, its uncertainty and repeat measurements are not described in the main text.

**Claims affected.** B-01, B-02, C-01, C-02.

**What would close it.** BPE with Gaussian priors on k_sapphire, L_Au-Cr and k_Au-Cr, a stated thickness method and uncertainty, and repeat measurements at several spots.

## Topic 2: Bayesian uncertainty quantification

**What the paper does.** Posterior median as the value, 5th–95th percentile as a 90% interval; uniform prior bounds chosen around preliminary fits and tested (asserted) for sensitivity (p. 3) [35].

**What standard practice requires.** The prior ranges and a test of their effect are shown [C-005] (abstract: priors can shift inferred values).

**Assessment.** Sound in principle; gap: the prior-bound test is asserted and not shown (B-06), and the intervals are called "confidence intervals" although they are posterior credible intervals (wording only).

**Claims affected.** B-06, C-01, E-03.

**What would close it.** Posteriors for two prior ranges for one film.

## Topic 3: Effective layer, transition layer and G23

**What the paper does.** Treats κ plus the β/γ transition region as one effective layer; reports an effective k (p. 3, B-04); separates G23 by extrapolating the two thinnest films' resistance to zero thickness (SI Sec. IV).

**What standard practice requires.** A thickness-series separation of series resistance spans a wide thickness range and carries the intercept uncertainty (P-25); [C-010] (abstract) shows that FDTR can resolve boundary conductance, not this procedure.

**Assessment.** Gap. The scope statement (B-04) is clear. With 159 and 198 nm films of equal read k (1.83, 1.82), the intercept is not constrained (−67 to +62 ×10^−9 m²K/W, 90%, calculation in B-05). A series resistance of 3–20 ×10^−9 m²K/W changes k(159) by 2–30% and the k(689)/k(159) ratio from 1.23 to 1.02–1.18 (C-02 table). The transition layer's thickness is 20–60 nm in the cited source [C-003] and is not measured in the six films.

**Claims affected.** B-04, B-05, C-01, C-02, C-03, A-06.

**What would close it.** The SI values of G23 with interval; TEM of the thinnest and thickest films; a series with more films below 200 nm.

## Topic 4: Sample preparation and structural characterisation

**What the paper does.** Six films, 159–689 nm, on c-sapphire at 530 °C; XRD, rocking curves, φ-scans, RSM and AFM (SI), TEM from an earlier film (p. 2).

**What standard practice requires.** Phase purity and defect content documented for each sample whose conductivity is compared.

**Assessment.** Mostly sound. Strength: φ-scans, RSM and AFM were done for several films, rocking-curve widths are within a factor of 1.6. Gaps: an unlabelled peak at 2θ ≈ 20.4° in three scans (A-02), a barely resolved φ-scan for the 159 nm film (A-04), no TEM of the measured films (A-06), no defect-sensitive measure (A-03).

**Claims affected.** A-02 to A-07, B-04, D-04, F-02.

**What would close it.** Assign the 20.4° peak; φ-scan of the 159 nm film; TEM of two measured films.

## Topic 5: Thickness series and statistics

**What the paper does.** Six thicknesses, one film each, one k per film with a 90% interval; no test of a trend (pp. 3–4).

**What standard practice requires.** A trend claim states its test and the independence of the points [P-19, P-21].

**Assessment.** Gap. The six values fit a constant (χ² 6.6/5), a weighted slope of 0.26 ± 0.11 W/m·K per e-fold is about 2.3σ, and common-mode errors are not separated from film-to-film errors (C-02). Each thickness is a single film, with no repeat films, so film-to-film variability (growth, transition layer) is not separated from thickness.

**Claims affected.** C-01, C-02, C-03, D-01.

**What would close it.** A stated trend test with correlated errors; a second film at two thicknesses.

## Topic 6: Temperature-dependent measurement

**What the paper does.** Two films, six temperatures from 293 to 400 K, power-law fits (Fig. 4, SI Fig. S11).

**What standard practice requires.** Temperature-dependent values of the fixed inputs, stated; a stated CI method.

**Assessment.** Gap. The handling of C(T), k_sapphire(T), k_Au-Cr(T) is not stated (Q-5); the n CIs are far narrower than independent errors give (E-03); the explanation for the thickness-dependent exponent fails a gray-model check (E-04).

**Claims affected.** E-01 to E-05, F-03.

**What would close it.** The inputs used at each T, the CI method, and the k(T, L) from the authors' own calculation.

## Topic 7: First-principles size-dependence calculation

**What the paper does.** RTA with Yang's force constants, Matthiessen boundary scattering (p. 4, SI Sec. S8).

**What standard practice requires.** The boundary model stated; the bulk value placed among published ones; the accumulation function shown; [C-011] (abstract) describes the mode-dependent boundary model the paper follows.

**Assessment.** Sound in approach; limited as a test: the curve follows the data within the intervals (D-01) but the data are also consistent with no trend; published bulk values range from about 1 to 4 W/m·K and [C-006] gives 4.0 W/m·K; no accumulation function or k(T) is shown.

**Claims affected.** C-03, D-01 to D-04, E-02, E-04.

**What would close it.** Show k(L) and k(T) with the MFP spectrum; discuss the choice among published force-constant sets.

## Topic 8: Availability of data and supplementary material

**What the paper does.** "Available from the corresponding author upon reasonable request"; SI referred to extensively (pp. 2–5); no code.

**What standard practice requires.** A repository with the phase-lag data, or a stated reason [P-1, P-2].

**Assessment.** Gap. Data on request only; the SI holds the G23 separation, BPE tables, prior-range test, k(T) fits and calculation details, and was not supplied to this review (3 claims Cannot Evaluate: A-07, B-05, B-06).

**Claims affected.** A-07, B-05, B-06, C-02, D-02.

**What would close it.** Deposit the phase-lag data and posterior samples; supply the SI.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis detail | not enough detail to tell | Topics 2, 3, 7; B-05, D-02 |
| P-3 | Uncertainty with origin | complies | B-03, E-03; note: for k (BPE); departs for n CI |
| P-4 | Fixed-input uncertainties carried | departs | B-02 |
| P-5 | Calibration described | complies | Topic 1; note: (r_spot, k_sapphire, Au-Cr) |
| P-6 | Control measurement | complies | Topic 1; note: in part (reference sample for r_spot) |
| P-7 | Alternatives tested | departs | C-03, A-05, E-04, F-02 |
| P-8 | Processing steps described | not enough detail to tell | B-05, B-06 |
| P-9 | Raw data shown | complies | Fig. 2c; note: in part (phase vs frequency for six films) |
| P-10 | Robustness to processing | not enough detail to tell | B-05, B-06 |
| P-11 | Independent lines of evidence | departs | C-03, F-02; note: (one technique, plus calculation) |
| P-12 | Conclusions match results | departs | C-03, C-07, F-02; note: in part |
| P-13 | Values beyond limits | complies | C-04, D-01; note: (k below β, within published κ predictions of 1–4 W/m·K) |
| P-14 | Same samples and values | departs | A-06, B-04; note: in part (B-04 caveat missing from abstract; transition layer ~20 vs 20–60 nm) |
| P-15 | Recomputable numbers | departs | B-03, D-03; note: in part (unit of C; "12%") |
| P-16 | Figures show what text says | departs | A-02, A-04; note: in part (extra peak in Fig. 1a; Fig. 1c 159 nm) |
| P-17 | Separate data, separate measurements | complies | Figs. 1, 2c, 4 |
| P-18 | Sample size and repeats | departs | Topic 5 |
| P-19 | Effect sizes with intervals | departs | C-02, E-03 |
| P-20 | Analysis choices disclosed | not enough detail to tell | B-02, B-06 |
| P-21 | Scatter fits uncertainties | complies | C-02, E-03; note: in part (smooth medians; consistent with a constant) |
| P-22 | Sensitive parameters fitted or carried | departs | B-02 |
| P-23 | k and G separable | not enough detail to tell | B-01, B-05; note: (G12 and G23 sensitivities small) |
| P-24 | T-dependence of fixed inputs | not enough detail to tell | E-01 |
| P-25 | Thickness and series resistance | departs | B-05, C-02 |
| P-26 | Repeat measurements | not enough detail to tell | Topic 1 |
| P-27 | Boundary-scattering model stated | not enough detail to tell | D-02 |
| P-28 | Bulk k among published values | departs | D-01; note: in part |
| P-29 | Calculation of the T dependence | departs | E-02, E-04 |

## Effect on verdicts

No verdict changed.
