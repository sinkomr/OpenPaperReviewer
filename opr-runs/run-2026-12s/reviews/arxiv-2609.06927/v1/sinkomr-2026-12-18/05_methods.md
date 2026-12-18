# Phase 5: Methods deep-dive

Eight topics. Where the paper's practice is sound this is said first. Supplementary Notes 1 to 4 and Figs. S1 to S12 were not supplied, so for items whose method is stated only there the answer is "not enough detail to tell" and not "departs".

## Topic 1: Absolute PLQY and its calibration

**What the paper does.** Reports a PLQY for IX in 34 MoSe2/PEA devices (mean 35.2%), for monolayer MoSe2 (0.6%) and for the WSe2/MoSe2 IX (0.5%) at nominal 1 µW, and as a function of power (Fig. 2c). The method is in Supplementary Note 2 and the "collection efficiency of the home-built PL measurement system" was measured (Author contributions, p. 11); the main text gives neither (pp. 4 to 5, p. 8).

**What standard practice requires.** PLQY is emitted over absorbed photons, with absorption computed or measured for the actual stack and emission collected over all angles, and the monolayer reference measured in a comparable environment and doping state [C-006, C-010]. For a value far above any published IX value the calibration should carry an uncertainty and a check on an emitter of known yield.

**Assessment.** Gap. The measurement is of the right kind and is applied consistently across devices (a strength: the same procedure for IX and monolayer in one device gives a monolayer value, 0.6%, in the usual range). The main text gives no absorption, no collection efficiency, no uncertainty and no check. A cross-check from the plotted spectra shows that PLQY ratios are 3 to 6 times the raw integrated-count ratios in three heterostructures (B-04). The excitation is nominal power, not a density, while PLQY changes by 25% between 0.6 and 1 µW (Fig. 2c).

**Claims affected.** B-02, B-04, B-05, B-06, E-02.

**What would close it.** Supplementary Note 2 with absorption (stack-specific), collection and angular-emission corrections, an uncertainty budget, and a measurement on a reference of known PLQY.

## Topic 2: Choice of comparison samples

**What the paper does.** Monolayer MoSe2 outside the perovskite overlap in the same device serves as the reference (Fig. 2a); a trilayer WSe2/MoSe2/PEA device provides the T/T comparison in the same flake (Fig. 2d); 27 WSe2/MoSe2 devices give the statistics, of which nine had detectable IX (Fig. 2f).

**What standard practice requires.** A control in which the effect should be absent, made the same way as the sample [C-010]; for a claim that a new system beats a class, a reference chosen to be the best of that class.

**Assessment.** Mixed. The same-device monolayer and the trilayer are good designs: they remove device-to-device and flake-to-flake variation, and the disclosure that 18 of 27 WSe2/MoSe2 devices showed no IX is a strength. The gaps: the monolayer lies on SiO2 and the sample on a 65 nm perovskite flake; the WSe2/MoSe2 stacks are not described as hBN-encapsulated or annealed and no twist angle was measured (C-01); adding PEA beneath MoSe2 raises the 1.4 eV IX_T/T peak about four-fold and shifts it by ≈ 30 meV (Fig. 2d: ≈ 350 against ≈ 83 counts), so the trilayer's T/T emission is not that of the bilayer.

**Claims affected.** B-05, C-01, C-02, C-03, C-04.

**What would close it.** An SHG-aligned, hBN-encapsulated, annealed WSe2/MoSe2 reference with its own PLQY and lifetime, and a reference monolayer on a PEA-like dielectric substrate.

## Topic 3: Assignment of the 1.45 eV band to an interlayer exciton

**What the paper does.** PL energy relative to the intralayer exciton, absence in either layer alone, spatial uniformity (Fig. 1b), a power-dependent blueshift (Fig. 2b), PL decay of 43 ± 2 ns (Fig. 1e), PLE with resonances of both layers (Fig. S2, not supplied) and a faint PEA bleach and a faster A-exciton decay in TA (Fig. 1f, g), plus a type-II calculation (Fig. 1c).

**What standard practice requires.** Several concordant signatures and, where possible, a test that distinguishes the interlayer origin from defects, e.g. gate or field tuning or saturation behaviour [C-009, C-004].

**Assessment.** Largely sound. The signatures converge and repeat earlier work on the same class [C-004]; the TA evidence is weak in the main text (faint feature, no PEA-only control shown, one TA structure with hBN on quartz that differs from the PL devices). Uniformity at 1 µm excludes sparse emitters only.

