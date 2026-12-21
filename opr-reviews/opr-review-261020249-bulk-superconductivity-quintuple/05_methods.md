# Phase 5: Methods deep-dive

## Topic 1: Synthesis and structural characterization

**What the paper does.** Sol-gel precursor, HPHT reaction at 5 GPa/1600 °C, slow cooling (Methods p. 14); LiAlH4-generated H2 reduction at 310–330 °C for 40 h (p. 14). Structure by SCXRD (deposited at CCDC), PXRD Rietveld on the whole ground product (Fig. 1f, g), HAADF/iDPC-STEM on FIB lamellae (Fig. 1b–e), EDS La:Ni ≈ 1.2.

**What standard practice requires.** Phase identification with fit quality and phase fractions, a detection limit for impurity phases, imaging conditions and dose for iDPC oxygen contrast, and enough regions to be representative (T-XRD 1, 2, 6, 7; T-ELECTRON-MICROSCOPY 1–3, 5).

**Assessment.** Sound for the existence of both phases: the synthesis recipe is reported in reproducible detail, two independent structure probes agree, and the structures are deposited. Gap: the quantitative phase analysis of the reduced product, the refinement statistics and the STEM of more than one region are in Extended Data that was not supplied; dose and thickness for iDPC are not given.

**Claims affected.** A-01, A-02, A-03, A-04.

**What would close it.** ED Tables 1–3 with phase fractions and uncertainties; STEM from several regions and crystals, with dose.

## Topic 2: Oxygen content and which phase superconducts

**What the paper does.** Average oxygen content by TGA on powders (15.9, 13.1, 12.7, 12.2); nominal valence +1.2 from the formula; superconductivity attributed to stoichiometric La6Ni5O12.

**What standard practice requires.** Composition measured on the samples whose properties are reported, by a method that resolves the relevant phase (T-COMPOSITION-ANALYSIS 1, 6); evidence that the claimed phase carries the superconductivity (CL-SUPERCONDUCTIVITY 6).

**Assessment.** Gap. TGA is a suitable method for average oxygen, and the parent value (15.9) is a useful check. But the superconducting 320 °C powder averages O12.7 (Ni +1.48); the insulating 330 °C powder is closest to O12; the 310 °C material (O13.1) superconducts at the same Tc. Combined with an unquantified second phase (Fig. 1g), these data leave open whether the superconducting quarter of the material is stoichiometric T′ La6Ni5O12. This is the single issue that limits the headline claims (E-01, D-02).

**Claims affected.** A-04, A-07, B-08, D-02, E-01, E-02, E-07, E-09.

**What would close it.** Correlating, across several batches, the refined T′ phase fraction and its local oxygen content with the Cp or corrected shielding fraction; local oxygen measurement on the zero-resistance crystal.

## Topic 3: Electrical transport

**What the paper does.** Four-probe ac resistivity with silver paste on faceted crystals; one crystal per annealing temperature, two at 320 °C; field along c to 9 T; onset criterion for Tc and Hc2.

**What standard practice requires.** Contact configuration, dimensions and conversion to resistivity, excitation level, zero resistance within stated resolution, yield (T-TRANSPORT 1, 2, 6; CL-SUPERCONDUCTIVITY 1; T-REPRODUCIBILITY 1).

**Assessment.** Sound in showing a superconducting transition with zero resistance in one crystal and consistent onsets in three. Gaps: geometry and excitation are not stated, the zero is not given in ohms, and the 70-fold spread in normal-state resistivity between the two 320 °C crystals (S3, S5) is left to cracks without a measurement. Hc2(0) values are extrapolations from t ≳ 0.78 with one model.

**Claims affected.** B-05, B-06, B-08, B-09.

**What would close it.** Dimensions and currents; residual resistance in ohms; the number of crystals measured and how many reached zero resistance.

## Topic 4: Magnetization: normalization, demagnetization and background

**What the paper does.** ZFC/FC at 100 Oe on seven crystals (0.287 mg) plotted as 4πχ; shielding 26%; M(H) at 2 K in emu/g; Hc1 from virgin-curve minimum; Jc from Jc = 5ΔM/(2R) with R from total mass.

**What standard practice requires.** Stated density/volume, orientation and demagnetizing correction for a shielding fraction; background from holder and magnetic contamination removed (T-MAGNETOMETRY 1, 2, 3, 5, 6; CL-SUPERCONDUCTIVITY 2). A later study of a sister compound measured with field in-plane and subtracted the ferromagnetic Ni background of over-reduced crystals [C-010].

**Assessment.** Gap. FC data are shown with ZFC (good practice), and the diamagnetic onset is clear. But orientation, density and demagnetization correction are not stated; for the platelet shape the correction could reduce 26% to ~11–22% [C-012]. A large positive, history-dependent background above Tc (4πχ ≈ +0.06) is consistent with a ferromagnetic contaminant such as Ni from reduction and is not discussed. The Jc formula is not a standard Bean form, and using the ensemble mass as one sphere is not physically meaningful; recomputation gives ~13,000 A cm⁻² with the standard sphere coefficient from the same inputs.

