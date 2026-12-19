# Phase 5: Methods deep-dive

## Topic 1: Film growth and characterisation

**What the paper does.** RF sputtering at room temperature on SrTiO3, then an O2 anneal (Section 4; Table S2). Phase from XRD (Fig. 1b) and one TEM/SAED region (Fig. S1b). Thickness by AFM on B08D (Fig. S1a).

**What standard practice requires.** Growth conditions given per sample; oxygen content or doping estimated (for example from c-axis length or normal-state Hall/Tc relations); all (00l) orders indexed, with limits on secondary phases; thickness measured on each film reported (T-THIN-FILM-GROWTH 1, 2, 4; T-XRD 1, 2, 8).

**Assessment.** Gap. The c-axis spacing confirms 2212 (A-01), which is sound. But Section 4 and Table S2 disagree on base and working pressure, RF power and anneal conditions (A-04). The doping level, which controls Tc, Hc2, the Hall sign and the pseudogap, is never estimated. Possible interdiffusion with SrTiO3 at 830–880 °C is not examined. B18's thickness is given as 35 nm and as 40 nm.

**Claims affected.** A-01, A-03, A-04, F-03, F-06.

**What would close it.** A per-sample table of growth, anneal, thickness, c-axis parameter and estimated hole doping.

## Topic 2: Transport configuration, geometry and units

**What the paper does.** Four-probe Hall bars made by mechanical scribing, a Keithley 6221/2182 in delta mode, and a cryogen-free magnet (Section 4.1). MC is reported as device ΔG in siemens.

**What standard practice requires.** Contact layout per data set; the excitation current; conversion to sheet conductance using L/W; for a layered film, the number of conducting CuO2 bilayers (T-TRANSPORT 1, 2, 6).

**Assessment.** Gap. No dimensions, contact geometry or measurement current are given for R(T) or MC. HLN's α′ and the AL prefactor G00π²/(8 ln(T/Tc)) in Eq. 10 are defined per square and per 2D layer. Fitting device conductance, from a film of ≈23 half-unit-cell layers, puts the fixed-prefactor AL term in the wrong units. The resulting mismatch has to be absorbed by the free coefficient C and by D (C-08, C-13). It also leaves α′ uninterpretable (C-05). Excitation dependence is not tested, which matters most for the mA-scale I–V (B-05).

**Claims affected.** C-04, C-05, C-08, C-13, B-05.

**What would close it.** Device dimensions; MC in sheet conductance per layer; measurement currents and a check that the results do not depend on them.

## Topic 3: Fluctuation-conductivity fits (R(T) and MC)

**What the paper does.** R(T): AL + MT + DOS with three free amplitudes plus Tc, τ, τφ (Eq. 6). MC: AL + MT with free Tc, C, τφ, D at each temperature (Eq. 17), D bounded at 10⁻⁶–10⁻⁴ m²/s.

**What standard practice requires.** Gaussian fluctuation theory applies where the correction is small and ε exceeds the Ginzburg number (Larkin & Varlamov [C-008], not opened in this run; unverified judgement). Fits should report parameters, uncertainties and correlations; material constants such as D should be shared across temperatures; bounds should follow from the stated physics (T-MODEL-FITTING 1, 2, 6, 7). For Bi-2212, the published transport analysis fits ε ≈ 0.02–0.15 and finds τφ ≈ 10⁻¹² s [C-004].

**Assessment.** Gap, and the largest one in the paper. (i) The D bound does not follow from Eq. 13 (C-10). (ii) The quoted ℓφ and τφ imply D varying about tenfold with temperature, with the 68 K value outside the bound (C-09). (iii) At 68 K the MC (≈12 mS) exceeds the normal conductance, outside the small-correction regime. (iv) The free coefficient C, which carries the MT magnitude, is never reported. (v) The fitted τφ (≈10⁻¹⁰–10⁻⁹ s) is 10²–10³ times the Bi-2212 transport value [C-004], and the R(T) τφ exceeds its own bound (B-01). (vi) No residuals except at 82 K for HLN. Taken together, the good visual fits (C-08) show the functional form is flexible enough. They do not test the SF mechanism quantitatively.

**Claims affected.** B-01, B-02, B-03, C-08, C-09, C-10, C-13, F-01, F-09.

**What would close it.** Fits with D shared across temperatures and bounded by Eq. 13; AL at its theoretical per-layer amplitude; a parameter table with uncertainties; excess conductivity plotted against ε.

## Topic 4: HLN fits and the choice between models

**What the paper does.** HLN over ±0.8 T at 80, 82 and 90 K, compared with a pure B² law (Fig. 2e–g). The SF model is fitted below 80 K, and HLN is fitted above it. The combined Eq. 8 is defined but not fitted.

**What standard practice requires.** Fit competing contributions together and compare them with a stated criterion, such as an information criterion or an F-test on residuals; show residuals for all fits; check α′ and ℓφ(T) for physical consistency (T-MODEL-FITTING 4, 5; T-QUANTUM-TRANSPORT 4). [C-001] fits SF and WL terms jointly with separate coefficients.

