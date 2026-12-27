# Phase 5: Methods deep-dive

## Topic 1: Single-crystal X-ray diffraction as used

**What the paper does.** Bruker D8 Quest, Mo Kα, 302(2) K; SHELXL average-structure refinements without the incommensurate modulation (Sec. 2). Table I gives cells, space groups, R1 and Rint. Five Type A bromide crystals screened; the best one refined in P21/c. C-centring violations quantified (≈ 40 % mean intensity) (Sec. 3.1).

**What standard practice requires.** A space-group assignment reports the Laue-class test, systematic absences, data statistics and a deposited CIF; a twinning proposal is tested by twin refinement [checklist T-XRD 6]. For an incommensurate structure, an average-structure refinement is a recognised first step, and Li et al. used a (3+1)-dimensional superspace analysis [C-008].

**Assessment.** Sound for cell metrics: same instrument and temperature for all four, so within-halide comparisons at the 0.1–0.3 % level are meaningful, and the recomputed a sin β, bc and V agree (B-03, B-04, B-06). Gap: the Type A bromide row has no standard uncertainties; no Laue-class test distinguishes P21/c from orthorhombic symmetry; no twin refinement; no CIFs or deposition numbers. These matter because "lower symmetry" and "suggestive of twinning" are in the abstract, and [14] reports an orthorhombic κ-HgBr form [C-006].

**Claims affected.** B-07, B-10, B-05, D-05.

**What would close it.** Laue-class merging statistics for mmm vs 2/m, a refinement in an orthorhombic group (e.g. Pmcn) for comparison, a twin refinement in C2/c, standard uncertainties, and deposited CIFs.

## Topic 2: Raman measurement as used

**What the paper does.** 632.8 nm, ×10/NA 0.25, 3.1 µm spot, 2.6 cm−1 resolution, daily Si calibration, 60 s, ≥ 3 locations averaged, backscattering from bc, vertical incident polarisation, no analyser, neutral density filters (Sec. 2).

**What standard practice requires.** Power at the sample and a check that bands do not shift with power or exposure; calibration and resolution compared with the shifts claimed; polarisation geometry relative to crystal axes when mode mixing matters [checklist T-VIBRATIONAL-SPECTROSCOPY 1, 2, 5].

**Assessment.** Sound: calibration against Si each day, resolution stated, spot size consistent (A-02). Gap: no power or heating check (A-03); in-plane crystal orientation relative to the laser polarisation not stated and no analyser, so the possible ν3 admixture (C-03) could differ between crystal types, especially if Type A bromide is twinned or differently stacked (D-01). Not stated whether all four κ types were measured on the same day (Q-3).

**Claims affected.** A-03, C-09, D-01, D-02.

**What would close it.** A power series; parallel and crossed polarised spectra with the b and c axes identified; all types measured in one session.

## Topic 3: Band fitting and uncertainty of ν27

**What the paper does.** Two-Lorentzian fits; ν27 values with "mean fit standard error ±0.55 cm−1"; A − B difference error √2 × 0.55 = 0.78 cm−1 (Sec. 3.2).

**What standard practice requires.** Baseline, fit range and constraints stated; residuals shown; uncertainties that include the scatter between independent measurements, not only fit covariance [checklist T-MODEL-FITTING 1, 4, 7; C-STATISTICS 4].

**Assessment.** Gap. The fits are shown on the data (Fig. 2a), which is good, but baseline, range and residuals are not given, and the location-to-location and crystal-to-crystal scatter, which the averaging over ≥ 3 locations would provide, is not reported. The bromide A − B difference (1.6 cm−1) is ≈ 2σ only against the fit error; the number of crystals per type is not stated. This is the main limit on D-01.

**Claims affected.** C-04 (values themselves fine), C-09, D-01, D-02.

**What would close it.** Report ν27 per location and per crystal, with several crystals per type, and use their standard deviation for the A − B comparison; show the effect of a one-Lorentzian vs three-Lorentzian (with ν3) model on ν27.

## Topic 4: Transfer of the IR calibration to the Raman mode

