# Phase 5: Methods deep-dive

## Topic 1: Sample temperature and thermometry

**What the paper does.** All results are temperature dependences in a closed-cycle cryostat (Montana Instruments S100; Methods I). Every transition temperature is "measured" or "fitted" on the cryostat's scale (Methods V, Table I). The thermometer, its location, calibration and the settling time per step are not stated. The sample is illuminated with ~30 mW of 532 nm light over 20 µm × 20 µm (≈7.5 kW cm⁻², taking the power before the objective; Methods I) and driven by an amplified microwave PCB. CW ODMR (used for Tc and static maps) and pulsed T1/T2 sequences have different duty cycles.

**What standard practice requires.** The thermometer type and calibration, the thermal path to the sample, and a check that illumination and microwave power do not raise the sample temperature (T-CRYOGENICS-THERMOMETRY items 1, 2, 7; T-MAGNETIC-IMAGING item 7).

**Assessment.** Gap. Absolute temperatures matter for three comparisons the paper makes with other laboratories: Tm0 and B0 against [8] (F-05), TBKT/Tc against [50], [51] (E-07), and the 95.4 K Tc of an "optimally doped" flake (A-03). Relative statements within one sweep are less affected, but heating that differs between CW and pulsed protocols would shift the noise data relative to the screening-defined Tc. The in-situ ODMR measurement of Tc is a partial safeguard, since it is made under illumination.

**Claims affected.** A-03, E-07, F-05, F-07.

**What would close it.** State the thermometer and its location; show the screening midpoint and the Γ1 peak temperature at two or three laser powers and duty cycles.

## Topic 2: Field measurement and calibration

**What the paper does.** Field from the ODMR splitting, Δf = 2γB with γ = 2.8 MHz/G (Methods II); the NV axis orientation relative to the applied field and the diamond cut are not stated. Applied fields 0.5-129.1 G. Ext. Data Fig. 7 shows the mapped average field (~12-14 G) below the ~16 G FC field of Fig. 1c.

**What standard practice requires.** Which component is measured and how the sensor orientation was calibrated (T-MAGNETIC-IMAGING item 2); calibration in the uncertainty budget (C-UNCERTAINTY 3).

**Assessment.** Sound for the qualitative claims; a gap for the precision quoted. The flux-quantum check (B-03) and the lattice-constant check (B-02) both agree with expectations, which is good evidence that the field scale is right; but the 0.15% uncertainty of Fig. 1e is statistical only.

**Claims affected.** B-03 (confidence only).

**What would close it.** State the NV orientation and the projection correction, and give a systematic uncertainty for the flux per vortex.

## Topic 3: NV noise spectroscopy as used

**What the paper does.** Γ1 (T1 relaxation, GHz) and Γ2 (Hahn echo, ~0.1-1 MHz band) measured wide-field; off-flake rates subtracted to isolate the sample contribution (Fig. 3c caption). Shallow NVs (5-10 nm) were rejected for charge-state quenching; 100-120 nm NVs used directly on BSCCO (Methods IV). In the model, Γ1 and Γ2 hopping amplitudes are separate free scales (C1, C2), the barrier distribution applies to Γ2 only, and Γ2 differences are unweighted (Methods VII, X).

**What standard practice requires.** The filter function of each sequence and the conversion from noise spectral density to rate computed from NV physics, so that one noise model predicts both rates (ad hoc P-46, benchmarked against the modelling in [C-005], [C-006]); separation of sample noise from intrinsic NV relaxation (P-47).

**Assessment.** Sound on background subtraction and on the charge-state precaution; that the method was checked on three diamond samples with two dielectrics (Ext. Data Fig. 4) is good practice. Gap in the model: the two bands are not tied by computed filter functions, so the multiband consistency that is the method's main strength is only partly used (D-04, D-05). The echo pulse spacing, number of pulses and the NV transition used at each field are not stated.

**Claims affected.** D-04, D-05, D-09, F-01, G-01.

**What would close it.** Give the echo timing and compute C1/C2 from the filter functions; fit both bands with one barrier distribution.

## Topic 4: Image processing for vortex positions, order and creep

**What the paper does.** High-pass filtering of field maps before vortex location (cut-off not given); centroid fitting; Voronoi segmentation for flux; S(q) from FT of the autocorrelation; g(r) and g6(r) with edge correction (Eqs. S1-S3); exponential fits of five shell peaks over r ≤ 5 a0 (Eq. S4) with stated lower-bound caveats; difference maps for creep without stated registration. One field of view per condition. ZFC data at varying vortex density (Ext. Data Fig. 7).

**What standard practice requires.** T-IMAGE-ANALYSIS items 1, 3, 5, 6, 7: background and filtering stated and shown not to create features; segmentation rules; choice of fields.

