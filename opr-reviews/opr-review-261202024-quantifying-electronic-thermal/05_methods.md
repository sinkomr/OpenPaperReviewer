# Phase 5: Methods deep-dive

## Topic 1: Pump-probe measurement and excitation density

**What the paper does.** Pump: 520 nm, 100 fs, 767 µm FWHM at 7°. Probe: 63 µm FWHM at 15° (Sec. II D). The spectrometer is described in [18]; it uses on-on-off-off modulation and a 90 kHz line camera. Fluence is quoted as 12.5-50 µJ/cm². The spot areas are computed as FWHM ellipses, which I recomputed and which agree (C-02). Average initial densities are given (3.3e18 and 8.6e17 cm⁻³, p. 9) and agree with my recomputation using absorbed fractions of ~0.56-0.59 (E-02).

**What standard practice requires.** Fluence definition (pulse energy over which area), repetition rate, absorbed fraction, IRF and chirp correction, time zero, repeat scans, and stability checks (T-ULTRAFAST-SPECTROSCOPY items 1-3; checklist P-26-P-28).

**Assessment.** Gap. The repetition rate, the fluence definition (average over the FWHM ellipse or peak), and the chirp/IRF treatment are not stated. Nor is any check of sample stability or cumulative heating. The fluence definition sets the absolute density, and through it B, C and dEg/dT. The repetition rate matters for steady-state heating with a 1 ns-scale lattice response and a fused-silica substrate.

**Claims affected.** E-02, D-06, C-04, D-02.

**What would close it.** State the repetition rate, the pulse energy and the fluence formula, the chirp correction and IRF, and show repeat scans and a before/after linear spectrum.

## Topic 2: Steady-state optical constants

**What the paper does.** VASE at 50° and 60°, a CL model (Table I), and a WVASE32 least-squares fit (Fig. S1). Cross-checked against near-normal R/T with TMM (Fig. 2a).

**What standard practice requires.** Layer model (roughness, interface), figure of merit, parameter uncertainties and correlations (T-OPTICAL-SPECTROSCOPY 5; P-24). Absolute reflectance reference (P-23).

**Assessment.** Sound, with a reporting gap. The R/T cross-check (Fig. 2a) is a meaningful independent validation, and it holds (A-02). Missing: parameter uncertainties, whether Eu and ε1(∞) were fixed, the layer model, whether the thickness came from the same fit, and whether the 355 nm film has its own fit. The silver-mirror reference is stated without saying whether the mirror's own reflectance was corrected for.

**Claims affected.** A-03, A-04 (minor).

**What would close it.** Report the layer model, MSE, parameter uncertainties and correlations, and the fit for each film.

## Topic 3: Model fitting, parameter identifiability and uncertainties

**What the paper does.** A single forward model (TMM + eTTM + three spectral terms). Most parameters are fixed from the literature or estimated (SM II). B and C are chosen by hand from "the range of values that still reproduce the measured kinetics of both films" (p. 6). dEg/dT is tuned to the late-time spectra (p. 8). In SM Figs. S4/S7, the N-scaling (±10%) and dEg/dT (±1e-4) float per delay. A global fit is said to be beyond scope (SM III B). No objective function, residuals, covariance or model comparison is given.

**What standard practice requires.** Stated objective and weights; residuals; parameter correlations; uncertainties from the fit, including calibration; comparison of nested models when a component is claimed (T-MODEL-FITTING 1-7; checklist P-31 to P-37).

**Assessment.** Gap, and the most consequential one. The observable, the decay and spectral redistribution of ΔR/R and ΔT/T, is affected at once by B, C, the absorbed-density scale, CS(t), D(t), CBF and dEg/dT. Without a global fit across a density series, and without correlations, the individual values of B, C and dEg/dT are not separately identified. Their ± values are a range set by eye (B, C) or a preset bound (dEg/dT). The fixed-parameter fits (Figs. S2, S3, S5, S6) are a real strength: one parameter set describes two thicknesses from 1 ps to 1 ns without per-delay adjustment (D-08).

**Claims affected.** E-01, E-02, E-03, E-04, E-07, E-08, D-06, D-09, F-01.