**What the paper does.** Applies Eq. (2), an IR calibration [C-001], to the Raman-active out-of-phase ν27 combination; tests the offset at ρ = 0.5 with two references (1.7 and 4.2 cm−1 below the line); restricts use to ρ ≈ 0.53–0.57; estimates absolute uncertainty ±0.1 in x; calls values provisional (Sec. 3.2).

**What standard practice requires.** A calibration used for absolute values is validated in the measured mode and range, with its uncertainty propagated [checklist C-UNCERTAINTY 2, 3].

**Assessment.** Sound for what is claimed in absolute terms: the paper tests the offset, states what is untested (slope, linearity), propagates a realistic uncertainty and labels results provisional (C-08). Gap for relative values: the conversion Δx = 0.014 Δν rests on the untested slope, and the paper's own data show the Br − Cl structural difference (≈ 0.08–0.11 in x) produces only ≈ 2.9 cm−1 instead of the 5.6–7.7 cm−1 Eq. (2) predicts (C-10). Either ν27 responds less to bulk doping than to the charge-ordering differences used to calibrate it, or halide-dependent structural shifts offset it; either way, structure-related shifts of a few cm−1 are present, which bears on D-01.

**Claims affected.** C-08, C-10, D-01.

**What would close it.** Raman ν27 of κ salts with independently known, differing ρ (e.g. different δ), or the IR ν27 of the same crystals.

## Topic 5: Samples and their representativeness

**What the paper does.** Electrochemical growth at two institutions; sorting by L/W [8]; SCXRD on separate uncut crystals assumed representative; Raman and SEM-EDX on the same κ-HgBr crystals, Raman and EPMA on crystals of the same batch for κ-HgCl (Sec. 2).

**What standard practice requires.** Growth conditions; number of batches and crystals per type; which crystal was used for which measurement; best vs typical specimen [checklist T-CRYSTAL-GROWTH 1, 6, 8; T-REPRODUCIBILITY 1, 2].

**Assessment.** Partly sound: the paper says which crystals were shared between techniques, and that SCXRD used different crystals, and screened five Type A bromide crystals. Gap: growth conditions, batches and the number of crystals per type are not given; the classification itself is in unavailable [8] (A-01, A-04).

**Claims affected.** A-01, A-04, C-09, D-01.

**What would close it.** A sample table: batch, site, L/W, mass, and which measurements were made on each crystal.

## Topic 6: Consistency between techniques

**What the paper does.** Compares Raman x with elemental x (Table II) and with structural x from [1, 6, 14] (Sec. 3.2, 3.3).

**What standard practice requires.** Agreement judged on magnitude with uncertainties [C-EVIDENCE 2; T-COMPOSITION-ANALYSIS 4].

**Assessment.** The paper reports the discrepancies openly (Raman exceeds elemental by 0.1–0.4; Raman Δx is an order of magnitude smaller than elemental Δx). Gap: the abstract's "consistent with elemental analysis" holds only for the sign (D-02). The standardless elemental values for Type B (2.45–2.57) are far from structural x (2.78–2.90) [C-006], so the elemental analysis carries large systematic error, which weakens it as a cross-check in either direction.

**Claims affected.** C-12, D-02, D-03, D-06, E-05.

**What would close it.** EPMA with Hg and halide standards on the Raman crystals, with point statistics.

## Topic 7: Availability

**What the paper does.** No data or code statement; no CIFs; no supplementary material; key inputs in a submitted reference [8]; XPS described but not shown.

**What standard practice requires.** Data behind main results available; CIFs deposited for new structure refinements [C-AVAILABILITY 1, 2].

**Assessment.** Gap. Without CIFs and reflection data, B-07 and B-10 cannot be checked independently; without [8], A-01, E-04, E-05 cannot be evaluated.

**Claims affected.** A-01, B-07, B-10, C-13, E-04, E-05.

