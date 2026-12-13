# Phase 5: Methods deep-dive

## Topic 1: In situ TEM with automated FFT tracking

**What the paper does.** One crystal per sample heated at 0.5 °C s⁻¹ on a Protochips MEMS SiN chip in a 200 kV ARM200F; every frame's FFT background-subtracted, thresholded and spot-detected with a Laplacian-of-Gaussian detector; spots tracked by position within 4 px (pp. 4–5, 14; SI p. 21; Figs. S1–S3). Lattice parameters read from {110}/{220} positions (Fig. 2).

**What standard practice requires.** Electron dose and dose rate, with a check that the beam did not alter structure or composition (T-ELECTRON-MICROSCOPY 2; T-ANALYTICAL-EM 8); pixel-size calibration and a sampling fine enough for the shifts claimed (T-IMAGE-ANALYSIS 3); stated processing parameters (T-IMAGE-ANALYSIS 5, 6); MEMS temperature calibration (ad hoc P-27); several crystals (T-ELECTRON-MICROSCOPY 5).

**Assessment.** Gap, with real strengths. The continuous frame-by-frame tracking of all reflections is a sound and informative design: it shows coexistence of parent and product spots, the selective survival of N = 3 reflections, and discontinuous jumps whose sizes are ratios immune to calibration error (B-05, B-08). Gaps: no dose or dose rate and no beam-blanked control, though copper sulfides are beam-sensitive and the second-stage claim is about chalcogen loss; no pixel calibration (the CuS parent a is ~2% above covellite, B-01, while CuSe matches); FFT region size, threshold values and sub-pixel fitting not stated, and the step-like traces in Fig. 2 show quantisation comparable to the expansion being interpreted; no MEMS temperature calibration; one crystal per sample, although the paper itself says onsets vary between crystals.

**Claims affected.** B-01, B-06, C-05, D-06, F-03, F-10, D-03.

**What would close it.** Report dose rate and total fluence; repeat one heating with the beam blanked except for brief snapshots; calibrate the FFT scale against the parent's known spacing; give FFT region size and peak-fitting precision; measure 3–5 crystals per sample.

## Topic 2: In situ XRD onset determination

**What the paper does.** Co Kα1 XRD under N2, 20 °C steps, 5 min equilibration plus four scans per step; onset defined as "the first temperature at which the parent reflections drop below their low-temperature level and keep falling", using covellite (006) and (110) and klockmannite (006) (pp. 5, 14–15; Fig. S4).

**What standard practice requires.** A single, quantitative criterion applied identically to all samples, with an uncertainty of at least the step size (C-PROCESSING 3, C-STATISTICS 3); for textured flat-lying sheets, awareness that basal-reflection intensities depend on orientation (T-XRD 3, 8); calibrated peak positions for shift-based conclusions (T-XRD 4).

**Assessment.** Gap. The integrated-intensity curves (Fig. S4) are a good way to report the evolution and let a reader check the onsets — which is how the inconsistency was found. Applied literally, the definition gives ~40–60 °C for the NPLs (their (110) falls from the start) and ~200 °C for both nanosheet samples; the quoted 160/200/240 °C mix criteria (steepening decline for CuS, first product signal for CuSe). The 40 °C CuSe delay (F-07) disappears under any consistent criterion. Different reflections are used for NPLs ((110)) and NSs ((006)). The CuSe (006) dips ~25% at 80 °C and recovers, showing intensity scatter of ~±0.1 that is not discussed. No angle calibration or specimen-displacement correction is mentioned for the Pt-strip heater, which matters for the 1.3% product shift used in F-10.

**Claims affected.** C-01, C-03, C-06, F-07, F-08, G-02, G-05.

**What would close it.** State one numerical criterion (e.g. parent intensity below 90% of its 40–120 °C mean, or product above 3σ of background), apply it to the same reflection family, and give ±10 °C (half-step) or larger uncertainties; add an internal standard for peak positions.

## Topic 3: Sample preparation and characterisation

**What the paper does.** Three colloidal syntheses (p. 14); morphology by TEM (Fig. 1); phase by SAED and XRD; no size histograms, no thickness, no direct composition except one EDS pair; the seeded-growth precursor amount is a placeholder "(amount)".

**What standard practice requires.** Size and thickness distributions from counted particles (T-NANOCRYSTAL-SYNTHESIS 2), direct composition (T-NANOCRYSTAL-SYNTHESIS 3), surface-ligand characterisation (T-NANOCRYSTAL-SYNTHESIS 4), complete reagent quantities and batch variation (T-NANOCRYSTAL-SYNTHESIS 5; T-REPRODUCIBILITY 2, 4).

