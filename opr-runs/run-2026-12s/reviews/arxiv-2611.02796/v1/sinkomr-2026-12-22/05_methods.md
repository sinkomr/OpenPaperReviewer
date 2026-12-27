# Methods deep-dive

## Topic 1: Films, sample sets and thickness
**What the paper does.** PLD films on three substrates; about 18 nm for STEM, 13 nm for XAS, XPS, transport and OER (pp. 5, 9); the Fig. S1 text gives 11 nm for the LAO film.
**What standard practice requires.** One stated thickness per film, and structure measured on the films that are tested.
**Assessment.** Gap: fault analysis is on thicker films than those tested; the LAO thickness disagrees; no replicate films. Sound: coherent strain by reciprocal-space maps, fringes and flat surfaces.
**Claims affected.** A-07, A-08, E-01, E-03.
**What would close it.** A sample table with thickness, c and roughness; STEM on the tested films.

## Topic 2: Spectroscopy
**What the paper does.** Ni L and O K XAS (TEY and PFY collected), XPS valence band; L2 linear combination.
**What standard practice requires.** Stated detection mode, normalisation, energy calibration, fit errors.
**Assessment.** Gap: none of these is stated. Sound: two references measured alongside, L3, L2 and transport agree on the valence direction.
**Claims affected.** B-02, D-02.
**What would close it.** Disclosure plus repeated spectra.

## Topic 3: DFT+U
**What the paper does.** PBE+U, U 2-4 eV on 4f and Ni, ferromagnetic, one random cation arrangement per composition, fixed in-plane parameters.
**What standard practice requires.** U sensitivity spanning accepted values; energies referenced to reservoirs; a computed quantity comparable with experiment.
**Assessment.** Gap: U below the range the paper itself calls typical; energies zeroed per curve; no simulated spectrum or bonding analysis. Sound: a U scan was done and reported, and element-resolved DOS is shown.
**Claims affected.** C-01, D-04 to D-08.
**What would close it.** Higher U, several arrangements, COHP, computed O K spectrum.

## Topic 4: Electrochemical activity
**What the paper does.** Three-electrode CV in O2-saturated 0.1 M KOH, iR-corrected, geometric current density; literature comparison.
**What standard practice requires.** Recommended protocols cover ohmic correction, reference-electrode selection and surface-area estimation [C-014], and surface area, activity and stability [C-013] (abstracts read). Stating the reference calibration is reviewer judgement.
**Assessment.** Gap: resistance value, scan rate, electrode area, reference calibration, active area and replicates are absent; literature films differ in thickness [C-003] [C-011]. Sound: all five cycles are shown, and first and fifth are both reported.
**Claims affected.** E-01, E-03, E-04, E-07.
**What would close it.** Full protocol, three films per substrate, matched LaNiO3 and NdNiO3 controls.

## Topic 5: Stability
**What the paper does.** 15 h chronoamperometry at 1.64 V, before/after XRD, AFM and STEM-EDS.
**What standard practice requires.** Stability tracked together with active surface area [C-013]; dissolution analysis is reviewer judgement.
**Assessment.** Sound: structural loss is measured by an independent method and compared with a LaNiO3 film. Gap: no dissolution or active-area data, one run each, LaNiO3 growth unstated, and whether the trace is iR-corrected is unstated.
**Claims affected.** F-01, F-03.
**What would close it.** ICP-MS of the electrolyte, replicate runs, LaNiO3 growth details.

## Topic 6: Availability
**What the paper does.** Data on request (p. 15); no code or structure files.
**Assessment.** Gap: the DFT cells and raw spectra and voltammograms are not deposited.
**Claims affected.** none directly.
**What would close it.** A repository deposit.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | uncertainties on quantities | departs | B-02, E-03, F-02 |
| P-3 | calibrations described | departs | Topics 2, 4 |
| P-4 | control isolating disorder | departs | E-08, G-04 |
| P-5 | ordinary alternatives tested | departs | E-04, E-06 |
| P-6 | processing steps stated | departs | Topic 2 |
| P-7 | evidence matches conclusions | departs | D-05, E-06 |
| P-8 | values agree everywhere | departs | A-02, D-06, Topic 1 |
| P-9 | derived numbers recomputable | departs | A-02 |
| P-10 | figures show the text | departs | D-06, D-07 |
| P-11 | independent films stated | departs | E-03 |
| P-12 | matched OER protocol | departs | E-07 |
| P-13 | area or dissolution tracked | departs | Topic 5 |
| P-14 | DFT+U robustness and link | departs | D-04, D-05 |
| P-15 | counted fault density | departs | A-08 |

## Effect on verdicts
No verdict changed in Phase 5. Phase 7 changes are logged in 07_verification.md.
