# Phase 5: Methods deep-dive

## Topic 1: STM scale calibration and lattice-constant extraction

**What the paper does.** Lattice periodicities (0.33 nm for both the SnS square net and the NbS2 hexagonal lattice) are read from FFTs (Figs. 2(e), 2(f)) of constant-current images (Figs. 2(c), 2(d)). No scanner calibration, drift correction or uncertainty is reported; tips were checked on Au(111) (Methods).

**What standard practice requires.** Calibration of the scanner against a reference lattice at the measurement temperature, or use of a known lattice in the same image as internal reference; drift correction; uncertainties on spacings (T-STM-STS item 8; T-IMAGE-ANALYSIS items 3–4; card benchmarks not re-verified in this run).

**Assessment.** Gap. The paper's own NbS2 lattice, measured in its scale, comes out ≈15% larger than the bulk value 0.332 nm [C-001] (Fig. 2(d) nearest-neighbour ≈0.38 nm; Fig. 2(f) |q| ≈ 2.95 nm⁻¹). Using NbS2 as internal reference rescales the SnS square period to ≈0.29 nm, the bulk value. The headline surface-registry claim depends on this scale and on equating a row spacing with a lattice constant.

**Claims affected.** B-03, B-06, B-07, B-08, B-09, F-01.

**What would close it.** Scanner calibration (e.g. on Au(111) or on the NbS2 termination itself) and a ratio analysis of square to hexagonal peak radii in Fig. 2(e), which is independent of calibration.

## Topic 2: FFT indexing and the registry model

**What the paper does.** Infers a new commensurate direction from the coincidence of one NbS2 Bragg pair with one square pair (Fig. 2(e)) and draws a model (Fig. 2(b)).

**What standard practice requires.** Index every peak against candidate models (bulk and relaxed), comparing predicted and measured radii and angles; ideally a simulated image or FFT of each model, and a second method (LEED, surface XRD, DFT).

**Assessment.** Gap. Equal |q| for square and hexagonal peaks means d(square) = (√3/2) a(hex); the bulk SnS b/2 and NbS2 row spacing b/2 coincide (0.2875 vs 0.2876 nm [C-001]), so the observed coincidence is the bulk commensurate b direction. The paper did not index against the bulk model.

**Claims affected.** B-07, B-08.

**What would close it.** Simulated FFT of the bulk-registry surface overlaid on Fig. 2(e); measurement of the incommensurate a-axis ratio (1.708 in bulk).

## Topic 3: Dynes fitting of spectra and gap maps

**What the paper does.** Fits spectra at 2.0 K with the Dynes formula; reports Δ ± error; maps Δ over 4 × 4 nm².

**What standard practice requires.** All fit parameters (Δ, Γ, T), which are fixed, fit ranges, normalization, how uncertainties were obtained, correlations (T-MODEL-FITTING items 1, 2, 6, 7; T-STM-STS item 7).

