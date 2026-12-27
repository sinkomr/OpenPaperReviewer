# Phase 5: Methods deep-dive

## Topic 1: Tunnelling spectroscopy and the magnetic-field test

**What the paper does.** Point spectra on defects at 4.3 K (Fig. 1, lock-in 0.5 mV rms) in 0, 2 T in-plane and 9 T out-of-plane; at 400 mK with a stated resolution of 0.36 meV from a Pb gap (S5) and fields to ±9 T (S6) (p. 5). Fluctuations of peak energy with field "within the spectral energy resolution" and "not linear".

**What standard practice requires.** Energy resolution set by temperature and modulation stated and smaller than the effect sought; peak energies extracted by a stated procedure with uncertainties (T-STM-STS 5, 7). For a magnetic/nonmagnetic test, the expected field response of each scenario compared quantitatively with the data: a linear shift of a spin-polarised level, g ≈ 2, as resolved for Fe vacancies in KFe2Se2 [C-007]; a splitting of a spin-degenerate level of a nonmagnetic impurity in a sign-changing superconductor [C-003].

**Assessment.** Gap. The 4.3 K data cannot resolve the ~0.5 meV shift expected at 9 T (Group B numbers). The 400 mK data are not in the material supplied, the modulation used is not stated, and no fitted peak energies are shown. The paper treats the absence of a linear shift as proof of nonmagnetism but does not discuss that its own resolution should have revealed the splitting expected for a nonmagnetic bound state. Sound: calibration of resolution against Pb is the right approach, and in-plane plus out-of-plane fields were both applied.

**Claims affected.** B-02, B-03, B-04, B-05, B-06, C-11, F-02, F-04, F-05.

**What would close it.** Fitted peak positions and widths versus field at 400 mK for several defects, with modulation stated, overlaid with both expectations.

## Topic 2: Conductance maps and setpoint

**What the paper does.** Maps in Figs. 2 and 5 at setpoint 12 mV / 500 pA, Vrms 0.5 mV; QPI maps in Fig. 4 at 16 mV / 0.1 nA, Vrms 1 mV. Acquisition mode not stated. One tip type (PtIr); tip conditioning and repetition with other tips not described.

**What standard practice requires.** Setpoint outside the energy range of the states studied, or constant-height/ratio maps, and an explicit acquisition mode, because the tip-height normalisation imprints spatial variation of the integrated LDOS on all energies [C-010] (T-STM-STS 4); repetition with different tips (T-STM-STS 2).

**Assessment.** Gap. With stabilisation at 12 mV, the normalisation integrates over the +4.4 meV bound state and the inner coherence peak region, so the spatial pattern of the electron-like state can be imprinted on the -4.4 meV map and on its Fourier phase. The point spectra of Fig. 2e-f show the asymmetry independently of mapping, which is sound; the effect on the DBS-QPI phase is not addressed.

**Claims affected.** C-02 (detail only), E-05, E-06, E-07.

**What would close it.** Repeat the Fig. 5 analysis on maps with setpoint above the outer coherence peak (e.g. 30-50 mV) or on ratio maps.

## Topic 3: Phase-referenced Fourier analysis

**What the paper does.** Eqs. (1)-(3); defect "located at the center" (Fig. 5); annulus integration, three windows compared (S15); FFTs in Fig. 4 four-fold symmetrized and background subtracted.

**What standard practice requires.** Precise placement of the defect at the FT origin with stated precision (an error of about 1% of a unit cell matters [C-009]); field of view, pixel size and drift/lattice correction; identification of which pocket pairs the integrated q-region contains; comparison with simulations for the competing gap and impurity scenarios [C-005] (AH-3; T-STM-STS 8; T-IMAGE-ANALYSIS 4, 5).

