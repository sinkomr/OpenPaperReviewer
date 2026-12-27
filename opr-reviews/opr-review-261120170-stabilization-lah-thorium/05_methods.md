# Phase 5: Methods deep-dive

## Topic 1: Pressure determination and its comparability with other laboratories

**What the paper does.** Pressures are given to ±3 GPa (SI S3, Table S1), attributed to transport, cycling and gradients. The gauge is never named: Raman spectra show the diamond edge (Fig. S8) and the H2 vibron (Figs. S3, S5), but neither the scale nor the calibration is stated, nor whether pressure was measured at low temperature. DAC SM has a 113–123 GPa gradient across the sample (Fig. 4c).

**What standard practice requires.** A named gauge and calibration, the temperature of the reading, and the gradient across the sample (T-HIGH-PRESSURE items 1–3, 5). For hydrides specifically, the reference the paper compares against notes that diamond-edge and H2-vibron scales can differ by up to ~18–25 GPa between laboratories at 100–200 GPa [C-001].

**Assessment.** Gap. The headline comparisons (stabilization relative to LaH10's ~135 GPa limit; 232 K vs LaH10's 241–243 K at 136–138 GPa; Tc above (La,Ce)H at "similar pressures") depend on pressure differences of 10–40 GPa, comparable to inter-scale offsets.

**Claims affected.** A-03, A-04, C-04, F-01, F-02, F-03.

**What would close it.** State the gauge and calibration for each pressure, the temperature at which it was read, and (ideally) cross-check with the H2 vibron or an internal marker in each cell.

## Topic 2: Sample composition and phase content

**What the paper does.** La–Th alloys arc-melted (S5); EDX of a sputtered La2Th film gives La:Th "close to" 2:1, standardless, with 6–13 at.% apparent Ga from FIB (Fig. S2, Table S1). No composition of the hydride products. Phases identified by Le Bail fits; hydrogen content from cell volume against DFT EOS of ordered models (Fig. 5d). Every transport cell contains at least two phases (Table S1).

**What standard practice requires.** Composition of the product phase carrying the claim, or a lattice parameter resolvably different from both end members; detection limits for absent phases (T-XRD 2, 4; T-ANALYTICAL-EM 3, 5) [C-006, C-007 give the end-member lattice parameters].

**Assessment.** Gap. Lattice parameters of the fcc phase coincide with ThH10 at 173 GPa and lie between ThH10 and LaH10 at 126 GPa; with no product composition, the solid-solution premise behind "substituting La with thorium" is inferred from Tc values, not shown. The XRD work itself (multiple cells, mapping, fits shown with raw cakes) is careful and identifies the main phases soundly. Ga contamination of 6–13 at.% (apparent) in DAC SM is acknowledged and argued to be a few at.% by volume; its effect on the RF sample is not assessed.

**Claims affected.** A-02, A-04, A-06, C-01, C-03, C-09, F-01, F-06.

**What would close it.** EDX/WDX of recovered hydride grains, or synchrotron XRD at the transport position with a reference LaH10 cell.

## Topic 3: Transport measurements and the definition of Tc

**What the paper does.** Four-probe van der Pauw with Ta/Au electrodes, DC 0.1 mA delta mode or AC 1 mA 33 Hz (Figs. S20, S21); fields to 16 T on one cell (S3). Tc criteria vary: onset (Figs. 3a, 5a, 5c), R50% (Fig. 3b), offset (E-02), dR/dT (S22b, S23a, S25d); onset is not defined numerically. Several curves are rescaled for display (Fig. 5a, stated in caption). Cooling rates are stated for S3 (0.5–1 K/min); S25 notes thermometer lag at fast cooling.

**What standard practice requires.** Zero resistance with residual value (met), a stated Tc criterion, field dependence on the sample whose Tc is quoted, and checks that results do not depend on contact pair (CL-SUPERCONDUCTIVITY 1, 4, 5; T-TRANSPORT 5).

**Assessment.** Sound for establishing superconductivity in the family (zero resistance at <10⁻⁴ of normal-state resistance in several cells; linear field shift to 16 T in S3). Gap for the headline number: the 232 K onset comes from the one cell (S1) without field data, and the onset criterion selects the highest-Tc fraction of a 25–30 K wide transition. Three contact combinations are shown for S3 (S21a) and agree, which is good practice.

**Claims affected.** C-02 (sound), C-03, C-04, D-04.

**What would close it.** Field dependence on S1 at 134 GPa; a numerical onset criterion (e.g., 90% of normal-state R) applied to all cells.