**Assessment.** Gap. The regime boundary at 80 K is set by which of two separately fitted models looks better, not by a joint fit. The only alternative tested at 82–90 K is a one-parameter B² law. α′ and ℓφ trend against WAL expectations (C-05). ℓφ in the HLN window is about the film thickness, so 2D HLN is marginal (C-03). The fit functions themselves are described accurately (C-04, C-06).

**Claims affected.** C-03, C-05, C-11, C-12, F-01.

**What would close it.** A joint SF + HLN fit across 72–110 K with a model-selection criterion, and an in-plane-field MC.

## Topic 5: BKT analysis (HN fits and I–V exponents)

**What the paper does.** HN fits over 68–78 K (B18) and 55–65 K (B08D). I–V log-log fits at 65–80 K (B18 only), with α = 3 crossing taken as TBKT.

**What standard practice requires.** HN fitted below Tc; exponents from the low-power regime; a sharp α jump or an independent superfluid-stiffness measurement; awareness that inhomogeneity and heating mimic BKT [C-002, C-007] (CL-PHASE-TRANSITIONS 1, 2, 5, 7).

**Assessment.** Gap with sound elements. The B18 TBKT values from two analyses agree (66–67 K), which is a reasonable consistency check. But the HN window extends above Tc. The exponents come from the high-current ends of curved traces at mA currents, and α(T) is gradual. TBKT for B08D is extrapolated 15 K below the fit window, below where R is already zero, and differs between text and table. No heating test, no current density, no stiffness measurement.

**Claims affected.** B-04, B-05, B-06, B-07, B-08, B-09, F-04.

**What would close it.** Low-current I–V with stated current density and a heating check; kinetic-inductance or two-coil stiffness on the same film.

## Topic 6: Controls and replication

**What the paper does.** One non-superconducting film (B59g) at 2 K. Three superconducting films, of which two have MC analysis, one has I–V and one has Hall data.

**What standard practice requires.** A control that differs only in the tested property and is measured in the same regime; replicates from independent growth runs, with variation tied to measured sample properties (C-CONTROLS 1, 3; T-REPRODUCIBILITY 1–3).

**Assessment.** Gap. The control differs in temperature, resistance, thickness and likely phase or oxygenation (D-03). Replication is qualitative only; regime boundaries do not coincide in reduced temperature (F-03). Fig. S2 contains a panel (105 K) inconsistent with its neighbours (C-14). Each key result rests on one film: I–V on B18, Hall on B08D, HLN fits on B08D.

**Claims affected.** D-02, D-03, F-03, C-14, B-05, E-02.

**What would close it.** MC at 80–110 K on a metallic non-superconducting film; the full analysis applied to every film, tabulated in reduced temperature.

## Topic 7: Hall measurement

**What the paper does.** Antisymmetrised Rxy from ±B sweeps (Section 4.1); Rxy(B) and Rxy(T) for B08D (Fig. 3).

**What standard practice requires.** Raw transverse signal and offset shown; current reversal or delta-mode offsets stated; field dependence of the sign-change temperature; avoiding a single-band "carrier concentration" near Tc (T-TRANSPORT 3, 4).

**Assessment.** Mostly sound. Antisymmetrisation is the right step, and the sign reversal is clear in the processed data (E-01). The raw data and the offset relative to the ≤0.17 Ω signal are not shown. The field independence of the crossing temperature is not discussed. The interpretation goes further than the data (E-02, E-04).

**Claims affected.** E-01, E-02, E-04.

**What would close it.** Raw Rxy(±B) and the sign-change temperature against field.

## Topic 8: Consistency of values across the paper

**What the paper does.** Reports Tc, TBKT, thickness, τ, τφ and growth parameters in several places.

**What standard practice requires.** One value per quantity, with its criterion (C-CONSISTENCY 1, 3; CL-SUPERCONDUCTIVITY 4).

**Assessment.** Gap. Values that disagree:
- B18 TBKT: 66.85, 66.15, 67 K, with the Fig. 1(d) arrow at ≈72 K.
- B08D TBKT: 39.9 vs 33 K.
- B18 thickness: 35 vs 40 nm.
- τ and τφ "from R(T)": two different pairs.
- Growth recipe: text vs Table S2.
- "Tc0" in Table S3 (B18: 79 K; B08D: 74 K) has no stated criterion and matches neither the fitted Tc (76.19, 66.5 K) nor the zero of resistance.
- The B18 R(T) fit window: 78–88 K vs 78–100 K.
- "WAL-like" window: "no such cusp" in the control vs a "pronounced low-field cusp" in SI §5.
- Fig. S2(f).
Each item is small, but together they make the regime map (Fig. 2h) hard to reproduce.

**Claims affected.** A-03, A-04, B-01, B-04, B-08, C-14, D-02.

**What would close it.** A single parameter table per sample, with the criteria stated.

## Topic 9: Availability

**What the paper does.** No data or code statement. The SI is included in the arXiv PDF.

**What standard practice requires.** Data for the main figures in a repository; fitting code or a full parameter listing (C-AVAILABILITY 1, 2).

