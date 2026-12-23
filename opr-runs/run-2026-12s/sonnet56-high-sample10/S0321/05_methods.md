# Phase 5: Methods deep-dive

## Topic 1: triple-axis measurement and resolution

**What the paper does.** Constant-Ef scans on Taipan, open-40′-40′-open, closed-cycle cryofurnace, three temperatures, two paths from (2, 0, 4) (p. 4).

**What standard practice requires.** Convolution of the instrument resolution with the model [C-017]; also a stated final energy, resolution widths and a check for spurious peaks (the reviewer's judgement, no source opened for these).

**Assessment.** Sound in design: both paths are well chosen (the first is within about 1° of transverse, the second exactly longitudinal for standard lattice constants), and three temperatures were measured with identical monitor normalisation. Gap: Ef, resolution widths, mosaic and spurion checks are not given. The longitudinal q = 0.1 peak has a velocity below the transverse one, which may indicate transverse intensity picked up through the resolution.

**Claims affected.** E-01, E-05, D-05.

**What would close it.** State Ef and resolution; show a resolution-convoluted one-phonon simulation for each path.

## Topic 2: peak fitting and background

**What the paper does.** "Resolution-convoluted models" in TasVisAn and InsPy (p. 4); fitted curves in Figs. 1 and 3; parameters in Figs. 2 and 4.

**What standard practice requires.** Line shape, background, number of peaks, constraints and residuals, so that another analyst could reproduce the numbers (core cards C-AVAILABILITY and C-PROCESSING, checklist P-2, P-8, P-9).

**Assessment.** Gap. None of these is stated. Several 650/750 K transverse curves miss the data systematically away from the peaks (Fig. 1b,c). Peaks listed in the legend or text are absent from the parameter plots (650 K, q = 0.2 transverse; CF1 at q = 0.4, 650 K longitudinal), with no exclusion rule. CF1 areas and widths are never shown longitudinally. Error bars are very large at small q and absent on several points. The open square at 4.5×10³ in Fig. 2b is not explained.

**Claims affected.** B-02, C-04, D-05, E-03, E-09.

**What would close it.** A table of all fitted parameters with errors, the model, and one refit with a sloping background.

## Topic 3: separating crystal-field from lattice scattering

**What the paper does.** Assigns peaks by energy, by their movement with q, and by comparison with DFT branches.

**What standard practice requires.** An independent discriminator: |Q| dependence (magnetic form factor against phonon structure factor) in a second zone, a population-weighted CF calculation, or a coupled model [C-012].

**Assessment.** Gap, and the central one. All data come from one zone. No CF spectrum is calculated at the measurement temperatures. At 650–750 K the first excited doublet is almost as populated as the ground doublet, so excited-state transitions (near 7 and 12 meV) must be expected [C-015]. Population alone lowers ground-state transitions only to about 0.7 of their 300 K strength.

**Claims affected.** D-01, D-03, D-07, E-06, E-08, F-05.

**What would close it.** The same scans at a small-|Q| zone, and a CF model (the levels exist for ErFeO3 [C-015]) evaluated at 300, 650 and 750 K.

## Topic 4: DFT phonons

**What the paper does.** VASP GGA+U (PBEsol), U = 5.0 eV (Er) and 4.5 eV (Fe), Phonopy finite displacements (p. 4); branches overlaid on data (Figs. 2a, 4a) and intensity maps (Fig. 5).

**What standard practice requires.** Stated magnetic state, 4f treatment, relaxed lattice and supercell (the reviewer's judgement), and a comparison of calculated with measured branches, as in the worked example [C-012].

**Assessment.** Gap. Those inputs are missing. The calculation is 50–90% above the acoustic peaks measured at 300 K at q = 0.1–0.2 and this is not mentioned. Near q = 0.4–0.5 transversely it agrees to within about 0.3 meV. The structure-factor maps are a useful, sound addition that shows where one-phonon intensity should be weak.

**Claims affected.** E-01, E-05, E-08, F-08.

**What would close it.** Compare calculated elastic constants and zone-centre modes with measured or Raman values.

## Topic 5: temperature as the control variable

**What the paper does.** Treats 300 K as weakly coupled and 650/750 K as strongly coupled.

**What standard practice requires.** Other temperature effects quantified: populations and lifetimes, as the worked example does for its CF intensities [C-012], and lattice expansion and magnetic transitions (the reviewer's judgement).

**Assessment.** Gap. ErFeO3 orders near 620 K [C-016], below both high temperatures, so the Fe exchange field on Er3+ is present at 300 K and essentially gone at 650 and 750 K. The paper states "approximately 670 K" and does not consider the transition. Sample temperature calibration in the cryofurnace at these temperatures is not described.

**Claims affected.** A-07, F-02, F-03, F-04.

**What would close it.** An intermediate-temperature series through T_N, with the CF2 energy at a low-|Q| position.

## Topic 6: uncertainty and significance

**What the paper does.** Error bars in Figs. 2 and 4; no numbers in the text.

**What standard practice requires.** Differences compared with their uncertainties (GUM, core card C-UNCERTAINTY; no source opened for this topic).

**Assessment.** Gap. Claimed dispersion and 300 K narrowing are 1.5–2 standard errors. Three text values (11.8, 11.8, 11.4 meV) do not match the plotted points. Error origin is not stated.

**Claims affected.** C-03, C-04, D-04, D-08, E-07.

**What would close it.** A parameter table and a slope fit with its error.

## Topic 7: availability

**What the paper does.** No data or code availability statement; the fitting packages are cited.

**What standard practice requires.** Raw scans available or deposited (core card C-AVAILABILITY).

**Assessment.** Gap. The data set is small (about thirty scans) and would settle most questions above.

**Claims affected.** None directly.

**What would close it.** Deposit scans, fit scripts and DFT inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 7 |
| P-2 | Analysis repeatable | departs | Topic 2 |
| P-3 | Uncertainty origin stated | departs | Topic 6 |
| P-4 | Uncertainty carried into claims | departs | C-04, D-08 |
| P-5 | Calibration described | not enough detail to tell | Topics 1, 5 |
| P-6 | Uncoupled comparison | departs | Topic 3 |
| P-7 | Alternatives tested | departs | E-06, F-02 |
| P-8 | Processing described | departs | Topic 2 |
| P-9 | Robust to fit choices | not enough detail to tell | Topic 2 |
| P-10 | Evidence for re-emergence | departs | F-05 |
| P-11 | Independent support | departs | F-08, F-09 |
| P-12 | Conclusions match results | departs | F-06, F-07, F-10 |
| P-13 | Values consistent | departs | C-03, D-04, E-07 |
| P-14 | Numbers recoverable | departs | D-06, E-07 |
| P-15 | Figures match text, legends | departs | D-06, D-10, E-07 |
| P-16 | Omitted points disclosed | departs | Topic 2 |
| P-17 | Differences exceed errors | departs | D-08, F-04 |
| P-18 | Anticrossing with correct sign | departs | C-05, D-10 |
| P-19 | CF population calculation | departs | D-01, E-06 |
| P-20 | Magnetic and lattice separated | departs | Topic 3 |
| P-21 | Resolution stated | departs | Topic 1 |
| P-22 | Spurions excluded | not enough detail to tell | Topic 1 |
| P-23 | DFT matches uncoupled phonons | departs | Topic 4 |
| P-24 | DFT inputs stated | departs | Topic 4 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changes are logged in 07_verification.md.
