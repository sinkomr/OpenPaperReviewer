# Methods deep-dive

## Topic 1: Reflectivity referencing and range
**What the paper does.** Bruker 70v/80v, near-normal incidence, in situ gold overcoating [10], cold finger (Sec. II).
**What standard practice requires.** This is the method of Homes et al. [C-015].
**Assessment.** Sound in method; gap in reporting: no reflectance uncertainty, resolution, polarizer or low-frequency limit (deposited files start at 49-125 cm⁻¹, differing between files).
**Claims affected.** A-02, C-05, D-02, D-04.
**What would close it.** State δR, the polarizer extinction and the measured range per temperature.

## Topic 2: Extrapolation, splicing and Kramers-Kronig
**What the paper does.** Hagen-Rubens below, ellipsometry to 5 eV, x-ray scattering functions above [C-010].
**What standard practice requires.** Positivity of σ1 and a check against dc transport [C-012].
**Assessment.** Gap: σ1 is negative in parts of the extrapolated region [C-016]; room-temperature data are appended above 15 000 cm⁻¹; no dc comparison.
**Claims affected.** A-03, C-02, C-05.
**What would close it.** Join frequency, density, sum rules, and σ1(ω→0) against 1/ρdc.

## Topic 3: Consistency between optics and transport
**What the paper does.** States Eq. (2) and asserts consistency (p. 3).
**What standard practice requires.** A numerical comparison [C-012].
**Assessment.** Gap, the largest in the paper. Using the paper's ωp and the ħ/τ read from Fig. 3:

| T (K) | a: ρdc / ρoptical | c: ρdc / ρoptical |
|---|---|---|
| 10 | 0.87 | 1.70 |
| 50 | 1.34 | 2.58 |
| 100 | 1.85 | 3.75 |
| 150 | 2.12 | 4.14 |
| 200 | 2.28 | 4.19 |
| 250 | 1.82 | 4.12 |
| 300 | 1.20 | no c fit |

ρoptical = 60 × ħ/τ[cm⁻¹] / ωp² (Ω cm); 1 meV = 8.066 cm⁻¹; ρdc from the deposit [C-016].
**Claims affected.** C-05, B-02.
**What would close it.** Same-crystal measurements and a dc-constrained fit.

## Topic 4: Transport and Hall analysis
**What the paper does.** Four-contact ρ and RH; single-band n.
**What standard practice requires.** Geometry uncertainty; two-band analysis for a compensated metal [C-007, C-008].
**Assessment.** Qualitative behaviour sound; absolute c-axis value and n are not secured. Xu et al. report a lower ρc [C-001].
**Claims affected.** B-02, B-05, B-06.
**What would close it.** Montgomery or microstructured geometry; ρxy(B) fits.

## Topic 5: Drude-Lorentz modelling and phonons
**What the paper does.** One Drude term plus many Lorentzians; fit parameters not tabulated.
**What standard practice requires.** Tabulated parameters and uncertainties.
**Assessment.** Fits overlay the data well in Fig. 3(a),(c) (sound); uncertainties are a uniform ±5 meV without origin; the factor-group counts are wrong.
**Claims affected.** C-04, C-06, D-03, D-04, E-05.
**What would close it.** A parameter table and corrected symmetry analysis.

## Topic 6: DFT and dimensionality
**What the paper does.** PBE+SOC optics with broadening and an added Drude term; visual comparison.
**What standard practice requires.** Stated inputs and feature assignment [C-013]; a test that discriminates between dimensionalities.
**Assessment.** Agreement of peak positions is a real strength. Gap: no b-axis data, no comparison model, no decomposition.
**Claims affected.** E-02, E-06, F-02, F-03, F-04, F-05.
**What would close it.** b-axis measurement, calculated plasma-frequency tensor, interlayer-decoupled comparison.

## Topic 7: Data availability
**What the paper does.** Zenodo deposit [C-016].
**What standard practice requires.** Data for every figure.
**Assessment.** Largely sound and it allowed this review to recompute; c-axis 300 K, fit parameters and inputs are missing.
**Claims affected.** F-06.
**What would close it.** Add the missing files and units.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | sample characterization shown | departs | A-01 |
| P-2 | reflectance uncertainty | departs | Topic 1; C-03 |
| P-3 | extrapolation and positivity | departs | Topic 2; A-03 |
| P-4 | transport geometry, Hall | departs | Topic 4 |
| P-5 | discriminating dimensionality control | departs | Topic 6 |
| P-6 | fit parameters, uncertainties | departs | Topic 5 |
| P-7 | optics against dc | departs | Topic 3 |
| P-8 | symmetry and selection rules | departs | D-03, D-04 |
| P-9 | text, figures, sources agree | departs | A-04, A-06, E-03 |
| P-10 | DFT inputs and assignment | not enough detail to tell | Topic 6 |
| P-11 | multiband consistency | departs | B-05, E-05 |
| P-12 | data for every figure | departs | Topic 7 |

## Effect on verdicts
No verdict changed.
