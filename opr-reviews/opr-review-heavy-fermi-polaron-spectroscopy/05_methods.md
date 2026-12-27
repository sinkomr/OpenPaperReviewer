# Phase 5: Methods deep-dive

## Topic 1: Characterisation of the Fermi sea (E_F, T/T_F, densities)

**What the paper does.** Takes E_F = h×32(4) kHz, T/T_F = 0.19(3) and the densities from the apparatus paper [40] (Sec. II); for Sec. V, varies Li losses during preparation and reports T, T_F and n_Cs/n_Li with propagated uncertainties (App. E, Fig. 11). Tests the homogeneous-density approximation with an FDA calculation averaged over the impurity cloud (App. C, Fig. 9).

**What standard practice requires.** Density from atom number, measured trap frequencies and temperature; temperature from a method valid for the interaction regime; local E_F for the region sampled by impurities (T-QUANTUM-GASES items 3–4). Ref. [40] (C-006) documents trap-frequency measurements, a trap model and Cs thermometry after thermalization.

**Assessment.** Sound. Values recompute correctly (E_F from density, τ_F, μK conversion). Two minor points: T/T_F is 0.19(3) here and 0.20(3) in [40] without comment, and the theory is evaluated only at T=0.2 T_F, without a band for the T/T_F uncertainty.

**Claims affected.** A-02, A-03, A-04, A-05, E-01, E-02.

**What would close it.** State whether the T/T_F=0.19 data are the [40] dataset; add a T/T_F band to the theory curves.

## Topic 2: Interaction calibration and frequency reference

**What the paper does.** Uses the Li|2⟩–Cs|1⟩ resonance near 888.6 G with 1/(k_F a) quoted with uncertainties of ±0.04–0.10; energies are referenced to "the bare Cs transition ħω0" (Fig. 1b). Field calibration and the scattering-length model are in [40] (C-006: B0 = 888.577(10)(10) G, ΔB = −58.1 G, R* = 65.2 a0; Cs transition sensitivity 0.24 kHz/mG). The paper does not say how ω0 was determined for each dataset, how often, or how field drift was controlled during the Sec. V runs.

**What standard practice requires.** Field at the atoms calibrated by spectroscopy, repeated often enough that drift is small compared with the features reported (T-FESHBACH-RESONANCES 1); for impurity spectroscopy, the reference transition measured under the same conditions (ad hoc P-39; final-state shifts corrected as in C-001).

**Assessment.** Gap for Sec. V. At T/T_F=0.19 the agreement with theory across interactions limits any offset of the zero to ≲0.05 E_F (≈1.6 kHz). At the lower densities of Sec. V, E_F drops to ≈7 kHz; a field difference of 20–30 mG between reference and data (5–7 kHz at 0.24 kHz/mG) would appear as a shift of 0.7–1 E_F, the size of the reported discrepancy. Final-state interactions are said to be small (Cs|2⟩ with a ≈ −41 a0, from [40]); its mean-field shift is not quantified.

**Claims affected.** E-05, E-06, D-01 (horizontal calibration).

**What would close it.** A description of the ω0 reference and field-stability checks for each dataset; an interleaved bare-transition measurement in the Sec. V runs.

## Topic 3: Conversion from transferred fraction to spectral function (desaturation)

**What the paper does.** Measures peak transfer vs drive strength, rescales by the FDA-predicted peak amplitude (Ω̃_FDA), fits a two-parameter saturation function per protocol (Eq. 2, App. B), converts α to I with Eq. (3), and passes the theory through the inverse transform (Sec. III–IV). Ejection uses Ω0 from 2π×4.2 to 12.8 kHz depending on interaction.

**What standard practice requires.** Work in linear response, or demonstrate the correction across the line and the conditions used (ad hoc P-37; Ref. [8], C-007).

**Assessment.** Partly sound, partly a gap. Sound: the comparison is made in α-space with identical treatment of theory and data, so a moderately wrong correction does not bias the comparison of line positions; the low-drive slope independently tests the FDA peak amplitude. Gaps: the correction is calibrated only at the peak and assumed to depend on α alone; the ejection collapse is interaction-dependent (Fig. 8, B-04); near resonance α reaches 0.35–0.55 where the correction is 28–83% (B-08); the Sec. V pulses use different parameters and the paper reports the scheme failing there (E-11). The ejection background offset is subtracted without its size being given.

