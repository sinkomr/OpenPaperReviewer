# Phase 5: Methods

## Topic 1: Growth and sample record

**What the paper does.** Bridgman growth of pure and Th-doped BaF2 in a 6 mm graphite crucible, 0.8 mm/h, PbF2 scavenger (§2.1, §3.1).

**What standard practice requires.** Charge mass and composition including additive, atmosphere, gradient, number of boules and sampling positions (judgement, not verified against a source).

**Assessment.** Gap. Methods give vacuum (~3×10^-3 Pa); results add an inert backfill. PbF2 amount, gas, pressure, gradient and seed use are missing. Sound: a clear boule was obtained and two polished plates are shown.

**Claims affected.** B-01, B-02.

**What would close it.** A growth table and a sketch of where each sample was cut.

## Topic 2: Composition and segregation

**What the paper does.** One ICP-OES result at the top of the boule, divided by the charge value (Table 1).

**What standard practice requires.** Stated species and density for conversion, replicates and calibration, and several positions for a segregation fit (judgement). Each value needs an uncertainty (judgement).

**Assessment.** Gap. The conversion matches ThF4 with about 4.72 g/cm3 and not Th with 4.910 g/cm3; no uncertainty; the Bridgman top is the wrong end for reading k from a single ratio.

**Claims affected.** B-06, B-07, B-08, G-02.

**What would close it.** ICP or EPMA at three or more positions, converted explicitly, with a Scheil fit.

## Topic 3: Structure (XRD, Laue)

**What the paper does.** Powder XRD with Cu Kα for both crystals, Laue at two positions.

**What standard practice requires.** Fitted lattice constants with method and uncertainty; a detection limit for second phases (judgement).

**Assessment.** Sound for phase identification and local single-crystallinity. Gap in Table 2 (6.119 Å inconsistent with its volume), no fit method, one stick mislabelled (422) for (222).

**Claims affected.** B-03, B-04, B-05, B-07, B-09.

**What would close it.** Rietveld refinement of both powders with an internal standard.

## Topic 4: Raman

**What the paper does.** 532 nm, Si calibration, ±0.2 cm^-1, pure crystal only.

**What standard practice requires.** Calibration as done; lattice-dynamics statements need IR or phonon-dispersion data.

**Assessment.** Sound measurement; the interpretation as maximum phonon energy is wrong, and the doped crystal is not shown.

**Claims affected.** C-01, C-03, C-04.

**What would close it.** Doped-crystal spectrum; remove the phonon-maximum label.

## Topic 5: VUV transmission

**What the paper does.** ML 6500 spectrophotometer, 120–200 nm, 1 mm plates; only the pure spectrum is shown.

**What standard practice requires.** Show the spectra behind the conclusions; state baseline, beam size, repeats; separate surface from bulk loss with two thicknesses (judgement).

**Assessment.** Gap, and the most consequential one. Derivation from Eq. (10): α_eff = −ln[T/((1−R)^2)]/L. With an assumed n = 1.67 (unverified), R = 0.063: α = 2.7 cm^-1 (pure, 67.15%) and 18 cm^-1 (doped, 14.44%). The difference, ln(67.15/14.44)/0.1 cm = 15.4 cm^-1, does not depend on n if both surfaces reflect alike; per Th (2.29×10^20 cm^-3) it would be 7×10^-20 cm^2.

**Claims affected.** F-01, F-02, F-03, F-04, F-08.

**What would close it.** Both doped spectra, repeats, a second thickness.

## Topic 6: Defect DFT

**What the paper does.** CASTEP PBE relaxation, PBE0 electronic structure, 2×2×2 cells, two interstitial monomers, one vacancy model, 31 dimers.

**What standard practice requires.** Chemical potentials bounded by competing phases, stated references, charged-cell corrections and finite-size tests (C-015, abstract only).

**Assessment.** Gap. Sound: many dimer starting points, same-composition comparisons, convergence thresholds listed. Missing: μTh, reference energies, the definition actually used for binding, size test, barriers, dimer optical properties. Eq. (4) omits the elemental references, and Eq. (6) is wrong by the factor of two per F atom (from μBa + 2μF = μBaF2 the lower bound is μF-gas + Δ/2).

Estimate of why the dimer question matters (calculation, assumptions: thermal equilibrium at about 1600 K, ΔE = −2.34 eV relative to monomers, about 12 neighbour sites, no vibrational entropy): the Th site fraction is 1.4%, and 12 × 0.014 × exp(2.34/0.138) is of order 10^6, so essentially all Th would be paired or further clustered on cooling. If the energy is relative to isolated point defects this does not follow.

**Claims affected.** D-01, D-02, D-03, D-04, E-01, E-02.

**What would close it.** Stated references, competing-phase limits, barriers, and dimer gaps.

## Topic 7: Availability

**What the paper does.** "Data will be made available on request."

**What standard practice requires.** Deposited data and structures (checklist card C-AVAILABILITY).

**Assessment.** Gap: no spectra, coordinates or inputs.

**Claims affected.** F-03, E-02.

**What would close it.** Deposit spectra, relaxed structures and ICP raw values.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Samples behind each datum | not enough detail to tell | Topic 1 |
| P-2 | Headline data shown | departs | F-03; Topic 7 |
| P-3 | Conclusions match results | departs | D-04, F-04 |
| P-4 | Alternatives tested | departs | F-04, B-07 |
| P-5 | Uncertainties on quantities | departs | Topic 2 |
| P-6 | Spectrum processing described | departs | Topic 5 |
| P-7 | Numbers recomputable | departs | B-06, B-09, G-02 |
| P-8 | Labels match content | departs | C-03, D-01, B-04 |
| P-9 | Growth conditions complete | departs | Topic 1 |
| P-10 | Lattice fit and detection limit | departs | Topic 3 |
| P-11 | ICP details and conversion | departs | Topic 2 |
| P-12 | Segregation from several positions | departs | B-08 |
| P-13 | Raman calibration | complies | C-01 |
| P-14 | Citations report what is cited | departs | A-02, C-02, G-04 |
| P-15 | Chemical-potential limits | departs | D-01 |
| P-16 | Reference states and corrections | departs | E-01 |
| P-17 | Barriers for kinetic claims | departs | D-02 |
| P-18 | Gap error against margin | departs | D-04 |
| P-19 | Structure equivalence and size test | departs | E-02 |
| P-20 | Doped and pure spectra alike | departs | F-03 |

## Effect on verdicts

No verdict changed.
