# Methods deep-dive

## Topic 1: Magnetotransport and separation of Rxx and Rxy

**What the paper does.** Lock-in, 7–17 Hz, 1–5 nA, 100 MΩ preamplifier, dilution refrigerator (Methods, p. 7).

**What standard practice requires.** In this material family, measuring at ±B and symmetrizing Rxx, antisymmetrizing Rxy, because the two mix [C-001].

**Assessment.** Gap in reporting: no ±B procedure, contact layout or device image is given. The measurement itself shows a clean plateau and small Rxx, and the ν = 1 state of Device II shows hysteresis with sign reversal (Supp. Fig. 6b).

**Claims affected.** B-02 (no change).

**What would close it.** State the ±B treatment and show the ν = 4/3 state at negative field.

## Topic 2: Filling calibration and dispersion analysis

**What the paper does.** Calibrates n_M from SdH oscillations; draws a C = −1 line on Fig. 2a,b.

**What standard practice requires.** Fit the incompressible feature's position against field and quote C with error [C-012].

**Assessment.** Gap: no fit, no calibration uncertainty; a_M and n_M inconsistent (A-03, D-01); the imaged ridge appears flatter than the line (B-04, tentative).

**Claims affected.** A-03, A-10, B-04, D-01.

**What would close it.** Landau-fan fit with δn_M; line cuts at 0.1 T steps in both field directions with fitted minima.

## Topic 3: Derived scales (gap, T*, A, B_C)

**What the paper does.** Arrhenius fit (Fig. 2f); linear extrapolations for T*; A from unshown T² fits; B_C marked by arrows (Supp. Fig. 2).

**What standard practice requires.** Formula, fit range, uncertainty and the data in the coordinates of the fit (unverified judgement).

**Assessment.** Gap. T* construction is shown; the Arrhenius convention, T² fits and B_C criterion are not, and the B_C arrows do not sit on the maxima (C-05).

**Claims affected.** B-09, C-02, C-05.

**What would close it.** State each criterion and plot each fit with its range.

## Topic 4: Controls for the link to Kondo breakdown

**What the paper does.** Compares ν–E maps at several fields (Figs. 3, 4).

**What standard practice requires.** Vary the proposed cause separately from the other variables and measure the state's strength (gap) against it (logic).

**Assessment.** Sound as a description: the maps show the state, the sign-change line and the region lines together. Gap as a causal test: the line is moved only by B, which also acts on the state directly; the gap is measured at one field.

**Claims affected.** C-07, C-09, C-10, C-11.

**What would close it.** Gap against B at several E values (different B_C), tilted-field data.

## Topic 5: Replication and device dependence

**What the paper does.** Shows Devices I and II; Supp. Fig. 4 lists four ranges.

**What standard practice requires.** Data or a table for every device that enters a trend.

**Assessment.** Gap. Two devices are undocumented; the one quantized device with data shown is Device I. Device II's ν = 1 QAH data (Supp. Fig. 6) are a useful quality control.

**Claims affected.** D-02, D-04, D-05, D-10.

**What would close it.** A device table and maps for all four.

## Topic 6: Availability

**What the paper does.** No data or code availability statement.

**What standard practice requires.** Data for main figures in a repository, or a stated reason.

**Assessment.** Gap.

**Claims affected.** None directly; B-04 would be checkable from raw line cuts.

**What would close it.** Deposit the map data of Figs. 1–4.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis repeatable | departs | Topics 2, 3 |
| P-3 | Uncertainties on headline values | departs | B-02, B-04, B-09 |
| P-4 | Calibrations described | departs | A-03, A-10 |
| P-5 | Control where effect absent | not enough detail to tell | region IV coverage, C-10 |
| P-6 | Alternatives tested by measurement | departs | Topic 4 |
| P-7 | Processing described | departs | Topics 1, 3 |
| P-8 | Robustness, raw data | not enough detail to tell | Topic 6 |
| P-9 | Evidence proportional | departs | C-07, C-09 |
| P-10 | Independent lines of evidence | departs | B-03 (transport only) |
| P-11 | Conclusions match results | departs | C-07, C-10, C-11, E-02 |
| P-12 | Values consistent | departs | A-03, D-01, C-05 |
| P-13 | Figures match text | departs | C-05, D-07, B-04 |
| P-14 | Devices and replication | departs | Topic 5 |
| P-15 | Selections disclosed | not enough detail to tell | cut at E = 0.575 V/nm chosen at state centre, stated |
| P-16 | ±B separation | not enough detail to tell | Topic 1 |
| P-17 | Fitted Středa slope | departs | B-04 |
| P-18 | Edge or bulk probe | departs | B-03 (optional) |
| P-19 | Activated fit range and formula | departs | B-09 |

## Effect on verdicts

No verdict changed.