**What would close it.** Deposit CIFs and hkl files; provide raw Raman spectra; make [8] available.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 7 |
| P-2 | Analysis repeatable | not enough detail to tell | Topic 3 |
| P-3 | Same value everywhere | complies | C-04, C-08; ν27 values agree across text, Fig. 2, Table II |
| P-4 | Derived numbers recompute | complies | B-03, B-04, B-06, C-01, C-08, C-09, D-03 |
| P-5 | Figures show what text says | complies | B-05, C-04 |
| P-6 | Separate data are separate | complies | C-04 |
| P-7 | Control comparison | complies | C-06 (ρ = +0.5 references); chloride pair as structural control in D-01 |
| P-8 | Protection against expectation | not enough detail to tell | A-04 ("best crystal"), Topic 3 |
| P-9 | Alternatives tested | departs | D-01, B-07, D-05 |
| P-10 | Tier-3 evidence strength | not applicable | no tier-3 claims |
| P-11 | Independent lines of evidence | departs | D-02, Topic 6 |
| P-12 | Conclusions matched to results | departs | D-02 (abstract "consistent"); D-01 ("indicates" vs "suggests") |
| P-13 | Values beyond limits | not applicable | none found |
| P-14 | Processing steps described | departs | Topic 3 |
| P-15 | Unprocessed data shown | complies | Fig. 2(a) data points |
| P-16 | Robust to processing | not enough detail to tell | Topic 3, D-01 |
| P-17 | Sample size stated | departs | A-04, C-09, Topic 5 |
| P-18 | Effect sizes with uncertainties | complies | C-09 (given, though incomplete) |
| P-19 | Analysis choices disclosed | not enough detail to tell | A-04, Topic 3 |
| P-20 | Scatter vs uncertainty | not enough detail to tell | C-09 |
| P-21 | Uncertainty stated | departs | Table I Type A bromide; Table II EPMA (B-04, E-05) |
| P-22 | Uncertainty carried through | departs | C-10 (slope); complies for absolute x (C-08) |
| P-23 | Calibration described | complies | A-02, C-06, Topic 4 |
| P-24 | Lattice parameter accuracy | complies | B-04, Topic 1 |
| P-25 | Refinement shown beyond indices | departs | B-07, B-10, Topic 1 |
| P-26 | Laser heating | departs | A-03 |
| P-27 | Axis calibration vs shifts | complies | A-02; shift below resolution noted in C-09 |
| P-28 | Baseline and fitting stability | not enough detail to tell | Topic 3 |
| P-29 | Band assignment | complies | C-02 |
| P-30 | Polarisation geometry | departs | C-03, D-01, Topic 2 |
| P-31 | One cause or several | departs | D-01 |
| P-32 | Growth conditions | departs | Topic 5 |
| P-33 | Measured vs nominal composition | complies | Table II (measured, though in [8]); C-12 |
| P-34 | Homogeneity | not enough detail to tell | Topic 5 (≥ 3 locations averaged, scatter not given) |
| P-35 | Single grain vs twinned | departs | B-10, D-05 |
| P-36 | Which sample per measurement | complies | Sec. 2 last sentence; Topic 5 |
| P-37 | Composition on reported samples | complies | Sec. 2 (same crystals or batch) |
| P-38 | Standards and matrix effects | departs | E-05, Topic 6 (standardless) |
| P-39 | Sampled volume | complies | C-12 (paper names different probed volumes) |
| P-40 | Model and components justified | complies | C-02, C-03 (two-band model justified by [12]; ν3 caveat stated) |
| P-41 | Correlated parameters | not enough detail to tell | Topic 3 |
| P-42 | Residuals shown | departs | C-04 |
| P-43 | Fixed parameters and constraints | not enough detail to tell | Topic 3 |
| P-44 | How fitted uncertainties obtained | departs | C-09 (fit error only) |
| P-45 | Resolution vs widths | complies | A-02; fitted widths are well above 2.6 cm−1 in Fig. 2(a) |
| P-46 | Best vs typical specimen | departs | A-04 (best Type A bromide crystal refined) |
| P-47 | Independent preparations | not enough detail to tell | Topic 5 |
| P-48 | Sources of variation | not enough detail to tell | Topic 5, C-09 |
| P-49 | Ageing and history | departs | C-13 ("non-fresh" crystals) |
| P-50 | Comparison with other labs | complies | C-11, B-02 |

## Effect on verdicts

No verdict changed.