**Assessment.** Largely sound. The correlation-function definitions are explicit and their limitations are stated (Methods VI), and raw g(r), g6(r) are shown (Ext. Data Fig. 8). Gaps: filter cut-off, vortex-detection threshold and drift registration of the difference maps are not given; the ZFC ordering trend is confounded with vortex density, which the FC data control for (C-03).

**Claims affected.** C-01 to C-04, D-01 (minor).

**What would close it.** State the filter and detection parameters; show a same-temperature difference map with no expected motion as a noise reference.

## Topic 5: Joint model fitting

**What the paper does.** 22 free parameters, three mechanisms, 353 points; Γ1 weighted by error bars, Γ2 unweighted; λ0, d_f, z0, Tc, α fixed; several starting points; covariance-matrix errors; reduced χ² = 1.18 quoted; model comparison by objective J (Table IV).

**What standard practice requires.** T-MODEL-FITTING items 1-7: model choice justified, weights matched to the noise, residuals shown, correlations reported, sensitivity to fixed parameters, uncertainties for all parameters, a model-comparison criterion that accounts for parameter number.

**Assessment.** Gap. The quoted reduced χ² is inconsistent with Table IV's J = 231.7 (231.7/331 = 0.70) and undefined for the unweighted Γ2 points; Γ0 and Umin have no errors; no correlations or residuals; no sensitivity to z0, d_f, λ0, which enter all amplitudes; the hopping/jitter λ(T) diverges at Tm0 = 94.06 K while the supercurrent model's stiffness vanishes at TMF = 114 K. Sound: the model is written out in full (Methods VII-X), fixed values are stated, and Table IV compares nested alternatives for the low-field peak, which is good practice.

**Claims affected.** D-04, D-09, D-10, E-07, E-09, F-01 to F-06.

**What would close it.** Weighted refit with per-band χ² and ν, normalized residuals, correlation matrix, AIC/BIC for Table IV, and a fixed-parameter sensitivity table.

## Topic 6: Samples, replication and ageing

**What the paper does.** Two flakes on two diamonds: Figs. 1-2 (Tc = 86.4 K, NV ~120 nm) and Figs. 3-4 (Tc = 95.39 K, NV ~100 nm). Ext. Data Fig. 14 is from an unidentified sample. The ordering analysis and the noise analysis are each from one flake. One flake re-measured after storage shows changed pinning and Tc (Methods XI) with inconsistent dates.

**What standard practice requires.** T-REPRODUCIBILITY items 1, 2, 3, 5: how many samples were measured and showed the effects; variation related to measured properties; dates and history of each dataset.

**Assessment.** Gap. No noise feature is shown in a second flake, the doping of neither flake is measured, and the measurement dates of Figs. 1-4 relative to the ageing are not given. The 9 K difference in Tc between two nominally optimally doped flakes is not discussed. The ageing study itself is a useful disclosure.

**Claims affected.** A-03, A-04, D-07, all of D-F by extension (single sample).

**What would close it.** State the number of flakes measured; show Γ1 and Γ2 vs T for a second flake; give dates for each figure's data.

## Topic 7: Internal consistency of reported numbers

**What the paper does / Assessment.** Gaps, mostly cosmetic: U0 = 624 ± 51 K (Table II, Sec. VI) vs "U0 = 614 K" (Ext. Data Fig. 9b); Γ0 (main text) vs Γ0/2π (Table II); Ext. Data Fig. 9b labels the barrier U0(1 − T/Tc) while the fit uses Tm0; ageing timeline (7, 10, 11 months; September vs October 2025; December 2025 vs October 2026); [29] cited without identifier. The main text quotes Tc = 86.4 K in Sec. II and 95.4 K in Sec. V without saying they are different samples (Methods V and figure captions do). Sound: the paper states which Tc applies to which figure in every caption.

**Claims affected.** A-04, F-04, F-06 (minor).

**What would close it.** A consistency pass on these numbers and dates.

## Topic 8: Data, code and supplementary material

**What the paper does.** Methods and Extended Data are in the PDF; data and code "available from the corresponding author upon reasonable request" (p. 7).

**What standard practice requires.** Data for the main results in a repository; code or a description sufficient to reimplement (C-AVAILABILITY).

**Assessment.** Gap for data and code (not deposited). The model is described in enough detail (Eqs. S5-S30, Table II) that the fit could in principle be reimplemented, given the data.

**Claims affected.** F-01 (reproducibility of the fit).