**Claims affected.** C-02, C-03, C-05, C-06, C-07, C-12, D-05.

**What would close it.** Orientation, density and N used; subtraction of a non-superconducting reference; per-crystal Jc with stated geometry and units.

## Topic 5: Torque magnetometry

**What the paper does.** Piezoresistive cantilever at 45°, τ(T) at 0.5 T and τ(H) isotherms on crystal S3; M⊥ = τ/μ0H in arbitrary units.

**What standard practice requires.** Calibration of the cantilever and a sample volume if a magnitude is to be interpreted; showing raw τ(H) (no card; general items C-UNCERTAINTY 3, C-PROCESSING 2).

**Assessment.** Sound as a qualitative probe: it shows the transition and flux pinning in the same crystal that has zero resistance, which ties transport and magnetism to one specimen. Gap: uncalibrated, so it cannot measure bulk fraction; M⊥ = τ/H amplifies near-zero-field offsets; the caption's "vanishes at 25 K" is contradicted by the 25 K panel, where a small loop persists above Tc. Raw isotherms (ED Figs. 5, 6) were not supplied.

**Claims affected.** C-09, C-10, C-11, C-12.

**What would close it.** Raw τ(H) at 25 and 40 K and the branch difference quantified; a calibrated measurement giving a fraction for S3.

## Topic 6: Specific heat: background, fraction and gap

**What the paper does.** Relaxation Cp on a 13 mg pellet at 0, 7, 14 T; lattice + electronic fit γT + βT³ to 14 T data at 14–20 K; γ0/γn = 75% → 25% fraction; α-model with Δ = 3.6 meV; entropy balance.

**What standard practice requires.** Addenda and coupling reported, lattice background tested against alternative models and windows, anomaly size compared with expectation and entropy balance (T-SPECIFIC-HEAT 1–3, 7, 8; T-MODEL-FITTING 1, 2, 6, 7).

**Assessment.** Sound in its central observation: an anomaly at the superconducting Tc in raw data, suppressed by field, with entropy balance satisfied; this is the paper's strongest evidence and it shows a substantial superconducting fraction. Gap: the fraction and gap depend on γn from a two-parameter fit over 6 K at T ≈ θD/20 (θD ≈ 329 K recomputed from β), with no alternative lattice models; γ0 ≈ 65 mJ mol⁻¹ K⁻² is fixed by raw data, so the fraction 1 − γ0/γn scales directly with γn. No uncertainty on the 25%. The pellet is a different specimen from the crystals used for shielding. Addenda and coupling are not reported.

**Claims affected.** D-02, D-03, D-04, D-05, D-06, D-07, D-08.

**What would close it.** γn and fraction for several lattice models and windows; Cp on a crystal assembly; phase analysis of the pellet itself.

## Topic 7: Consistency between probes and specimens

**What the paper does.** Combines crystals S1–S5 (transport, torque), seven crystals (magnetization), and a powder pellet (Cp, TGA, PXRD).

**What standard practice requires.** Stating which specimen each measurement was made on and whether characterization was done on the same material (T-CRYSTAL-GROWTH 8; T-REPRODUCIBILITY 3).

**Assessment.** Partly sound: Tc agrees across all probes and specimens (onsets 18–19 K; α-model Tc 17.5 K; entropy 17.8 K), which is good evidence for a single superconducting transition. Gap: the volume-fraction quantities come from different specimen types and are compared as if they were the same quantity (D-05); composition was measured only on powders.

**Claims affected.** C-12, D-05, E-01.

**What would close it.** Shielding and Cp on the same material; TGA on the material used for Cp.

## Topic 8: Statistics, reproducibility and availability

**What the paper does.** No uncertainties on Tc, Hc2, Hc1, Jc, shielding, oxygen content, fraction or Δ; one or two crystals per condition; no data-availability statement; Extended Data referred to but not supplied with the preprint.

**What standard practice requires.** Uncertainties carried into derived quantities, yield, data availability (C-UNCERTAINTY 1, 2; T-REPRODUCIBILITY 1, 2; C-AVAILABILITY 1).

**Assessment.** Gap, affecting how firmly every quantitative claim can be held; the qualitative observations are robust to it.

**Claims affected.** A-04, A-06, B-06, B-08, C-02, C-06, D-04, D-06.