**What would close it.** A global fit of fluence series on both films, with residual maps, a B-C confidence region, and fits with B = 0, C = 0, constant CS and constant D.

## Topic 4: Physical consistency of the eTTM and spectral terms

**What the paper does.** Ce = 4e4 J m⁻³ K⁻¹ is set from τep·Gep. Gep is taken from polycrystalline Si [47]. Mobility µ = µd + a(Te − Tl) with a = 0.5 cm² V⁻¹ s⁻¹ K⁻¹. CS = −0.4(1 − ΔTp_norm). The band-filling term uses EF = 2.8 eV at 295 K and a Tp-based decay (SM II-III).

**What standard practice requires.** Model components justified on physical grounds or by independent evidence, and the number of adjustable forms matched to what the data resolve (T-MODEL-FITTING 1, 6).

**Assessment.** Gap. (i) With this Ce, ΔTe peaks at ~12 K, whereas a carrier gas with 0.666 eV excess energy would be at ~5000 K. Ce is ~280 times 3/2 N kB, so Te is not a carrier temperature, and the "hot carriers for 100 ps" reading is model-internal (C-05). (ii) The linear µ(Te) with its slope a makes D(t) an input (C-06). (iii) The CS form makes CS ≈ 0 at the Tp maximum (~2-10 ps) and −0.4 only after ~100 ps. That contradicts the main-text description (D-03), and it gives CS ≈ −0.3 at 0.1 ps, against the stated Drude-like early regime (D-02). (iv) With EF = 2.8 eV the Fermi factor is ≈ 1, so band filling is a scaled ε2 bleach (D-05). Each choice is reasonable as a phenomenological device. The paper presents several of them as physical findings ("we observe", "electronic temperature remains elevated").

**Claims affected.** C-05, C-06, D-02, D-03, D-04, D-05, F-03, F-05, F-06.

**What would close it.** Describe Te, D(t) and CS(t) as imposed model forms, or test them against data (e.g. fits with alternative forms), and plot the CS(t) actually used.

## Topic 5: Samples and replication

**What the paper does.** Two PECVD films, 233 and 355 nm, on fused silica, from one recipe (Sec. II A). One fluence per film is shown.

**What standard practice requires.** How many samples were made and measured; whether the films come from independent depositions; growth conditions sufficient to repeat (T-REPRODUCIBILITY 1-3; T-THIN-FILM-GROWTH 1-2; checklist P-39 to P-44).

**Assessment.** Gap. Substrate temperature, chamber pressure, hydrogen content, defect density and the thickness measurement are not given. Whether the films were grown in one run is not stated. Using two thicknesses is a useful variation for testing the photonic part of the model (F-01). It does not test transferability across growth conditions (F-07).

**Claims affected.** F-01, F-07, A-01.

**What would close it.** Full deposition parameters, the thickness method, the number of films measured, and repeat measurements on a second film of each thickness.

## Topic 6: Consistency between main text and Supplemental Material

**What the paper does.** The main text gives the analysis narrative; the SM gives the parameters actually used.

**What standard practice requires.** One value per quantity, and one description per procedure (C-CONSISTENCY 1; P-14).

**Assessment.** Gap. Three discrepancies: (a) the fluence series (main text) versus two data sets and no global fit (SM III B; E-01); (b) CS constant after ~5 ps (main text) versus the Tp-tied form (SM III A; D-03); (c) band filling decaying "as the carriers thermalize" (main text) versus a Tp-based decay function (SM III A; D-05). The SM is otherwise detailed and makes these checks possible, which is to its credit.

**Claims affected.** E-01, D-03, D-05.

**What would close it.** Bring the main-text descriptions into line with the SM.

## Topic 7: Data and code availability

**What the paper does.** Data "available from the corresponding author upon reasonable request". No code statement. The model equations and parameters are given in the main text and SM.

**What standard practice requires.** Data in a repository with an identifier; code or a description precise enough to reimplement (C-AVAILABILITY 1-2; checklist P-1, P-2).

**Assessment.** Gap for data and code. Partly mitigated: the SM lists enough parameters that the forward model could be largely reimplemented. The KK implementation, the mesh, the time integration and the per-delay fitting are not specified.

