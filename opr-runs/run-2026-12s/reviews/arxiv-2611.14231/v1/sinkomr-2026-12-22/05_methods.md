# Phase 5: Methods deep-dive

## Topic 1: Preparation and the annealing matrix

**What the paper does.** RF-sputters from a 2212 target at room temperature and anneals in flowing O2, varying temperature (830-880 °C) at 3 h and time (0.5-5 h) at 860 °C (SI S20). Thickness by AFM step for 5 and 10 min films (S1).

**What standard practice requires.** One-variable series with replicates and film composition (unverified judgement).

**Assessment.** Sound in design: a clean one-variable series with fixed deposition, extended to two more thicknesses. Gap: no cation composition, one film per condition, no 210 nm step height.

**Claims affected.** A-08, C-01, C-02, E-03

**What would close it.** ICP or EDS composition per anneal and at least three films at the key conditions.

## Topic 2: XRD: assignment and quantification

**What the paper does.** θ-2θ scans, Gaussian peak fits, summed-intensity phase fractions, single-line microstrain (S2-S4).

**What standard practice requires.** Check substrate satellite lines [C-007]; index 00l of all candidate phases; refine fractions; use several orders for strain (unverified judgement).

**Assessment.** Peak positions and c values follow from Bragg's law. Gaps: substrate Kβ lines (20.5, 41.8, 64.7°) are not recognised and one is labelled Bi2O3; several Bi2O3 labels coincide with BSCCO 00l positions; 2201(008) overlaps 2212(0010); ε header is wrong by 100 and two entries do not recompute.

**Claims affected.** A-01, A-03, A-04, A-07, A-10, A-13, A-14

**What would close it.** Bare-substrate scan, Kβ-free optics, refinement, local chemical analysis.

## Topic 3: XPS

**What the paper does.** Monochromated Al Kα, C 1s reference, 30 s Ar+ etch, CasaXPS fits (S9).

**What standard practice requires.** Binding energies consistent with reference values [C-009]; etch damage excluded [C-008]; constraints stated.

**Assessment.** Gap: Cu 2p and Bi 4f energies far from reported values; large Bi0 and Cu+ shares; a variable 527 eV peak called a source satellite; fit constraints, backgrounds and C 1s not shown; 2 h fraction differs between Fig. 3 and S9.

**Claims affected.** B-01 to B-07

**What would close it.** Unetched and etched spectra, full doublets and survey, stated constraints.

## Topic 4: Transport, Tc, ΔTc and doping

**What the paper does.** Four-probe R(T); ΔTc as Gaussian FWHM of dR/dT (S14, S17, S19); p from Tc by the parabolic formula (S12).

**What standard practice requires.** A stated Tc criterion and current; p from an independent probe, or labelled nominal [C-002].

**Assessment.** Sound: ΔTc is defined and the fits are shown; the R(T) trends are clear. Gap: Tc criterion and current are not stated; p is Tc re-expressed with Tc,max = best film; R/R(200 K) hides resistivity.

**Claims affected.** C-04, C-09, C-10, C-12

**What would close it.** Tc criterion, resistivity, Hall data.

## Topic 5: Junction measurement

**What the paper does.** One 1.5 µm constriction; Ic(B) at one temperature, one sweep (Fig. 5d, S16).

**What standard practice requires.** Zero-voltage state, stated Ic criterion, Shapiro steps or clear periodic modulation, thin-film period relation [C-010, C-011].

**Assessment.** Gap: none of these; 55 K V(I) shows no switching; the area relation used is not the one for a thin planar strip.

**Claims affected.** D-03 to D-07

**What would close it.** Raw V(I,B), repeat sweeps, microwave response, control bridge.

## Topic 6: Statistics, replication and availability

**What the paper does.** One film per condition and one device per width or special type; no uncertainties on Tc, ΔTc, c, FWHM or fit fractions; no data statement.

**What standard practice requires.** Stated number of independent samples and uncertainties (unverified judgement).

**Assessment.** Gap: differences of a few kelvin and hundredths of a degree are read as trends without a scatter estimate. Raw curves are shown for most transport results.

**Claims affected.** C-01, C-02, D-02, D-08, D-09, E-03

**What would close it.** Replicates, uncertainties, deposited data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | analysis repeatable | departs | Topics 3, 4 |
| P-3 | uncertainties stated | departs | Topic 6 |
| P-4 | calibration | not enough detail to tell | Topic 3; B-07 |
| P-5 | controls | departs | A-03, B-06, D-03 |
| P-6 | alternatives tested | departs | B-08, D-03 |
| P-7 | processing robustness | departs | B-02 |
| P-8 | evidence proportionate | departs | B-08, D-07 |
| P-9 | abstract matches results | departs | C-02, C-09 |
| P-10 | values within limits | departs | B-07, C-10 |
| P-11 | values consistent | departs | A-10, A-14, B-03 |
| P-12 | numbers recompute | departs | A-14; p values recompute |
| P-13 | figures match text | departs | A-11, D-04 |
| P-14 | number of samples | departs | Topic 6 |
| P-15 | differences vs scatter | not enough detail to tell | C-02, D-08 |
| P-16 | substrate lines | departs | A-03 |
| P-17 | unique phase assignment | departs | A-04 |
| P-18 | core-level energies | departs | B-07 |
| P-19 | sputter damage | departs | B-06 |
| P-20 | independent doping | departs | C-09, C-10 |
| P-21 | zero-voltage state, criterion | departs | D-04 |
| P-22 | bridge size vs ξ | not enough detail to tell | D-03: width and ξ not given |
| P-23 | period-area relation | departs | D-06 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changes are logged in 07_verification.md.
