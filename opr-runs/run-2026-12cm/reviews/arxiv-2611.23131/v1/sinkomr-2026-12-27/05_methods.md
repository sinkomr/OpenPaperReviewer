# Phase 5: Methods deep-dive

## Topic 1: OPTP acquisition

**What the paper does.** Air-plasma source and ABCD detection, reflection geometry, 75-300 K (p. 11).

**What standard practice requires.** Broadband phase-resolved detection with a stated reference and noise level.

**Assessment.** Sound as described: a wide, fast probe in a geometry that avoids the reststrahlen absorption of transmission. Raw waveforms and noise floor are not shown.

**Claims affected.** C-01

**What would close it.** Show reference and pumped waveforms at representative delays.

## Topic 2: Extraction of Δε

**What the paper does.** Equilibrium ε from a Drude-Smith plus two-Lorentzian forward model; transient ε from a perturbed transfer matrix with a 122 nm absorption depth; a low-frequency tail subtracted (pp. S8-S11).

**What standard practice requires.** The transient layer is treated with its depth profile, every step is stated, and the result obeys passivity unless gain is argued.

**Assessment.** Sound in part: the equilibrium fit (Fig. S7) follows amplitude and phase well, and a depth profile is used. Gap: the subtraction is undescribed and the result implies total Im ε near -40 at 2.7 THz. The equilibrium model has only two oscillators, so a weak equilibrium feature below 5 THz would not be represented.

**Claims affected.** C-02, C-05, C-09, C-10, E-01

**What would close it.** Publish waveforms and code; repeat without subtraction; plot total ε.

## Topic 3: Kinetic fits and activation analysis

**What the paper does.** Multi-exponential fits; two three-parameter Arrhenius laws on three temperatures (p. S7, Figs 2E, S6B).

**What standard practice requires.** Uncertainties on fitted times; more temperatures than parameters.

**Assessment.** Gap: no fit functions or uncertainties; zero degrees of freedom in both laws.

**Claims affected.** B-02, B-13, B-14, B-15, B-16, E-02

**What would close it.** Eight or more temperatures, repeated, with errors.

## Topic 4: Controls on excitation

**What the paper does.** One 800 nm trace at equal incident fluence (Fig. S6A); TAS at a third photon energy.

**What standard practice requires.** Comparison at equal absorbed density.

**Assessment.** Gap: absorbed densities differ greatly between 650 and 800 nm; TAS at 592 nm is not the OPTP excitation.

**Claims affected.** B-06, B-18, E-05

**What would close it.** 650 and 800 nm at matched absorbed density and several fluences.

## Topic 5: Static optics and PL

**What the paper does.** Diffuse reflectance and CW PL at 300 K (p. 12).

**What standard practice requires.** Band assignments from optical constants; PL attribution from temperature dependence.

**Assessment.** Gap: the absorbance spectrum disagrees with published ellipsometry; PL features are assigned without a temperature series. Fig. 1D has an unexplained peak near 1.77 eV.

**Claims affected.** A-04, A-05, A-08, A-09

**What would close it.** Reflectance or ellipsometry and temperature-dependent PL on the same crystal.

## Topic 6: First-principles calculations

**What the paper does.** SCAN bands; PBE+U finite-displacement phonons; an excited-state phonon calculation (Notes 2, 4).

**What standard practice requires.** Each calculation described well enough to repeat.

**Assessment.** Sound for ground-state bands and phonons. Gap: the excited-state method is given only in outline (Note 4, Fig. S4B); cell, constraint, intensities and ranking are not reported.

**Claims affected.** D-01, D-02, D-03, C-11

**What would close it.** State the constraint and cell; tabulate Y-point dipoles and excited-state intensities.

## Topic 7: Replication and availability

**What the paper does.** Error bars "from repeated measurements" (Fig. 2); no sample or repeat counts; no repository.

**What standard practice requires.** Counts stated; data available.

**Assessment.** Gap.

**Claims affected.** B-10, C-12, E-08

**What would close it.** Report counts and deposit data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | E-08; Topic 7 |
| P-2 | uncertainties carried through | departs | B-14; Topic 3 |
| P-3 | calibration and references | not enough detail to tell | Topics 1, 5 |
| P-4 | control where effect absent | departs | B-18; Topic 4 |
| P-5 | alternatives tested by measurement | departs | B-03, E-01 |
| P-6 | processing described, raw shown | departs | C-02; Topic 2 |
| P-7 | evidence proportional to claim | departs | C-09, E-02 |
| P-8 | values within established limits | departs | C-02 |
| P-9 | internal agreement, recomputation | departs | A-10, B-08, C-03 |
| P-10 | separate panels, separate data | complies | Fig. 1B is restated as S3B, as a replot |
| P-11 | repeats and degrees of freedom | departs | B-14, C-12 |
| P-12 | passivity of extracted ε | departs | C-02 |
| P-13 | thin layer and equal density | departs | B-18; Topic 4 |
| P-14 | mode shown as resonance | departs | C-09, C-05 |
| P-15 | activation fit is constrained | departs | B-14, B-15 |
| P-16 | spectrum against optical constants | departs | A-04 |

## Effect on verdicts

No verdict changed.
