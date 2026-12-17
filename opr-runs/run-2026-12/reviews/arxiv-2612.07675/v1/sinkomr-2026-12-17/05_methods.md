# Phase 5: Methods deep-dive

## Topic 1: Sample growth and characterisation

**What the paper does.** Bi-flux growth with 10% extra Sb in the arc-melted precursor; SEM-EDS composition Dy:Pt:Sb = 31.3:35:33.7; Laue pattern along [001] (Sec. II.A, p. 2; Figs. S1(b),(c),(d)).

**What standard practice requires.** For a low-carrier half-Heusler whose transport depends on defects and stoichiometry, composition with an uncertainty, a phase-identification measurement giving the lattice parameter (powder or single-crystal diffraction of crushed crystals) and a check for flux inclusions [C-011 notes the dependence of band inversion on lattice parameter; the standard references of the checklist cover uncertainty].

**Assessment.** Gap. The Laue pattern supports a single-grain cubic crystal along [001]. Missing: an EDS uncertainty, any lattice parameter (the calculations use an optimised one), a check for Bi inclusions, and the crystal count.

**Claims affected.** A-01, A-02, F-01, F-02.

**What would close it.** A powder or single-crystal XRD lattice parameter and phase check, EDS with uncertainty on several crystals.

## Topic 2: Magnetometry and heat capacity

**What the paper does.** MPMS XL, 1.8-300 K, to 7 T; PPMS relaxation heat capacity to 0.5 K with a He³ insert; Curie-Weiss analysis; dM/dB; field-dependent C(T) at 0-5 T (Sec. II.A, Sec. III.A, Fig. 1).

**What standard practice requires.** The Curie-Weiss fit and its plotted line from one fit with uncertainties; a lattice or non-magnetic-analogue subtraction before a Schottky analysis; field points that bracket the critical field.

**Assessment.** Sound for the identification of T_N (the transition is seen in both probes and both agree to ≈ 0.3 K) and the metamagnetic anomaly; gap for the Curie-Weiss moment (A-04: the plotted line gives 9.7 µB, the text 10.41 µB), the Schottky attribution (A-08) and the critical field (no 4 T point, A-09).

**Claims affected.** A-03, A-04, A-05, A-06, A-07, A-08, A-09.

**What would close it.** The fit parameters with uncertainties, C(T) of a non-magnetic analogue, M(B) and dM/dB to 9 T, C(T) at 3.5-4.5 T.

## Topic 3: Resistivity, magnetoresistance and Hall measurement

**What the paper does.** Four-probe AC measurements with silver-epoxy contacts in a PPMS, to 9 T, 2-300 K; MR symmetrised and Hall antisymmetrised; B ⊥ I and B ∥ I (Sec. II.A, Fig. 2).

**What standard practice requires.** Sample dimensions and contact geometry with an uncertainty for absolute ρ; raw data before (anti)symmetrisation where the response is hysteretic or the contacts are misaligned; more than one crystal for a new feature.

**Assessment.** Sound for the qualitative curves: TMR at 2 K and ρ(θ = 0) of Fig. S4(a) agree to within ≈ 7%, the Hall conductivity computed from ρxy and ρxx read from Fig. 2 (≈ 12 kS m⁻¹ at 9 T) agrees with the plotted σxy (≈ 10 kS m⁻¹) within the ≈ 20% reading uncertainty, and σdc from transport matches that from Fig. 2(a) at 300 K and at the 35 K minimum (Fig. 5(a)). Gap: no geometry or contact description, no crystal count, no raw curves, and a symmetrisation that assumes no hysteresis (the 0.8 T metamagnetic transition could produce some).

**Claims affected.** B-01 to B-07, C-01, C-06, E-01.

**What would close it.** Dimensions and contact geometry, a second crystal, and raw up and down sweeps.

## Topic 4: Multiband Hall analysis

**What the paper does.** σxy = ρxy/(ρxx² + ρxy²) fitted with Eq. (S2) using two or three bands at 2-50 K (S3, Fig. S3).

**What standard practice requires.** A multiband analysis of a magnetic metal should be consistent with ρxx(0) and the MR, include the anomalous Hall term where the magnetisation is nonlinear (C-001, C-002 report such a term in DyPtBi, persisting above T_N), and give parameter uncertainties and goodness of fit; the Na₃Bi study (C-005) uses Hall and ρxx together to fix the mobilities.

**Assessment.** Gap, and the principal gap of the paper. The 2 K parameters imply ρ(0) = 0.65 mΩ cm (measured 4.4) and +520% MR (measured −2.5%); n_e changes by 12× between 2 and 4 K; the four-temperature parameter table is non-monotonic; no anomalous term; no uncertainties. The sign convention of electrons in Eq. (S2) is not shown.

**Claims affected.** C-02, C-03, C-04, C-05, D-07, G-01.

**What would close it.** A joint σxx/σxy fit or mobility spectrum with uncertainties, with and without an R_s M term, at 2, 3, 4, 6, 8 K.

