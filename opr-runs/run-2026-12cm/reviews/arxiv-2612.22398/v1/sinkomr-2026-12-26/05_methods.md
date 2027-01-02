# Phase 5: Methods deep-dive

## Topic 1: High-field ESR measurement and geometry

**What the paper does.** Induction-mode spectrometer, non-resonant holder, field modulation, c ∥ H, crystal glued on a mirror (p. 2).

**What standard practice requires.** A stated orientation check and, for an anisotropic magnet, angular dependence, since the resonance condition depends on orientation [C-011][C-012].

**Assessment.** Gap. Sound: broadband coverage from 100 to 300 GHz gives a well-determined slope for both lines. Missing: orientation verification, angular dependence, empty-holder spectrum, microwave-field polarization.

**Claims affected.** A-01, B-05, B-06, D-01.

**What would close it.** Rotation of one X-ray-checked crystal; blank spectrum.

## Topic 2: Line fitting and data processing

**What the paper does.** Derivative-Lorentzian fits (p. 3); below 30 K lines are distorted.

**What standard practice requires.** Fits shown over the data, with windows and uncertainties, especially for distorted lines.

**Assessment.** Gap. No fit is shown, the narrow high-temperature feature is not discussed, and the meaning of the error bars is not given.

**Claims affected.** A-01, A-02, A-11, D-11.

**What would close it.** Overlaid fits and a table of resonance fields.

## Topic 3: Consistency between figures

**What the paper does.** Fig. 2 (100 GHz, temperature), Fig. 3 (19 K, frequency), Fig. 4 (derived fields).

**What standard practice requires.** The same quantity at the same conditions agrees within uncertainty.

**Assessment.** Gap. At 19 K and 100 GHz, Hr1 is 2.39 T in Fig. 2 and 2.56 T in Fig. 3; Hr2 4.00 and 4.11 T. HA is 1.11 T (Fig. 4) and 0.94 T (text). ∆H is printed as 1.52 T and plotted as 1.62 T. Fig. 4 is arithmetic on Fig. 2.

**Claims affected.** A-08, A-09, A-10, D-06.

**What would close it.** State samples and runs; give uncertainties.

## Topic 4: Two-macrospin model

**What the paper does.** Two identical layers, undamped equations, Eqs. 1–5 (p. 4).

**What standard practice requires.** Eigenvectors, their coupling to the drive field, and stability of the assumed ground state [C-003].

**Assessment.** Gap. Sound: Eqs. 4 and 5 are the two eigenfrequencies. Missing: drive term (the second mode has zero net moment), stability (with 2|HE| > HA the aligned state is unstable at low field), consistent sign definitions. A bulk rhombohedral crystal with one layer per primitive cell has no interlayer optical mode at the zone centre.

**Claims affected.** C-01, C-02, C-03, D-01, D-03, D-05.

**What would close it.** An intensity calculation for a stated symmetry breaking and a spin Hamiltonian that yields both the FM ground state and the branch.

## Topic 5: Controls and alternatives

**What the paper does.** Argues against spin flop, demagnetization, standing spin waves and multiple centres.

**What standard practice requires.** Each alternative tested by measurement.

**Assessment.** Gap. Demagnetization and standing waves are reasonably excluded. Misorientation and a second structural region are not considered; a misoriented-piece calculation from the main line alone comes within 0.05 to 0.2 T of the second line (D-01). Replication across thicknesses is not shown.

**Claims affected.** B-03, B-05, B-06, D-01.

**What would close it.** Angular dependence; spectra of the other samples.

## Topic 6: Cross-technique consistency

**What the paper does.** Compares the ESR field with DFT+U signs.

**What standard practice requires.** Comparison with measured exchange constants [C-001][C-002].

**Assessment.** Gap. Two neutron studies give ferromagnetic interlayer coupling of similar total size (0.73 and 0.61 meV per spin); neither agrees in sign with the ESR reading, and the DFT Jz1 term is AFM.

**Claims affected.** D-02, D-08, E-02, E-06, F-01.

**What would close it.** A model fitted jointly to the neutron dispersion along L and the resonance.

## Topic 7: DFT+U

**What the paper does.** Ten collinear configurations, Ueff = 3 eV and a second value, structures for several temperatures (p. 5–6).

**What standard practice requires.** Code, functional, convergence, Hamiltonian convention and coordination numbers.

**Assessment.** Gap in what could be seen: all details are in a supplement that was not supplied. Sound: percentages quoted follow from the values, and the text cautions against identifying HE with any single Jz.

**Claims affected.** E-01 to E-06.

**What would close it.** The supplement and the z-weighted net coupling.

## Topic 8: Availability

**What the paper does.** No data or code statement; supplement cited but absent; placeholders in reference [39].

**What standard practice requires.** Supplement posted and data available.

**Assessment.** Gap.

**Claims affected.** A-11, B-01, B-03, E-01, E-04.

**What would close it.** Post the supplement and resonance-field tables.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and supplement available | departs | Topic 8 |
| P-2 | Uncertainties carried through | departs | Topic 3; A-09 |
| P-3 | Calibration stated | not enough detail to tell | Topic 1 |
| P-4 | Null control for Hr2 | departs | Topic 1; A-06 |
| P-5 | Alternatives tested | departs | Topic 5; D-01 |
| P-6 | Fitting shown | departs | Topic 2 |
| P-7 | Conclusions match results | departs | D-09, F-03 |
| P-8 | Independent evidence for AFM field | departs | D-06, D-08 |
| P-9 | Values against established ones | departs | Topic 6 |
| P-10 | Internal consistency | departs | Topic 3 |
| P-11 | Number of samples | departs | B-03 |
| P-12 | Mode couples to drive field | departs | Topic 4; C-03 |
| P-13 | Orientation verified | departs | Topic 1; D-01 |
| P-14 | Stable ground state | departs | Topic 4; D-03 |
| P-15 | Comparison with neutron values | departs | Topic 6; F-01 |
| P-16 | DFT coordination and comparison | departs | Topic 7; E-02 |

## Effect on verdicts

No verdict changed.