**Claims affected.** A-02 to A-09.

**What would close it.** A PEA-only TA control, a saturation or gate-tuning measurement, and the supplementary PLE.

## Topic 4: Temperature-dependent linewidth and the Huang–Rhys factor

**What the paper does.** Fits FWHM(T) of IX_T/P (80 to 180 K) and IX_T/T (80 to 220 K) with FWHM = 2.36 √S ħω √coth(ħω/2k_BT) (p. 6, Fig. 3e), obtaining S = 18.1 ± 2.6, ħω = 11.3 meV and S = 0.4 ± 0.05, ħω = 29.4 meV.

**What standard practice requires.** A model that includes inhomogeneous broadening, a temperature range reaching below ħω/2k_B, uncertainties on both fitted parameters, and a second determination of S [C-011, unverified]; a benchmark taken from like-for-like measurements [C-001].

**Assessment.** Gap, with a sound core. The observation that IX_T/P broadens by ≈ 57 meV between 80 and 180 K while IX_T/T broadens by ≈ 3 meV is clear and carries information. The model's S·ħω (≈ 0.2 eV) follows from the slope; S then follows from ħω, which only the weak curvature sets (a refit of the plotted points gives 8.5 to 14 meV at 2σ, S ≈ 14 to 25, in this single-mode model), with no uncertainty on ħω given in the paper and no inhomogeneous term. The calculated mode energy (18 to 22 meV) is outside the range the data allow. The benchmark for "weak" coupling misreads the earlier work [C-001].

**Claims affected.** D-07, D-08, D-09, D-10, D-11.

**What would close it.** The linewidth down to 5 to 10 K, a fit with an inhomogeneous term, and the uncertainties on both parameters; an independent S from sidebands or Stokes shift.

## Topic 5: First-principles and ROKS calculations

**What the paper does.** PBE+D3 in VASP on a 19.9 × 8.7 Å supercell (3.6% strain, 2.72 Å spacing), 3 × 3 × 1 k grid for self-consistency, 1 × 1 × 1 for ionic relaxation; ROKS energies and a configuration-coordinate diagram (Fig. 3d); electron and hole densities (Fig. 3c). The Methods list no ROKS entry and Note 4 was not supplied.

**What standard practice requires.** Convergence of localization and relaxation energies with cell size; band alignment from a method beyond PBE or a measurement; benchmarking of the excited-state method for the type of system [C-012, C-007].

**Assessment.** Gap. The use of a localized-state energy surface is the right kind of calculation. The small periodic cell cannot separate localization from cell confinement; ROKS was benchmarked for molecules; the calculated emission energy (≈ 1.0 eV) is not compared with the observed 1.45 eV, nor the mode energy with the fitted one.

**Claims affected.** A-01, D-03 to D-06, D-10, D-11.

**What would close it.** A cell-size series, ROKS details, and a table of calculated against measured emission energy, linewidth and ħω.

## Topic 6: Statistics, selection and reporting

**What the paper does.** 34 MoSe2/PEA and 27 WSe2/MoSe2 devices with nine of the latter detectable; box plots with means (Fig. 2f); single numbers for six other combinations (Fig. 4b); one device for each of Figs. 1, 2a to e and 3e.

**What standard practice requires.** The unit of replication, selection rules, and uncertainty on means (JCGM, [C-010] for PLQY practice); results from "representative" devices identified as such.

**Assessment.** Partly sound. The 34-device distribution is shown with all points, and the 9-of-27 selection is disclosed. Missing: the number of monolayer devices, quartiles beyond the box, an uncertainty on single PLQY values, device counts for Fig. 4b and for Fig. 3e (one device), and the way the shown spectra were chosen.

**Claims affected.** B-04, B-07, B-08, E-02, E-04.

**What would close it.** Device counts per panel, uncertainty on each PLQY, and a statement on how shown devices were chosen.

## Topic 7: Consistency between techniques

**What the paper does.** Reports PLQY (Fig. 2), lifetime (Fig. 1e), linewidth against temperature (Fig. 3e) and calculated energies (Fig. 3d).

**What standard practice requires.** That quantities obtained in different ways agree in scale; PLQY and lifetime combine to a radiative rate.

