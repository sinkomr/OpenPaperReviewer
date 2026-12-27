# Phase 5: Methods deep-dive

## Topic 1: Sample growth and structural characterisation

**What the paper does.** RF sputtering at room temperature on 5 mm × 5 mm (100) SrTiO3, then an oxygen anneal; thickness by AFM; XRD, TEM/SAED (Sec. 4, p. 7; Figs. 1a, 1b, S1; Table S2).

**What standard practice requires.** The growth and anneal conditions of each measured film, the phase and orientation of each film, and thickness for each film; unverified judgement (no source opened).

**Assessment.** Gap. Methods quote one set of conditions (850 °C, 1 h, 100 W, base ≈ 10⁻⁸ mbar, working ≈ 10⁻³ mbar) while Table S2 gives 830–880 °C, 1–3 h, 50–100 W, base 1.2–4.2 × 10⁻⁷ mbar, working 5 × 10⁻³ mbar. XRD (Fig. 1b) shows (119) and (319) reflections alongside (00l): non-c-axis grains. The B18 thickness is 35 nm (Fig. 1) or 40 nm (Table S3). XRD, TEM and AFM are shown for one film each (B18 for XRD, B08D for AFM and TEM, not tied to the transport films).

**Claims affected.** A-01, A-02, B-11.

**What would close it.** A per-sample table of conditions and characterisation, and XRD for each transport film.

## Topic 2: Transport measurement and device geometry

**What the paper does.** Hall bars by mechanical scribing; Keithley 6221/2182 delta mode; cryogen-free system with out-of-plane field; antisymmetrised Hall data (p. 7).

**What standard practice requires.** Bar width, length and voltage-contact spacing (to convert to sheet resistance and conductance), excitation current (R(T), R(B), Hall) and its effect on the sample temperature; field sweep rate and thermometer position (P-5; unverified judgement).

**Assessment.** Gap. None of these is given; I–V currents reach 2.3 mA with V = 0.1 V (0.2 mW). Whether G is a conductance or a sheet conductance decides whether Eq. 10 can be compared to the data (Q-8). Delta mode and antisymmetrisation are sound practice for the Hall signal.

**Claims affected.** B-06, B-08, C-01, C-04, F-01.

**What would close it.** Bar dimensions, currents and a heating test (Joule heating check at several currents).

## Topic 3: Fitting of R(T): SF and HN

**What the paper does.** Eq. 6 SF fit to R(T) over 78–88 K (B18) and 72–80 K (B08D) with a linear normal-state line (110–300 K in the Fig. S3 caption, 110–130 K in the text); HN fit over ≈ 68–78 K (B18) and 55–65 K (B08D).

**What standard practice requires.** Parameters and uncertainties, validity of each form in its range (HN: TBKT < T < Tc0), fit-window dependence ([C-004] reports b with the fit; [C-001] states ε ≪ 1 for the SF forms).

**Assessment.** Gap. No amplitude, A, b or uncertainty is reported; the B18 HN window extends above the fit Tc; the SF fit with six parameters (three amplitudes, Tc, τ, τφ) is to a smooth sigmoid; the fitted τφ = 2.06 × 10⁻⁹ s is above the stated bound. TBKT and Tc values differ between text, SI and Table S3 (Q-2). The normal-state line from 110 K and above is a reasonable baseline in principle; its extrapolation to 80–95 K is what shows excess conductance (D-05).

**Claims affected.** B-01, B-02, B-03, B-04, B-05, D-05.

**What would close it.** Parameter tables with covariance and a window scan.

## Topic 4: I–V analysis for the BKT exponent

**What the paper does.** Log–log I–V at 65–68.5 K and 72–79 K, linear fits to log V against log I, α(T) from the slopes, TBKT from α = 3 (Fig. 1e, 1f).

**What standard practice requires.** Fit windows in current that avoid the nonlinear heating regime and the finite-size cut-off; a test of heating; and a check against inhomogeneity ([C-003], [C-004]).

**Assessment.** Gap. In the left panel the fit lines cover ≈ 1–2.3 mA at V up to 0.1 V; the exponents depend on this window; no low-current or pulsed test; α(T) is smooth over ≈ 14 K. One sample only (B18).

**Claims affected.** B-06, B-07, B-08, B-10, B-11.

**What would close it.** Window-dependence of α(T), a pulsed-current check, a second device.

## Topic 5: Magnetoconductance fits (SF and HLN)

**What the paper does.** Eq. 17 (AL + MT) fits over 68–80 K with Tc, C, τφ, D free and D bounded by 50–150 T for Bc2(0); HLN fits over ±0.8 T at 80–90 K with α′ and ℓφ free.

**What standard practice requires.** Fits whose functional forms differ enough over the fit range to discriminate; parameters and uncertainties; temperature dependence tested against theory ([C-001], [C-002]); validity limits (ε ≪ 1, B < kBT/4eD).