**Claims affected.** B-04, B-05, B-08, B-09, E-05, E-11, D-01 (saturation could move fitted maxima of asymmetric lines).

**What would close it.** Drive scans off-peak and per interaction; per-interaction C0, C1; spectra at reduced drive for the near-resonant ejection points to check peak positions are unchanged.

## Topic 4: Equilibration before ejection

**What the paper does.** Optimises the waiting time by increasing it until spectra stop changing, shown at one interaction (Fig. 2); notes waiting times comparable to the repulsive-polaron lifetime [42].

**What standard practice requires.** Show the prepared state is the claimed thermal state across the conditions used, with loss and heating time scales (T-ANALOG-QUANTUM-SIMULATION items 5–6); for impurity spectroscopy, detailed balance between injection and ejection is the direct test (ad hoc P-38; C-009).

**Assessment.** Gap. Stationarity at one interaction is shown; equilibrium at other interactions and at the ten-times-lower densities of Sec. V is assumed; the waiting time used is not stated; losses during the wait are not quantified. The detailed-balance test is deferred to an unpublished Letter.

**Claims affected.** B-01, B-02, C-03, D-01, D-03, E-05.

**What would close it.** Waiting-time series for representative interactions and the lowest density; the detailed-balance comparison on the data already in Fig. 7.

## Topic 5: Peak extraction and its uncertainties

**What the paper does.** Fits a skewed Gaussian to data and theory and plots the difference (Fig. 5, Fig. 10a); says two other methods give similar results (App. D) but shows only one.

**What standard practice requires.** Fit uncertainties reported and obtained by a stated method; robustness to the model choice shown (T-MODEL-FITTING items 1, 7; C-PROCESSING 3).

**Assessment.** Gap. No uncertainties on fitted peak positions; fit range not stated; robustness asserted. Applying the same fit to theory and data is sound practice and removes much of the line-shape bias.

**Claims affected.** D-01, D-02, D-03, D-04, D-06, E-05, E-06.

**What would close it.** Bootstrap or covariance uncertainties for each peak; Fig. 5 inset for all three methods.

## Topic 6: Theory comparisons

**What the paper does.** Compares with FDA and finite-T Chevy at T=0.2 T_F, with no parameter fitted to the spectra (B-09), and with mass-gap theory at T=0 only (App. D, F). Finite-impurity-size and impurity-momentum effects checked within the models (App. C, G).

**What standard practice requires.** Methods named, inputs measured independently, theory at the experimental conditions (T-ANALOG-QUANTUM-SIMULATION items 3–4).

**Assessment.** Sound for the FDA/Chevy comparisons: two methods with different approximations, parameter-free, at the measured T/T_F, with an E_F band; they agree with each other and with the data. Gap for the mass-gap comparison, which is used to interpret the ejection deviations but is at T=0 while the paper itself argues both polaron and molaron are thermally populated at the experimental temperature (D-08). A finite-T mass-gap theory exists [34] but is not used.

**Claims affected.** C-02, C-03, C-04, C-06, D-02, D-03, D-06, D-07.

**What would close it.** Mass-gap (or another dimer-inclusive) calculation at T = 0.19 T_F.

## Topic 7: Statistics and replication

**What the paper does.** Shows single-shot data (Figs. 4, 6, 7) and means with standard deviations of "several" measurements (Fig. 8); rolling means with Gaussian weighting in Figs. 6 and 12a. The number of shots per spectrum, the Gaussian width and any exclusion rules are not stated. Figs. 3 and 4 show "representative" selections; Figs. 7 and 8 show all data.

**What standard practice requires.** Number of independent realizations, uncertainty on derived quantities, rules for showing representative data (C-STATISTICS items 1–4).

**Assessment.** Partly sound: showing all single shots and all interaction strengths in the appendix lets a reader see the scatter, which looks like what shot-to-shot atom-number noise should give. Gap: derived quantities (peak positions, −E0/E_F in Fig. 12b) have no statistical uncertainty except T/T_F error bars in Fig. 12b.

**Claims affected.** C-02, C-07, D-01, E-05.

