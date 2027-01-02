# Methods deep-dive

## Topic 1: Thermodynamics and crystals

**What the paper does.** Susceptibility, heat capacity in fields, magnetisation, entropy with a La2Zn17 reference (Secs. II, VII, S1, S2).
**What standard practice requires.** Stated samples, background subtraction, field and temperature ranges.
**Assessment.** Sound. Sample masses and orientations are tabulated and the entropy recovers R ln 2. Gap: 3-5 degree alignment limits what the basal-plane curve can show.
**Claims affected.** A-01, A-02, B-05, C-07.
**What would close it.** A rotation study of the basal susceptibility on a better-aligned crystal.

## Topic 2: Magnetic diffraction

**What the paper does.** Mesh and rocking scans on two crystals, symmetry analysis, a count-scale bound (Secs. II, S3).
**What standard practice requires.** A sensitivity bound for each candidate.
**Assessment.** Sound for the in-plane bound; gap: no c-axis bound, although the data appear to give one (A-05). The nuclear fit has a reduced chi-square of 110.
**Claims affected.** A-03, A-04, A-05.
**What would close it.** Print the c-axis bound.

## Topic 3: Crystal-field spectroscopy

**What the paper does.** Five temperatures, one Stevens set, tests of background and starting values, systematic error from the spread (Sec. S4).
**What standard practice requires.** Multi-temperature fit with an independent check (P-4, unverified judgement).
**Assessment.** Sound and unusually well documented. The low-temperature basal susceptibility remains unexplained.
**Claims affected.** B-01 to B-05.
**What would close it.** Item under B-05.

## Topic 4: Inelastic scattering and polarisation

**What the paper does.** Two planes and a tilted plane, polarised cuts, stated integration ranges (Secs. III, S5).
**What standard practice requires.** Polarisation geometry that isolates components (reviewer judgement; method source [C-011], abstract only).
**Assessment.** Sound. The (H,K,0) plane is free of twin effects. Gap: near the zone centre the resolution and elastic tail leave the gap open (C-04).
**Claims affected.** C-01 to C-05, D-01 to D-03.
**What would close it.** Higher-resolution cuts.

## Topic 5: Spin-wave fitting and model choice

**What the paper does.** Seven-parameter XXZ, Nelder-Mead from many starts, held-out cuts, six surviving sets (Secs. IV, VII, S7).
**What standard practice requires.** A statement of what the data can and cannot constrain; independent constraints such as polarised-state data [C-010].
**Assessment.** Sound as an exploration; gap in the ansatz: anisotropy on one bond only, which fixes the relative sign of the two Ce moments by assumption. No parameter uncertainties or profile.
**Claims affected.** C-09, C-10, D-03, D-05 to D-09.
**What would close it.** Fit both sublattice sign conventions with free anisotropy on J1, J2; show the profile in J2/J1.

## Topic 6: Beyond linear theory

**What the paper does.** First-order 1/S shift with a development version of Sunny; SCGA above TN.
**What standard practice requires.** Validation where corrections are large [C-010].
**Assessment.** The calculation checks out (independent code, about 15%). Gap: no method that works where 1/S fails.
**Claims affected.** E-02, E-05, E-08.
**What would close it.** DMRG, exact diagonalisation or self-consistent magnons for the fitted couplings.

## Topic 7: Availability

**What the paper does.** Data and code on request, to be deposited on publication.
**What standard practice requires.** Deposition with an identifier.
**Assessment.** Gap. The 1/S result depends on unreleased code.
**Claims affected.** E-02.
**What would close it.** Public deposit of data, fitting scripts and the Sunny branch.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Scatter against noise | complies | C-01; Topic 4 |
| P-2 | Polarisation geometry | complies | C-02 |
| P-3 | Gap fits near centre | departs | C-04, D-06 |
| P-4 | CEF multi-temperature check | complies | B-02, B-04 |
| P-5 | Sensitivity of null result | complies | A-03, A-04 |
| P-6 | Bound per direction | departs | A-05 |
| P-7 | Temperature against TN | departs | E-10 |
| P-8 | Ordering-vector coverage | complies | C-06 |
| P-9 | Alternative structures tested | departs | C-09 |
| P-10 | Magnitudes across probes | departs | B-05, C-07, C-08 |
| P-11 | Twin fraction independent | departs | D-04 |
| P-12 | Uniqueness and uncertainties | departs | D-08 |
| P-13 | Validation beyond linear theory | departs | E-05 |
| P-14 | Mechanism supported | departs | D-09 |
| P-15 | Independent like-for-like tests | departs | E-08, E-09 |
| P-16 | Data and code | departs | Topic 7 |
| P-17 | Headline uncertainties | departs | D-08; Topic 5 |
| P-18 | Processing described | complies | Topics 3, 4 |
| P-19 | Panels and text agree | departs | E-09; synthesis section 4 |
| P-20 | Values beyond limits | complies | no case found |

## Effect on verdicts

No verdict changed.