**Assessment.** Gap. The design — growing the NSs from the NPLs, and choosing an isostructural selenide — is a sensible attempt to vary one parameter at a time, and phase purity is well shown. But the comparisons on which both headline effects rest assume that thickness, defect content and surface chemistry are equal, and none of these is measured; the CuSe NSs come from a different synthesis. One batch per sample.

**Claims affected.** A-03, A-04, A-05, F-04, F-07, F-09, G-02, G-04, G-05.

**What would close it.** AFM or cross-sectional TEM thickness for every sample; ICP composition; TGA/IR of ligand content; complete precursor amounts; a replicate batch of each.

## Topic 4: Ex situ protocols and the bridge to in situ data

**What the paper does.** Raman and UV–Vis–NIR on separate aliquots heated in air (3 min, heating mantle) and cooled; ex situ XRD on aliquots heated 5 min in air (Fig. S5); the paper argues the ex situ series can be compared with the in situ (vacuum TEM, N2 XRD) results (p. 11).

**What standard practice requires.** Separating atmosphere effects from the claimed effect (T-SAMPLE-ENVIRONMENT 5); structural characterisation of the aliquots used for spectroscopy (T-REPRODUCIBILITY 5); laser power and calibration for Raman (T-VIBRATIONAL-SPECTROSCOPY 1, 2); stated absorbance normalisation (T-OPTICAL-SPECTROSCOPY 1).

**Assessment.** Gap. The authors recognise the problem and add ex situ XRD, which is good practice. But Fig. S5 covers one CuS sample only, at a different heating time, and its 250–310 °C patterns contain reflections that coincide with the plotted hexagonal Cu2S reference, not only digenite (F-02). The UV–Vis–NIR temperatures (120, 150, 200, 250, 310, 340 °C) are not those of the Raman series (40–320 °C in 40 °C steps), although p. 8 says both come from the same series. The Raman laser power is not given. Fig. 5 is normalised in an unstated way, so intensity statements ("half", "70%") cannot be checked. One text statement contradicts Fig. 5b (E-03).

**Claims affected.** D-02, E-02, E-03, E-05, F-02, G-01.

**What would close it.** Indexed ex situ XRD of every sample at every optical/Raman temperature and the same heating time; or in situ Raman/NIR under N2; state laser power and normalisation.

## Topic 5: Composition evidence for chalcogen loss

**What the paper does.** One EDS pair on "CuS" before and after "one cycle of heating" in the TEM (Fig. S6); stoichiometric reasoning from the product cell (p. 10); no TGA, mass spectrometry or ensemble composition.

**What standard practice requires.** Stated quantification method, uncertainty, region and dose (T-ANALYTICAL-EM 3, 4, 8); for a mechanism built on chalcogen loss, a composition trajectory with temperature (C-CONTROLS 3).

**Assessment.** Gap. This is the weakest link. The mechanism (G-01, F-10–F-12) rests on chalcogen loss before, during and after the structural change, but composition is measured only twice on one specimen of one compound, and the Si-normalised EDS signals indicate the change is mostly in Cu, not S (D-06). For CuSe there is no composition measurement.

**Claims affected.** D-06, F-10, F-11, F-12, G-01.

**What would close it.** TGA with evolved-gas mass spectrometry under the XRD conditions for each sample; same-area, dose-controlled EDS series in the TEM.

## Topic 6: Consistency between techniques

**What the paper does.** Compares onsets, cubic cells and expansion between TEM, XRD, Raman and optics (pp. 6, 8, 11–13).

**What standard practice requires.** Quantities obtained in different ways should agree within stated uncertainties (C-CONSISTENCY 1, 2).

**Assessment.** Mixed. Sound: the ordering NPL < NS is the same in all four techniques; the cubic product cell agrees between TEM and XRD to ~1%; the extinction pattern and XRD texture both give (001)hex ∥ {111}fcc. Gaps: TEM–XRD cell differences change sign between CuS and CuSe (C-05); the TEM post-transformation expansion of the NPL product (~3.6 × 10⁻⁴ K⁻¹) is about four times the XRD value for the same sample (~8 × 10⁻⁵ K⁻¹) (B-06); the CuSe-vs-CuS onset difference is +40 °C in XRD as quoted, −10 °C in TEM and 0 in Raman (F-07).