**Assessment.** Gap. None of the centring, field-of-view, pixel or drift details is given; the window's units are given three inconsistent ways (E-10); the window is not tied to specific pockets ("inter- or intra-pocket"); no simulation is shown. The integration over a window with the same radial span as the bound state's own form-factor sign change (E-07) is not separated from a gap-sign effect. Sound: the equations are correct (E-11) and the energy dependence in Fig. 5i is clean, with extrema at the bound-state energies.

**Claims affected.** E-03, E-05, E-06, E-07, E-08, E-10.

**What would close it.** Methods detail on centring and processing; simulated g_pr for FeSe/STO; release of the raw maps.

## Topic 4: Samples and defect identification

**What the paper does.** MBE growth on Nb:STO at 400 °C under Se-rich conditions, Se capping, 15 min air exposure, anneals at 200 °C and 460-480 °C (Methods); defect types classified by topography (Fig. 1, S3); type A assigned to Fe vacancy by DFT vs 77 K images (S4).

**What standard practice requires.** Growth conditions and coverage determination (T-THIN-FILM-GROWTH 1, 2), air-exposure effects separated (T-SAMPLE-ENVIRONMENT 5), DFT settings and computed alternatives for a defect assignment (T-FIRST-PRINCIPLES-EVIDENCE 1, 3, 7).

**Assessment.** Partly sound, partly gap. Growth and anneal conditions are given in useful detail. The number of films and growth runs is not stated; air exposure is short and followed by anneals, which is reasonable. The Fe-vacancy assignment conflicts with ref. 21 [C-003] and its DFT basis is not in the material supplied.

**Claims affected.** A-04, A-05, A-06.

**What would close it.** S4 with competing structures computed; number of films measured.

## Topic 5: Statistics and replication

**What the paper does.** 70 defects in Fig. 3f; ~11 in Fig. 3g without a statistic; the DBS-QPI analysis on one defect in the main text and two in S16-S17; no uncertainties on bound-state energies or on Fig. 5i.

**What standard practice requires.** Number of independent units for each result, all data or the selection rule shown, effect sizes with uncertainties (C-STATISTICS 1-3; T-REPRODUCIBILITY 1-2).

**Assessment.** Gap for the headline analysis: the DBS-QPI result rests on one defect in what was supplied; the selection of the defect and of the Fig. 3g subset is not described. Sound: the bound-state histogram over 70 defects shows the variation openly.

**Claims affected.** D-04, E-06, E-07, E-09.

**What would close it.** DBS-QPI on all well-isolated defects in a field of view, with the distribution of integrated signals.

## Topic 6: Availability of data and supplementary material

**What the paper does.** Data "within the paper, its Supplementary Information files, and from the corresponding author upon reasonable request"; no code.

**What standard practice requires.** Data in a repository with an identifier; analysis code or a description sufficient for reimplementation (C-AVAILABILITY 1-2).

**Assessment.** Gap. Nineteen supplementary figures carry much of the evidence (400 mK field data, normal-state control, robustness, replication) and are not in the arXiv posting; this review could not obtain them.

**Claims affected.** A-02, A-04, A-06, B-04, B-05, C-05, C-07, C-09, E-08, E-09, F-01.

**What would close it.** Post the Supplementary Information with the arXiv version, and deposit the raw maps and analysis scripts.

## Topic 7: Internal consistency

**What the paper does.** See C-03, C-04, E-10, A-03.

**What standard practice requires.** One value and one description per quantity (C-CONSISTENCY 1).

**Assessment.** Gap, minor: symmetry of the ±4.4 meV states is reversed in two sentences; the integration window appears in three inconsistent forms; Tc attributed to ref. 28 differs from what ref. 28 reports. Sound: bound-state energies and the doping numbers are consistent between text and figures (D-01 to D-03).

**Claims affected.** A-03, C-03, C-04, E-10.

