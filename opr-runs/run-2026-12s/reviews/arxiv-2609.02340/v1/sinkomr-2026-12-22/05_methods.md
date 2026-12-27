# Phase 5: Methods deep-dive

## Topic 1: multi-Gaussian decomposition of room-temperature PL

**What the paper does.** Six Gaussians are fitted to broad spectra (Figs. 1d, 1e, 4e), then amplitudes, positions and widths are followed against power and strain.

**What standard practice requires.** A stated reason for the number of components, the constraints, uncertainties and residuals; the earlier studies of this system show four components at 5 K [C-002] and three peaks at room temperature [C-003].

**Assessment.** Gap. No constraint, uncertainty or alternative count is given. The unstrained Fig. 4e band has no visible structure but is assigned six components, four of which share one width.

**Claims affected.** C-01, D-04, G-01, G-02.

**What would close it.** Second derivatives, residuals against 3–7 components, a table of constraints and parameter uncertainties.

## Topic 2: strain generation and calibration

**What the paper does.** A blunted tip (about 400 nm apex) indents the bilayer on PDMS; strain percentages label Fig. 4.

**What standard practice requires.** A stated mechanical model or measurement linking displacement to strain, including both components; the cited indentation study uses finite-element modelling [C-004].

**Assessment.** Gap. The main text does not say how strain is obtained; no values are given for Fig. 1c or 2. The collection area (100×, 0.8 NA, spot of order 0.9 µm at 1.2–1.3 µm emission, estimated as 0.61 λ/NA) exceeds the tip apex, so unstrained material contributes.

**Claims affected.** F-03, F-05, F-06, H-02.

**What would close it.** Supplementary Sections IX and X, a contact simulation and spatial PL maps under indentation.

## Topic 3: power dependence and excitation conditions

**What the paper does.** CW 594 nm, 1.3–670 µW, saturation fit (Eq. 1).

**What standard practice requires.** Fit range, uncertainties, excitation density and a heating control.

**Assessment.** Gap. No spot size or density is stated; 670 µW into a spot of roughly 0.5–1 µm is of order 10^5 W/cm² on a polymer. Heating is not addressed. Powers used in Figs. 1 and 4 are not stated.

**Claims affected.** D-02 to D-07, D-09.

**What would close it.** Density per moiré cell, pulsed or chopped excitation at equal peak power, a low-energy-side temperature check.

## Topic 4: modelling

**What the paper does.** DFT potential (GPAW, optB88-vdW) with registry strains from ref. 46 [C-008]; linear cascade rate equations; Lorentzian sum with γ = 40 meV and an energy offset.

**What standard practice requires.** Stated parameters and predictions compared quantitatively with data.

**Assessment.** Sound: the DFT settings are stated in enough detail to repeat. Gap: cut-off, coupling, rates and pump vector are not in the main text; the equations are linear; only the lowest calculated energies match; γ exceeds the fitted widths of the dominant component.

**Claims affected.** E-01 to E-05, F-06.

**What would close it.** Parameter table, non-linear occupancy terms, level assignment.

## Topic 5: controls, replication and alternatives

**What the paper does.** Two stacking types; reversibility series; drift mapping mentioned.

**What standard practice requires.** A non-moiré control under identical indentation and a stated number of samples.

**Assessment.** Sound: the loading–unloading series (Fig. 4a) argues against damage. Gap: no monolayer or large-twist control, number of samples unstated, reproducibility only in the supplement.

**Claims affected.** B-03, B-05, C-01, F-05.

**What would close it.** Large-twist bilayer control and several spots and samples.

## Topic 6: consistency between data sets

**What the paper does.** R-type spectra appear in Fig. 1e and Fig. 4; H-type in Figs. 1c, 1d, 2.

**What standard practice requires.** One account of each sample's spectrum at a given condition.

**Assessment.** Gap. R-type maximum-strain X3 is near 0.994 eV in Fig. 1e and 0.948 eV in Fig. 4e. The caption of Fig. 1 says both spectra in (d, e) are from panel (c), which is H-type only. The H-type band does not shift on indentation (Fig. 1c) although the R-type band does (Fig. 4b).

**Claims affected.** C-01, F-05.

**What would close it.** Identify sample, spot and strain for every panel.

## Topic 7: availability

**What the paper does.** No data or code statement; supplement not provided.

**What standard practice requires.** Data and code access or a reason.

**Assessment.** Gap.

**Claims affected.** A-01, B-05, D-08, E-03.

**What would close it.** Deposit spectra, fit scripts and model code, and post the supplement.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 7 |
| P-2 | Code or repeatable description | departs | Topic 7; E-03 |
| P-3 | Uncertainties on quantities | departs | D-04; G-01 |
| P-4 | Propagated uncertainties | departs | only 1/S has bars; D-04 |
| P-5 | Calibrations described | departs | Topic 2 |
| P-6 | Control without effect | departs | Topic 5 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 1 |
| P-8 | Alternatives measured | departs | C-01; D-06; G-04 |
| P-9 | Processing described | departs | Topic 1 |
| P-10 | Unprocessed data shown | complies | raw spectra shown in Figs. 1–4; A-04 |
| P-11 | Features survive fit choices | not enough detail to tell | Topic 1 |
| P-12 | Evidence proportional | departs | B-03; D-09 |
| P-13 | Conclusions match results | departs | E-04; H-02 |
| P-14 | Values against limits | departs | E-01 |
| P-15 | Same samples and values | departs | Topic 6 |
| P-16 | Numbers recomputable | complies | wavelength conversion and moiré period agree; F-05, A-02 |
| P-17 | Figures show what text says | departs | B-02; G-01 |
| P-18 | Separate panels differ | complies | no duplicated traces seen; Figs. 1, 4 |
| P-19 | Number of samples | departs | B-05 |
| P-20 | Effect sizes with uncertainty | departs | F-02; G-02 |
| P-21 | Data selection disclosed | departs | representative series only; Topic 5 |
| P-22 | Scatter fits measurement | not enough detail to tell | Fig. 2b and 4b scatter is small; no noise model |
| P-23 | Component number justified | departs | Topic 1 |
| P-24 | Saturation analysis discriminates | departs | D-06 |
| P-25 | Strain mechanics | departs | Topic 2 |
| P-26 | Collection area against strained area | departs | Topic 2 |
| P-27 | Model against data | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