**What would close it.** Shot counts per spectrum and uncertainties on every derived peak position.

## Topic 8: Data and code availability

**What the paper does.** No data or code availability statement.

**What standard practice requires.** Data for the main results deposited with an identifier, or a stated reason (C-AVAILABILITY 1–2).

**Assessment.** Gap. The paper is offered as a benchmark for theories; without the spectra in machine-readable form, others cannot use it as one except by digitising figures.

**Claims affected.** F-01.

**What would close it.** Deposit the α(ω) data for Figs. 4, 6, 7 and 12 with the calibration constants.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8; F-01 |
| P-2 | Code or analysis detail | not enough detail to tell | Topics 3, 5 |
| P-3 | Same value everywhere | departs | B-08, E-06, A-04 (0.19 vs 0.20) |
| P-4 | Recomputed numbers | complies | A-01, A-02, B-06, B-07, A-07, E-01, F-05 |
| P-5 | Figures match text | departs | B-04, B-08, E-02, E-06 |
| P-6 | Separate panels are separate data | complies | Figs. 4/7 and 6/12a are stated to share data; no unexplained duplication seen |
| P-7 | Control comparison | complies | non-interacting reference state; weak-interaction spectra recover bare transition (C-01) |
| P-8 | Protection against expectation | not enough detail to tell | Topic 5 (no statement on blinding or pre-fixed analysis) |
| P-9 | Alternatives tested | departs | D-03, D-07, E-05, B-02 |
| P-10 | Independent lines of evidence | complies | injection and ejection, two theories (C-02, C-03) |
| P-11 | Conclusions match results | departs | C-07, D-09 |
| P-12 | Values beyond limits | complies | none found |
| P-13 | Processing steps described | departs | Topic 3 (offset size, rolling-mean width), B-09 |
| P-14 | Unprocessed data shown | complies | α shown alongside I axis in Figs. 4, 6, 7 |
| P-15 | Robustness to processing | departs | D-04; Topic 5 |
| P-16 | Number of realizations | departs | Topic 7 |
| P-17 | Effect sizes with uncertainties | departs | D-01, D-02, C-07 |
| P-18 | Analysis choices disclosed | complies | full data in Figs. 7, 8 |
| P-19 | Scatter fits measurement | complies | Figs. 3, 4, 8 |
| P-20 | Uncertainty stated | departs | peak positions (D-01); Topic 5 |
| P-21 | Uncertainty carried through | departs | T/T_F not propagated (Topic 1); C-07 |
| P-22 | Calibration described | departs | Topic 2 (ω0 reference), Rabi frequency calibration in [40] |
| P-23 | Density from imaging and trap | complies | Topic 1; C-006 |
| P-24 | T/T_F determination | complies | Topic 1; C-006 |
| P-25 | Field at atoms | not enough detail to tell | Topic 2 |
| P-26 | Broad resonance | complies | A-06 |
| P-27 | Field-to-scattering-length conversion | complies | in [40] (C-006); not repeated here |
| P-28 | Fit model justified | departs | Eq. (2) heuristic; skewed Gaussian (Topics 3, 5) |
| P-29 | Residuals and goodness of fit | departs | C-02, C-03 (visual only) |
| P-30 | Fitted uncertainties | departs | C0, C1 have uncertainties; peak positions do not (Topic 5) |
| P-31 | Instrument response | complies | Eq. (1) convolution, B-06, B-07 |
| P-32 | Validation in tractable regimes | complies | weak-interaction spectra; FDA/Chevy agreement (C-01, C-04) |
| P-33 | Numerical methods named and independent | departs | mass-gap at T=0 only (Topic 6) |
| P-34 | Loss and heating vs protocol | departs | B-02; Topic 4 |
| P-35 | Prepared state is the claimed state | departs | B-02; Topic 4 |
| P-36 | Inhomogeneity | complies | A-05 |
| P-37 | Linear response verified | departs | B-04, B-05, B-08; Topic 3 |
| P-38 | Detailed-balance check | departs | C-09, F-03; deferred to Ref. [35] |
| P-39 | Frequency zero and final-state shifts | not enough detail to tell | Topic 2; E-05 |

## Effect on verdicts

No verdict changed.
