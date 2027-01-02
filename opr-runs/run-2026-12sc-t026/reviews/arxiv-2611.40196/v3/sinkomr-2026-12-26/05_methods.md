# Phase 5: Methods deep-dive

## Topic 1: Two-source vector-current geometry

**What the paper does.** Two current sources on orthogonal lead pairs of an eight-terminal disc, voltages projected on the programmed current direction (v1 Methods 3, ED Fig. 1).

**What standard practice requires.** For linear response the construction measures a rank-2 tensor [27, not opened]. For nonlinear and switching measurements the current density must be computed for the real geometry.

**Assessment.** Sound for the linear resistivity tensor (A1, R parallel and perpendicular fit the expected forms closely, v1 ED Fig. 3a). Gap for α and Ic: see C-03.

**Claims affected.** A-02, C-03, F-01.

**What would close it.** Current maps; rotated device; narrow bridges.

## Topic 2: BKT and TAFF analysis

**What the paper does.** α from power-law fits with per-curve windows, TBKT at α = 3, TAFF activation energies (v1 Methods 4, 5).

**What standard practice requires.** Test of the jump and of the resistance above TBKT, and allowance for inhomogeneity [C-004].

**Assessment.** Fits are shown with standard errors. Gaps: finite resistance at TBKT, no jump, one BKT temperature expected per film, TAFF and BKT stiffness differ by a factor of about 11 to 22.

**Claims affected.** B-03, B-04, B-05.

**What would close it.** A non-resistive two-axis stiffness measurement.

## Topic 3: Critical current as a depairing probe

**What the paper does.** dV/dI peak positions, averaged over both polarities, 2 to 8 K (v1 Methods 6).

**What standard practice requires.** Magnitude and temperature dependence compared with depairing theory [C-001].

**Assessment.** Pulsing with low duty cycle is sound. Gaps: no magnitude comparison, narrow temperature range, near-Tc formula used at low T, lead geometry.

![Digitised critical current against the two-lead-pair limit](figures/ic_lead_limit.png)

*Points: digitised from v1 Extended Data Fig. 7i-l of Xu et al., arXiv:2611.40196v1. Lines: this review's model min(I(0°)/|cos φ|, I(90°)/|sin φ|). Redrawn plot.*

**Claims affected.** C-03, C-05, C-06, C-08.

**What would close it.** Tests listed in C-03 and C-05.

## Topic 4: Strange-metal fits and correlation

**What the paper does.** Least squares over 110 to 300 K; correlation of angular curves.

**What standard practice requires.** Independent points; harmonic decomposition before correlating quantities.

**Assessment.** The A1 fit is sound and window-independent (v1 ED Fig. 8a-c). The correlation analysis does not account for shared symmetry.

**Claims affected.** E-03, E-04, E-05.

**What would close it.** Variation of the anisotropy across samples.

## Topic 5: Consistency, reporting and availability

**What the paper does.** v3 gives main text and four figures only.

**What standard practice requires.** Methods and cited supplementary items in the posted version.

**Assessment.** Gap. v3 lacks Methods, Extended Data and Supplementary Information that it cites; v1 supplies all but Supplementary Figures and Notes. Inconsistencies: Tc,onset 25 K (v1 ED Figs. 2, 6a,b) against about 20 K (Fig. 3d, ED Fig. 6e); Eu 0.34 (v1 Methods) against 0.20; Ic minima stated at 90°; v1 ED Fig. 8f plots Ic,even(2 K) with its maximum near 10 to 20° (normalised 1.02 at 0°, 0.96 at 50°), while ED Fig. 7i at 2 K has its minimum at 0° (normalised 0.89) and maximum at 50° (1.12), so the two cannot both show the same data; Fig. 1i is cited and does not exist. No data statement in v3; v1 offers data on request; no code.

**Claims affected.** A-04, C-02, F-03.

**What would close it.** A complete revised version with deposited data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 5 |
| P-2 | methods in reviewed version | departs | Topic 5 |
| P-3 | uncertainties on headline values | departs | B-05, F-03 |
| P-4 | null or rotated-device control | departs | E-05, F-01 |
| P-5 | alternatives tested by measurement | departs | B-06, D-04 |
| P-6 | processing choices disclosed | not enough detail to tell | B-01; Topic 2 |
| P-7 | evidence proportionate to tier 3 | departs | E-05, F-01 |
| P-8 | values agree | departs | Topic 5 |
| P-9 | independent devices | departs | C-07, D-02 |
| P-10 | correlation statistics | departs | E-03, E-04 |
| P-11 | current distribution established | departs | A-02, C-03 |
| P-12 | stiffness methods agree | departs | B-04 |
| P-13 | BKT tested beyond alpha = 3 | departs | B-03, B-05 |
| P-14 | depairing magnitude and T law | departs | C-05, C-06 |
| P-15 | stiffness dependence of depairing | departs | C-08 |

## Effect on verdicts

No verdict changed.
