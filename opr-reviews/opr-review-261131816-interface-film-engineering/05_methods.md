# Phase 5: Methods deep-dive

## Topic 1: Film growth and structural characterization

**What the paper does.** Two sputter recipes on 200 mm wafers (p. 3); Raman, XRD and a reference-film HAADF image (Fig. 1); Hall on 100 nm films on SiO2 (Table 1). Recipes deferred to a future publication; compositions said to differ but not reported.

**What standard practice requires.** Growth conditions and film composition reported, and characterization done on the films whose properties are claimed (T-THIN-FILM-GROWTH 1, 4; T-XRD 8).

**Assessment.** Gap. Raman and the Hall analysis are sound and internally consistent (A-02, A-07). But the structural comparison is a symmetric scan on films of unstated thickness/substrate, compositions are missing, and the transport data are from 100 nm films on SiO2 rather than 10 nm films on TiN. The mobility of the "improved" GeTe2 is three times lower, which the paper does not discuss.

**Claims affected.** A-05, A-06, D-03, D-04.

**What would close it.** Recipes and compositions of both films; XRD (with rocking curves) and Hall/R(T) on 10 nm films grown as for devices.

## Topic 2: STEM and EDX of devices

**What the paper does.** One lamella from one 250 nm GeTe1/Ti device; HAADF, bright field and EDX maps for Sb, Ge, Te, Ti, Fe, Co, O, N, Si away from and under the FM (Fig. 3, S3–S5).

**What standard practice requires.** For an absence-of-intermixing claim: line profiles, a detection limit, and the comparison sample (T-ANALYTICAL-EM 3, 5; T-THIN-FILM-GROWTH 6).

**Assessment.** Sound for what the device shows (continuous Ti, no visible Co/Fe in GeTe, residual Sb at the top, some O in GeTe). Gap for the causal role of Ti: no no-Ti device was imaged, and no detection limit is given.

**Claims affected.** B-05, B-06, D-01.

**What would close it.** Same analysis on a sample-1 device, with Co/Fe line profiles and detection limits.

## Topic 3: Spin-charge signal and its controls

**What the paper does.** Local T-geometry readout with lock-in, in-plane field sweeps, trace and retrace (Fig. 4); reciprocity check on one device (S2); FEM estimate of the AHE (S4). Sources of spurious signals are named and cited ([34]–[37]).

**What standard practice requires.** Separation of AHE, PHE and ordinary-Hall contributions by geometry/thickness dependences and FEM tied to measured parameters, and a control in which the spin-orbit layer is absent ([35], C-004; [38], C-001).

**Assessment.** Gap. Signals are clean steps with hysteresis and the 2ΔR definition is correct (C-02). The reciprocity check cannot exclude spurious Hall effects (C-08); the AHE simulation lacks its parameters and its two panels disagree by about a factor of 4 (C-09); there is no GeTe-free control or GeTe-thickness series, so conversion in Ti, TiN or residual Sb2Te3 is not excluded (C-10).

**Claims affected.** C-08, C-09, C-10, D-01.

**What would close it.** CoFe/Ti/TiN control devices and a GeTe thickness series, plus FEM with stated parameters for each stack.

## Topic 4: Current distribution in the stack

**What the paper does.** The TiN (10 nm) under GeTe is the electrical contact and is in parallel with GeTe in the channel; S1 says the stack sheet resistance is dominated by the least resistive layer; S8 shows the CoFe contacting GeTe and TiN directly at the sidewall.

**What standard practice requires.** The share of the injected current crossing the FM/Ti/GeTe interface and the shunting of the transverse charge current by parallel layers enter the output and any extracted efficiency ([38], C-001, G factor; T-TRANSPORT 5).

**Assessment.** Gap. From S1 (27.7 Ω/□ stack) and Table 1 (GeTe1 10 nm ≈ 239 Ω/□ if the 100 nm resistivity applies), TiN carries most of the in-plane current. Neither this nor the sidewall path is quantified, and it bears on whether GeTe2's 3× higher resistivity, rather than its texture, changes the output.

**Claims affected.** C-10, D-03, D-05, A-09.

**What would close it.** Measured sheet resistances of each layer in the device, and the FEM with them.

## Topic 5: Statistics and replication

**What the paper does.** N = 5, 4, 3 devices at 100 nm; mean ± s.d. (Table 2); all devices plotted (Fig. 4d); the abstract and text quote single (best) devices.

**What standard practice requires.** Unit of replication, number of independent fabrication runs, yield, typical vs best values (C-STATISTICS 1, 3; T-REPRODUCIBILITY 1, 2).

**Assessment.** Sound in showing every device and giving N and s.d.; the differences between conditions are clear (Welch t ≈ 5.1 and 3.3). Gap: headline numbers are best devices; yield is unsupported (B-04); whether conditions are separate fabrication runs is not stated, so batch effects are confounded with condition.

