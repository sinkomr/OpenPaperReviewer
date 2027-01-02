# Methods deep-dive

## Topic 1: THz emission and the absolute scale

**What the paper does.** Pump at 45° on [001] Rh0.95Ni0.05Si, p-polarized field by EOS in ZnTe; ZnTe optical rectification as reference; FTIR optical constants; τ fixed from the calculation (Results, Methods).

**What standard practice requires.** βτ in physical units with its factors and uncertainty, and an independent τ if β is to be quoted [C-002, C-003].

**Assessment.** Sound: reference in the same geometry and separate FTIR optics. Gap: no βτ values, no budget (Supplementary Note 2 absent), τ taken from theory.

**Claims affected.** D-01, D-02, D-03, E-02, G-02.

**What would close it.** Supplementary Notes 2 and 3; measured or independently bounded τ(ħω).

## Topic 2: Polarization analysis

**What the paper does.** RCP/LCP waveforms (Fig. 2); QWP scan at 2200 nm (ED Fig. 2).

**What standard practice requires.** A QWP scan dominated by the sin 2φ term [C-003].

**Assessment.** Gap: as printed, ED Fig. 2a has zeros at circular polarization; its curve and the fit bars agree with Eq. (1) only if the angle axis is wrong by a factor of two, which Fig. 2b supports. s-polarized data are not shown.

**Claims affected.** C-02, C-01, C-03.

**What would close it.** Corrected axis, raw scan with angle zero stated; scans at other wavelengths (Supplementary Figure 1).

## Topic 3: Samples and ARPES

**What the paper does.** Bridgman crystals of nominal x = 0.05; SX-ARPES of RNS and RhSi at two beamlines (Methods, Fig. 1e).

**What standard practice requires.** Fitted node energies with uncertainty [C-008].

**Assessment.** Sound: bulk-sensitive ARPES and agreement in sign with earlier work on this composition [C-008]. Gap: no fitted energy; Fig. 1e's offset scales unexplained; measured Ni content, handedness of the THz crystal and number of crystals not given.

**Claims affected.** B-01, B-02.

**What would close it.** Energy-distribution fits; composition analysis; handedness.

## Topic 4: First-principles calculation

**What the paper does.** Eqs. (M2)–(M4) on a Wannier Hamiltonian, rigid Fermi level.

**What standard practice requires.** Spin treatment, broadening, temperature, mesh and convergence stated [C-003, C-007].

**Assessment.** Gap: none of these is stated; no spin-degeneracy factor is written and the bands show no spin-orbit splitting, while the literature value for this node is 4β0 [C-003, C-007, C-010].

**Claims affected.** E-01, F-01, F-02, F-03, E-04.

**What would close it.** Recalculation with SOC or an explicit factor 2, with parameters listed.

## Topic 5: Statistics and uncertainty of the spectrum

**What the paper does.** 22 points with error bars in Fig. 3; average quoted without uncertainty.

**What standard practice requires.** Defined error bars, repeat counts, and separate statistical and scale uncertainties.

**Assessment.** Sound: dense wavelength sampling in the plateau; scatter consistent with the bars (χ² = 13.0, 15 degrees of freedom). Gap: bars undefined; no scale uncertainty; no points between 5300 and 6000 nm; pump fluence and linearity not reported.

**Claims affected.** D-03, D-04, C-05.

**What would close it.** Fluence dependence, noise floor, error-bar definition.

## Topic 6: Data and code availability

**What the paper does.** Data on reasonable request; no code statement.

**What standard practice requires.** A repository for the data behind the headline.

**Assessment.** Gap.

**Claims affected.** none.

**What would close it.** Deposit waveforms, reference traces, calculation inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainty on headline quantities | departs | D-03; Topic 5 |
| P-3 | Calibration described | not enough detail to tell | D-01 |
| P-4 | Undoped control | departs | C-05 |
| P-5 | Alternatives measured | departs | C-02, C-03, E-03 |
| P-6 | Processing described | not enough detail to tell | D-02 |
| P-7 | Evidence matches tier | departs | E-02 |
| P-8 | Conclusions match results | departs | G-01, G-02 |
| P-9 | Departure from theory value | departs | E-01, D-03 |
| P-10 | Consistency across paper | departs | B-02, C-02, F-02 |
| P-11 | Number of crystals and repeats | departs | Topic 3 |
| P-12 | Scatter against error bars | complies | D-04; Topic 5 |
| P-13 | τ independent of theory | departs | D-02 |
| P-14 | sin 2φ term in QWP scan | departs | C-02 |
| P-15 | Optical factors per wavelength | not enough detail to tell | D-01 |
| P-16 | Spin counted in quantized value | departs | E-01 |
| P-17 | Calculation parameters stated | departs | F-01; Topic 4 |
| P-18 | Node energy with uncertainty | departs | B-02 |

## Effect on verdicts

No verdict changed.
