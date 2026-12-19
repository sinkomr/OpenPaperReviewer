# Phase 5: Methods deep-dive

## Topic 1: Pressure-cell magnetometry and pressure determination

**What the paper does.** An MPMS with "a low-background pressure cell consisting of a CuBe cylinder, a zirconia piston, and a Teflon tube", Daphne oil 7373 as pressure medium (p. 2). Pressures of 0.00 to 1.13 GPa appear in Figs. 4, 5 and 7.

**What standard practice requires.** The pressure is calibrated (manometer such as a superconducting Tc or a calibrated gauge), stated at the temperature of the measurement, with its drop on cooling; the medium is hydrostatic in the range used; the cell background is measured or subtracted for weak signals; the sample mass, orientation and holder are stated. Daphne 7373 is a standard medium; the authors' own earlier work states hydrostaticity to about 1.5 GPa (C-001).

**Assessment.** Gap. The gauge, the pressure at low temperature, the number of cell loadings, the sample orientation and mass, the background treatment and the temperature sweep protocol are not given. The ZFC curves go below zero at the lowest temperatures (Fig. 4a), which points to a remanent field of the magnet or a background offset. The quantities that carry the paper (Tinf1, Tinf2, TC) are temperatures from derivatives and are insensitive to a mass or background scale error; the quantities in Fig. 7(c, d) (Ms changes of 0.6 to 2.5%) and Mr are not.

**Claims affected.** C-01, C-02, C-05, E-03, E-04.

**What would close it.** State the manometer and the pressure at 2 K and 300 K, the number of crystals and loadings, a background measurement of the empty cell, and repeat at least one pressure on a second crystal.

## Topic 2: Identification of the inflection temperatures

**What the paper does.** Tinf1 and Tinf2 are read as local minima of dM/dT of FC data at 0.05 T measured on warming (Figs. 2c, 4a inset, 5). The features are weak: a change of order 10% of the dM/dT range, on noisy traces.

**What standard practice requires.** Numerical differentiation of noisy data needs a stated smoothing or fitting window, and an uncertainty from varying it; a feature to be used as a measure of a pressure coefficient of 20 K/GPa (Tinf2) needs an uncertainty of a few kelvin at most.

**Assessment.** Gap. The shifts reported (Tinf1 -41 K and Tinf2 +23 K) are larger than plausible smoothing effects (B-01, C-01), so the observation stands, but individual values in Fig. 5 (for instance the non-monotonic Tinf1 at 0.57 and 0.85 GPa) cannot be assigned an uncertainty, and the slope comparison to DFT (F-05) needs one.

**Claims affected.** B-01, C-01, F-05.

**What would close it.** The window and procedure, an uncertainty on every point of Fig. 5, and a second derivative analysis (for example of the relaxation or of a fit of M(T) with a model) showing the same temperatures.

## Topic 3: Sample growth and characterisation

**What the paper does.** CVT growth, XRD (00l), STEM, one EDX ratio, M-T and M-H (p. 2-3, Fig. 1); the growth details and Fig. S1 are in the supplementary information (not supplied).

**What standard practice requires.** Composition with an uncertainty and a second method; evidence of phase purity; a sample list that states which crystals were measured where.

**Assessment.** Gap in reporting. The EDX ratio shows Fe about 15% below 3 per Ga (A-02), described as almost stoichiometric. The CVT crystals here differ from the self-flux crystals of [43] that are used for the "intrinsic" argument (G-06). The DFT is for Fe3GaTe2.

**Claims affected.** A-01, A-02, G-06, F-05.

**What would close it.** Composition with uncertainty for each crystal used, stated Fe occupancy in the calculation (or a calculation with Fe vacancies), and the supplementary growth information.

## Topic 4: Plate geometry, anisotropy and domain structure

**What the paper does.** Measures a mm-size plate crystal with strong perpendicular anisotropy with the field along c at 0.05 T, far below the stated saturation field of 0.6 T.

**What standard practice requires.** At fields below the saturation field set by the demagnetising factor, the magnetisation of a plate is domain-limited and sample-shape dependent (Aharoni, C-007); the shape, size and demagnetising correction are stated before the shape of M(T) is interpreted physically.

**Assessment.** Gap. The saturation field of 0.6 T equals μ0Ms = 0.62 T from the paper's own Ms and the crystal density (my calculation, B-02), so the 0.05 T measurements sit in the demagnetisation-limited regime where features of M(T) report on domain structure and on the temperature and pressure dependence of Ms, wall energy and anisotropy (Q about 9). The paper recognises the domain character of the features but then assigns Tinf2 to an interlayer-order onset without separating these effects (D-03).

**Claims affected.** B-02, B-04, D-01, D-03.

**What would close it.** Sample dimensions, M(H) loops at several temperatures across Tinf2, and domain imaging.

## Topic 5: DFT energy mapping

**What the paper does.** PBE+D3, Quantum ESPRESSO, 70 Ry, 12 × 12 × 4 k-points, full relaxation to 0.02 eV/Å at each pressure; ΔE = (E_L-AFM - E_L-FM)/2 for two configurations (p. 2, 8; Fig. 8).

