# Phase 5: Methods deep-dive

## Topic 1: Triple-axis scans and fitting

**What the paper does.** Constant-Ef scans on Taipan along one transverse and one longitudinal line from (2,0,4) at 300, 650, 750 K; resolution-convoluted fits (§II; Figs. 1-4).

**What standard practice requires.** A stated model (line shapes, background, fixed parameters), resolution, uncertainties and unstructured residuals; software support for this exists [C-011].

**Assessment.** Gap. The scans resolve the strong TA peak well. The model is not stated, Ef and resolution are not given, and Fig. 1b, c show residuals of one sign over 2-7 and 14-18 meV. "Intensity" and "width" are not defined.

**Claims affected.** A-08 (caveat), B-03, B-04, B-07, B-09, B-10, E-02, E-04.

**What would close it.** One stated background for all scans, a component near 5 meV, residual plots, and a table of parameters.

## Topic 2: Separating CF, phonon and hybrid modes

**What the paper does.** Assigns peaks by energy and q dependence at |Q| near (2,0,4).

**What standard practice requires.** CF intensity falls with |Q| and phonons dominate at high |Q| [C-003]; excited-state CF transitions appear on heating [C-002]; hybridization is shown by a split level or anticrossing against an uncoupled model [C-005, C-010].

**Assessment.** Gap. No second |Q|, no uncoupled model, no anticrossing; the excited-state transition near 7 meV is not considered.

**Claims affected.** B-05, B-11, B-14, C-05, C-08, D-04, E-06.

**What would close it.** Scans at a smaller equivalent |Q|; a fine q grid through the TA/first-CF crossing near q = 0.2.

## Topic 3: Temperature dependence

**What the paper does.** Compares three temperatures and argues that CF peaks should be strongly suppressed.

**What standard practice requires.** Comparison with the Boltzmann population (CF) and Bose factor (phonons).

**Assessment.** Gap. With the levels of [C-001] the ground-state population changes by a factor 0.72 (650 K) and 0.68 (750 K), a moderate change from 300 K (though strong relative to low temperature), which removes the premise of anomalous persistence relative to 300 K. The phonon growth agrees with the Bose factor. Fe magnetic order is lost near 640 K [C-004, preprint] between the first and second temperature, which the paper does not discuss. Temperature calibration and sample stability at 750 K in the cryofurnace are not described.

**Claims affected.** A-03, B-06, B-07, B-10, E-02, E-03, E-07.

**What would close it.** Population-corrected intensities with uncertainties.

## Topic 4: DFT

**What the paper does.** PBEsol+U phonons and simulated intensities (Figs. 2a, 4a, 5).

**What standard practice requires.** Stated supercell and magnetic configuration, and agreement with measured phonons before using the result for assignment (unverified judgement).

**Assessment.** Gap. Functional, U, cutoff and k mesh are stated. Supercell, magnetic state and 4f treatment are not. The calculated acoustic energies are up to 3 meV above the measured ones at q = 0.1-0.3, and the calculation has no CF-phonon term.

**Claims affected.** D-02, C-01, C-04, C-07, C-08.

**What would close it.** Disclosure of the settings, a resolution-convoluted comparison, and a coupled model.

## Topic 5: Consistency of text, figures and labels

**What the paper does.** Five figures, no tables.

**What standard practice requires.** Legends, axes and text that agree.

**Assessment.** Gap. The 650 K, q = 0.2 transverse trace is missing (Fig. 1b); Fig. 4c legend reverses the colours of Fig. 4b; Fig. 5b's axis sign differs from the text; Fig. 4a plots the 10 meV points as CF peaks while the text calls them LA; the 650 K phonon at q = 0.1 is about 1 meV off the other two temperatures; the low-energy part of the q = 0.2 longitudinal scans at 650 and 750 K is not shown; several quoted energies differ from the plotted fits (11.8, 11.4 meV).

**Claims affected.** B-03, B-08, B-15, C-04, C-06, D-03.

**What would close it.** Corrected figures and fitted values in a table.

## Topic 6: Data and code availability

**What the paper does.** No statement; the fitting packages are cited.

**What standard practice requires.** Data for the main results, or a way to get them.

**Assessment.** Gap. Fitted values exist only as plot symbols.

**Claims affected.** none.

**What would close it.** Deposit of scans, fit scripts and DFT inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Detail to repeat analysis | departs | A-08, D-01 |
| P-3 | Uncertainties stated | not enough detail to tell (bars shown, undefined) | Topic 1 |
| P-4 | Resolution and calibration | departs | A-07 |
| P-5 | Control without coupling | departs | E-06 |
| P-6 | Alternatives measured | departs | Topic 2 |
| P-7 | Background and fit model | departs | A-08 |
| P-8 | Robustness to fit model | departs | B-09 |
| P-9 | Independent lines of evidence | departs | E-06, D-02 |
| P-10 | Conclusions match results | departs | E-01 to E-05 |
| P-11 | Text and figures agree | departs | Topic 5 |
| P-12 | Separate panels, separate data | complies (no duplicated trace seen) | Figs. 1, 3 |
| P-13 | Differences against errors | departs | B-04, B-12 |
| P-14 | Magnetic vs phonon by \|Q\| | departs | Topic 2 |
| P-15 | Population factors | departs | Topic 3 |
| P-16 | Anticrossing or model | departs | B-14 |
| P-17 | DFT reproduces phonons first | departs | Topic 4 |

## Effect on verdicts

No verdict changed in Phase 5. Later changes made in Phase 7 are logged in 07_verification.md.