**Assessment.** Gap, limited consequence. The spectra need large broadening (Γ ≈ 0.25 meV at 2.0 K, by the reviewer's calculation, or a higher effective temperature) to reach only ≈20% zero-bias suppression, so Δ, Γ and T are strongly correlated; the absolute Δ is conditional, the equality between terminations is not. Energy resolution: 3.5 kBT ≈ 0.6 meV at 2.0 K plus Vmod 0.03–0.06 mV, comparable to 2Δ; gaps are resolved but shallow.

**Claims affected.** D-02, D-03, D-04, D-05.

**What would close it.** Full fit parameter tables with covariances; spectra at lower temperature.

## Topic 4: Gap-map sensitivity and field of view

**What the paper does.** One 4 × 4 nm² map (≈58 × 58 pixels) on SnS; visual inspection; histogram.

**What standard practice requires.** Noise floor of fitted Δ, map FFT/autocorrelation, map size spanning several periods of the modulation sought, cross-correlation with topography.

**Assessment.** Gap. The map spans only 1–2 of the expected misfit periods (≈2 nm beat, ≈4 nm near-commensurate supercell, from [C-001]); scatter (≈0.02 meV) is comparable to fit uncertainty; no detection limit. The null result is real but weak, and the abstract does not say it concerns one termination and one small area.

**Claims affected.** D-04, D-05, F-01.

**What would close it.** Larger maps on both terminations with FFT and detection limits.

## Topic 5: Sample characterization and composition

**What the paper does.** CVT growth; (00l) XRD; one STEM image; no composition measurement; which crystal was used for each measurement not stated.

**What standard practice requires.** Measured composition (EDX/WDX), in-plane diffraction for a misfit phase, sample traceability (T-CRYSTAL-GROWTH items 5, 8; T-XRD items 1, 8).

**Assessment.** Sound for identifying a known phase by its c repeat and stacking; gap for "confirming" the in-plane misfit structure.

**Claims affected.** A-03.

**What would close it.** An (hk0) diffraction pattern; EDX composition.

## Topic 6: Transport and temperature

**What the paper does.** Four-probe PPMS resistivity, 0.5 mA; zero resistance below ≈2.25 K. STM at nominal 2.0 K.

**What standard practice requires.** Geometric factor, noise floor at zero resistance; STM junction temperature (CL-SUPERCONDUCTIVITY items 1, 4; T-CRYOGENICS-THERMOMETRY items 1–2).

**Assessment.** Sound for a known superconductor. The BCS comparison depends on the Tc criterion and the junction temperature, neither discussed.

**Claims affected.** C-01 (no change), D-03.

**What would close it.** Stating the Tc criterion used for t and an independent junction-temperature estimate.

## Topic 7: Replication and data availability

**What the paper does.** Data deposited in Edmond (doi:10.17617/3.IMYAUM; the DOI resolves to the Edmond repository, contents not inspected). Numbers of samples, cleaves, tips and areas not stated.

**What standard practice requires.** Data with identifier (C-AVAILABILITY 1); unit of replication stated (C-STATISTICS 1).

**Assessment.** Sound for availability; gap for replication reporting.

**Claims affected.** B-01, D-01, D-05 (notes only).

**What would close it.** A statement of the number of crystals, cleaves, tips and areas behind Figs. 2–4.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability with identifier | complies | Topic 7 |
| P-2 | Analysis reproducible / code | not enough detail to tell | Topics 2, 3 |
| P-3 | One value per quantity | departs | B-03, B-06 (0.33 nm used for a row spacing and a lattice constant) |
| P-4 | Derived numbers recomputable | departs | B-03, B-07 (FFT radii); D-03 complies |
| P-5 | Figures match text | departs | B-03, B-07; A-01 (single crystal vs powder) |
| P-6 | Independent panels differ | complies | D-01 |
| P-7 | Control for gap-map null | departs | D-05, Topic 4 |
| P-8 | Alternatives to registry claim tested | departs | B-08, Topic 1 |
| P-9 | Alternatives to proximity tested | departs | E-01, E-02 |
| P-10 | Second method for registry | departs | B-08 |
| P-11 | Conclusions match body | departs | D-05, F-01 |
| P-12 | Processing described | not enough detail to tell | B-03 (Fourier filter), Topic 3 |
| P-13 | Sample/area/tip numbers | not enough detail to tell | Topic 7 |
| P-14 | Gap-map scatter vs fit error | not enough detail to tell | D-04 |
| P-15 | Uncertainties stated | departs | B-03, B-06 (no uncertainty on spacings); D-02 partly |
| P-16 | Scanner calibration | departs | Topic 1 |
| P-17 | Surface/bulk relation | departs | B-09, E-04 |
| P-18 | Tip and set-point independence | not enough detail to tell | D-01 |
| P-19 | Energy resolution adequate | complies | Topic 3 |
| P-20 | Gap extraction described | departs | D-02 |
| P-21 | Fit correlations, fixed parameters | departs | D-02, Topic 3 |
| P-22 | Drift/filter artefacts excluded | not enough detail to tell | B-03 |
| P-23 | Field-of-view choice | not enough detail to tell | B-01, D-05 |
| P-24 | Zero resistance, Tc criterion | complies | C-01 |
| P-25 | Thermodynamic/magnetic signature | not applicable | C-01 (known superconductor; optional) |
| P-26 | XRD assignment; in-plane info | departs | A-03 |
| P-27 | STEM preparation and field | complies | A-02 |
| P-28 | Resistivity geometry, excitation | not enough detail to tell | C-01 |
| P-29 | Composition measured | departs | A-03, Topic 5 |
| P-30 | STS temperature known | not enough detail to tell | D-03 |

## Effect on verdicts

No verdict changed.
