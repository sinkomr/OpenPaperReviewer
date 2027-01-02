# Methods deep-dive

## Topic 1: flux-line phase biasing

**What the paper does.** A flux line sets the right-loop flux; the period is quoted once for both devices and compared with Φ0 through a geometric integral (Methods B).

**What standard practice requires.** A period per device from the data, and a calibration that can be recomputed.

**Assessment.** Gap. The plotted traces give about 130 µA (T) and 160 µA (B); the printed formula with the stated dimensions does not give the printed flux. The loop-inductance estimate is sound.

**Claims affected.** A-05, A-06, B-04.

**What would close it.** Fitted periods, current calibration and the line geometry.

## Topic 2: zero-bias conductance as the device-T signal

**What the paper does.** Uses the averaged and flux-normalized zero-bias conductance (Supp. II).

**What standard practice requires.** Extraction of Ic from I-V curves with a phase-diffusion model [C-002].

**Assessment.** Gap. No fit, no excitation or bias details. The flux periodicity is a sound demonstration of phase coherence.

**Claims affected.** A-07, D-01, D-02.

**What would close it.** Fitted I-V curves at the operating points.

## Topic 3: parity identification

**What the paper does.** Assigns parity from the stability diagram in device T and by analogy and model in device B.

**What standard practice requires.** An independent charge-state identification of each region compared with the phase [C-002].

**Assessment.** Gap. Device T: one window, about a third unmeasured, charge states read from the conductance map itself; the sign pattern is consistent with total parity. Device B: no independent information, and ref [45] describes a device B in the weakly interacting regime [C-001].

**Claims affected.** D-02, D-04, D-05, D-06, D-07.

**What would close it.** Diamonds or spectroscopy and a full phase map on both devices.

## Topic 4: definitions and processing of contrasts and maps

**What the paper does.** Defines CI (Eq. 1), calls CG the "normalized amplitude", masks parts of Figs. 4c,d.

**What standard practice requires.** Formulas that the plotted numbers follow, and stated masking rules.

**Assessment.** Gap. Fig. 2c legend values are (max-min)/max; Fig. S3b has a point above 1; CG has no formula; the masking criterion is not stated. The traces themselves are shown with their scatter, which is good.

**Claims affected.** B-02, B-03, C-01.

**What would close it.** Formulas, masking rule, code.

## Topic 5: model

**What the paper does.** Exact diagonalization of a two-site Hamiltonian with hand-chosen parameters.

**What standard practice requires.** A stated regime of validity and, for quantitative agreement, independently measured parameters.

**Assessment.** Sound as a qualitative illustration, which is how Methods C describes it. Independent diagonalization reproduces it. Gaps: the Fig. 4f axis offset, and U = 10 Γ for a device that may be in the opposite limit.

**Claims affected.** E-01 to E-04, D-04.

**What would close it.** Measured U, Γ, t and Δ per device.

## Topic 6: replication, uncertainty and availability

**What the paper does.** Two devices; single traces; no error bars on Isw or contrasts; no data or code statement.

**What standard practice requires.** Stated repeat counts, uncertainties and available data.

**Assessment.** Gap, mostly not decisive: modulations in Figs. 2c and 3d are far larger than their scatter.

**Claims affected.** none changes verdict.

**What would close it.** Deposit raw I-V sets and maps with analysis code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties on derived numbers | departs | A-05, A-06; Topic 6 |
| P-3 | Control without nonlocal effect | not enough detail to tell | B-01 |
| P-4 | Alternatives to parity tested | departs | D-02, D-04 |
| P-5 | Processing steps described | departs | Topic 4 |
| P-6 | Conclusions match results | departs | D-05, D-06, D-07 |
| P-7 | Numbers agree and recompute | departs | A-05, A-06, B-03, E-03 |
| P-8 | Separate panels, reuse stated | not enough detail to tell | A-02 |
| P-9 | Devices, sweeps, region choice | departs | C-02, D-02; Topic 6 |
| P-10 | Flux period calibration | departs | Topic 1 |
| P-11 | Phase-diffusion regime shown | departs | Topic 2 |
| P-12 | Switching statistics, Isw vs Ic | not enough detail to tell | A-08 |
| P-13 | Independent parity identification | departs | Topic 3 |
| P-14 | Model regime matches devices | not enough detail to tell | D-04; Topic 5 |

## Effect on verdicts

No verdict changed.