**What would close it.** Uncertainties, sample counts, the Extended Data and a data repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 8 |
| P-2 | Analysis repeatable | not enough detail to tell | Topics 4, 6 |
| P-3 | Same value everywhere | departs | C-11; D-05 |
| P-4 | Derived numbers recomputable | departs | C-06 (Jc); A-05, D-06 comply |
| P-5 | Figures show what text says | departs | C-11 |
| P-6 | Separate panels show different data | complies | Fig. 2c/f, 3c/d inspected; noise and detail differ |
| P-7 | Control where effect absent | complies | S1 and S4 show no SC; no magnetic background control (Topic 4) |
| P-8 | Alternatives tested by measurement | departs | D-02, E-01, B-03 |
| P-9 | Evidence proportionate to claim | departs | E-01, E-02 |
| P-10 | Independent lines of evidence | complies | E-01 (transport, magnetization, Cp) |
| P-11 | Conclusions no stronger than results | departs | E-02, E-08, E-09, C-10 |
| P-12 | Values beyond established limits | departs | B-06 (Hc2 above Pauli limit without comment) |
| P-13 | Processing steps described | complies | Methods; Topic 5 |
| P-14 | Unprocessed data shown | complies | D-01 (raw Cp) |
| P-15 | Robust to processing choices | not enough detail to tell | D-03 |
| P-16 | Number of independent samples | departs | B-08; Topic 8 |
| P-17 | Effect sizes with uncertainties | departs | Topic 8 |
| P-18 | Selection disclosed | not enough detail to tell | B-05 ("selected microcrystals") |
| P-19 | Scatter fits measurement | complies | Figs. 2–4 show ordinary noise |
| P-20 | Uncertainty stated | departs | Topic 8 |
| P-21 | Uncertainty carried through | departs | D-04; C-06 |
| P-22 | Calibration described | departs | Topic 5 (torque a.u.); TGA balance not described |
| P-23 | Zero resistance with resolution | departs | B-05 (zero shown, resolution not stated) |
| P-24 | Shielding with demagnetization | departs | C-02 |
| P-25 | Thermodynamic signature and size | complies | D-01, D-04 |
| P-26 | Tc criterion and agreement | complies | Topic 7 |
| P-27 | Field response in all probes | complies | B-04, D-01; criterion stated (onset) |
| P-28 | Claimed phase carries SC | departs | D-02, E-01; Topic 2 |
| P-29 | Sample mass and share | departs | D-01 (mass given; share not) |
| P-30 | Addenda | not enough detail to tell | Topic 6 |
| P-31 | Thermal contact | not enough detail to tell | Topic 6 |
| P-32 | Lattice background range and sensitivity | departs | D-03 |
| P-33 | Anomaly size and entropy balance | complies | D-06, D-08 |
| P-34 | Dimensions, orientation, mounting | departs | C-02 |
| P-35 | Holder/background removal | departs | C-02; Topic 4 |
| P-36 | Magnetic contamination | departs | C-02, C-11 |
| P-37 | Normalization to volume | not enough detail to tell | C-02 |
| P-38 | Demagnetizing correction | departs | C-02, C-05 |
| P-39 | Contacts and configuration | not enough detail to tell | Topic 3 |
| P-40 | Geometry and resistivity conversion | not enough detail to tell | Topic 3 |
| P-41 | Excitation and heating | not enough detail to tell | Topic 3 |
| P-42 | Growth route reported | complies | A-01 |
| P-43 | Measured vs nominal composition | departs | A-07 |
| P-44 | Homogeneity | departs | C-03, A-07 |
| P-45 | Which sample each measurement used | complies | sample labels S1–S5, pellet and ensemble stated; D-05 |
| P-46 | Peaks assigned | complies | A-02, A-03 |
| P-47 | Detection limit for phases | not enough detail to tell | A-04 |
| P-48 | Fit quality and model shown | not enough detail to tell | A-02 (ED Tables missing) |
| P-49 | Phase fractions with accuracy | not enough detail to tell | A-04 |
| P-50 | STEM preparation artefacts | not enough detail to tell | Topic 1 |
| P-51 | Electron dose | departs | Topic 1 |
| P-52 | Contrast interpretation | not enough detail to tell | A-03 |
| P-53 | Regions examined | not enough detail to tell | A-01 |
| P-54 | Composition on reported samples | departs | A-07 |
| P-55 | Oxygen by suitable method | complies | A-06 (TGA) |
| P-56 | Phase specificity of composition | departs | A-07 |
| P-57 | Order parameter of 94 K transition | departs | B-03 |
| P-58 | Order of transition | complies | B-02 (thermal hysteresis) |
| P-59 | Transition width | not enough detail to tell | B-05 (widths ~2 K, origin not discussed) |
| P-60 | Yield, best vs typical | departs | B-05, B-08 |
| P-61 | Independent preparations | not enough detail to tell | Topic 8 |
| P-62 | Variation related to properties | departs | B-08 (S3 vs S5) |
| P-63 | Ageing and air exposure | not enough detail to tell | Methods p. 14 (opened in air; timing not stated) |
| P-64 | Model form justified | departs | B-06, C-06, D-03 |
| P-65 | Parameter correlations | departs | D-03, D-06 |
| P-66 | Residuals shown | departs | Fig. 4b, c and 2d, g show fits without residuals |
| P-67 | Fixed parameters and effect | departs | D-04 (γ0 fixed from low-T value; effect of γn not tested) |
| P-68 | How fitted uncertainties obtained | not enough detail to tell | D-03 |

## Effect on verdicts

No verdict changed.