**Assessment.** Gap, and the most consequential one. (1) For T ≥ 72 K the AL part of Eq. 10 contributes < 1 % and the MT part of Eq. 14 equals the HLN form (D-05, C-01): the two fits are the same function with a free amplitude. (2) C, D, τφ are free or bounded and unreported; α′ is not tested for constancy. (3) The 80 K SF fit fails although the equations allow the HLN-like fit; the regime boundary at 80 K is set by a failed fit. (4) HLN window ±0.8 T is narrower than the data. Sound practice: the fits are shown on the data over a range of temperatures, with a −B² comparison and one residual plot (Fig. S6).

**Claims affected.** C-01, C-02, C-04, C-05, D-01 to D-07, G-01.

**What would close it.** Amplitude versus T at fixed C with the theoretical 1/(ε − δ) scaling, fit-window scans, a residual plot at every temperature.

## Topic 6: Controls, alternatives and replication

**What the paper does.** One non-superconducting film (B59g) measured at 2 K; three superconducting films (B18, B08D, B06C); only B08D has MC fits across regimes and Hall data.

**What standard practice requires.** A control in the same temperature window; replicates analysed identically ([C-001], [C-008] separate components by temperature and field dependence within the same film).

**Assessment.** Gap. The control is a different resistance regime and temperature; B06C has no MC analysis; Hall data are for one sample; alternatives (inhomogeneity, Tc distribution, heating) are not tested; regime boundaries differ between films by 20 K (E-03).

**Claims affected.** E-01, E-02, E-03, F-03, B-08.

**What would close it.** MC of a metallic non-superconducting film over 80–110 K and a second film with the full analysis.

## Topic 7: Hall measurement

**What the paper does.** Antisymmetrised Rxy(B) at 25–95 K and Rxy(T) at fixed B for B08D (Fig. 3).

**What standard practice requires.** Hall data at normal-state temperatures to establish the carrier type, field and current linearity, and a vortex/SF model comparison as in [C-005].

**Assessment.** Sound for the observation (sign reversal visible, even part removed); gap for the interpretation (no carrier density, no model, one film).

**Claims affected.** F-01 to F-04.

**What would close it.** n_H above the transition, and a vortex/SF fit.

## Topic 8: Availability and reporting

**What the paper does.** No data or code statement; the SI is a Word-format file bound into the PDF; no fit parameters in the SI.

**What standard practice requires.** Data and analysis code or a complete parameter table ([1], [2] of card C-AVAILABILITY; benchmark papers not opened).

**Assessment.** Gap.

**Claims affected.** all quantitative claims.

**What would close it.** Deposit raw R(T), R(B), Rxy and I–V with the fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis detail | departs | Topics 3, 5; C-01 |
| P-3 | Uncertainties stated | departs | Topics 3, 5; B-01, C-02 |
| P-4 | Uncertainty carried through | departs | C-02, C-03 |
| P-5 | Calibration, heating | not enough detail to tell | Topic 2; B-06 |
| P-6 | Control present | departs | E-01; Topic 6 |
| P-7 | Fit ranges set independently | not enough detail to tell | Topic 5; D-07 |
| P-8 | Alternatives tested | departs | B-08, C-04, D-05, F-02 |
| P-9 | Processing steps described | departs | Topics 3, 5 |
| P-10 | Raw data shown | departs | Figs. 2, 3, S2 (data are shown with fits; no raw and processed pairs) |
| P-11 | Robustness to windows | departs | Topic 5; C-01, D-01 |
| P-12 | Evidence matches claim size | departs | C-04, D-05, G-01 |
| P-13 | Independent lines | departs | B-08, E-01, F-03 |
| P-14 | Conclusions matched to results | departs | G-01, G-04, F-04 |
| P-15 | Values beyond limits | departs | B-01, C-02, C-01 (τφ bound exceeded; ℓφ above the allowed maximum) |
| P-16 | Same samples and values | departs | Q-2 to Q-4; B-04, E-03 |
| P-17 | Numbers recomputable | departs | C-02, B-04 |
| P-18 | Figures show what text says | departs | B-04, D-07, D-08 |
| P-19 | Separate measurements, separate data | complies | Figs. 2, S2, S4 (no duplicated trace seen) |
| P-20 | Number of independent samples | departs | E-03; F-03 |
| P-21 | Effect sizes with uncertainties | departs | D-01, E-02 |
| P-22 | Analysis choices disclosed | departs | E-03; D-01 |
| P-23 | Scatter against noise | not enough detail to tell | D-01 (one residual plot, at 82 K) |
| P-24 | HLN distinguishable from MT | departs | D-05 |
| P-25 | α′, ℓφ vs T and thickness | departs | D-02, D-05, B-12 |
| P-26 | SF validity and parameters | departs | C-01, C-05 |
| P-27 | SF absence tested above 80 K | departs | D-05, B-02 |
| P-28 | I–V heating, finite size, inhomogeneity | departs | B-06, B-08 |
| P-29 | HN window and parameters | departs | B-04, B-05 |
| P-30 | Hall compared with literature | departs | F-02, F-03, F-05 (cites [52] but does not compare or note the dispute) |

## Effect on verdicts

No verdict changed.