**Assessment.** Gap in the combination, not in the individual numbers. η = 0.352 and τ = 43 ns give k_r ≈ 8 × 10⁶ s⁻¹ (radiative lifetime ≈ 120 ns), a slow radiative rate that the paper does not use; the same quantity for IX_T/T is missing, so the ratio of radiative rates can be anywhere from about 3 (τ_T = 1.8 ns) to 65 (τ_T = 40 ns) (order of magnitude only: 43 ns is the longer of two decay components and η is a mean over devices). The calculated emission energy (≈ 1.0 eV), mode energy (18 to 22 meV), implied width (≈ 230 meV) and relaxation energy (0.40 eV) disagree with the experimental 1.45 eV, 11.3 meV, 138 meV and ≈ 0.2 eV. Minor numerical differences: the text gives ≈ 150 meV for the 77 K linewidth against ≈ 138 meV at 80 K in Fig. 3e (different devices or powers), "nearly three orders" of power (Fig. 2b spans 2.4), and "two orders" (abstract) against "two to three orders" (introduction) for the IX oscillator-strength reduction.

**Claims affected.** C-04, D-03, D-06, D-10, D-11.

**What would close it.** TRPL of both IX, and the table described in Topic 5.

## Topic 8: Availability of data, code and supplementary material

**What the paper does.** "All data supporting the findings of this study are available within the paper and the Supplementary Materials. Additional data are available from the corresponding authors upon reasonable request." (p. 11). Supplementary Figs. S1 to S12 and Notes 1 to 4 carry the PLQY method, the efficiency-ratio model, the calculation details and several controls; none was available on arXiv.

**What standard practice requires.** A repository or a stated reason, and a description complete enough to repeat the analysis [C-010 for PLQY practice; the FAIR principles and the reproducibility manifesto named in the checklist were not opened].

**Assessment.** Gap. Several headline numbers (PLQY, ratio of 300, S = 18.3) cannot be reproduced from the main text; no data or code identifier is given; the supplementary material was not available with the preprint.

**Claims affected.** A-03, A-07, B-02, B-04, B-06, C-03, C-05, D-05, E-02.

**What would close it.** Depositing the supplement with the preprint and the spectra and calculation inputs in a repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available with identifier | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | Topics 1, 5, 8 |
| P-3 | Uncertainty on headline quantities | departs | Topics 1, 4; B-04, C-03 |
| P-4 | Uncertainty propagated | not enough detail to tell | Topic 1 |
| P-5 | Calibration described | not enough detail to tell | Topic 1 |
| P-6 | Controls where effect absent | departs | Topic 2; A-08, C-01 |
| P-7 | Protection against expectation | departs | Topic 6 (not stated) |
| P-8 | Alternatives tested by measurement | departs | D-10, E-03 |
| P-9 | Processing steps described | not enough detail to tell | Topics 1, 4; Fig. S9 not supplied |
| P-10 | Robustness to processing | not enough detail to tell | Topic 4 |
| P-11 | Evidence proportional to tier 3 | departs | B-04, D-10 |
| P-12 | Independent lines of evidence | departs | D-10, D-03 |
| P-13 | Conclusions match results | departs | D-11, E-04, F-03 |
| P-14 | Values beyond limits discussed | departs | B-04, D-06 |
| P-15 | Same samples and values everywhere | complies | Topic 7 (minor numerical differences) |
| P-16 | Numbers recomputable | departs | B-04, D-06, D-07 |
| P-17 | Figures show what text says | departs | A-07, E-01 |
| P-18 | Separate panels, separate data | complies | Figs. 2a, 2d, 4a show different devices and powers |
| P-19 | Sample size and unit stated | departs | Topic 6 |
| P-20 | Effect sizes with uncertainty | departs | B-04, Topic 6 |
| P-21 | Selection and exclusion disclosed | complies | B-08 (9 of 27); "representative" spectra not described |
| P-22 | Scatter fits measurement | not enough detail to tell | B-07, Fig. 3e |
| P-23 | PLQY with stack-specific absorption and same procedure | not enough detail to tell | Topic 1 |
| P-24 | PLQY at comparable density and doping | departs | B-05, Topic 1 |
| P-25 | IX assignment by more than one tool | complies | A-02 |
| P-26 | Linewidth analysis complete | departs | D-07 |
| P-27 | Calculated emission energy compared; cell-size test | departs | D-04, D-11 |
| P-28 | TA PEA-bleach control and fluence | not enough detail to tell | A-07, A-08 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changes are listed in 07_verification.md.
