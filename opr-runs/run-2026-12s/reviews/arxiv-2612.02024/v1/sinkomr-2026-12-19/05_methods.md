# Phase 5: Methods deep-dive

## Topic 1: Broadband pump-probe measurement and ΔAbs

**What the paper does.** Pump 520 nm, 100 fs, 767 μm FWHM at 7° (area 4.7×10⁻³ cm²), supercontinuum probe 500–1000 nm, 63 μm FWHM at 15° (3.2×10⁻⁵ cm²), "on-on-off-off" burst modulation with a 90 kHz CMOS line sensor; ΔR/R and ΔT/T recorded, converted to ΔR, ΔT with the measured R and T, and to ΔAbs = −log(1 + ΔR + ΔT) (p.4, App. A p.10).

**What standard practice requires.** Stated fluence definition and calibration, time-zero and chirp handling, repeat measurements, and raw data (P-5, P-9, P-10). Earlier a-Si:H pump-probe work varied pump power over orders of magnitude to identify the recombination order [C-001].

**Assessment.** Sound for the instrument and geometry: the spot areas recompute (4.65×10⁻³ and 3.23×10⁻⁵ cm²) and the pump is uniform to 0.5% over the probe (C-03). Gap: the fluence definition (pulse energy over FWHM area, or peak), calibration, time resolution and the sub-picosecond data are not stated or shown; the log base of Eq. (3) is not given; no repeat measurements.

**Claims affected.** D-01, B-01, F-07.

**What would close it.** State the fluence definition and its uncertainty, and show the fluence series and sub-ps data.

## Topic 2: Sample preparation and steady-state optics

**What the paper does.** PECVD a-Si:H on fused silica (10% SiH₄/Ar, 10 W, ≈ 0.5 nm s⁻¹), 233 and 355 nm; spectroscopic ellipsometry at 50° and 60°, 300–1300 nm, fitted with the CL model; R, T on an FT spectrometer; TMM comparison (Fig. 2a, S1; Table I).

**What standard practice requires.** Thickness, hydrogen content, defect density characterization, fit uncertainties [C-012: CL expression and its physical parameters].

**Assessment.** Gap and sound parts. Sound: Fig. 2a shows the TMM matching R, T and A across 500–1000 nm. Gap: film thickness determination, CL parameter uncertainties (Table I has none), hydrogen content and defect density are not reported although defect-related processes are part of the argument; the 355 nm film's steady-state data are not shown; E_t is called a mobility edge though it is a fit parameter (A-04).

**Claims affected.** A-01, A-02, A-04, A-06.

**What would close it.** Thickness and CL uncertainties, defect/hydrogen characterization, steady-state data for both films.

## Topic 3: The carrier-density scale

**What the paper does.** N₀(z) = (Φ/E_s) Q_abs(z), with Q_abs from the TMM and ε₂ (Eq. 2, 4e); ⟨N₀⟩ = 3.3×10¹⁸ (233 nm, 50 μJ cm⁻²) and 8.6×10¹⁷ cm⁻³ (355 nm, 21 μJ cm⁻²).

**What standard practice requires.** An absolute N with uncertainty, because B scales as 1/N and C as 1/N² for a given decay (P-25).

**Assessment.** Sound arithmetic: the mean density recomputes to 3.4×10¹⁸ with A ≈ 0.6 (A-06). Gap: a Gaussian beam's peak fluence is 1/1.44 of pulse energy over the FWHM area, so a definition ambiguity of 1.44 in N changes B by 1.44 and C by 2.1, which exceeds the quoted ranges; no uncertainty on Φ, R, or Q_abs is propagated.

**Claims affected.** D-01, D-03, D-07.

**What would close it.** State Φ's definition and uncertainty and propagate it to B, C.

## Topic 4: Provenance of the eTTM inputs

**What the paper does.** Eq. (4) with "previously reported parameters" (p.6); SM II lists G_ep, C_e, C_p, G_pl, C_l, k_l, μ bounds, a, boundary conditions.

**What standard practice requires.** Inputs consistent with the material and the carrier density, with sources and with uncertainty carried through (P-4, P-26).

