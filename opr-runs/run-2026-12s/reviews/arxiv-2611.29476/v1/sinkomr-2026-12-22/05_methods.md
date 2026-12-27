# Methods deep-dive

## Topic 1: Galvanostatic and voltammetric capacitance
**What the paper does.** CV (Eq. 1) and GCD (Eq. 2) on two-electrode devices over ±1.25 V, normalised to one electrode (p.19).
**What standard practice requires.** Clear metrics from measured performance [C-014]: steady cycles with charge and discharge capacities, stated normalisation, several devices.
**Assessment.** Gap: at the lowest currents discharge lasts longer than charge (Fig. 3d, S19a); the reported values cannot be re-derived from the traces with Eq. 2; e4 and e8 differ (S19, S20).
**Claims affected.** D-01, D-04.
**What would close it.** A table of Q_ch, Q_dis and C per device and current after steady state.

## Topic 2: Energy and power normalisation
**What the paper does.** Energy integrated over +1.25 to 0 V, divided by two electrode areas and 8 nm (Eqs. 3-7).
**What standard practice requires.** Areal metrics and careful volumetric definitions for on-chip devices [C-015].
**Assessment.** Integrating the positive branch with measured V(t) is a sound definition, but the plotted low-current traces give about 0.016-0.017 µWh/cm2, not the stated maximum of 0.0124. Gap: electrode-only volume quoted beside a 28 nm stack; no footprint or stack value; power inputs not listed.
**Claims affected.** D-02, D-05, D-11, D-12.
**What would close it.** Stack- and footprint-normalised values and a Ragone table.

## Topic 3: Role of the electrolyte and of water
**What the paper does.** EIS with and without VMT (S22), heating series (S24), free-standing film transport (S25).
**What standard practice requires.** A blank device and controlled humidity for a hydrated ion conductor (unverified judgement).
**Assessment.** Sound: the same device before and after VMT for EIS. Gap: no CV/GCD of the blank; humidity unstated; mobile ion not identified.
**Claims affected.** A-06, E-03, E-04.
**What would close it.** Blank devices and humidity-controlled series.

## Topic 4: Imaging ellipsometry
**What the paper does.** Maps of MXene thickness, conductivity and VMT thickness (Figs. 2h, 4a, S9-S14, S27), following ref. 38 [C-007].
**What standard practice requires.** Stated optical model and fit quality, and an electrical check of derived conductivity (unverified judgement).
**Assessment.** Sound: AFM cross-check of thickness and an explicit statement that degraded-region thicknesses are apparent. Gap: no model or uncertainties; four-probe values on the same process are far lower [C-001], [C-002].
**Claims affected.** C-01, C-02, C-05, F-01, F-03.
**What would close it.** Fit residuals, parameter correlations and four-probe data on the same chip.

## Topic 5: Cycling and degradation
**What the paper does.** CV cycling (S16), GCD cycling (Fig. 3i, S23), overvoltage (S17, S18), post-mortem AFM, STEM, ellipsometry.
**What standard practice requires.** Before/after data on the same device and replicate devices.
**Assessment.** Sound: several independent probes and a deliberate failure test. Gap: no before map; one device per voltage window; videos not supplied.
**Claims affected.** D-06, D-09, F-01, F-03, F-04.
**What would close it.** Paired before/after maps with an unbiased control.

## Topic 6: Availability and statistics
**What the paper does.** Data in article and SI; more on request; device labels e2, e4, e7, e8.
**What standard practice requires.** Deposited data and stated device counts.
**Assessment.** Gap: no repository, no device count, no uncertainties on headline values.
**Claims affected.** D-01, D-02, D-12.
**What would close it.** Deposit raw traces and fit files; report mean and spread.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Uncertainty and calibration | departs | Topic 6; A-05, C-01 |
| P-3 | Blank without VMT | departs | Topic 3; A-06 |
| P-4 | Ordinary alternatives tested | departs | F-01, D-04 |
| P-5 | Processing and model steps | not enough detail to tell | Topic 4 |
| P-6 | Evidence matches claims | departs | D-11, F-01 |
| P-7 | Independent methods | complies | A-05 (departs for conductivity, C-01) |
| P-8 | Values consistent | departs | D-10, D-11, D-09, B-04 |
| P-9 | Figures match text | complies | D-09 and F-03 are exceptions |
| P-10 | Device count and selection | departs | D-01, D-06 |
| P-11 | Coulombic efficiency physical | departs | D-04 |
| P-12 | Normalisation consistent | departs | D-01, D-02 |
| P-13 | Stack and footprint metrics | departs | D-02 |
| P-14 | Humidity control | departs | E-03, E-04 |
| P-15 | Electrical check of optical conductivity | departs | C-01 |

## Effect on verdicts
No verdict changed.