**What standard practice requires.** An energy-mapping analysis uses enough configurations to fix the spin Hamiltonian, states the moments, U and spin-orbit treatment, tests convergence and the functional, and compares relaxed lattice constants with the measured structure (Xiang et al., C-009, metadata only).

**Assessment.** Gap in reporting; the calculation is plausible and internally consistent (Fig. 8d, g agree with each other: 2ΔE = 39 meV against about 0.04 eV, F-01). Not reported: moments, lattice parameters, functional sensitivity, Fe occupancy, comparison of compressibility with experiment.

**Claims affected.** F-01, F-02, F-04, F-05.

**What would close it.** The listed details, a second functional, and the relaxed c(P) against the measured c(P).

## Topic 6: Linking the calculation to the measurement

**What the paper does.** Equates kB Tinf2 with ΔE per interface per cell (p. 8, Fig. 9a).

**What standard practice requires.** An ordering temperature is obtained from the exchange constants by a statistical-mechanical calculation (mean field, Monte Carlo, or a quasi-2D formula that includes the intralayer stiffness; Yasuda et al., C-010, metadata only).

**Assessment.** Gap. The relation is not derived and the result changes by a factor of 3 with the normalisation (F-05, F-06); the pressure slope is 2.7 times the measured one. There is no free parameter, so the figure is a unit conversion plus a plot.

**Claims affected.** F-05, F-06, F-08, D-03.

**What would close it.** A computed ordering temperature from the full set of exchange constants, with the intralayer ones from the same calculation.

## Topic 7: Replication, statistics and consistency

**What the paper does.** One data set per pressure; no replicate crystals are stated; no error bars on Tinf1, Tinf2; small error bars on TC in Fig. 7(d). Values are mutually consistent between text and figures (Tinf1 160 to 119 K, Tinf2 250 to 273 K in text, 251 to 274 K in Fig. 5, TC 349 to 353 K; "36%" recomputes). One reported TC coefficient differs from the authors' earlier study ([43]: +6% over 1 GPa, here +1.1% over 1.13 GPa, G-06).

**What standard practice requires.** Independent samples named, uncertainties on every plotted characteristic temperature, discrepancies with earlier work explained.

**Assessment.** Gap in replication and uncertainty; no internal numerical contradiction found.

**Claims affected.** C-01, C-02, G-06.

**What would close it.** A second crystal and error bars.

## Topic 8: Availability of data, code and supplementary material

**What the paper does.** No data or code statement. Supplementary Secs. S1, S2, S4 and Fig. S1 are cited and were not supplied (not among the arXiv files).

**What standard practice requires.** A data statement or a stated reason (core card C-AVAILABILITY).

**Assessment.** Gap. The film data behind the thickness argument (S2) and the electronic-structure support (S4) cannot be checked.

**Claims affected.** D-06, F-04, A-01.

**What would close it.** A data statement, the supplement, and the M(T) and M(H) curves per pressure.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis described | departs | Topics 2, 5; B-01 |
| P-3 | Uncertainties stated | departs | Topics 2, 7; C-01, A-02 |
| P-4 | Uncertainty carried to comparisons | departs | F-05 |
| P-5 | Pressure calibration | departs | Topic 1 |
| P-6 | Effect sizes with intervals | departs | C-01 |
| P-7 | Alternatives excluded by measurement | departs | D-01, D-03, E-01 |
| P-8 | A control where the effect is absent | departs | D-03, D-06 |
| P-9 | Evidence in proportion for tier-3 claims | departs | D-03, F-08 |
| P-10 | Independent second probe | departs | D-03 |
| P-11 | Conclusions at the strength of results | departs | F-08, G-03 |
| P-12 | Values beyond limits | complies | no value beyond an established limit found |
| P-13 | Same samples and values everywhere | departs | A-02, G-06; Topic 7 |
| P-14 | Recomputable numbers | complies | 36%, 227 K, ratios recompute (F-01, F-05) |
| P-15 | Figures show what text says | departs | B-03 (T'inf1), D-05 (Fig. 9 caption) |
| P-16 | Separate measurements distinct | complies | Fig. 2c and Fig. 4a differ in noise |
| P-17 | Number of independent samples | not enough detail to tell | Topics 1, 7 |
| P-18 | Analysis choices disclosed | departs | Topic 2 |
| P-19 | Scatter in keeping with noise | complies | noisy dM/dT traces; DFT line exact by construction (F-06) |
| P-20 | Steps between raw and plotted data | departs | Topic 1 |
| P-21 | Features robust to processing | not enough detail to tell | B-01, Topic 2 |
| P-22 | Demagnetisation (plate) | departs | Topic 4 |
| P-23 | Blocking picture needs time dependence | departs | D-01 |
| P-24 | DFT exchange mapping details | departs | Topic 5 |
| P-25 | Quasi-2D ordering consistent with scaling | departs | D-03, F-06 |
| P-26 | Novelty and prior work | departs | G-04, G-06 |

## Effect on verdicts

No verdict changed.