**Claims affected.** none directly.

**What would close it.** Deposit the transient data sets and the model code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Code or reimplementable analysis | departs | Topic 7 |
| P-3 | Uncertainties stated | departs | A-03, D-03, D-06, E-02; Topic 3 |
| P-4 | Uncertainties propagated | departs | D-06, E-02; Topic 3 |
| P-5 | Fluence and reference calibration | not enough detail to tell | Topic 1, Topic 2 |
| P-6 | Null comparison for model terms | departs | C-06, E-04, E-07, F-03 |
| P-7 | Alternatives tested | departs | D-04, E-04, F-03, F-06 |
| P-8 | Processing steps described | complies | B-03; App. A |
| P-9 | Unprocessed data shown | complies | Figs. 3, S2, S5 (ΔR/R, ΔT/T maps) |
| P-10 | Robustness to model choices | departs | D-05; Topic 3 |
| P-11 | Evidence in proportion to claims | departs | E-08, F-06, F-08 |
| P-12 | Independent lines of evidence | departs | F-01, F-02, C-06 |
| P-13 | Values beyond limits addressed | departs | C-05 (Te), E-08 (C vs Scholz) |
| P-14 | Same value everywhere | departs | E-01, D-03, D-05; Topic 6 |
| P-15 | Derived numbers recompute | complies | C-02, C-03, E-02, E-03, E-06, F-04 |
| P-16 | Figures show what text says | departs | F-03, F-05 |
| P-17 | Separate panels show different data | complies | Figs. S3/S4, S6/S7 differ in model curves only, as captioned; data panels show independent noise between films |
| P-18 | Number of independent samples | departs | Topic 5 |
| P-19 | Analysis choices disclosed | departs | E-01, D-09 |
| P-20 | Scatter consistent; calculated curves marked | complies | Figs. 5(e,f), S3, S6 (model in black, data as symbols) |
| P-21 | Interference handled with optical model | complies | A-02, A-05, B-04 |
| P-22 | Band-gap extraction and tails | complies | A-03 (CL model with Urbach tail); A-04 note |
| P-23 | Absolute reflectance | not enough detail to tell | Topic 2 |
| P-24 | Ellipsometry model and fit reported | departs | Topic 2 |
| P-25 | Localization from conductivity model; alternatives | departs | A-04, D-04 |
| P-26 | Excitation density and density dependence | departs | E-01; Topic 1 |
| P-27 | Heating, damage, stability | not enough detail to tell | Topic 1 |
| P-28 | IRF, time zero, chirp | not enough detail to tell | C-04, D-02; Topic 1 |
| P-29 | Decay set by recombination vs transport | departs | E-01, E-02 (D(t) imposed) |
| P-30 | Assignment of features; kinetic model tested | departs | B-04 (complies), C-06, E-04 (departs) |
| P-31 | Model form justified, free parameters vs data | departs | C-01, D-01; Topic 4 |
| P-32 | Parameter correlations | departs | D-03, D-06, E-02, F-01 |
| P-33 | Objective function and weights | departs | D-09 |
| P-34 | Residuals and goodness of fit | departs | D-09 |
| P-35 | Model comparison test | departs | E-04, E-07 |
| P-36 | Fixed parameters and bounds stated | complies | C-01 (SM lists them); sensitivity not shown, Topic 3 |
| P-37 | How fitted uncertainties obtained | departs | D-06, E-02 |
| P-38 | IRF convolution at short times | not enough detail to tell | C-04 |
| P-39 | Samples made and measured | departs | F-07; Topic 5 |
| P-40 | Independent preparations | not enough detail to tell | Topic 5 |
| P-41 | Variation related to sample properties | departs | F-07 |
| P-42 | Comparison with other laboratories | departs | E-05, E-06, E-08 |
| P-43 | Growth conditions | departs | Topic 5 |
| P-44 | Thickness determination | not enough detail to tell | A-01; Topic 5 |
| P-45 | Signal from film, not substrate | complies | Fused silica is transparent at 520 nm; TMM includes the substrate (A-02) |

## Effect on verdicts

No verdict changed.
