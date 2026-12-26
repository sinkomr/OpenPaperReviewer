# Phase 5: Methods deep-dive

## Topic 1: Implant geometry, dose and damage
**What the paper does.** Line fluence from current and point spacing; area fluence by dividing by beam diameter; static SRIM; AFM depth on 200 nm chips (Secs. 2.2, 3.1, 3.2).
**What standard practice requires.** A measured damage or composition profile when depth and alloying carry the interpretation (unverified judgement).
**Assessment.** Sound: the write parameters in Table 1 are unusually complete and recompute (ions per s, dwell, area fluences). Gap: no beam-current or diameter uncertainty; no cross-section; "beam-spot" area fluence is not the local dose when the cascade is several times wider than the beam.
**Claims affected.** A-04, A-06, A-09, B-04, B-10, E-04.
**What would close it.** Cross-section microscopy with composition mapping; a beam-diameter control.

## Topic 2: Transport measurement and controls
**What the paper does.** Four-terminal R(T) and I-V; 10 µV criterion; one unimplanted reference electrode for R(T) (Sec. 2.3, Fig. 4a).
**What standard practice requires.** An unimplanted J_C control when a suppression factor is quoted (unverified judgement).
**Assessment.** Sound: two-step R(T) with a fixed film transition; defined criteria; both polarities. Gap: no unimplanted J_C; electrodes switched before the line below 5.5 K for the lightest implant.
**Claims affected.** C-01, C-06, E-04.
**What would close it.** I-V of unimplanted electrodes of equal geometry at 2 and 4.2 K.

## Topic 3: Definitions of Tc and R, and the scaling fit
**What the paper does.** Three Tc definitions (dR/dT peak; I-V bracket midpoint; linear zero of J_C(T)) and two R definitions; power-law fit to Exp. 2 (Secs. 2.3, 3.6).
**What standard practice requires.** One independent Tc and R definition, parameter uncertainties, all fitted points shown (unverified judgement).
**Assessment.** Gap: the fitted Tc come from the I-V data being scaled (up to 1 K below the R(T) values, and for two 100 nm lines below temperatures where a supercurrent was measured), not from R(T), which the recommended use of Eq. (1) relies on; most fit points (Exp. 2, 200 nm) are not plotted; no uncertainties on V0 and n. Sound: the definitions are all written down, and Exp. 1 was left out of the fit, giving a partial independent test.
**Claims affected.** D-01, D-02, D-03, D-07, D-08.
**What would close it.** Refit and replot with dR/dT Tc and a stated R; tabulate points.

## Topic 4: Consistency of text and figures
**What the paper does.** Quotes values in Secs. 3.1–3.6.
**What standard practice requires.** Agreement with the figures (C-CONSISTENCY).
**Assessment.** Gap: the plateau ratio (4×, not 10×), the 4.2 K J_C range, the 30 % spread, the Fig. 2b collapse, the Exp. 1 offset and the constants of the line drawn in Fig. 7 disagree with the figures. Captions of Figs. 5 and 7 say colours follow Fig. 4's scale, but Figs. 5c and 7 use orange, cyan and dark blue for fluences that Fig. 4c draws in purple, blue and green. Sec. 3.4 does not name the film in several statements. Sound: fluence conversions, the 0.375 MA/cm² example and the 80-fold ratio recompute.
**Claims affected.** A-05, B-05, C-04, C-05, C-07, D-04, D-08.
**What would close it.** A corrected text and a table of values.

## Topic 5: TDGL simulation
**What the paper does.** 2D simulation with weakened circular discs, ε and η set from Tc (Sec. 3.5, Fig. 6).
**What standard practice requires.** Geometry, ξ, κ, field, drive and code stated (unverified judgement).
**Assessment.** Gap: not reproducible; resistivity change not modelled. Sound: ε and η follow from the stated Tc values, and the text says the model is 2D and pinning strength unmeasured.
**Claims affected.** E-01, E-02, E-04.
**What would close it.** A parameter table, time series and code.

## Topic 6: Uncertainty, replication and availability
**What the paper does.** Some ranges and a fit scatter; no data or code statement.
**What standard practice requires.** Uncertainties and data availability [C-AVAILABILITY, C-UNCERTAINTY cards].
**Assessment.** Gap: no error bars on depth, J_C, ρ_eff, V0, n; number of lines per condition not tabulated; no data statement. Sound: exclusion of 250 nm electrodes is disclosed.
**Claims affected.** A-02, B-07, B-08.
**What would close it.** A per-line data table in a repository.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | analysis repeatable | departs | Topics 3, 5 |
| P-3 | uncertainties | departs | Topic 6 |
| P-4 | instrument calibration | not enough detail to tell | Topic 1 |
| P-5 | unimplanted control | departs | Topic 2 |
| P-6 | alternatives measured | departs | A-06, A-08 |
| P-7 | processing steps | complies | Sec. 2.3 |
| P-8 | robustness to choices | departs | Topic 3 |
| P-9 | conclusions match results | departs | A-01, E-04 |
| P-10 | second line of evidence | departs | A-01 |
| P-11 | established limits | complies | claim C-01 |
| P-12 | consistent samples, values | departs | Topic 4 |
| P-13 | recomputable numbers | departs | A-07, D-06 |
| P-14 | figures match text | departs | Topic 4 |
| P-15 | panels separate data | complies | Figs. 4, 5 |
| P-16 | number of lines stated | departs | Topic 6 |
| P-17 | exclusions disclosed | complies | Topic 6 |
| P-18 | scatter vs noise | not enough detail to tell | D-01 |
| P-19 | depth on right film | departs | E-03 |
| P-20 | composition, damage depth | departs | Topic 1 |
| P-21 | J_C reference measured | departs | Topic 2 |
| P-22 | independent Tc | departs | Topic 3 |
| P-23 | TDGL parameters | departs | Topic 5 |

## Effect on verdicts
No verdict changed in Phase 5. Phase 7 changes are logged in `07_verification.md`.
