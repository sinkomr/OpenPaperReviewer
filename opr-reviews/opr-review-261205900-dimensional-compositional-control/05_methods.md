# Phase 5: Methods deep-dive

## Topic 1: Quantum-oscillation analysis (frequencies, densities, masses, lifetimes)

**What the paper does.** Background removed by "over-smoothing" (SI S3); frequencies from FFT (Figs. 2f, 3c); densities from n2D = f e/h, n3D = n2D/t (SI Eq. 1); masses from LK fits of individual extrema vs T (Figs. 2b, 3e, SI-2f); Dingle fits on 3–6 extrema (Figs. 2c, 3d). Oscillations are shown vs 1/B at several temperatures, with raw Rxx alongside (Figs. 3a, SI-1a). This is the right set of analyses and the raw and processed data are both visible.

**What standard practice requires.** Window, number of periods and resolution for each FFT; density conversion matching the Fermi-surface shape and degeneracies; LK fits at stated fields; Dingle fits with residuals and enough extrema (T-QUANTUM-OSCILLATIONS 1, 4–6 [card]; Landau-level theory in [C-005]).

**Assessment.** Gap. (i) The density convention is 2D without spin degeneracy divided by an uncertain thickness, inconsistent with the 3D Fermi surface the paper claims; it creates most of the reported "increase" in Γ density after thinning (B-03, D-02). (ii) With 2–4 periods, FFT peak positions are not resolved to the precision claimed; the angle-dependent shift is contradicted by the extrema (C-02). (iii) Masses are given with uncertainties (good), but fields are not stated and the L-valley reference mass is uncited (B-05). (iv) The τq in the text is 100× the figure value (B-06); SI Eq. 2 is misprinted. (v) Nanowire Dingle fits use three points (D-04).

**Claims affected.** B-03, B-05, B-06, C-02, C-04, D-01, D-02, D-04.

**What would close it.** Landau-index plots from extrema; 3D density conversion; stated fit windows and fields; corrected τq and Eq. 2.

## Topic 2: Layer thickness and the conversion from resistance to material quantities

**What the paper does.** Thinned thickness "25 nm" (main text) and "roughly 20 nm" (SI); Table 1 gives RBS thicknesses of the as-grown layers; nanowire thickness used is not stated; σ = L/(R W t) (SI Eq. 9).

**What standard practice requires.** Thickness measured on the devices whose properties are reported (T-THIN-FILM-GROWTH 2; T-TRANSPORT 2).

**Assessment.** Gap. Every 3D density, L-valley density and the "unchanged resistances" argument depends on t; the two values disagree and neither is measured on the thinned piece (B-01, B-03, B-09).

**Claims affected.** B-01, B-03, B-04, B-09, D-02.

**What would close it.** Thickness of the thinned layer by TEM or profilometry on the measured device; sheet quantities reported alongside 3D ones.

## Topic 3: Parallel conduction through the p-type buffer

**What the paper does.** Measures buffer conductivity on Hall bars with the GeSn:P removed, at 2, 5, 15, 25 K (Fig. SI-2a); compares with the nanowire conductivity band. This direct measurement of a suspected parallel channel is good practice and is the paper's strongest control.

**What standard practice requires.** Showing where the current flows (T-TRANSPORT 5; T-THIN-FILM-GROWTH 7), comparing sheet conductances in the device geometry, and including the parallel channel in Hall analysis (T-TRANSPORT 4).

**Assessment.** Gap. Conductivities, not sheet conductances, are compared, which understates the buffer by its 5–7× larger thickness (E-02). The mesa etch depth and whether contacts touch the buffer are not stated (A-05, E-02). In the 8.5 at.% device the buffer is still about two thirds of the device's sheet conductance if connected, and the single-channel Hall density changes by 2.5× between 1.6 and 8 K (F-02), a sign of a second channel that is not included in any fit. The paper's argument for why buffer conduction suppresses UCF but not WL or SdH misreads the scaling of UCF (E-04).

**Claims affected.** A-05, B-09, E-02, E-03, E-04, E-06, F-02, F-04, G-02, G-05.

**What would close it.** Etch depth; sheet-conductance comparison; temperature-dependent multi-channel Hall fits including the buffer; a device with the buffer removed under the channel.

## Topic 4: Weak-localization fitting

**What the paper does.** Reduced HLN without free prefactor, spin–orbit neglected (SI Eq. 4), over ±0.2–1 T; 1D formula for wires (SI Eq. 6); fits shown with data (Figs. SI-1e,f, SI-3, SI-4a).

**What standard practice requires.** The formula's regime shown to apply (dimensionality, diffusive limit kF·l ≫ 1, field range), free parameters stated, uncertainties and residuals (T-QUANTUM-TRANSPORT 4; T-MODEL-FITTING 4, 6, 7; [C-005]).