**Assessment.** Gap, with sound parts. Sound: ρ, c_p, k_l are standard a-Si values and C_l recomputes (2200 × 850 = 1.87×10⁶). Gap: C_e, a, C_p, A are assumed (SM II.A–C; C-01); G_ep is a value from a simulation of polycrystalline silicon at a carrier concentration 10³ times higher [C-003]; C_e is 130–300× a carrier gas (C-05) so T_e is an effective variable; τ_pl ≈ 10 ps is the upper end of a theoretical 1–10 ps range for Si nanocrystals [C-016] and the a-Si:H source reports 51–92 ps for Si–H stretch modes [C-004] (C-06); no uncertainty is carried through.

**Claims affected.** C-01, C-05, C-06, C-08, F-03.

**What would close it.** A provenance table and a sensitivity analysis of B, C, D(t) to each assumed input.

## Topic 5: Spectral functions and fitting

**What the paper does.** Δε_r = Δε_DS + Δε_BF + Δε_BG (Eq. 5–8); DS with m* = 0.12 m₀, τ_D = 0.5 fs, C_S = −0.4(1 − ΔT_p,norm); band filling with a constant Fermi factor; band-gap shift ∝ ΔT_p; fits "with all fit parameters fixed" (SM Figs. S2, S3, S5, S6).

**What standard practice requires.** A stated objective and fit statistic, parameter covariance, tests that removing a term degrades the fit [C-007, C-010] (P-6, P-11, P-21, P-22, P-28).

**Assessment.** Gap, with sound parts. Sound: the photonic part is computed explicitly by TMM; the 233 nm fits reproduce the main features at 1–2000 ps. Gap: no goodness of fit; the main text and the SM disagree on C_S (C-09); Eq. (7) reduces to −C_BF N ΔT_norm ε₂ since the Fermi factor is 1 (E-01); the thermal term has only a rigid band shift; the 355 nm fits are poor by 30–100% in amplitude (E-02).

**Claims affected.** E-01, E-02, E-03, C-09, D-08, F-07.

**What would close it.** Residual maps, fit statistics, fits with terms removed or freed.

## Topic 6: Recombination analysis

**What the paper does.** Fits B and C with A fixed at 10⁵ s⁻¹, "using a set of … measurements over which the fluence is varied from 12.5 to 50 μJ cm⁻²", uncertainties from "the range of values that still reproduce … both films".

**What standard practice requires.** A fluence series spanning an order of magnitude or more, with single-order alternatives and a first-order term [C-001, C-002] (P-24).

**Assessment.** Gap. Only one fluence per film is shown (C-02); A is not fitted (C-04); no fit with C = 0 or B = 0; ± ranges have no criterion; the paper's C is 65× the k₃ of Scholz et al. and the difference is not explained (D-07). The model is nevertheless internally consistent: N*, τ_c and the ratios recompute (D-02, D-03).

**Claims affected.** D-01, D-04, D-07, C-02, C-04.

**What would close it.** Global fit of the series with B, C, A free, single-order comparisons, and joint confidence regions.

## Topic 7: Diffusion and transport

**What the paper does.** 1-D diffusion with D(t) = μ(T_e − T_l) k_BT/e, μ between 1 and 7.3 cm² V⁻¹ s⁻¹; no-flux boundaries (Eq. 4a; SM II.C, S3).

**What standard practice requires.** A measured or independently constrained D; ambipolar treatment for an electron–hole plasma (P-30) [C-011].

**Assessment.** Gap. Sound: the lateral 1-D assumption (C-03); Fig. 6b recomputes from the mobility law (C-08). Gap: single-carrier mobility; μ_d, a are assumed; time dependence of D does not change the 100 ps profile (constant D gives the same contrast); the "diffusive transport benchmark" (SM IV) is the Drude model re-parameterized (m* = k_BT/(Dγ_D)) and not an independent check.

**Claims affected.** C-08, F-02, F-04, F-06, F-07.

**What would close it.** Fits with D = 0 and alternatives; an independent determination of D.

## Topic 8: Thermal modelling and dE_g/dT

**What the paper does.** C_l from ρ c_p; k_l = 1.6 W m⁻¹ K⁻¹; isolated boundaries at both interfaces; late-time spectra fitted for dE_g/dT = −(8 ± 1)×10⁻⁴ eV K⁻¹.

**What standard practice requires.** Boundary treatment consistent with the time window; independent comparison [C-006, C-002] (P-27, P-29).