**What would close it.** Corrections in text.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available with identifier | departs | Topic 6 |
| P-2 | Analysis reproducible | departs | Topic 3; E-10 |
| P-3 | Same value everywhere | departs | C-03, C-04, E-10; Topic 7 |
| P-4 | Derived numbers recomputable | complies | D-01 (20 meV); Group B numbers |
| P-5 | Figures show what text says | departs | C-03, C-04; C-06 |
| P-6 | Separate measurements differ | not enough detail to tell | Figs. 2 and 5 may be the same dataset (same setpoint); not claimed separate |
| P-7 | Control where effect absent | not enough detail to tell | C-09 (S9 missing) |
| P-8 | Protection against expectation | not enough detail to tell | Topic 5 (defect selection not described) |
| P-9 | Alternatives tested | departs | B-06, C-08, E-07 |
| P-10 | Tier-3 evidence strength | departs | C-11, E-07, F-02, F-04 |
| P-11 | Independent lines of evidence | departs | Two lines offered, both Unsupported (C-11, E-07) |
| P-12 | Conclusions match results | departs | F-04 (abstract stronger than conclusion) |
| P-13 | Values beyond limits | complies | A-02, A-03 |
| P-14 | Processing steps described | departs | Topic 3 |
| P-15 | Unprocessed data shown | departs | E-01 (only symmetrized FFTs); Fig. 5a-d real-space maps shown |
| P-16 | Robust to processing choices | not enough detail to tell | E-08 |
| P-17 | Number of independent units | departs | Topic 5 |
| P-18 | Effect sizes with uncertainties | departs | D-04, E-06 |
| P-19 | Analysis choices disclosed | departs | D-04 |
| P-20 | Scatter fits measurement | not enough detail to tell | D-04 |
| P-21 | Uncertainties stated | departs | A-02, B-01 |
| P-22 | Uncertainties propagated | departs | E-06 |
| P-23 | Calibration described | not enough detail to tell | B-04 (S5 missing) |
| P-24 | dI/dV read as LDOS | complies | C-01 |
| P-25 | Tip condition, multiple tips | departs | Topic 2 |
| P-26 | Surface identified | complies | A-01, A-05 |
| P-27 | Setpoint effects | departs | Topic 2 |
| P-28 | Energy resolution adequate | departs | Topic 1; B-03 |
| P-29 | Band bending | not applicable | metallic sample |
| P-30 | Energy extraction procedure | departs | B-01, D-03 (no procedure or uncertainty) |
| P-31 | Calibration, drift, processing | departs | Topic 3 |
| P-32 | Growth conditions | complies | Topic 4 |
| P-33 | Monolayer thickness determined | not enough detail to tell | Topic 4 |
| P-34 | Composition measured | not enough detail to tell | Topic 4 |
| P-35 | Signal from film | not applicable | STM probes top layer |
| P-36 | DFT settings | not enough detail to tell | A-06 (S4 missing) |
| P-37 | DFT alternatives | not enough detail to tell | A-06 |
| P-38 | Yield, typical vs best | departs | E-09; Topic 5 |
| P-39 | Independent preparations | not enough detail to tell | Topic 4 |
| P-40 | Variation related to properties | complies | D-01 to D-05 |
| P-41 | Handling details | complies | Topic 4 |
| P-42 | Comparison with other labs | departs | ref_21 (paper's summary of ref. 21 stronger than source); C-11 |
| P-43 | Drift and scan distortions | not enough detail to tell | Topic 3 |
| P-44 | Processing creating features | departs | E-01 (symmetrization) |
| P-45 | Choice of fields and defects | not enough detail to tell | E-09 |
| P-46 | Field at sample | not enough detail to tell | B-02 |
| AH-1 | Field test discriminates scenarios | departs | B-06, F-05; Topic 1 |
| AH-2 | e-h asymmetry discriminates sign | departs | C-08 |
| AH-3 | DBS-QPI centring, q-assignment, simulation | departs | E-03, E-07; Topic 3 |
| AH-4 | Incipient-band alternative considered | departs | C-11, F-02 |

## Effect on verdicts

No verdict changed.