**Assessment.** Gap. Quasi-2D HLN is justified for the Hall bars (W > lφ > t), and fits are shown. But the prefactor is fixed at one in a multichannel system; no uncertainties; non-monotonic temperature points (1.6 K below 2 K) not discussed; kF·l ≈ 1–2 in the 8.5 at.% device places the HLN formula near its limit (F-06). In the wires neither 2D nor 1D is self-consistent, and SI Eq. 6 is misprinted relative to the cited source (D-05).

**Claims affected.** B-10, D-05, F-06, G-02, G-03.

**What would close it.** Free-prefactor fits with uncertainties; a crossover formula for the wires; the corrected Eq. 6.

## Topic 5: UCF analysis

**What the paper does.** Background subtraction; rms amplitude converted to lφ with SI Eq. 7 (no thermal averaging); autocorrelation half-width converted with lφ = (h/eBc)^{1/2}; two devices.

**What standard practice requires.** The finite-temperature UCF expression when lT < lφ; the field range of the rms stated, excluding the WL cusp; noise floor; repeated sweeps [C-005, C-006].

**Assessment.** Gap. Using the paper's D, lT ≈ 79 nm at 1.6 K < lφ(WL); the measured amplitude equals what thermal averaging alone predicts, so Eq. 7 returns a length set by lT (F-07). This alone accounts for the "systematically shorter" UCF lengths and their steeper T dependence (F-08, F-10). The rms range and WL-cusp exclusion are not stated; the ACF and rms methods disagree in T dependence (F-09). Device-2 exponents and amplitude in the SI text disagree with its figure (F-12).

**Claims affected.** F-05, F-07, F-08, F-09, F-10, F-11, F-12, G-02, G-03.

**What would close it.** Reanalysis with LSF finite-temperature expressions using the measured D; field ranges and noise floor stated.

## Topic 6: Measurement conditions, contacts and temperature

**What the paper does.** Lock-in, 10 μA (Hall bars) and 100 nA (nanowires, nano-Hall bars), 1.6–15 K, fields to ±14 T, tilt to 45°.

**What standard practice requires.** Contact configuration and ohmicity; excitation-independence; thermometry and electron temperature; field and angle calibration (T-TRANSPORT 1, 3, 6; T-CRYOGENICS-THERMOMETRY 1, 3, 6).

**Assessment.** Not enough detail. No contact I–V, lock-in frequency, excitation-dependence, thermometer or angle calibration is reported. The 100 nA current across a 3.4 kΩ, 500-nm wire segment gives ≈0.34 mV (eV/kB ≈ 4 K), above kBT at 1.6 K, so the electron temperature at the lowest temperatures may exceed the bath; this bears on the lowest-T masses and lφ (D-05, E-06, F-06). For the 8.5 at.% Hall bar the bias is ≈90 μV (eV/kB ≈ 1 K) across 800 nm, less critical. Hall data appear antisymmetric, but the symmetrization procedure is not stated.

**Claims affected.** D-05, E-05, E-06, F-06.

**What would close it.** Excitation-dependence of the WL and SdH amplitudes at 1.6 K; contact resistances; thermometry details.

## Topic 7: Replication and the composition–geometry confound

**What the paper does.** One Hall bar per thinned composition; two wires (one with two segments); two 8.5 at.% Hall bars; all replicates on the same wafer. Different geometries are used for high-Sn (wires) and low-Sn (1-μm Hall bars) mesoscopic devices.

**What standard practice requires.** Number of devices made and measured; independent preparations; separation of the variable of interest from other differences (T-REPRODUCIBILITY 1–3; C-CONTROLS 1).

**Assessment.** Gap. Replicates are reported and help (D-06, F-12), but the central comparison (UCF absent in high-Sn wires, present in low-Sn Hall bars) changes composition, geometry and transport regime together, so the compositional conclusion cannot be separated from geometry (G-02, G-05).

**Claims affected.** B-08, D-06, F-12, E-03, G-02, G-05.

**What would close it.** Same-geometry devices on both wafers; device counts.

## Topic 8: Internal consistency, uncertainties and availability

**What the paper does.** Main text, figures and SI give the same quantities in several places; no data or code statement.

**What standard practice requires.** One value per quantity, recomputable numbers, uncertainties, and available data (C-CONSISTENCY 1–3; C-UNCERTAINTY 1; C-AVAILABILITY 1–2).

