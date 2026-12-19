# Phase 5: Methods deep-dive

## Topic 1: Thermal measurements (SSTR and TDTR)

**What the paper does.** In-plane κ of 25, 50, 100 nm Ir, Mo, Co films on 100 nm SiO2/Si measured by SSTR through a 20 nm Al/60 nm Ti transducer, with a five-layer model, a sapphire γ calibration, κ_SiO2, κ_Si, heat capacities and most TBRs fixed from the literature, κ∥ as the only fit parameter; TDTR on the 100 nm films fixes the Ti/metal TBRs (SI pp. 7-10, Table S1, Figs S1-S4).

**What standard practice requires.** A calibrated instrument [C-004]; a sensitivity analysis computed at the measured values; fixed inputs carried through; two techniques on one film in agreement or explained [C-001 for the Cu series].

**Assessment.** Gap, with sound parts. Sound: a stated calibration reference (sapphire, HPFS beam-radius check), an explicit sensitivity formalism (Eq. S16), a quadrature uncertainty with an honest statement that it grows below 50 nm, and a plot of the fit residual window. Gap: Fig. S3 is computed at κ∥ = 99-145 W/m·K, 1.5-3 times the values measured (A-02); the transducer's lateral sheet conductance (≈3.4e-6 W/K) exceeds that of a 25 nm film (≈1.5e-6 W/K), so the film is a minor part of what is fitted; TDTR κ∥ at 100 nm (16-32 W/m·K) disagrees with SSTR (49-67) and with the WF electronic value (35-63), undiscussed (A-05); the residual criterion is quoted as 1.5% and 2.0%, and plotted at ≈2.0 and ≈2.4% in Fig. S2b.

**Claims affected.** A-02, A-03, A-05, D-01, E-03.

**What would close it.** SSTR sensitivity at the measured κ∥ and including the TBR; a reconciliation of TDTR and SSTR; one residual criterion.

## Topic 2: Electrical measurement and the Wiedemann-Franz comparison

**What the paper does.** σ by "standard four-point probe"; κ_e = L0σT with the Sommerfeld L0, compared with SSTR κ (p. 3, SI p. 10, Fig. S5).

**What standard practice requires.** Probe geometry corrections, thickness measurement and uncertainty on σ; uncertainties on both sides of a comparison (P-26) [C-006 gives the expected phonon part].

**Assessment.** Gap. No thickness calibration, probe spacing, correction factors, resistivities or uncertainties are given; κ_e has no error bar in Fig. S5, so "consistently exceeds" holds in central values for all nine points but clears the SSTR bars only for Ir (all) and Mo (50, 100 nm) (A-04). The sizes of the excess agree with published phonon contributions [C-006, C-012]; the film resistivities implied (Ir ≈21 µΩ·cm, Mo ≈17 µΩ·cm at 100 nm) are several times bulk, which marks the films as defective or fine-grained and weakens the reading of rank orders as intrinsic.

**Claims affected.** A-04, C-06, D-01.

**What would close it.** A table of resistivities and thicknesses with uncertainties; κ_e with error bars.

## Topic 3: Normalization and derived quantities (Figs 2b, 3)

**What the paper does.** Plots κσ normalized by "κbulk σbulk" (Fig. 2b) and absolute (Fig. 3) from "nominal" values.

**What standard practice requires.** A stated reference for a normalization and an uncertainty on a derived product.

**Assessment.** Gap. The normalization is to each series' thickest film (all = 1.00; Mo 1.20 at 50 nm), not bulk (B-06); no bulk values are given; κσ error bars are absent, though κ alone is ±45-50% at 25 nm. Absolute κσ is correctly formed from measured κ × σ (checked: Ir 49 × 4.8e6 = 2.4e8; Fig. 3a 2.3e8).

**Claims affected.** B-05, B-06, B-07, D-01, D-07.

**What would close it.** Explicit reference values and propagated error bars.

## Topic 4: The thickness-scaling model

**What the paper does.** FOM = (λ(d)/λ_bulk)², with λ(d) = (1/λ_bulk + 1/d)^-1 (Eqs 1-2, S1-S9), no fitted parameter.

**What standard practice requires.** Size-effect models of polycrystalline metal films carry grain-boundary reflection and surface specularity [C-003, C-002]; a model is validated quantitatively.

**Assessment.** Sound as algebra (B-01), reproducing its own curves except Co (B-04). Gap as a predictor: no grain-boundary scattering, no thickness-independent phonon part [C-005], only one comparison by eye (B-02, B-05). The model's scale-free form means ordering depends on λ_bulk only.

**Claims affected.** B-02, B-04, B-05, E-01.

**What would close it.** Fit of Mayadas-Shatzkes/Fuchs-Sondheimer parameters to σ(d) and κ(d), with grain sizes.

## Topic 5: The Cu/Ta stack model

**What the paper does.** Cu and 3 nm Ta "in series" (Eqs S10-S14) with ρ_Ta = 2.69e-6 Ω·m and κ_Ta from WF.

**What standard practice requires.** A stated geometry and a reproducible calculation; in-plane transport in a liner/conductor stack is a parallel combination.

**Assessment.** Gap. L, A_i and the way κeff, σeff are formed are not given; from the stated inputs a series-through-thickness convention gives factors of ≈73 (27 nm) and ≈18 (110 nm) in κσ and a parallel convention ≈1.23 and ≈1.05, against the paper's ≈5.2 and ≈2.7 (C-03). The Ta resistivity measurement is not described (C-05).

**Claims affected.** C-03, C-04, C-05, E-04, D-06.