**What would close it.** Deposit the Γ1, Γ2 datasets with errors and the fitting code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Code availability | departs | Topic 8 |
| P-3 | Same value everywhere | departs | Topic 7; A-04, F-04, F-06 |
| P-4 | Derived numbers recomputable | departs | F-01 (χ²); B-02, B-03, D-06, E-07 recomputed and agree |
| P-5 | Figures show what text says | complies | D-01 partly; groups B-E |
| P-6 | Separate measurements, separate data | complies | Fig. 2a vs Ext. Data Fig. 6 are the same data shown at more temperatures, as stated |
| P-7 | Null comparison | complies | off-BSCCO subtraction; ZFC vs FC; vortex vs far (E-02) |
| P-8 | Protection against expectation | not enough detail to tell | Topic 5 (model choices) |
| P-9 | Alternatives tested | departs | C-03, D-04, D-09, E-04 |
| P-10 | Tier-3 evidence | not applicable | no tier-3 claim |
| P-11 | Independent lines of evidence | complies | B-04, D-08 (one field, other sample) |
| P-12 | Conclusions match results | departs | G-01, G-03, G-04 |
| P-13 | Values beyond limits | not enough detail to tell | A-03 (Tc 95.4 K), D-09 (c = 41) |
| P-14 | Processing steps described | departs | Topic 4; E-03 |
| P-15 | Unprocessed data shown | complies | Fig. 3d raw Γ1, Γ2; Ext. Data Figs. 5, 8 |
| P-16 | Robustness to processing | not enough detail to tell | Topic 4; E-03 |
| P-17 | Number of samples stated | departs | Topic 6 |
| P-18 | Effect sizes with uncertainties | complies | Table II (except Γ0, Umin) |
| P-19 | Analysis choices disclosed | complies | fixed parameters listed (Methods X) |
| P-20 | Scatter vs uncertainties | not enough detail to tell | F-01; error-bar origin unstated |
| P-21 | Each quantity has uncertainty | departs | A-03, F-04; NV depth, flake thickness |
| P-22 | Uncertainty propagated | departs | Topic 5; E-07 |
| P-23 | Calibration described | departs | Topics 1, 2 |
| P-24 | Stand-off and resolution | complies | depths stated (approximate); 100 nm ≪ 0.8-1.6 µm spacing |
| P-25 | Field component and conversion | departs | Topic 2; B-03 |
| P-26 | Reconstruction assumptions | complies | Voronoi flux; Eq. S6 stated |
| P-27 | Probe influence on sample | departs | Topic 1 |
| P-28 | Order parameter measured | complies | S(q), g6 across T* (Ext. Data Fig. 14) |
| P-29 | Transition vs crossover | departs | D-06, F-07 |
| P-30 | Bulk thermodynamic signature | departs (optional) | D-08 |
| P-31 | Order of transition | not applicable | paper does not claim the order from its own data |
| P-32 | Scaling-collapse range | departs | E-08 |
| P-33 | Breadth of transition | not enough detail to tell | A-03, F-07 |
| P-34 | Model form and parameter count | departs | D-04, D-09, F-01 |
| P-35 | Parameter correlations | departs | F-02 |
| P-36 | Weights match noise | departs | F-01 |
| P-37 | Residuals | departs | D-10, F-01 |
| P-38 | Model-comparison criterion | departs | E-04 (Table III), E-05 (Table IV J without parameter penalty) |
| P-39 | Fixed parameters and sensitivity | departs | Topic 5; D-06, E-07 |
| P-40 | How fitted uncertainties obtained | complies | covariance matrix stated (Methods X) |
| P-41 | Filtering creating features | not enough detail to tell | Topic 4; D-01 |
| P-42 | Pixel calibration and sampling | not enough detail to tell | pixel size not stated; B-02 agreement suggests correct scale |
| P-43 | Segmentation rules | departs | Topic 4; E-02 region masks from 70 K |
| P-44 | Choice of fields of view | departs | one field per condition; Topic 6 |
| P-45 | NV charge state and coherence type | complies | Methods IV; A-02 |
| P-46 | Filter functions used in models | departs | Topic 3; D-05 |
| P-47 | Sample noise vs intrinsic NV relaxation | complies | Fig. 3c caption (off-flake subtraction) |
| P-48 | Field-dependent predictions of competing models | departs | E-04, G-01 |
| P-49 | Number of samples, best vs typical | departs | Topic 6 |
| P-50 | Variation tied to measured properties | departs | A-03, Topic 6 |
| P-51 | Ageing and history | departs | A-04 |
| P-52 | Comparison with other laboratories | departs | E-07, F-03, F-05, F-06 |
| P-53 | Thermometer and calibration | departs | Topic 1 |
| P-54 | Sensor vs sample temperature | departs | Topic 1 |
| P-55 | Settling time | not enough detail to tell | Topic 1 |

## Effect on verdicts

No verdict changed.