## Topic 5: Angular magnetoresistance

**What the paper does.** Rotator measurements at 2 and 4 K, 2-9 T; Eq. (2) fits with C₀, C₂, C₄ and phases; B-θ maps (Sec. III.C, Fig. 3, Figs. S4, S5).

**What standard practice requires.** The geometry stated once and consistently; alignment accuracy; harmonics sufficient for the data with uncertainties; a measurement above T_N and above the critical field to separate magnetic from band effects.

**Assessment.** Gap. The geometry is stated three ways (Fig. 3 caption, text, supplement list); for I ∥ [010] and B ⊥ I the stated T_d symmetry forbids a two-fold term, which the data show strongly (D-01); the 2 K fits miss structure comparable to C₄ at ≥ 5 T (D-02); the C₂ sign-change statement is contradicted by Fig. S4(c) (D-04); only 2 K and 4 K were measured, and only 4 K is above T_N. A strength: Fig. S4 shows the raw ρ(θ) with the fits, so the claims can be checked; the data at θ = 0 agree with the TMR.

**Claims affected.** D-01, D-02, D-03, D-04, D-05, D-06, D-07.

**What would close it.** Alignment accuracy, a second crystal, AMR at 10-30 K, C₂, C₄ with uncertainties, residuals.

## Topic 6: Infrared reflectivity, Kramers-Kronig and Drude-Lorentz analysis

**What the paper does.** 130-18000 cm⁻¹ reflectivity with a gold reference on a polished surface; Kramers-Kronig (Tanner routines) and RefFIT; one Drude term, two phonons, four Lorentz oscillators; ω_p^scr from the loss-function peak (Sec. II.A, III.D, Figs. 4, 5).

**What standard practice requires.** A lowest frequency well below the plasma edge and the scattering rate; stated Kramers-Kronig extrapolations; a parameter table with uncertainties; the screened plasma frequency taken with damping considered; for a linear-in-frequency test, the Drude part modelled and an added linear term fitted (C-003 measured to 20 cm⁻¹ with a Lorentzian zero-frequency extrapolation).

**Assessment.** Mixed. Sound: the reflectivity spectra and the reconstructed σ1 are mutually consistent with Eq. (3) (my recomputation of σdc from ω_p, γ gives 135 S cm⁻¹ against 133 plotted), and the temperature-dependent edge is clear. Gap: the plasma edge (230-280 cm⁻¹) and γ (≈ 260 cm⁻¹) lie close to the 130 cm⁻¹ lower limit and the phonons; extrapolations and the parameter table are missing; the loss-function maximum is lower than ω_p^scr by about 5-11% (E-02); a polished surface of a non-cleavable cubic crystal may have damage affecting the low-frequency level (not examined). The 2.4 eV "gap" label of Fig. S6 lies above the measured range (E-10).

**Claims affected.** E-01, E-02, E-03, E-04, E-05, E-07, E-08, E-10.

**What would close it.** Reflectivity to below 50 cm⁻¹, stated extrapolations and a parameter table; a fit with an added linear term; the damping-corrected ω_p^scr.

## Topic 7: Band-structure calculations

**What the paper does.** VASP, GGA and MBJGGA, +U (8 eV) on Dy 4f for magnetic runs, SOC, 600 eV cutoff, 16×16×16 k mesh, geometry-optimised lattice parameter; NM, FM and −1% lattice cases (Sec. II.B, IV, Figs. 6-8, S7).

**What standard practice requires.** The experimental lattice parameter for a quantity as sensitive as the gap (C-011 relates inversion strength to lattice parameter; C-012 shows MBJ and LDA band order differ); convergence tests; the Dy 4f treatment stated for each run; a calculation of the magnetic state that is measured; a calculated σ1 or Fermi surface before comparing with σ1 or transport.

**Assessment.** Gap for the use made of it. The calculations are done carefully as far as stated and the paper reports honestly that the result depends on functional and lattice parameter; but only NM and FM are computed (no AFM, no partial polarisation), the lattice parameter value is not stated, the NM 4f treatment is not stated, no σ1 or Fermi surface or transport is computed, and the conclusions drawn from them (narrow-gap semiconductor, explanation of the AMR) go further (F-02, F-04, F-05).

**Claims affected.** F-01 to F-06, E-05, G-04.

**What would close it.** Calculations at the experimental lattice parameter with the 4f treatment stated, an AFM supercell, a calculated σ1, and Boltzmann transport for the AMR.

## Topic 8: Consistency between techniques and statistics

**What the paper does.** Compares optical σdc with transport (Fig. 5(a)), Hall densities with optical weight (Sec. III.D), the 4 T scale across TMR, LMR, AMR and heat capacity.

**What standard practice requires.** Independent measurements that agree within stated uncertainties; the number of independent samples stated.