**Assessment.** Gap. Without the fitted parameters (C, D, τφ per temperature; amplitudes), the central fits cannot be reproduced.

**Claims affected.** B-03, C-08, C-13.

**What would close it.** Deposit raw R(T), R(B), I–V and Rxy data and the fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9 |
| P-2 | Analysis reproducible | departs | B-03; Topic 9 |
| P-3 | Uncertainties on fitted values | departs | B-01, B-05, C-09; Topic 3 |
| P-4 | Uncertainty propagation | departs | C-09; Topic 3 |
| P-5 | Thermometry calibration | not enough detail to tell | Topic 2 |
| P-6 | Control where effect absent | departs | D-02, D-03; Topic 6 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 4 (regime boundaries chosen from fits) |
| P-8 | Ordinary alternatives tested | departs | C-05, C-12, C-13, D-03; Topic 4 |
| P-9 | Processing steps described | departs | C-15 (symmetrisation of MC not stated) |
| P-10 | Raw data shown | departs | E-01; Topic 7 |
| P-11 | Robustness to processing choices | departs | B-04, B-08; Topic 3 |
| P-12 | Independent lines of evidence | departs | C-13, F-01 (one technique, one film per result) |
| P-13 | Conclusions match results | departs | E-02, F-01, F-04 |
| P-14 | Values beyond established limits | departs | B-01, C-09, C-13 (τφ; ΔG > G) |
| P-15 | Same quantity, same value | departs | Topic 8 |
| P-16 | Derived numbers recomputable | departs | C-09, C-10 |
| P-17 | Figures show what text says | departs | B-04 (arrow), C-01, C-14 |
| P-18 | Separate measurements separate data | not enough detail to tell | C-14 (Fig. S2(f) inconsistent; duplication not established) |
| P-19 | Number of samples stated | complies | Table S3; F-03 |
| P-20 | Effect sizes with uncertainties | departs | C-06; Topic 4 |
| P-21 | Representative choices disclosed | departs | C-04 (two temperatures shown for 82–90 K) |
| P-22 | Scatter fits measurement | not enough detail to tell | C-15 |
| P-23 | Contacts and configuration | not enough detail to tell | Topic 2 |
| P-24 | Geometry and sheet conductance | departs | C-05, C-13; Topic 2 |
| P-25 | Hall offsets and raw signal | departs | E-01; Topic 7 |
| P-26 | Hall-to-carrier model | departs | E-01 ("carrier concentration") |
| P-27 | Current homogeneity in scribed bars | not enough detail to tell | Topic 2 |
| P-28 | Excitation level and heating | departs | B-05, B-07; Topic 5 |
| P-29 | HLN regime and parameter interpretation | departs | C-03, C-05 |
| P-30 | Order parameter measured (stiffness) | departs | B-05, B-09; Topic 5 |
| P-31 | Sharp transition vs crossover | departs | B-05 |
| P-32 | Fit range and TBKT fixing | departs | B-04, B-08 |
| P-33 | Transition width and inhomogeneity | departs | B-02, B-04 |
| P-34 | Zero resistance resolution | not enough detail to tell | Topic 8 |
| P-35 | Tc criteria and agreement | departs | Topic 8 (Table S3 "Tc0") |
| P-36 | Field response and critical-field criteria | departs | C-16 |
| P-37 | Growth conditions complete and consistent | departs | A-04; Topic 1 |
| P-38 | Thickness measured on reported films | departs | A-03 (B18 not shown) |
| P-39 | Oxygen content measured | departs | Topic 1 |
| P-40 | Substrate contribution or interdiffusion | not enough detail to tell | Topic 1 |
| P-41 | XRD peaks assigned; secondary phases | departs | A-01 |
| P-42 | More than symmetric scan for films | departs | A-01 |
| P-43 | TEM preparation and regions | departs | A-01, A-02 |
| P-44 | SAED assignment | departs | A-02 |
| P-45 | Model form and free parameters | departs | B-01, C-08; Topic 3 |
| P-46 | Parameter correlations | departs | B-01, C-09 |
| P-47 | Residuals shown | departs | C-04, C-15 |
| P-48 | Model comparison criterion | departs | C-06, C-11, C-12; Topic 4 |
| P-49 | Bounds and their basis | departs | C-10, F-09 |
| P-50 | How uncertainties obtained | departs | Topic 3 |
| P-51 | Yield of samples | not enough detail to tell | F-03 |
| P-52 | Independent growth runs | not enough detail to tell | F-03 (Table S2 suggests separate runs) |
| P-53 | Variation related to sample properties | departs | F-03 |
| P-54 | Gaussian fluctuation validity | departs | B-02, C-13; Topic 3 |
| P-55 | MT parameters physically consistent | departs | C-09; Topic 3 |
| P-56 | BKT I–V criterion with jump, inhomogeneity | departs | B-05 |
| P-57 | HN window near TBKT, TBKT vs zero R | departs | B-04, B-08 |
| P-58 | Hall reversal vs known phenomenology | departs | E-02 |

## Effect on verdicts

No verdict changed.
