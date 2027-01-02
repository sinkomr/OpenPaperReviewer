# Methods deep-dive

## Topic 1: Antidot charge spectroscopy
**What the paper does.** Gate-period comparison between ν = 1 and 2/3 in one device; field period and positive-slope stripes (Figs. 2, 3).
**What standard practice requires.** Period ratio referenced to an integer state, with constriction filling determined from R_D [C-001], in the Coulomb-dominated regime [C-011].
**Assessment.** Sound for the period ratio and the regime; minor gap for a direct constriction-filling map at 2/3 (V_CG leakage is small, ED Fig. 3), larger gaps for an independent lever arm per filling, and for replication.
**Claims affected.** B-01, C-06, C-07, C-09.
**What would close it.** V_CG-ν maps at D = -0.93 V/nm around 2/3; Coulomb diamonds at both fillings; 2/3 data from a second device.

## Topic 2: Quasi-bulk two-terminal resistance
**What the paper does.** Grounds all downstream contacts and measures current upstream (Fig. 4).
**What standard practice requires.** Edge current diverted by grounding [C-016]; linearity in excitation, since the extended state is current-sensitive [C-003].
**Assessment.** Geometry sound; excitation and linearity not reported. The 20 MΩ / <0.5 nA bound allows up to about 0.4 mV across 30 h/e² (an upper bound, not the value used).
**Claims affected.** D-01 to D-05.
**What would close it.** I-V curves at 10, 50 and 150 mK.

## Topic 3: Temperature
**What the paper does.** Quotes lattice temperature down to 12 mK (7 mK for device 3).
**What standard practice requires.** An electron-temperature estimate; another group's similar system reports incomplete thermalization below about 50 mK [C-024].
**Assessment.** Gap. Transition scales of 10-150 mK are compared across different observables and D values.
**Claims affected.** C-08, D-05, D-10.
**What would close it.** Electron thermometry and one crossover criterion applied to Rxy, R_bulk and the Fourier amplitude.

## Topic 4: Electrostatics and calibration
**What the paper does.** SdH density calibration (ED Fig. 2); COMSOL lever arm (ED Fig. 7).
**What standard practice requires.** Uncertainties and model sensitivity.
**Assessment.** Calibration sound; simulation simplified (uniform metallic mRG, perfect top gate).
**Claims affected.** A-02, B-08.
**What would close it.** Parameter variation and an incompressible-bulk model.

## Topic 5: Data processing, statistics and availability
**What the paper does.** Fourier transforms, symmetrized Rxx/Rxy, maps with lines drawn at preset slopes.
**What standard practice requires.** Window and background parameters, fits with uncertainties, data deposit.
**Assessment.** Raw R_D traces and maps are shown (sound). Processing parameters, uncertainties and a data statement are absent.
**Claims affected.** C-02, D-07.
**What would close it.** Processing description and a data repository.

## Topic 6: Consistency between observables
**What the paper does.** Combines antidot, Hall-bar, dispersion and R_bulk data.
**What standard practice requires.** The same conditions, or an account of differences.
**Assessment.** R_D matches Rxy + Rxx (good). But Rxy(2/3) at 51-104 mK disagrees with the stated C = 1 range; D is -0.93 (Figs. 1i-j, 3), -0.90 (Fig. 4c-e), -0.88 (ED 5, 6).
**Claims affected.** C-08, D-05.
**What would close it.** All temperature series at one D.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 5 |
| P-2 | ν = 1 temperature control | departs | C-05 |
| P-3 | alternatives tested | departs | C-09, D-08, D-09 |
| P-4 | values agree across paper | departs | C-08, B-09, A-02; 10 vs 12 mK in Fig. 4d |
| P-5 | devices and repeats | departs | C-06, C-07 |
| P-6 | yield and selection disclosed | departs | A-01 |
| P-7 | processing described | departs | Topic 5 |
| P-8 | raw data shown | complies | Topic 5 |
| P-9 | uncertainties on derived values | departs | A-02, C-02, D-07 |
| P-10 | electrostatic model sensitivity | departs | B-08 |
| P-11 | independent lines of evidence | complies | C = 1: antidot, Rxy, dispersion; crystal: none |
| P-12 | abstract matches body | departs | C-09, D-09 |
| P-13 | values beyond limits | complies | none found |
| P-14 | separate panels separate data | complies | no repeated data seen |
| P-15 | excitation linearity | departs | Topic 2 |
| P-16 | lever arm per filling | not enough detail to tell | C-06 |
| P-17 | electron temperature | departs | Topic 3 |
| P-18 | constriction filling measured | departs | B-01 |
| P-19 | gaps measured | departs | D-10, D-11 |
| P-20 | thermodynamic or symmetry probe | departs | D-05, D-09 |

## Effect on verdicts

No verdict changed in Phase 5; later changes are logged in 07_verification.md.
