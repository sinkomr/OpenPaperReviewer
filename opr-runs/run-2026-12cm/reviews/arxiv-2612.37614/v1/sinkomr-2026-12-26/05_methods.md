# Phase 5: Methods deep-dive

## Topic 1: Films and stoichiometry

**What the paper does.** Sputtered C/A-B/C stacks on sapphire bonded to Si; thicknesses and nominal ratios in Sec. 2.1.

**What standard practice requires.** Measured thickness and composition, or at least consistent nominal values.

**Assessment.** Gap. The nominal ratios disagree with the thicknesses by a factor of two (A-03); no measured composition and no pristine EDS maps are shown.

**Claims affected.** A-03, E-08, E-11.

**What would close it.** Areal composition by RBS or calibrated EDS, and pristine-film EDS.

## Topic 2: Temperature gradient and atmosphere

**What the paper does.** Laser gradient annealing with salt calibration (Sec. 2.1, ref. [19] [C-003]); forming gas with 2.92 % H2.

**What standard practice requires.** Calibration with a stated uncertainty, and control of reactive gases for reactive metals.

**Assessment.** Calibration method sound and documented; no uncertainty, and maps run to 850 °C against a calibration ending at 817 °C. The atmosphere is not inert for Sc: the reflections labelled β-Sc fit a hydride (C-03), and oxygen ingress is evident, with no measured level.

**Claims affected.** A-02, C-03, E-10, G-04.

**What would close it.** Temperature uncertainty; an Ar-only control; oxygen partial pressure.

## Topic 3: Grazing-incidence scattering

**What the paper does.** 17 keV at 0.2°; GISAXS peak from Kratky plots; Gaussian fits of GIWAXS peaks in fixed windows.

**What standard practice requires.** Incidence angle chosen against critical angles with the probed depth stated; phases assigned from several reflections with overlaps checked.

**Assessment.** The model-free post-hoc peak finding is a sensible replacement for Guinier analysis, and the paper says d is for relative trends. Gaps: probe depth not discussed (A-04; about 70 nm for the Cr stack, with attenuation values that are unverified [C-006]); β-Sc assignment (C-03); Cr2O3 (024) under Cu (200) (D-05); single-reflection V assignment (D-04); no image-based check of d (E-06, E-12).

**Claims affected.** A-04, C-03, D-02, D-04, D-05, E-06, E-12.

**What would close it.** Angle series, multi-phase whole-pattern fits, size statistics from images.

## Topic 4: XANES on sample twins

**What the paper does.** Six ex-situ films, one per duration; foil calibration; 2–4 scans.

**What standard practice requires.** Controls that separate time, temperature and film; energy shifts compared against all plausible environments.

**Assessment.** Foil calibration and reference spectra are sound. Time is confounded with temperature in Fig. 5a, b and with film in run 4; the energy step (about 0.5 eV from Fig. 7b) is large beside the 2.5 eV range of the white-line variable; one spectrum is labelled 7200 s although no such twin is described.

**Claims affected.** E-02, E-04, F-01, F-02.

**What would close it.** Fixed-temperature series, repeat twins, corrected spectrum label.

## Topic 5: Gaussian-process sampling and post-hoc maps

**What the paper does.** Posterior-variance sampling in (t, x) with stage-speed constraint; post-hoc refit with rescaled noise; derivatives of the posterior mean.

**What standard practice requires.** Disclosure of kernel and noise model, a baseline for efficiency claims, uncertainty on derived features.

**Assessment.** The kernel, acquisition rule and post-hoc changes are disclosed, and the paper shows its striped real-time models. Gaps: noise scaling sometimes chosen by eye; no posterior uncertainty on derivatives or boundaries; no baseline; no evidence on how measured values shaped selection.

**Claims affected.** B-04, D-03, F-01, F-03.

**What would close it.** Uncertainty maps, sensitivity of features to the noise factor, replay against a fixed design.

## Topic 6: Replication, consistency and availability

**What the paper does.** One run per signal mode; no data or code statement.

**What standard practice requires.** Stated number of independent films; data and analysis code available.

**Assessment.** Gap. Runs 3 and 4 on the same system differ in maximum d by a factor of three or more (D-02, D-03). No availability statement.

**Claims affected.** D-02, D-03, F-02.

**What would close it.** A repeat film; deposit of patterns, spectra, run logs and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Analysis repeatable | departs | Topic 5 (noise factor) |
| P-3 | Samples and values agree | departs | A-03, F-01, D-03 |
| P-4 | Numbers recomputable | departs | A-03 |
| P-5 | Figures match text | departs | D-04, G-02 |
| P-6 | Separate data are separate | complies | no repeated panel noticed |
| P-7 | Baseline comparison | departs | B-04 |
| P-8 | Alternatives measured | departs | E-10, E-11 |
| P-9 | Independent support for headlines | departs | E-09, A-01 |
| P-10 | Conclusions within results | departs | D-06, G-02 |
| P-11 | Robust to processing | not enough detail to tell | D-03 |
| P-12 | Raw data for headlines | departs | Topic 6 |
| P-13 | Number of films | departs | Topic 6 |
| P-14 | Scatter against noise | not enough detail to tell | D-01, Topic 5 |
| P-15 | Uncertainties | departs | D-03, F-03 |
| P-16 | Calibrations described | complies | A-02; Topic 2 |
| P-17 | Peak assignment and overlaps | departs | C-03, D-05 |
| P-18 | Probe depth | departs | A-04 |
| P-19 | Lengths against images | departs | E-06, E-12 |
| P-20 | Other causes of XANES shift | departs | E-04 |
| P-21 | Time at fixed temperature | departs | E-02 |
| P-22 | Non-adaptive comparison | departs | B-04, F-01 |

## Effect on verdicts

No verdict changed.