## Topic 4: Critical-current measurement and the gap analysis

**What the paper does.** Custom pulsed current source to 0.6 A, 10–50 µs pulses at 10–50 ms intervals; 2 µV criterion after offset subtraction (S3–S4). Jc from a cross section given inconsistently (2×7 µm² vs <1.5×7 µm²) and not matching the plotted Jc (E-03). Fit to the Talantsev–Tallon self-field model (eqs. S1–S4) with one and two gaps. Sample degradation during the measurements is shown (S24d).

**What standard practice requires.** The model's conditions (weak-link-free, thickness ≤ λ) [C-004]; free and fixed parameters, correlations, residuals and uncertainty method (T-MODEL-FITTING 1, 2, 4, 6, 7); a check for Joule heating at the voltage contacts during pulses.

**Assessment.** Gap. The model's conditions are not met; the free parameters and the origin of the ±4.5 meV are not stated; degradation during the sweep is acknowledged but its effect on the fitted parameters is not quantified. Pulse heating is plausibly controlled by the short duty cycle (≤0.5%), though not demonstrated. The common-mode offset analysis (S3) is a careful touch. The derived quantities (λL, κ, VF, Bc1) inherit all of this.

**Claims affected.** E-02, E-03, E-04, E-05, E-08, E-09.

**What would close it.** Report the fit parameters and their covariance; show Jc(T) measured in both temperature directions to bound degradation; state the cross section used and justify it from the sample image.

## Topic 5: Radio-frequency detection

**What the paper does.** Lenz lenses with pick-up coils; carrier 1.55–75 MHz; 2nd harmonic of a 19 Hz modulation field; broadband noise detection; constant fields 0–4 T (§2.4; SI §6). Features are anomalies of various shapes ("peaks, steps, or kinks", SI S22); polynomial backgrounds are subtracted (Fig. 4e, S27a) and Savitzky–Golay smoothing is used (Fig. 4g). Raw data are shown for one case (S27b).

**What standard practice requires.** For inductive or RF detection: a field shift at fixed frequency, a background run (empty cell, or sample above Tc/before synthesis), comparison with resistive Tc on the same sample, and stated lock-in settings and phase (T-LOW-NOISE-ELECTRONICS 2, 5, 7; ad hoc P-56, P-57 [C-013, unverified]).

**Assessment.** Gap. The method has potential for contactless detection, and the ~200 K anomaly appears in several independent RF channels, which is a strength. But the anomaly criterion is flexible (any of peaks, steps or kinks), backgrounds are subtracted with polynomials whose order is unstated, no reference run is shown, and the field series mixes frequencies. These weigh most on the 253 K and 83 K features, which rest on RF alone.

**Claims affected.** D-02, D-03, D-04, D-05, D-06, D-07, F-04.

**What would close it.** A field series at fixed frequency for each anomaly; an RF scan of the same cell before laser heating as background; stated polynomial order and lock-in settings.

## Topic 6: Replication and selection

**What the paper does.** Eight cells; each property comes from one cell: 232 K (S1), field dependence and gap (S3), RF (SM), 83 K (S5), decompression stability (S0), XH4 (S4). Different alloys (La2Th, La3Th, La5Th) and gaskets are used across cells.

**What standard practice requires.** Number of samples showing each effect, best versus typical values, and comparison of spread with stated uncertainty (T-REPRODUCIBILITY 1, 2; C-STATISTICS 1, 4).

**Assessment.** Gap, in part. Superconductivity near 190–230 K is reproduced across five transport cells, which is a strength. The headline 232 K is the best of about seven values (205–232 K) at 115–173 GPa; the 83 K, 253 K and stability results are single-cell.

**Claims affected.** C-03, C-04, D-05, D-07, A-03.

**What would close it.** A table of all cells with Tc (same criterion), pressure and phases.

## Topic 7: Data and code availability

**What the paper does.** "Data are available from the corresponding author upon reasonable request" (p. 12). No repository, no fitting code.

**What standard practice requires.** Data deposited with an identifier, or a reason (C-AVAILABILITY 1, 2).

**Assessment.** Gap. Raw R(T), I–V and RF traces would let readers check the onset criterion, the Jc fits and the background subtractions.

**Claims affected.** All; none changes verdict.