**Assessment.** Mostly sound with one gap. Sound: thermal diffusion length (≈ 80 nm at 2 ns) recomputes, and the coefficient is at the top of the 4–8×10⁻⁴ range reported earlier. Gap: no heat loss to the substrate over 2 ns although [C-002] reports such loss for a 25 nm film; the "±1" has no derivation; the coefficient multiplies ΔT_p (with C_p assumed at 10% of C_l).

**Claims affected.** E-04, E-05, E-06.

**What would close it.** A substrate boundary conductance parameter, and an uncertainty from C_l, Φ and the boundary choice.

## Topic 9: Statistics and uncertainty

**What the paper does.** Parameter ranges ("±") for B, C, dE_g/dT; no statistics, no replicates, no residuals.

**What standard practice requires.** Joint confidence regions and replicate samples (P-3, P-20, P-21, P-23).

**Assessment.** Gap. One sample per thickness, one run per fluence is shown; ranges have no stated basis; no goodness of fit.

**Claims affected.** D-01, E-02, E-04.

**What would close it.** Replicate films and a stated fit statistic.

## Topic 10: Availability of data, code and supplementary material

**What the paper does.** "available from the corresponding author upon reasonable request" (p.10); the SM is an arXiv ancillary file (ref. [44] has a placeholder URL).

**What standard practice requires.** A repository for the main data and the fitting code, or a precise description [FAIR principles, C-020, listed in the checklist card] (P-1, P-2).

**Assessment.** Gap. The fluence series, the raw transients and the fit code are not available; the objective function and bounds are not described.

**Claims affected.** C-02, D-01.

**What would close it.** Deposit of the transient data (all fluences) and the model code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 10; C-02 |
| P-2 | Code or analysis detail | departs | Topic 5, 10 |
| P-3 | Uncertainties on headline quantities | departs | D-01; E-04; Topic 9 |
| P-4 | Uncertainties of inputs carried through | departs | C-01; Topic 4 |
| P-5 | Calibration described | departs | Topic 1, 3 |
| P-6 | Control comparison (C = 0, D = 0, term removed) | departs | D-04; E-01; F-02 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 5, 6 |
| P-8 | Alternatives tested | departs | D-08; E-01; F-02 |
| P-9 | Processing steps described | complies | B-01; Topic 1 (log base missing) |
| P-10 | Raw data for headline results | departs | C-02; Topic 1 |
| P-11 | Robustness to processing choices | departs | E-03; E-01 |
| P-12 | Evidence proportional to the tier-3 claim | departs | D-07 |
| P-13 | Independent lines of evidence | departs | F-07; G-02 |
| P-14 | Conclusions matched to results | departs | D-07; D-08; G-05 |
| P-15 | Values beyond limits or others' values | departs | D-05; D-06; D-07 |
| P-16 | Same samples and values everywhere | departs | C-09; G-02; A-01 |
| P-17 | Recomputable numbers | complies | D-02; D-03; F-04; C-03 |
| P-18 | Figures show what text says | departs | A-05; F-05; F-06 |
| P-19 | Separate panels, separate data | complies | Figs. 3, 5, S2–S7 show different data |
| P-20 | Number of independent samples | departs | G-02; Topic 9 |
| P-21 | Effect sizes with fit quality | departs | E-02; C-09 |
| P-22 | Analysis choices disclosed | departs | C-01; C-02; C-09 |
| P-23 | Scatter against noise | not enough detail to tell | E-02 |
| P-24 | Order identified by wide fluence series | departs | C-02; D-04 |
| P-25 | N scale with uncertainty | departs | Topic 3; D-01 |
| P-26 | eTTM inputs physical | departs | C-05; C-06 |
| P-27 | Thermal boundary consistent | departs | E-04 |
| P-28 | Smith parameter justified | departs | C-09 |
| P-29 | dE_g/dT benchmarked | complies | E-04 (top of range; uncertainty not derived) |
| P-30 | Ambipolar, D tested against D = 0 | departs | F-02; C-08 |
| P-31 | Thickness, CL uncertainties, mobility edge | departs | A-04; Topic 2 |

## Effect on verdicts

Phase 3–6 verdicts were not changed here. (Phase 7 changed some; see 07_verification.md.)
