# Phase 5: Methods deep-dive

## Topic 1: Electrodeposition and resist

**What the paper does.** Voltammetry, chronoamperometry and SEM with three deposition times on the MTJ wafer (Figs. 2-4); resist thickness by AFM (Fig. 6, Table 1).

**What standard practice requires.** A bracketed deposition-time series with imaging (general practice; no source cited).

**Assessment.** Sound for showing that vias fill. Gap: no pillar counts, no composition or cross-section, no scan rate or pH.

**Claims affected.** A-02, A-07.

**What would close it.** Counts per deposition time; EDX or TEM of one pillar.

## Topic 2: Junction size

**What the paper does.** One SEM diameter (Fig. 5c); D_elec from R_min and the blanket R·A (p. 4).

**What standard practice requires.** Calibration of conductance against measured diameter, with a dead width [C-001].

**Assessment.** Gap. Series and shunt terms, edge damage and R·A changes are not bounded, and ECD medians do not follow via size.

**Claims affected.** C-02, C-03, C-10, D-02.

**What would close it.** TEM on devices of known R_min; G against diameter.

## Topic 3: Screening and statistics

**What the paper does.** Screens devices (R_min > 1 kΩ, TMR > 10 %, coercivity and stray field > 1 mT); box plots for D_elec; yields as percentages.

**What standard practice requires.** One stated screen, n of N, and rejected counts (unverified judgement).

**Assessment.** Gap: no counts; Fig. 5f omits devices that Fig. 5e shows. Showing every screened device in Fig. 5e is a sound practice.

**Claims affected.** B-05, C-01, C-10.

**What would close it.** A table of vias, measured, screened and plotted devices per size.

## Topic 4: Controls

**What the paper does.** A reference wafer with the same stack, RIE mask, 50 nm vias, 12 min trim.

**What standard practice requires.** Matched size and process except for the variable tested (unverified judgement).

**Assessment.** Gap: size, mask and trim all differ, which the paper states. The reference cannot isolate the effect of the wet step.

**Claims affected.** D-05, C-09.

**What would close it.** Split wafer at matched via size and trim.

## Topic 5: Switching analysis

**What the paper does.** 100 ns pulses, 200 sweeps, one device; Δ and V_c0 from a fit.

**What standard practice requires.** A stated model and attempt time [C-001].

**Assessment.** The switching measurement is sound; the fit is not described.

**Claims affected.** D-03, D-04.

**What would close it.** Fit equation, uncertainties, several pulse widths.

## Topic 6: Availability

**What the paper does.** Data in the article or on request (p. 7).

**What standard practice requires.** Deposited device-level data (C-AVAILABILITY card; unverified judgement).

**Assessment.** Gap: the article holds plots, not the device table; no analysis code.

**Claims affected.** C-03, C-10.

**What would close it.** A repository with R_min, TMR, via size and screen flags per device.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Analysis repeatable | departs | Topics 3, 5 |
| P-3 | Values consistent across paper | departs | C-10, D-02 |
| P-4 | Derived numbers follow | complies | C-03, D-03 |
| P-5 | Figures match text | departs | A-02, C-06 |
| P-6 | Separate panels, separate data | complies | Figs. 3-5 |
| P-7 | Like-for-like control | departs | Topic 4 |
| P-8 | Selection protected | departs | Topic 3 |
| P-9 | Alternatives measured | departs | C-02, C-08, C-09 |
| P-10 | Conclusions match results | departs | C-03, D-05 |
| P-11 | Second line of evidence | departs | C-03 |
| P-12 | Values beyond limits | complies | C-05 |
| P-13 | Processing steps described | departs | C-01, C-10 |
| P-14 | Sample sizes stated | departs | B-05, D-01 |
| P-15 | Exclusions and scatter | departs | Topic 3 |
| P-16 | Uncertainties | departs | B-02, D-03 |
| P-17 | D_elec against physical size | departs | Topic 2 |
| P-18 | Series and shunt bounded | departs | C-02, C-09 |
| P-19 | Switching model stated | departs | D-03 |
| P-20 | Coercivity against stability | not enough detail to tell | C-03 |
| P-21 | Yield n of N | departs | B-05 |

## Effect on verdicts

No verdict changed.