**Assessment.** Gap. Inconsistencies: τq 11 ps vs 0.11 ps (B-06); thickness 25 vs 20 nm; n ≈ 10¹⁹ vs 2–4 × 10¹⁹ cm⁻³ (F-03); 1D lφ 90–130 vs 87/141 nm; HLN 300 vs 306 nm (D-05); device-2 exponents and amplitude (F-12); Larmor radius 15 nm vs 88 nm from the stated inputs (E-07); "conductance" vs plotted conductivity (E-02); SI Eqs. 2 and 6 misprinted. No uncertainties on lφ, n or F(θ). No data availability statement. No duplicated panels were found: separate measurements (SI-2c vs 3c; SI-4e vs 4d) differ in detail as independent data should.

**Claims affected.** B-03, B-06, D-05, E-02, E-07, F-03, F-12.

**What would close it.** Correcting the listed values; uncertainties; a data repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis detail to repeat | not enough detail to tell | Topics 1, 5 |
| P-3 | Uncertainties stated | departs | B-10, C-02, F-03, F-06; Topic 8 |
| P-4 | Uncertainties propagated | departs | B-09, D-04 |
| P-5 | Thermometry, field, angle calibration | not enough detail to tell | Topic 6 |
| P-6 | Control comparison | departs | B-01, E-03, G-02; Topic 7 |
| P-7 | Protection against expectation | not enough detail to tell | not stated in paper; optional for this kind of study |
| P-8 | Alternatives tested | departs | B-04, E-03, E-06, F-08; Topic 3 |
| P-9 | Evidence for tier-3 claims | not applicable | no tier-3 claims |
| P-10 | Independent lines of evidence | complies | WL and UCF both used (F-08, G-03); SdH and Hall (B-09) |
| P-11 | Conclusions matched to results | departs | G-03, G-05, D-07 |
| P-12 | Values beyond limits | departs | B-06 (11 ps) |
| P-13 | Same quantity, same value | departs | Topic 8 |
| P-14 | Recomputable numbers | departs | B-03, E-07 (fail); B-06, F-07, F-09 (agree with figures) |
| P-15 | Figures match text | departs | C-02, F-03, F-11, A-04 |
| P-16 | Separate measurements, separate data | complies | D-06, F-12; Topic 8 |
| P-17 | Processing steps described | departs | Topics 1, 5 |
| P-18 | Unprocessed data shown | complies | Figs. 3a, 4a, SI-1a; D-01, F-05 |
| P-19 | Robustness to processing | not enough detail to tell | D-01, F-05 |
| P-20 | Sample size and unit | departs | B-08; Topic 7 |
| P-21 | Effect sizes with uncertainty | departs | B-05 |
| P-22 | Representative choice disclosed | not enough detail to tell | Topic 7 ("representative" wire) |
| P-23 | Scatter fits measurement | complies | Figs. 2c, 3d, 4e show visible scatter |
| P-24 | Contacts | not enough detail to tell | A-05; Topic 6 |
| P-25 | Geometry and thickness conversion | departs | Topic 2 |
| P-26 | Hall offsets | not enough detail to tell | Topic 6 |
| P-27 | Hall model tested | departs | F-02, B-09 |
| P-28 | Current distribution | departs | E-02, F-02; Topic 3 |
| P-29 | Excitation and heating | not enough detail to tell | Topic 6 |
| P-30 | Field window and periods | departs | C-02, D-01 |
| P-31 | Frequency assignment | departs | B-05, D-03 |
| P-32 | Angle range for dimensionality | departs | C-04 (0–45° only) |
| P-33 | Density from frequency | departs | B-03, D-02 |
| P-34 | LK fits shown | complies | Figs. 2b, 3e, SI-2f (fields not stated) |
| P-35 | Dingle analysis | complies | Figs. 2c, 3d (few points; μq kept apart from Hall μ) |
| P-36 | WL regime | departs | D-05, F-06 |
| P-37 | Periodic vs aperiodic | complies | D-01 vs F-05 |
| P-38 | Model form and parameter number | departs | D-04, B-09 |
| P-39 | Correlated parameters | departs | B-09 |
| P-40 | Residuals | departs | B-06, B-10 |
| P-41 | Fixed parameters | departs | B-09, B-10, F-06 |
| P-42 | Fit uncertainties method | not enough detail to tell | D-04 |
| P-43 | Model comparison | departs | D-05 |
| P-44 | Thermometer | not enough detail to tell | Topic 6 |
| P-45 | Electron temperature | not enough detail to tell | Topic 6; F-06 |
| P-46 | Thermometer in field | not enough detail to tell | Topic 6 |
| P-47 | Yield, best vs typical | departs | D-06, F-12 |
| P-48 | Independent preparations | departs | B-08, D-06, F-12 |
| P-49 | Sources of variation | departs | G-02; Topic 7 |
| P-50 | Thinned thickness | departs | Topic 2 |
| P-51 | Film vs buffer contribution | departs | Topic 3 (buffer measured, but not in device geometry) |

## Effect on verdicts

No verdict changed.
