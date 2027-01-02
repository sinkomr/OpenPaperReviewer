# Methods deep-dive

## Topic 1: Samples, composition and controls

**What the paper does.** Commercial crystals of nominal ZrTe2.985Se0.015; supplier XRF; magnetization and pump-probe on one crystal, STM and Raman on others (Experimental Section; Sec. 2.1). No Se-free crystal is measured.

**What standard practice requires.** A control in which the effect should be absent, ideally same source and same setup (C-CONTROLS). Se-free ZrTe3 can show bulk superconductivity up to 4 K after disorder-inducing high-temperature growth [C-003].

**Assessment.** Gap. Without a parent control and without a reported composition analysis, Se substitution, Te deficiency and growth disorder are not separated. Using one crystal for magnetization and pump-probe is sound.

**Claims affected.** A-02, A-03, A-08, C-05, F-04, G-03.

**What would close it.** Parent crystals from the same growth route measured identically; analysed Se and Te contents.

## Topic 2: Magnetometry

**What the paper does.** ZFC and FC in an in-plane field, uncorrected for demagnetization, with the onset defined at a very small signal (Sec. 2.1, p. 19).

**What standard practice requires.** A demagnetization estimate from the sample shape before comparing with perfect screening [C-020]; a thermodynamic measurement for bulk superconductivity.

**Assessment.** Sound in showing ZFC and FC and in declining to quote a volume fraction. Gap: -1.32 exceeds -1 and no dimensions are given.

**Claims affected.** A-01, A-04.

**What would close it.** Crystal dimensions and N; specific heat.

## Topic 3: STM, CDW analysis and tunneling

**What the paper does.** Fourier filtering (0.025 nm^-1), defect counting in three fields, normal and superconducting tips; states that filtering can create features.

**What standard practice requires.** Resolution finer than the length scale tested; reference spectra to assign a suppression; stated selection criteria.

**Assessment.** Sound: the Nb-tip reference on Ag(111) and the refusal to call filtered features dislocations. Gap: 5 nm resolution against 4.2 nm defect spacing; no reference spectrum for the CDW suppression.

**Claims affected.** B-02 to B-05, B-10, C-01, C-02, F-03.

**What would close it.** High-resolution lock-in phase and amplitude maps with an injected-signal test; spectra above TCDW.

## Topic 4: Time-resolved reflectivity and the parent comparison

**What the paper does.** Damped-cosine fits with bootstrap errors; Fourier weight and synthetic-signal tests; mean-field fits to this crystal and to published parent data.

**What standard practice requires.** Matched polarization, fluence and analysis for comparisons between samples, with both sets of uncertainties [C-002]; frequency and damping reported together [C-021].

**Assessment.** Sound: frequency, damping and fluence dependence are examined and the visibility limit is tested. Gap: probe polarization is not stated; parent error bars (undefined in the source, and larger than its scatter) are dropped; the 50 K value in Fig. 5d,e disagrees with the text.

**Claims affected.** E-02, E-03, E-04, E-05.

**What would close it.** A parent temperature series on the same setup; corrected 50 K value.

## Topic 5: Raman fitting

**What the paper does.** Bose-corrected spectra, Lorentzian and Fano lines, anharmonic references fitted above 125 K, alternative line shapes (p. 20; Fig. 4).

**What standard practice requires.** Stated fit model, robustness to line shape, heating calibration.

**Assessment.** Sound for the large mode-selective narrowing. Gap: heating not calibrated; a small step and a peak-height curve are read more finely than the scatter supports.

**Claims affected.** D-04, D-05.

**What would close it.** Stokes/anti-Stokes temperature check; finer temperature steps; integrated weights.

## Topic 6: First-principles calculations

**What the paper does.** PBE+U, 48-atom cells; states the dense-defect limitation and unmatched k meshes.

**What standard practice requires.** Matched numerical settings and a check of U sensitivity.

**Assessment.** Largely sound and candid about scope; k-mesh effect on the apex energy not quantified.

**Claims affected.** C-03, C-04, C-06.

**What would close it.** Matched k meshes and a U scan.

## Topic 7: Data, code and supplement

**What the paper does.** Data on request; Supporting Information referred to but not in the preprint.

**What standard practice requires.** Deposited data and code, supplement with the preprint.

**Assessment.** Gap: several checks rest on material that could not be seen.

**Claims affected.** B-03, B-04, C-07, E-07 and parts of B-10.

**What would close it.** Post the Supporting Information and deposit data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data, code availability | departs | Topic 7 |
| P-2 | Uncertainties carried through | departs | A-08, E-03, E-04 |
| P-3 | Parent control | departs | Topic 1; A-02 |
| P-4 | Guard against expectation | not enough detail to tell | C-01 |
| P-5 | Alternatives measured | departs | F-03, F-04 |
| P-6 | Processing described | complies | Topics 3-5 |
| P-7 | Unprocessed data shown | complies | Figs. 2a, 4a, 5a |
| P-8 | Robust to processing | not enough detail to tell | SI missing |
| P-9 | Conclusions match results | departs | F-04, G-03 |
| P-10 | Values beyond limits | departs | A-04 |
| P-11 | Same values everywhere | departs | B-07, E-02, A-07 |
| P-12 | Numbers recompute | departs | B-07 (others reproduce) |
| P-13 | Figures match text | departs | E-02 |
| P-14 | Sample numbers, effect sizes | departs | one crystal per technique |
| P-15 | Scatter and analysis choices | departs | D-04 |
| P-16 | Demagnetization | departs | A-04; stated as uncorrected |
| P-17 | Matched pump-probe comparison | departs | E-03, E-04 |
| P-18 | Frequency and damping together | complies | E-02, E-06 |
| P-19 | Resolution against defect spacing | departs | B-10 |

## Effect on verdicts

No verdict changed.
