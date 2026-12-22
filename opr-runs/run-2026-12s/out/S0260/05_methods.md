# Methods deep-dive

## Topic 1: HHG detection and cutoff
**What the paper does.** Reflection-geometry spectra corrected for mirrors, grating and detector (App. C); fine wavelength scans near 4 eV with a second laser (SI Sec. 4).
**What standard practice requires.** Show the chain can detect above the claimed ceiling; consider competing cutoff causes [C-006].
**Assessment.** Largely sound; the wavelength scans are a good test. Gap: no reference emitter above 4 eV, and UV escape depth is not discussed.
**Claims affected.** B-03, B-06.
**What would close it.** Spectrum from a reference crystal emitting above 4 eV in the same setup.

## Topic 2: Pump-probe design and dose
**What the paper does.** 3.1 eV pump, b-polarized, 150 um spot against a 60 um drive spot, 300 fs delay; dose from Eq. S8 (App. C, SI Sec. 11).
**What standard practice requires.** Absorbed dose verified against fluence; pumped linear optics accounted for (reviewer's judgement, no benchmark source).
**Assessment.** The spot ratio and delay are sound. Gaps: absorbed energy versus fluence not measured; drive in-coupling and harmonic escape of the pumped state not corrected; App. B does not describe the ellipsometry behind R and depth; a "shortpass" dichroic with a 414 nm edge would pass 400 nm light, so the description needs checking.
**Claims affected.** C-02, E-03, E-04, C-06.
**What would close it.** Absolute absorption versus fluence and pumped-state optical constants.

## Topic 3: Reflectivity analysis
**What the paper does.** 1.65-2.4 eV window, linear background plus skew Gaussian(s); single-peak chi2; R at the equilibrium peak (SI Sec. 9).
**What standard practice requires.** Both models with goodness of fit and uncertainties; features away from the window edge (reviewer's judgement, no benchmark source).
**Assessment.** Gap. No two-peak chi2 or parameters; lower feature at the edge; upper step near the point scatter; probe spot not stated, so the fluence scale shared with HHG cannot be checked.
**Claims affected.** D-02, D-03, D-07, E-05.
**What would close it.** Wider window, denser fluence grid, dielectric-function fits.

## Topic 4: Uncertainty, replication and data
**What the paper does.** No error bars on yields, F* or enhancement; repeat count not stated; data and code on request.
**What standard practice requires.** Stated uncertainties and replication; deposited data (reviewer's judgement, no benchmark source).
**Assessment.** Gap. Curves are smooth and internally consistent, so the large effects (several-fold) do not depend on it; F* and the differences in fitted tau do.
**Claims affected.** D-02, E-04.
**What would close it.** Repeat scans, error bars, repository.

## Topic 5: Cluster simulations
**What the paper does.** ED on 12 sites; size test on unpumped current (Fig. S19); semiclassics and SBE as auxiliaries.
**What standard practice requires.** Size convergence for the reported observables and matched dose (reviewer's judgement, no benchmark source).
**Assessment.** The semiclassical and SBE controls are useful. Gap: pumped observables not size-tested; A0 not mapped to density; no dephasing in ED; 1D only.
**Claims affected.** F-03, F-05, F-06, F-07, G-01.
**What would close it.** L = 14, 16 pumped runs; densities; a 2D check.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code | departs | Topic 4 |
| P-2 | Uncertainties | departs | Topic 4 |
| P-3 | Calibration | not enough detail to tell | Topic 2 |
| P-4 | Controls, alternatives | departs | E-03, E-05, D-04 |
| P-5 | Processing robustness | departs | Topic 3 |
| P-6 | Proportionate evidence | departs | D-07, G-01, F-07 |
| P-7 | Abstract matches results | departs | G-01, G-02, B-06 |
| P-8 | Consistency | departs | B-05, C-01, D-01 |
| P-9 | Recomputation | departs | A-02, A-03 comply; C-06, B-07 |
| P-10 | Sample count and choices | departs | Topic 4 |
| P-11 | Cutoff artefacts | complies | B-03, Topic 1 |
| P-12 | Separating pump effects | departs | Topic 2 |
| P-13 | Splitting statistics | departs | Topic 3 |
| P-14 | Finite size and dose mapping | departs | Topic 5 |

## Effect on verdicts
No verdict changed.