**Assessment.** Partly sound: σdc(opt) and σdc(transport) agree in magnitude within 8-26% and the order of magnitude of n is consistent between Hall and optical analysis; the dc agreement is weaker in temperature dependence; the mobilities from Hall (700-4600) and optics (≈ 250 cm² V⁻¹ s⁻¹) differ by 3-18×; the 4 T scale is common to TMR and C₄ but not LMR and C₂ (B-03, D-04, D-05). No uncertainties on any derived quantity and no statement of the number of crystals used (one cannot tell whether the optical, transport and magnetic data are from one crystal).

**Claims affected.** E-01, E-09, D-05, G-01.

**What would close it.** A second crystal across the measurement set, uncertainty budgets, and a table of the crystal used for each figure.

## Topic 9: Availability of data, code and supplementary material

**What the paper does.** No data or code statement; the Supplementary Information is included in the PDF and the main text refers to its sections correctly, apart from the labelling issues listed in Phase 0.

**What standard practice requires.** A repository or a stated reason (C-AVAILABILITY).

**Assessment.** Gap for data and fit code; sound for the supplementary material (the supplement shows raw ρ(θ), σxy fits and σ1 to higher energy, which is what allowed the checks in this review). Note that the supplement contains the quantities that contradict or limit the main-text statements (Fig. S4(c), Fig. S6, Fig. S3).

**Claims affected.** None directly.

**What would close it.** Deposition of the raw M, C, ρ, ρxy, ρ(θ), R(ω) data and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9 |
| P-2 | Analyses repeatable | departs | Topics 4, 5, 6, 7 |
| P-3 | Uncertainty on headline quantities | departs | A-04, C-03, D-04, Topic 8 |
| P-4 | Uncertainty carried into derived quantities | departs | E-01, Topic 6 |
| P-5 | Calibration and geometry described | departs | Topic 3, Topic 6 |
| P-6 | A comparison where the effect is absent | departs | D-07 (AMR above T_N only at 4 K; no AMR above 4 K) |
| P-7 | Alternatives tested, not only argued | departs | C-02, D-07, E-05 |
| P-8 | Every processing step described | departs | Topic 3, Topic 6 (KK extrapolations unstated) |
| P-9 | Unprocessed data shown | departs | Topic 3 (raw ρxx, ρxy and R(ω) not shown; ρ(θ) is shown raw) |
| P-10 | Features robust to processing choices | not enough detail to tell | D-03, C-05 |
| P-11 | Conclusions traceable to results | departs | G-01, D-07 |
| P-12 | More than one independent line of evidence | departs | D-07, G-01 (the 4 T scale rests on one set of transport data) |
| P-13 | Values beyond established limits | departs | A-04 (µeff reading vs free ion), E-03 |
| P-14 | Tier-2 claims have the evidence the field expects | departs | C-02, D-07 |
| P-15 | One value per quantity | departs | A-08, A-09, B-01, B-03, D-04, E-10 |
| P-16 | Derived numbers recomputable | departs | A-04, C-03, E-01 (checks made: Eq. 3 complies) |
| P-17 | Figures show what the text says | departs | D-01, D-04, E-10, Fig. S5 |
| P-18 | Separate measurements, separate data | departs | D-05 (TMR and AMR at θ = 0 are the same data) |
| P-19 | Number of independent samples stated | not enough detail to tell | Topic 8 |
| P-20 | Effect sizes with uncertainties | departs | D-03, D-04 |
| P-21 | Analysis choices disclosed | departs | C-03, C-04 (choice of 2 vs 3 bands) |
| P-22 | Scatter fits the measurement | complies for Figs. 2 and 4 (smooth, low noise); departs for the 4-point HLN fits | B-05, C-04, D-02 |
| P-23 | Hall parameters reproduce ρxx(0) and MR | departs | C-03 |
| P-24 | Anomalous Hall term excluded | departs | C-02 |
| P-25 | Fit parameters, goodness of fit, uncertainties | departs | C-03, C-04 |
| P-26 | HLN formula appropriate, sign right | departs | B-05 |
| P-27 | Rotator alignment and geometry labels | departs | D-01 |
| P-28 | Harmonic fits adequate, uncertainties | departs | D-02, D-03 |
| P-29 | 4 T compared with AFM suppression, T > T_N, CEF anisotropy | departs | D-05, D-07 (AFM suppression compared; CEF not) |
| P-30 | Lowest frequency vs edge and γ; extrapolation stated | departs | E-01, Topic 6 |
| P-31 | Drude-Lorentz table, uncertainties, ω_p^scr with damping | departs | E-01, E-02 |
| P-32 | Null σ1 test accounts for Drude, window, E_F | departs | E-04, E-05 |
| P-33 | ω_p² ∝ T² applied within validity | departs | E-06, E-08 |
| P-34 | Calculations at experimental lattice parameter and sensitivity | departs (sensitivity shown honestly; experimental lattice parameter not used) | F-01, F-02, G-04 |
| P-35 | Calculations model the measured state; 4f stated | departs | F-04, F-01 |
| P-36 | Calculated quantity compared quantitatively with measured | departs | F-04, F-05, E-10 |

## Effect on verdicts

No verdict changed.