**What would close it.** The formulas and geometry used, and a calculation with line geometry.

## Topic 6: Uncertainty, replication and statistics

**What the paper does.** Eq. S15 for SSTR κ∥; plots values as "nominal".

**What standard practice requires.** [JCGM 100] style budgets; the number of independent samples (P-20); conclusions based on effect sizes with uncertainties (P-21).

**Assessment.** Gap. The number of films per condition, spots per film and repeats is not stated; no uncertainty on σ, κσ or the normalized FOM; rankings among metals at 25 nm are given without error bars and are within them (D-01, C-06). Fig. S5's error bars are the only uncertainty plotted. Separate figures show separate data; no repeated panel found (Figs S2, S4, S5).

**Claims affected.** A-03, B-05, B-07, C-06, D-01.

**What would close it.** Replicate films, propagated uncertainties, a data table.

## Topic 7: Sample provenance and characterization

**What the paper does.** Ir, Mo, Co films "deposited by Intel" on SiO2/Si, 5-100 nm; Cu, Ru, W from earlier work (Cu and W on 3 nm Ta).

**What standard practice requires.** Characterization (phase, grain size, roughness, thickness, oxidation) of films whose conductivities are compared.

**Assessment.** Gap for the new films: none given. For Cu, Ru, W the characterization lives in [C-001], [C-005]. The sample lists disagree on the range (25-100 vs 5-100 nm) and the W "barrierless" label (A-01, A-07).

**Claims affected.** A-01, A-07, C-06, D-01.

**What would close it.** A table of films and characterization.

## Topic 8: The selection criterion and integration claims

**What the paper does.** Uses κσ to rank the metals, then cites literature for barrierless integration, EM and adhesion (pp. 1, 4).

**What standard practice requires.** A criterion tied to circuit performance [C-002]; integration claims with sources that address the metal.

**Assessment.** Gap in the criterion (E-01): κσ is not derived from RC delay, self-heating or EM; under WF it duplicates σ². Sound in conclusion: the literature [C-002] supports Ru and Mo for barrierless integration with strong EM; the cited [17], [18] concern Ru (D-03). Co is excluded on adhesion, whereas [C-002] gives barrier/drift as the obstacle (D-05).

**Claims affected.** D-02 to D-07, E-01, E-04.

**What would close it.** A derivation connecting κσ to a circuit metric; line-width-dependent data.

## Topic 9: Availability of data and code

**What the paper does.** Nothing stated; no table of the new data; the model is a closed-form equation; SI describes the fit methods.

**What standard practice requires.** Data for the main results or a stated reason [FAIR].

**Assessment.** Gap. The earlier study [C-005] says data are available from the corresponding author on request. The new κ, σ values can only be read off plots.

**Claims affected.** E-03.

**What would close it.** A table and a repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | E-03; Topic 9 |
| P-2 | Code or analysis detail | departs | C-03; Topics 1, 5 |
| P-3 | Uncertainty on each quantity | departs | A-03; Topic 6 |
| P-4 | Uncertainty carried into derived quantities | departs | A-03, B-05; Topic 3 |
| P-5 | Calibration described | not enough detail to tell | A-02; Topics 1, 2 (SSTR calibrated; four-point probe not described) |
| P-6 | Control comparison | not applicable | Topic 1 (sapphire is the calibration reference; no null effect in a measurement paper) |
| P-7 | Randomization or blinding | not applicable | Topic 6 |
| P-8 | Alternatives tested | departs | B-02, B-05, C-08; Topic 4 |
| P-9 | Processing steps described | departs | B-06, C-03; Topics 3, 5 |
| P-10 | Unprocessed data available | departs | A-05; Topic 9 (raw traces for representative films only) |
| P-11 | Robustness to processing choices | departs | A-03, C-03 |
| P-12 | Evidence vs tier-3 claims | not applicable | no tier-3 claim registered |
| P-13 | Independent lines of evidence | departs | D-01, D-06, E-01 |
| P-14 | Conclusions matched to results | departs | D-06, D-07, E-01, E-03, E-04 |
| P-15 | Values beyond limits | departs | B-06 (values >1) |
| P-16 | Same samples and values everywhere | departs | A-01, A-07, C-07 |
| P-17 | Recomputable numbers | departs | B-04, C-03, C-05 |
| P-18 | Figures show what the text says | departs | B-04, C-04, D-01, D-07 |
| P-19 | Separate measurements, separate data | complies | Topic 6 |
| P-20 | Sample size and unit of replication | departs | A-01, E-03 |
| P-21 | Effect sizes with uncertainties | departs | B-05, B-07, C-06, D-01 |
| P-22 | Analysis choices disclosed | departs | A-03, A-05 (thresholds, choice of representative fits) |
| P-23 | Scatter against stated measurement | not enough detail to tell | A-04, D-01 (no error bars in Figs 2b, 3; the non-monotonic Mo, Ir points cannot be judged) |
| P-24 | SSTR/TDTR sensitivity at measured values | departs | A-02; Topic 1 |
| P-25 | TBR inputs and TDTR-SSTR consistency | departs | A-05; Topic 1 |
| P-26 | κ > WF with uncertainties | departs | A-04; Topic 2 |
| P-27 | Model includes the dominant scattering | departs | B-02; Topic 4 |
| P-28 | Cu/Ta stack geometry and reproducibility | departs | C-03; Topic 5 |
| P-29 | Integration claims supported by the right sources | departs | D-02 to D-05; Topic 8 |
| P-30 | κσ tied to a circuit criterion | departs | E-01; Topic 8 |

## Effect on verdicts

No verdict changed.
