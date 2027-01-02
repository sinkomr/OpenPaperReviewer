# Phase 5: Methods deep-dive

## Topic 1: Referencing, interpolation and extrapolation of the reflectance

**What the paper does.** Rs-d is referenced to the CuBe gasket in the far and mid infrared and to the empty-cell diamond-air interface (Rdia = 0.1667) above; 1600-2650 cm-1 and 0 cm-1 are filled from a Drude-Lorentz fit; x-ray scattering functions are used above the range; KK is corrected for the diamond interface (Sec. II).

**What standard practice requires.** Each step stated, and no conclusion drawn from filled-in regions (unverified judgement).

**Assessment.** Sound in outline: the steps are stated and the filled band is marked in the figures. Gaps: a metal gasket is taken as the reference without a stated reflectance correction; one statement uses 1800 cm-1, inside the filled band (A-05). Calculation by the review: for the diamond-air value, ((2.38-1)/(2.38+1))² = 0.167, which agrees with Rdia.

**Claims affected.** A-01, A-05.

**What would close it.** State the gasket correction and test the KK result against a changed low-frequency extrapolation.

## Topic 2: Drude-Lorentz decomposition

**What the paper does.** One Drude term and Lorentzians L1-L4, L* and a weak mode; reports ωp and the centres of L1 and L3; shows fits at the two end pressures (Figs. 3, 4).

**What standard practice requires.** All parameters with uncertainties, including the Drude width, and a comparison with dc transport, as done for ambient TaIrTe4 in [C-001].

**Assessment.** Gap. The fits to the two end spectra are close. But no scattering rate is reported, the broad L1 (width about 1000-1300 cm-1) overlaps the Drude term down to the cutoff, and error bars appear at one pressure with no stated origin. Values recovered by the review from the plotted Drude curves: γ falls from about 140 to 36 cm-1 (NbIrTe4) and 110 to 36 cm-1 (TaIrTe4); ωp²/(60γ) rises by factors of about 2.2 and 2.6. The high-pressure γ is weakly constrained (34-38 cm-1 fit equally well).

**Claims affected.** B-04, B-05, B-06, B-08, B-10.

**What would close it.** A parameter table for all 12 pressures; fits with alternative decompositions (fixed γ, no L1); dc resistivity under pressure on the same crystals.

## Topic 3: Spectral weight

**What the paper does.** Describes transfer from low to high frequency by eye and from σ1,inter.

**What standard practice requires.** Partial integrals of σ1 against pressure (unverified judgement).

**Assessment.** Gap. Integrals by the review show that above Pc weight falls below 800 cm-1 and rises at 800-2000 cm-1, as the paper says (B-09). The pointwise crossover above Pc is near 550 cm-1, not 800 cm-1 (A-09).

**Claims affected.** A-09, B-08, B-09.

**What would close it.** Plot ∫σ1 against pressure for several cutoffs.

## Topic 4: Pressure conditions, sampling and reversibility

**What the paper does.** CsI medium, ruby scale, 12 pressures from 1.5 to 13.5 GPa; increasing pressure only is shown.

**What standard practice requires.** Pressure uncertainties, number of loadings, release data.

**Assessment.** Gap. None of the three is given. CsI is a solid medium; some non-hydrostatic stress at the top of the range is possible (recollection, not checked in this run), so "hydrostatic" should be read as quasi-hydrostatic. Pc rests on one series per compound as far as the paper shows.

**Claims affected.** A-06, E-01, E-06.

**What would close it.** A second loading with release, ruby line widths, and pressure error bars.

## Topic 5: Density functional calculations

**What the paper does.** PBEsol, relaxed structures, Wannier interpolation, Kubo-Greenwood interband σ1 (Sec. II).

**What standard practice requires.** Stated symmetry and spin-orbit treatment; the calculated quantity that corresponds to the fitted one (intraband plasma frequency).

**Assessment.** Gap. Spin-orbit coupling is not mentioned in the methods although Weyl points and nodal lines are discussed (the Wannier projections and relaxation settings are given; the broadening is not). No intraband ωp, carrier density or competing structure is computed. The van der Waals test is reported without numbers. Sound: the calculation gives smooth trends for both compounds and an interband σ1 of the right magnitude.

**Claims affected.** C-03, C-05, C-06, C-07, F-03.

**What would close it.** State spin-orbit and symmetry; add ωp,intra(P), electron and hole densities, and enthalpies of 1T' and Pmn21.

## Topic 6: Supplement and data availability

**What the paper does.** Points to "Supplemental Material at xxx" and "Fig. S??".

**What standard practice requires.** The supplement supplied; data deposited or a statement.

**Assessment.** Gap. The Raman data, on which the structural null rests, cannot be seen. No data statement.

**Claims affected.** D-01, D-02, D-04, E-02.

**What would close it.** Upload the supplement and deposit spectra.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and fit parameters available | departs | Topics 2, 6 |
| P-2 | Uncertainties on pressure and fits | departs | B-04, B-06; Topics 2, 4 |
| P-3 | Control against smooth evolution | departs | E-01, E-06; Topic 4 |
| P-4 | Processing steps described | complies | A-01; Topic 1 |
| P-5 | Conclusions matched to evidence | departs | E-01, E-03, E-04 |
| P-6 | Text, figures, captions agree | departs | A-09, B-02, C-03 |
| P-7 | Number of samples and runs | not enough detail to tell | Topic 4 |
| P-8 | Claims kept to measured range | departs | A-05, F-02 |
| P-9 | Drude split unique, γ reported | departs | B-05, B-10; Topic 2 |
| P-10 | Spectral weight integrated | departs | B-09; Topic 3 |
| P-11 | Raman and decompression shown | not enough detail to tell | D-01, D-02 |
| P-12 | DFT tests the feature explained | departs | C-05, C-07; Topic 5 |

## Effect on verdicts

No verdict changed in Phase 5; Phase 7 changes are logged in `07_verification.md`.
