# Phase 5: Methods

## Topic 1: High-pressure transport and the definition of Tc

**What the paper does.** Van der Pauw resistivity in a DAC with cBN/epoxy insulation, ruby pressure calibration, Runs I–IV (pp. 4–5, Fig. 5d).

**What standard practice requires.** A stated pressure medium, a single Tc criterion, pressure uncertainty, and a comparison of runs. Pressure medium affects measured Tc(P) [C-002].

**Assessment.** Sound: several runs; zero resistance reached; field suppression shown. Gap: no transport medium is stated, no pressure uncertainty, onset construction undefined, Runs II–IV curves not in the main text, caption and text give different criteria (10 % and 90 %). The Run I midpoint values read by this review keep the double-dome shape.

**Claims affected.** B-07, B-09, B-16, E-05, F-08.

**What would close it.** Tabulate onset, midpoint and zero-resistance Tc for every run with pressure media and uncertainties.

## Topic 2: Two-carrier analysis

**What the paper does.** Fits ρyx(B) at 10 K with Eq. (1), four free parameters, below 7 GPa (p. 9). No fits, mobilities or zero-field ρ of that run are shown.

**What standard practice requires.** A joint fit of ρyx and ρxx, or at least the zero-field constraint σ = e(ne μe + nh μh) (unverified judgement; textbook relation).

**Assessment.** Gap. Test by this review on digitised 0.8 GPa data, with densities fixed at Fig. 5a (ne ≈ 1.15e27, nh ≈ 8.9e24 m⁻³):

- Fitted to ρyx alone, Eq. (1) follows the curve roughly (4 % rms), but only with ρ0 thousands of times below the measured value and MR(9 T) above 10⁴ % (measured 20 %).
- Fitted to ρyx and MR(9 T), both from Fig. 2 and independent of any assumed ρ0, the best Hall error is 12 %. It stays at 11–12 % for nh from 7.5e24 to 1.0e25 and ne from 1.0e27 to 1.3e27.

With densities free, ρyx fits to 3.5 % with ρ0 and MR(9 T) matched, at ne ≈ 7e24, nh ≈ 1e24 m⁻³. That form is still imperfect, so these are not offered as the true densities. At 2.9 GPa, plotted densities with ρ0 = 0.8 mΩ cm give a 9 % Hall error and MR(9 T) ≈ 0.08 % (measured 6 %).

![Two-band model against digitised 0.8 GPa data](figures/two_band_0p8GPa.png)

Assumptions: digitisation ±0.004 mΩ cm; where ρ0 is used, it is interpolated between Run I pressures 0.5 and 1.2 GPa (the run of the Hall data is not stated); isotropic two-band model.

**Claims affected.** C-03, C-04, C-05, C-06, C-07, E-01.

**What would close it.** Publish ρxx(B) and ρyx(B) data, fitted curves, n and μ with uncertainties.

## Topic 3: Upper critical field

**What the paper does.** GL form fitted to Hc2(T) at 2.4 and 15.3 GPa (pp. 7–8).

**What standard practice requires.** Slope and extrapolation consistent with the points (unverified judgement).

**Assessment.** Hc2(0) and ξ are consistent with the data and recompute. The slopes are wrong in units: they match derivatives against T/Tc (B-14). The 2.4 GPa Tc is not stated; with the 3.1 K of Run IV the two slopes in T/K would be about equal (B-15).

**Claims affected.** B-14, B-15.

**What would close it.** Refit against T in kelvin.

## Topic 4: Synchrotron XRD

**What the paper does.** 300 K patterns to 31.8 GPa with silicone oil; Rietveld refinement with GSAS (p. 5, Fig. 3).

**What standard practice requires.** Refinement plots, R factors, lattice constants and impurity check (unverified judgement).

**Assessment.** Sound: dense pressure series that shows a transition and volume step clearly. Gap: refinements are only in unavailable supplements; no parameters in the text; announced equation-of-state curves absent; the text misplaces the discontinuity.

**Claims affected.** A-07, A-08, A-09.

**What would close it.** Supply Figs. S2 and S5 with refined parameters and B0, V0.

## Topic 5: Calculations

**What the paper does.** CALYPSO search, PBE electronic structure, phonons, Z2, surface states (p. 5).

**What standard practice requires.** Spin-orbit coupling stated for Bi compounds, pressures of each property, and evidence of a gap throughout the zone (unverified judgement).

**Assessment.** Gap: spin-orbit coupling is not mentioned; hull, phonons and Z2 are in unavailable figures; no calculation of Tc; DOS starts at 2.8 GPa.

**Claims affected.** A-05, A-06, D-01, D-02, D-03, D-07.

**What would close it.** State spin-orbit treatment; give parity data; compute electron-phonon Tc.

## Topic 6: Consistency between techniques

**What the paper does.** Compares XRD, transport and calculation (pp. 10–14).

**What standard practice requires.** Pressures of the compared features should agree within stated uncertainty (unverified judgement).

**Assessment.** Gap. The structural transition (1.7–2.8 GPa) coincides with the steep rise of Tc in Runs I and III, and the decline starts where it is complete; the calculated Lifshitz change lies between 11.0 and 15.6 GPa, not at 7 GPa.

**Claims affected.** E-01, E-03, E-05, E-06, F-07.

**What would close it.** Same-medium XRD and transport; band structures on a fine pressure grid.

## Topic 7: Availability

**What the paper does.** Refers to Figs. S1–S11 and Table S1; no data statement.

**What standard practice requires.** Supplement accessible with the preprint.

**Assessment.** Gap: none of it is posted.

**Claims affected.** A-05, A-06, A-07, D-03.

**What would close it.** Post the Supporting Information.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and supplement available | departs | Topic 7 |
| P-2 | Uncertainties and criteria | departs | Topic 1; B-16 |
| P-3 | Controls and repeats | not enough detail to tell | Topic 1; B-08, B-09 |
| P-4 | Fits shown with data | departs | Topic 2; A-09 |
| P-5 | Evidence for mechanisms | departs | E-02, E-06, F-06 |
| P-6 | Text, captions, figures agree | departs | A-08, B-14, B-16, E-03 |
| P-7 | Correlation selection and size | departs | D-07, F-04 |
| P-8 | Pressure medium and spread | departs | Topic 1 |
| P-9 | Two-carrier consistency | departs | Topic 2 |
| P-10 | Hc2 slopes and extrapolation | departs | Topic 3 |
| P-11 | Refinements shown | not enough detail to tell | Topic 4 |
| P-12 | Spin-orbit and topology documentation | not enough detail to tell | Topic 5 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 later changed some (07_verification.md).
