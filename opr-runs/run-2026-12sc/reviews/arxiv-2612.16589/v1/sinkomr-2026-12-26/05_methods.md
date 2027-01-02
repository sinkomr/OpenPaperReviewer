# Phase 5: Methods deep-dive

## Topic 1: Devices and fabrication

**What the paper does.** Cryogenic Xe FIB lamellae, four-terminal c-axis geometry (three-terminal for Od28K), post-fabrication anneals stopped before equilibrium (pp. 3, 21).

**What standard practice requires.** Demonstrated structural and compositional integrity; sharp transitions.

**Assessment.** Sound in geometry: current path and dimensions are well defined and the zero-field transitions reach zero. Gap: XRD/STEM are asserted and not shown; agreement with bulk ρc is asserted against ref. 7's finding [C-005]; one device per doping.

**Claims affected.** A-01, A-02, B-09.

**What would close it.** Device characterisation data and replicate devices.

## Topic 2: Angle-resolved transport and alignment

**What the paper does.** Aligns the field by maximising resistance about 10 K below Tc; states run-to-run changes of several percent (p. 21). Fig. 1C shows the angle sweep.

**What standard practice requires.** A shown angle dependence with a control orientation.

**Assessment.** Sound. The 1.5° tilted data are a strong internal control with the same device and field: zero resistance returns. Rotator step and alignment reproducibility are not given.

**Claims affected.** B-01, B-02, B-03.

**What would close it.** Angle sweeps at two or more temperatures and fields.

## Topic 3: The maximum-of-V/I definition, critical current and heating

**What the paper does.** Takes the maximum of V/I from reconstructed waveforms; shows fixed-current curves (fig. S3C); quotes power up to about 100 µW; argues heating gives lower bounds.

**What standard practice requires.** Flux-flow resistance from the linear branch of I–V, as in ref. 10 [C-001], or a shown equivalent; a test for heating.

**Assessment.** Sound for the qualitative result: the rise appears at fixed currents from 30 µA up and the definition is stated. Gap: no extended linear branch exists, heating is not separated from intrinsic nonlinearity, and no thermometry check is given.

**Claims affected.** B-06, B-07, B-08, C-06, E-02.

**What would close it.** Pulsed I–V with varied duty cycle.

## Topic 4: Eq. 1 fits and derived conductivities

**What the paper does.** Fits ρ(B) above Bcr at each temperature for σc and Bσ; converts Bσ to σab with γ ≈ 110; shades γ = 100–125 (Fig. 2D, fig. S5).

**What standard practice requires.** Fit range inside the model's validity, data that constrain both parameters, uncertainty from all inputs, comparison with independent σ [C-001, C-002].

**Assessment.** Gap. Pinning, which the model omits, is said to dominate up to high fields; Bσ is at or beyond the field range at low T, so σc is an extrapolation; γ enters σab to the fourth power and the paper's own cited range is 50–110; the σab(T) shape is not compared with microwave data [C-010]. The paper does state the model's limits and that saturation is a postulate, and it shows the fit's γ-insensitivity for Bσ.

**Claims affected.** D-01, D-02, D-03, D-04, E-02, E-03.

**What would close it.** Higher fields, measured γ, independent σc and σab.

## Topic 5: Commensurability oscillations

**What the paper does.** dc-cryostat data 8–12 T (Fig. 3D) and pulsed-field data with FFT (fig. S6).

**What standard practice requires.** Period compared with an independently measured width; phase quoted only when the width precision allows.

**Assessment.** Sound for the period, which is a parameter-light geometric check, confirmed by two measurement methods. Gap for the phase: the effective width is fitted. The pulsed data are correctly used for period only.

**Claims affected.** C-01, C-02, C-04, E-05.

**What would close it.** Devices of different widths.

## Topic 6: Uncertainty, replication and availability

**What the paper does.** Gives uncertainties on the Hc2 extrapolation and a band on Fig. 2D; no error on headline resistivities; one device per doping; data and code to be deposited on publication.

**What standard practice requires.** Geometry-derived uncertainty on ρ, replicate devices, data available with the preprint.

**Assessment.** The headline effect is orders of magnitude or factors of 2–20, so missing error bars do not affect it. Data are not yet available, so the digitised values in this review could not be checked against source data.

**Claims affected.** A-05, B-09, D-04.

**What would close it.** Deposit of I–V waveforms and fit code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainty propagation | departs | D-04; Topic 4 |
| P-3 | Calibration described | not enough detail to tell | Topics 1, 2 |
| P-4 | Controls where effect absent | complies | B-01–B-03 |
| P-5 | Alternatives tested | departs | E-06 |
| P-6 | Processing described | complies | Topic 3 |
| P-7 | Independent measurements | complies | E-01, E-05 |
| P-8 | Conclusions match results | departs | E-06, F-02 |
| P-9 | Values beyond limits discussed | departs | D-04, F-01 |
| P-10 | Internal consistency | departs | A-04, D-02 |
| P-11 | Independent devices | departs | B-09; Topic 6 |
| P-12 | Choices and their effect shown | complies | figs. S3, S5 (γ effect on σab omitted) |
| P-13 | Linear flux-flow branch | departs | B-06, C-06 |
| P-14 | Fit within validity | departs | D-01 |
| P-15 | Independent check of σ | departs | D-01, D-03 |
| P-16 | Width independently known | departs | C-02 |
| P-17 | Alignment at each condition | not enough detail to tell | Topic 2 |

## Effect on verdicts

No verdict changed.