**What would close it.** Deposit raw data and the Jc fitting script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis code or detail | departs | Topic 7; E-03 |
| P-3 | Uncertainties stated | departs | C-07, E-02, E-03 |
| P-4 | Uncertainty propagation | departs | C-07, E-04 |
| P-5 | Calibrations described | departs | Topic 1 |
| P-6 | Control comparison (LaH10) | departs | A-04, F-01 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 5 |
| P-8 | Alternatives tested | departs | A-02, C-11, D-05 |
| P-9 | Processing steps described | departs | Topic 5 (polynomial order unstated) |
| P-10 | Unprocessed data shown | complies in part (S27b raw) | Topic 5 |
| P-11 | Robustness to processing | not enough detail to tell | D-05, D-07 |
| P-12 | Tier-3 evidence strength | departs | C-10, D-05 |
| P-13 | Independent lines of evidence | departs | D-04, D-07 |
| P-14 | Conclusions match results | departs | E-01, F-06 |
| P-15 | Values beyond limits | departs | D-05 |
| P-16 | Same value everywhere | departs | E-03 cross section; E-09; B-04; D-07 pressure |
| P-17 | Derived numbers recomputable | complies (all recomputed match, except Jc) | C-07, E-03–E-06, E-09, D-06 |
| P-18 | Figures match text | departs in detail | D-02 (S18 cited for RF) |
| P-19 | Separate data are separate | complies | Fig. S24c shows the same curves as Fig. 3c; both captions describe the same DAC S3 measurement at 10–90 K, so no data are presented as separate |
| P-20 | Number of samples | complies in part | Topic 6 |
| P-21 | Effect sizes with uncertainty | departs | F-03 |
| P-22 | Selection disclosed | departs | Topic 6; F-07 |
| P-23 | Scatter vs uncertainty | departs | C-04 |
| P-24 | Zero resistance | complies | C-05 |
| P-25 | Shielding / flux expulsion | departs (not measured) | D-04, E-08 |
| P-26 | Thermodynamic signature | departs (not measured; ΔC/C is a fit parameter) | E-04 |
| P-27 | Tc criteria and probe agreement | departs | Topic 3; D-02 |
| P-28 | Field response in every probe | complies in part | C-06, D-03 |
| P-29 | Which phase superconducts | departs | C-01, C-03, C-09, D-07 |
| P-30 | Pressure gauge and temperature | departs | Topic 1 |
| P-31 | Diamond Raman edge calibration | not enough detail to tell | Topic 1 |
| P-32 | Pressure gradient | complies in part (SM map, ±3 GPa) | Topic 1 |
| P-33 | Leads, insulation, bypass | complies in part (gaskets described; bypass not discussed) | Topic 3 |
| P-34 | Jc geometry | departs | E-03 |
| P-35 | Current distribution, contact pairs | complies in part (S21a) | Topic 3; E-02 |
| P-36 | Excitation, heating | not enough detail to tell | Topic 4 |
| P-37 | Peaks assigned | complies in part (asterisked peaks) | A-01, B-04 |
| P-38 | Single-phase detection limit | departs | B-03 |
| P-39 | Lattice parameters vs end members | departs | A-02 |
| P-40 | Size broadening | complies | B-02 |
| P-41 | Refinement fits shown | complies in part (S18 profile not refined) | B-04 |
| P-42 | EDX quantification | departs (standardless, precursor only) | A-02 |
| P-43 | Model choice justified | departs | E-03, C-08 |
| P-44 | Parameter correlations | departs | E-03 |
| P-45 | Residuals and model comparison | departs | E-07 |
| P-46 | Fixed parameters | not enough detail to tell | E-03 |
| P-47 | Fitted uncertainties | departs | E-03 |
| P-48 | Lock-in pickup, phase, harmonics | not enough detail to tell | Topic 5 |
| P-49 | Beam footprint, configuration | complies | Fig. S16, wavelengths, CeO2 |
| P-50 | DFT model vs sample, convergence | departs | A-06, C-08 |
| P-51 | DFT tests interpretation | departs | C-08 |
| P-52 | Best vs typical | departs | C-03; Topic 6 |
| P-53 | Independent preparations | complies in part (several cells; S1 heated repeatedly) | Topic 6 |
| P-54 | Ageing and degradation | complies in part (S24d shown; air stability unshown) | E-07, A-07 |
| P-55 | Inter-laboratory comparisons | departs | F-01–F-04 |
| P-56 | RF field shift and reference run | departs (unverified judgement) | D-03, D-05, D-07 |
| P-57 | RF vs resistive Tc on same sample | departs (unverified judgement) | D-02, D-04 |
| P-58 | Self-field Jc conditions | departs | E-03 |
| P-59 | Tc used in gap fit | complies in part (175 K offset, phase inferred) | E-02, E-03 |

## Effect on verdicts

No verdict changed.
