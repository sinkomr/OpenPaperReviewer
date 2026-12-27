# Phase 5: Methods deep-dive

The reviewer's numerical checks used points and curves taken from the vector drawing of Fig. 3, weighted by the plotted error bars, fitted with a least-squares routine. Structure factors used the Bmmb CIF of Ref. [7] (arXiv:2108.02527 ancillary files) and b(Sr, Fe, O) = 7.02, 9.54, 5.805 fm. Lorentz factor, resolution, absorption and Debye–Waller factors were not modelled.

## Topic 1: Neutron superlattice measurement

**What the paper does.** Elastic scans on a cold triple-axis instrument, kf = 1.30 Å⁻¹, velocity selector (§2; Fig. 3).

**What standard practice requires.** A signal absent from the parent space group, shown against background, with a temperature dependence and exclusion of magnetic and spurious origins.

**Assessment.** Sound. The peak is strong, commensurate, temperature dependent and persists far above T_N. Flat through the magnetic transitions.

**Claims affected.** C-01, C-07, C-08.

**What would close it.** Optional: data above T_CO.

## Topic 2: Momentum resolution and correlation lengths

**What the paper does.** Calls in-plane widths resolution-limited; converts L widths with ξ = 1/FWHM.

**What standard practice requires.** A measured or calculated resolution and a stated definition of correlation length (P-4, P-17).

**Assessment.** Gap. No resolution is given; the definition differs by up to a factor of about three from another common one and from the number in Ref. [7].

**Claims affected.** B-02, C-03, C-04, C-09.

**What would close it.** Bragg-peak widths and a deconvolved fit with the definition stated.

## Topic 3: Structural modelling of the L dependence

**What the paper does.** Eq. 1 (free amplitudes) and Eq. 2 (one sin² with a weighted mean distance); no Bragg-intensity calculation is shown; no mention of orthorhombic twins.

**What standard practice requires.** A structure factor built from scattering lengths and positions, both twin domains, and comparison with the data with stated fit quality (P-15, P-16; Ref. [7] as the source of positions and twin ratio [C-001]).

**Assessment.** Gap. In Ref. [7]'s positions only displaced atoms (essentially oxygen) contribute; Eq. 2 weights all atoms, including undisplaced Sr and Fe. For near-equal twins the published positions do not reproduce the measured ratios either as Bragg peaks or as a single bilayer (a free twin ratio improves the Bragg fit but does not describe the scan), so the data carry structural information that the paper has not yet extracted.

**Claims affected.** D-02, D-05, D-06, D-07, D-08.

**What would close it.** A refinement of oxygen displacements and twin ratio against the L scan, with more (H, K) positions.

## Topic 4: Order-parameter fit and temperature coverage

**What the paper does.** Eq. 3 above 205 K; neutron data to 315.6 K.

**What standard practice requires.** Data through the transition, or the fit-window dependence of the extrapolated value (P-3, P-5).

**Assessment.** Gap, partly acknowledged. T_CO runs from about 321 to 333 K with the lower fit limit (150 to 270 K). Offsetting the intensities by ±1300 counts (background treatment, unstated) moves T_CO by about 1 K.

**Claims affected.** C-06, C-10.

**What would close it.** Scans from 320 to 350 K.

## Topic 5: Resonant x-ray spectra

**What the paper does.** L scans at 15 energies or more and energy scans at three reflections; no corrections described.

**What standard practice requires.** Absorption and fluorescence treatment before quantitative use, and model calculations for site assignments (P-18, reviewer's judgement).

**Assessment.** Sound for the qualitative statement that the spectra depend strongly on energy; gap for attributing features to valence and symmetry. A rising background above the edge is visible and not discussed.

**Claims affected.** B-06, B-08.

**What would close it.** Corrected spectra and resonant structure-factor calculations.

## Topic 6: Relation to the earlier work

**What the paper does.** Presents the structural question as open after x-ray work.

**What standard practice requires.** An accurate statement of what earlier work measured.

**Assessment.** Gap. Ref. [7] used neutron Larmor diffraction and reported an orthorhombic distortion [C-001]. The new element here is the neutron observation of the superlattice reflections.

**Claims affected.** A-03, A-04, C-05.

**What would close it.** Revised abstract and §1, §4.

## Topic 7: Availability and reproducibility

**What the paper does.** Points to ILL and OPARA datasets; describes fits briefly.

**What standard practice requires.** Deposited data and enough analysis detail to repeat (P-1, P-2).

**Assessment.** Data: sound as stated (repositories not opened). Analysis: gap — fitted amplitudes, χ², the d/c = 0.0858 construction, the temperature of Fig. 3(b), counting times and crystal details are not given.

**Claims affected.** D-01, D-02, D-05.

**What would close it.** A parameter table and short analysis description.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data deposited | complies | Topic 7 |
| P-2 | Analysis reproducible | departs | Topic 7; D-01, D-02 |
| P-3 | Uncertainties and model systematics | departs | C-06, D-05 |
| P-4 | Resolution given | departs | Topic 2 |
| P-5 | Signal absent where expected | not enough detail to tell | C-10; x-ray data do, neutron data stop at 315 K |
| P-6 | Alternatives excluded | complies | C-01, C-07 |
| P-7 | Processing described | departs | Topic 5 |
| P-8 | Conclusions traceable | departs | D-07, D-08 |
| P-9 | Independent lines of evidence | complies | C-01, B-09 |
| P-10 | Consistent with text and cited work | departs | A-04, C-05 |
| P-11 | Derived numbers recompute | complies | C-03, C-06, D-05; Eq. 2 excepted (D-02) |
| P-12 | Figures match text | complies | C-02 |
| P-13 | Crystals and repeats stated | departs | A-09; one crystal implied, not described |
| P-14 | Scatter and fit quality | departs | D-01 |
| P-15 | Calculated nuclear structure factor | departs | Topic 3 |
| P-16 | Twin domains | departs | B-01, Topic 3 |
| P-17 | Definition of correlation length | departs | C-03 |
| P-18 | REXS corrections | departs | B-06, B-08 |

## Effect on verdicts

No verdict changed.