**Claims affected.** C-03, C-04, C-06, D-02, B-04, E-05.

**What would close it.** Number of runs per condition, device counts and yield; abstract values as means.

## Topic 6: FEM modelling (S4)

**What the paper does.** FEM of the device for AHE (Fig. S7) and for converting 2ΔR into θSHE with λ = 9 nm fixed from [S2] (Fig. S6).

**What standard practice requires.** Stated input parameters, sensitivity to fixed parameters, uncertainties (T-MODEL-FITTING 6; C-UNCERTAINTY 2; C-AVAILABILITY 2).

**Assessment.** Gap. No parameters, no uncertainty, best-device inputs, a λ whose source could only be reached as an abstract that does not mention it (C-006).

**Claims affected.** C-09, D-05, D-03.

**What would close it.** Full parameter table and sensitivity analysis; extraction on mean values.

## Topic 7: Benchmarking against Pt

**What the paper does.** States that its signals exceed Pt at comparable size, citing [38], with no values quoted.

**What standard practice requires.** The benchmark values and geometries stated beside the paper's own (C-EVIDENCE 4; T-REPRODUCIBILITY 6).

**Assessment.** Gap with consequence: [38] reports 30–32 mΩ for Pt at 95–110 nm, above the best GeTe device (C-001; E-02).

**Claims affected.** E-02, E-03, D-06.

**What would close it.** A comparison table, or Pt devices made in the same process.

## Topic 8: Availability

**What the paper does.** No data or code statement; supplementary information included in the PDF; growth recipe withheld.

**What standard practice requires.** Data for the main figures and the analysis/FEM inputs available (C-AVAILABILITY 1, 2).

**Assessment.** Gap.

**Claims affected.** none directly (affects reproducibility of C-05, D-05).

**What would close it.** Deposit the transverse-resistance sweeps and FEM inputs; give the growth recipes.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | FEM reproducibility | departs | C-09, D-05; Topic 6 |
| P-3 | Same value throughout | departs | C-03, C-06 |
| P-4 | Recomputable numbers | complies | A-07, C-05 |
| P-5 | Figures match text | departs | B-02, C-07, A-09 |
| P-6 | Separate panels separate data | complies | Fig. 4a–c and S2 show different noise and detail; C-03 |
| P-7 | Control without effect | departs | C-10, B-06; Topic 3 |
| P-8 | Selection of shown devices | not enough detail to tell | C-03 |
| P-9 | Alternatives tested | departs | C-08, C-10, D-01, D-03 |
| P-10 | Evidence vs claim size | departs | E-03 |
| P-11 | Independent lines of evidence | departs | C-08, C-10 |
| P-12 | Conclusions matched to results | departs | D-04, D-06, E-03 |
| P-13 | Benchmarks stated | departs | E-02; Topic 7 |
| P-14 | Processing described | complies | A-03 (Fourier filtering described); C-02 |
| P-15 | Raw data available | departs | Topic 8 |
| P-16 | Robustness of 2ΔR windows | not enough detail to tell | C-02 |
| P-17 | Unit of replication | complies | C-05 |
| P-18 | Effect sizes with uncertainty | complies | C-05, C-06 |
| P-19 | Analysis choices disclosed | departs | B-04, C-03 |
| P-20 | Scatter vs measurement | complies | C-05 |
| P-21 | Uncertainty on each quantity | departs | D-05, C-03 |
| P-22 | Uncertainty propagated | departs | D-05 |
| P-23 | Calibration of chain | not enough detail to tell | C-01 |
| P-24 | Growth conditions | departs | A-01, E-05; Topic 1 |
| P-25 | Film composition | departs | A-05; Topic 1 |
| P-26 | Interface intermixing with/without Ti | departs | B-06; Topic 2 |
| P-27 | Signal from film not buffer | departs | C-10; Topic 4 |
| P-28 | XRD beyond symmetric scan, same films | departs | A-04, A-06 |
| P-29 | STEM sampling and detection limit | departs | B-03, B-05, B-06 |
| P-30 | Geometry, current distribution, offsets | departs | A-09, C-10, C-12; Topic 4 |
| P-31 | Spurious Hall separated | departs | C-08, C-09 |
| P-32 | Control or thickness series | departs | C-10 |
| P-33 | Pt comparison at matched geometry | departs | E-02 |
| P-34 | Device resistivities in model | departs | D-03, D-05 |
| P-35 | Hysteresis shown | complies | C-03, C-04 |
| P-36 | Raman details | not enough detail to tell | A-02 |
| P-37 | Best vs typical; independent runs | departs | C-06, D-02; Topic 5 |
| P-38 | Inter-lab comparison | departs | E-02 |
| P-39 | Lock-in phase and noise floor | not enough detail to tell | C-01 |
| P-40 | Fixed λ justified | departs | D-05 |
| P-41 | Interface preparation recipe | not enough detail to tell | B-01 |

## Effect on verdicts

No verdict changed.
