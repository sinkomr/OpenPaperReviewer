# Methods deep-dive

## Topic 1: Polarised Raman geometry and what it can measure

**What the paper does.** Parallel-polarised backscattering with E along b (HO) or c (VO); temperature fits of the same labelled modes in each (Figs. 7, S4d, Tables S2-S3).

**What standard practice requires.** Polarisation enters Raman scattering through the Raman tensor and sets intensity [C-016]. A given zone-centre mode, in a fixed scattering geometry, has one frequency and width.

**Assessment.** The mode symmetry analysis (Fig. S2) is sound. The use of HO/VO differences in ω(T) as directional coupling and anharmonicity is a gap: the two orientations disagree by 10 cm-1 for N3 at 3.5 K while agreeing within 1 cm-1 at 300 K, which points to peak identification.

**Claims affected.** E-02, E-04, E-05, E-06, F-03, F-04.

**What would close it.** Joint HO/VO fits with shared positions and widths, raw spectra in the 35-65 cm-1 window, and momentum-resolved probes for directional coupling.

## Topic 2: Peak fitting

**What the paper does.** Lorentzian and BWF fits; no statement of background, fit windows, number of peaks, spectral resolution or how error bars were obtained.

**What standard practice requires.** Stated, reproducible fit choices and a test that features survive them (card C-PROCESSING).

**Assessment.** Gap. It matters most for N3 (Figs. S3a, S5a) and the VO 250 cm-1 data (Fig. 5c). The high-frequency normal modes (Fig. 6) are well separated and their fits are credible.

**Claims affected.** D-01, D-02, D-03, E-02, E-09, E-10.

**What would close it.** Fit parameters for every peak in each window, and a model comparison for the 35-65 cm-1 region.

## Topic 3: Temperature models and reporting

**What the paper does.** Anharmonic decay and a tanh e-ph term (p. 9-10).

**What standard practice requires.** The expression fitted is the one printed; the decay form carries (1+2n) and higher-order terms matter in some cases [C-012].

**Assessment.** Gap: N3 and N6 curves follow (1+2n), N14-N19 follow n, the printed width law has the wrong sign for positive δ', and δ' uncertainties (e.g. 1.24±3.21) exceed the values for N14. The N3 and N6 curves do reproduce from the tabulated parameters.

**Claims affected.** D-06, E-02, E-06.

**What would close it.** One stated convention and a refit.

## Topic 4: First-principles calculations

**What the paper does.** PBE, 400 eV, 4×16×3 mesh, DFPT on a 1×2×1 supercell, band structure and Fermi surface.

**What standard practice requires.** Frequencies are exact only at q points commensurate with the supercell [C-011]; convergence of soft modes with k mesh and smearing; an electron-phonon calculation where coupling is claimed [C-013].

**Assessment.** The band structure and Γ-point mode list are reasonable. Gaps: no convergence tests, no spin-orbit statement, no eigenvectors, no e-ph calculation, and the path does not show a minimum near 0.483 b*.

**Claims affected.** B-05, B-06, B-07, F-01, F-02.

**What would close it.** Dispersion to (0,1,0) with a denser supercell, smearing and mesh tests, and mode-resolved linewidths.

## Topic 5: Sample characterisation, transport and heat capacity

**What the paper does.** XRD, HRTEM, EDX, R(T) along b and Cp.

**What standard practice requires.** Enough to identify the phase and Tc.

**Assessment.** Sound for identification and Tc. The number of crystals measured by Raman, laser power and heating test are not given; heating at low temperature could shift weakly absorbing modes.

**Claims affected.** A-01, A-02, A-03, E-02.

**What would close it.** Laser power, spot size, a power-dependence test, and the sample count.

## Topic 6: Data availability

**What the paper does.** No availability statement.

**What standard practice requires.** Spectra and fit outputs available (card C-AVAILABILITY).

**Assessment.** Gap. The SI shows spectra only as stacked images.

**Claims affected.** D and E groups.

**What would close it.** Deposit raw spectra, fit tables and DFT input files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis available | departs | Topic 6 |
| P-2 | Uncertainties on headline values | departs | E-04, E-06; fit errors given, ratios not |
| P-3 | Frequency calibration and resolution | not enough detail to tell | Topic 2 |
| P-4 | Control where effect absent | departs | E-02, E-05 |
| P-5 | Alternatives tested | departs | D-03, E-10, F-02 |
| P-6 | Fitting choices stated | departs | Topic 2 |
| P-7 | Evidence against size of claim | departs | F-02, F-04 |
| P-8 | Conclusions match results | departs | F-01, F-06, A-05 |
| P-9 | Consistent values across paper | departs | C-02, D-05, E-01, E-11 |
| P-10 | Recomputable ratios and curves | departs | C-01, D-06, E-04 |
| P-11 | Sample and repeat numbers | departs | Topic 5 |
| P-12 | Scatter against error bars | not enough detail to tell | Figs. 6, S4d; error bar origin unstated |
| P-13 | Polarisation sets intensity only | departs | E-02, E-05 |
| P-14 | Laser heating excluded | not enough detail to tell | Topic 5 |
| P-15 | Anharmonic model as stated | departs | D-06 |
| P-16 | Comparable coupling quantity | departs | E-02, E-03 |
| P-17 | Fano separated from overlap | departs | E-10 |
| P-18 | Commensurate q and convergence | departs | B-05, B-06 |
| P-19 | Instability at measured q | departs | B-05 |
| P-20 | Coupling calculated | departs | F-01 |

## Effect on verdicts

No verdict changed.