**Claims affected.** B-06, C-05, F-07, F-10.

**What would close it.** A table of every onset, completion temperature, cell and expansion rate by technique, with uncertainties.

## Topic 7: Data, code and supplementary availability

**What the paper does.** No data or code statement; FFT script described but not supplied; Fig. S7 cited twice but absent.

**What standard practice requires.** C-AVAILABILITY 1, 2.

**Assessment.** Gap. The FFT method is described in enough outline to rewrite, but key parameters are missing (Topic 1). Fig. S7 carries the expansion-coefficient fits and the ⟨112⟩ indexing.

**Claims affected.** B-06, B-07, F-10.

**What would close it.** Deposit the image series (or extracted spot tables), the XRD and spectra, the script, and Fig. S7.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Code availability | departs | Topic 7 |
| P-3 | Uncertainties on quantities | departs | C-01, B-06; Topic 2 |
| P-4 | Calibration uncertainty propagated | departs | C-05 |
| P-5 | Instrument calibration described | departs | B-01; Topic 1 |
| P-6 | Control where effect absent | departs | F-10, G-01 |
| P-7 | Fixed onset rule | departs | C-01, C-06, F-07; Topic 2 |
| P-8 | Alternatives tested | departs | F-04, F-08, F-10, E-02, E-05 |
| P-9 | Processing steps described | not enough detail to tell | Topic 1; Topic 4 |
| P-10 | Unprocessed data shown | complies | Figs. S1–S3 show raw FFTs and traces |
| P-11 | Onsets robust to criterion | departs | C-01, F-07 |
| P-12 | Conclusions match results | departs | G-01, G-04, F-07 |
| P-13 | Independent lines of evidence | complies | D-03, E-04 (size ordering); departs for second stage (G-01) |
| P-14 | Same value everywhere | departs | C-03, C-05, E-03 |
| P-15 | Derived numbers recompute | complies | B-03, B-05, F-01, F-09, D-06 |
| P-16 | Figures show what text says | departs | E-03, F-02 |
| P-17 | Number of independent samples | departs | F-03, G-04 |
| P-18 | Effect sizes with uncertainty | departs | F-04 |
| P-19 | Symmetry-coupled measurement | complies | B-08 |
| P-20 | Breadth intrinsic or spread | not enough detail to tell | F-03 |
| P-21 | Coexistence; heating-rate effects | departs | F-03 |
| P-22 | Electron dose and beam effects | departs | Topic 1; D-06, F-10 |
| P-23 | Diffraction area and orientation | complies | B-08, B-07 |
| P-24 | Crystals examined in situ | departs | F-03; Topic 1 |
| P-25 | EDS quantification and region | departs | D-06 |
| P-26 | Pixel calibration and sampling | departs | B-01, B-06 |
| P-27 | MEMS temperature calibration | departs | Topic 1 |
| P-28 | Beam-induced heating | not enough detail to tell | Topic 1 |
| P-29 | XRD peaks assigned | departs | F-02 (Fig. S5 unassigned peaks); complies for Fig. 3 (C-02, C-07) |
| P-30 | XRD angle calibration | not enough detail to tell | F-10; Topic 2 |
| P-31 | Texture effects on intensities | departs | C-01, C-06, F-07 |
| P-32 | Raman laser power | departs | D-01 |
| P-33 | Raman calibration and resolution | not enough detail to tell | D-01 |
| P-34 | Raman assignment, impurity bands | complies | D-01, D-04 (assignment source not read, C-001) |
| P-35 | Absorbance normalisation stated | departs | E-01, E-03 |
| P-36 | LSPR carrier model | not enough detail to tell | E-01, E-05 |
| P-37 | Size/thickness distributions | departs | A-01, A-04 |
| P-38 | Direct composition | departs | A-03 |
| P-39 | Ligand shell considered | departs | D-05, F-12 |
| P-40 | Reagents complete; batch variation | departs | A-04 ("(amount)") |
| P-41 | FFT processing does not create spots | not enough detail to tell | B-08; Topic 1 |
| P-42 | Sample differences measured | departs | A-04, A-05, F-04, G-05 |
| P-43 | Sample history stated | not enough detail to tell | Topic 4 |
| P-44 | Atmosphere effects separated | departs | F-02, E-02, E-05 |

## Effect on verdicts

No verdict changed. The methods findings were already applied claim by claim in the Phase 3 files.
