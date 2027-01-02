# 05 Methods deep-dive

## Topic 1: Differential-resistance and lock-in measurements

**What the paper does.** Lock-in Rxx at 1.4 nA; dV/dI with 10-80 pA on a DC bias; filling and field maps (Methods, Figs. 2-3).

**What standard practice requires.** A small excitation relative to the feature width, and a fitted threshold with uncertainty when a threshold law is claimed [C-003].

**Assessment.** Sound: the excitation used for the maps is small against the peak widths, and the same structure is seen at several B⊥ and both in-plane axes. Gap: no line cuts with fitted thresholds, and no statement of how many sweeps were made or kept.

**Claims affected.** B-05, B-06.

**What would close it.** Line cuts and fitted Ic(B∥) per branch.

## Topic 2: Magnetic field calibration and offsets

**What the paper does.** Misalignment of 1.75° and trapped flux of ±9.5 mT from MR peak positions and a control filling (ED Fig. 8).

**What standard practice requires.** A calibration independent of the effect under study where possible, and stated uncertainty on the corrected axes.

**Assessment.** Mostly sound: the linear coil-offset law is a good check, and ED Fig. 8b-c give a second estimate of the flux. Gaps: the in-plane zero is defined by the peak itself; whether B⊥ values (4.5-30 mT) and the Fig. 3e-f axes are flux-corrected is not stated; the ED 8 caption calls ±9.5 mT a Bx,coil intercept, where the plotted intercepts are about 0.3 mT (9.5 mT × tan 1.75° = 0.29 mT).

**Claims affected.** B-07, D-03.

**What would close it.** State which axes are corrected and the residual uncertainty.

## Topic 3: Samples, reproducibility and domain preparation

**What the paper does.** One t1+3 device and one t2+2 map (ED Fig. 7); gate-sweep and field training (Fig. 3, ED 6).

**What standard practice requires.** Numbers of devices, cooldowns and probe pairs, and how often a feature appears.

**Assessment.** Sound: the training protocol is repeated at four temperatures and both sweep directions. Gap: the features "were not observed in every scan"; no count is given; the domain flip of Fig. 3d is not plotted.

**Claims affected.** B-02, B-09, C-01, D-01.

**What would close it.** A table of scans and states; Rxy recorded with the Fig. 3d data.

## Topic 4: The threshold model, its scale and thermal noise

**What the paper does.** A zero-temperature overdamped coordinate (Eqs. 8-15) with chosen λ and Ly.

**What standard practice requires.** For a single macroscopic coordinate, comparison of the barrier with kBT and a thermally rounded V(I) [C-010, C-013].

**Assessment.** Gap. The zero-temperature algebra is correct (C-05). Thermal noise is not treated.

*Calculation of this review.* Add fluctuation-dissipation noise to Eq. 8. In units of Ic: φ' = i - sin φ + ξ, with diffusion 1/γ and γ = M∥B/(kBT) = ħIc/(e kBT) (full barrier 2M∥B). The mean velocity follows the Stratonovich formula v = 2πD(1 - e^(-2πi/D)) / ∫₀^2π dx ∫ₓ^(x+2π) dy exp{[V(y) - V(x)]/D}, D = 1/γ, V(φ) = -iφ - cos φ. It was evaluated by numerical quadrature. ħ/e × 1 nA corresponds to 4.1 µeV.

| Ic (nA) | T (mK) | γ | largest (dV_FJ/dI)/Rdw, i ≤ 2.5 | zero-bias value |
|---|---|---|---|---|
| 0.25 | 10 | 1.19 | 1.07 | 0.52 |
| 0.25 | 25 | 0.48 | 1.01 | 0.89 |
| 0.25 | 100 | 0.12 | 0.99 | 0.99 |
| 0.5 | 10 | 2.4 | 1.19 | 0.11 |
| 0.5 | 25 | 0.95 | 1.05 | 0.65 |
| 0.8 | 10 | 3.8 | 1.31 | 0.01 |
| 0.8 | 25 | 1.5 | 1.10 | 0.36 |
| 2.5 | 25 | 4.8 | 1.38 | 0.00 |
| 2.5 | 100 | 1.19 | 1.07 | 0.52 |
| 2.5 | 700 | 0.17 | 0.99 | 0.986 |

Reading: for the thresholds seen at base temperature (0.25-0.8 nA) the model predicts at most a weak maximum, no larger than about 1.3 Rdw even at 10 mK. In Fig. 2b the B∥ = 0 trace sits about 1 kΩ above the -0.5 mT trace, a step of the size Rdw would give, while its sharpest peak rises about 7 kΩ above that; the thermally rounded model allows only about 0.3 Rdw above the plateau R0 + Rdw. At 700 mK and B∥ = 1 mT (Ic = 2.5 nA) the model gives |MR| ≤ 1.4 %; Fig. 3e shows 4-5 %. Sensitivity: at small γ the difference scales roughly as γ², so dIc/dB∥ = 1.6-3.3 nA/mT gives about 0.6-2.5 %. These bounds take Rdw ≫ R0; reaching 4 % needs a slope above about 4 nA/mT as well as Rdw ≫ R0, whereas the 30 % MR at base temperature suggests Rdw is nearer 0.3 of the total.

Assumptions: one rigid coordinate; noise set by a bath at the refrigerator temperature; spin-transfer efficiency P ≤ 1 (a smaller P lowers the barrier for a given Ic). A hotter electron system strengthens the conclusion. A torque of more than ħ per electron, a non-thermal stabilization or a many-coordinate wall would change it. The result would be falsified as an objection by a measured barrier much larger than ħIc/e.

**Claims affected.** C-02, C-04, C-06, C-07, C-09, E-02.

**What would close it.** Temperature dependence of one resonance fitted with a thermally rounded form.

## Topic 5: Alternatives and nulls

**What the paper does.** Control fillings (Fig. 1d); depinning and Joule heating arguments (p. 3-4).

**What standard practice requires.** Each competing mechanism tested by a distinct observable, including anisotropy-set wall motion [C-012].

**Assessment.** Sound: control fillings and the B∥ dependence argue against simple heating. Gap: moving-wall and domain-switching explanations are not separated from precession, and no frequency test is made.

**Claims affected.** C-01, C-02, C-03, C-04, E-03.

**What would close it.** Shapiro-type locking; local magnetometry under bias.

## Topic 6: Availability

**What the paper does.** "Source data are available"; other data on request. No code.

**What standard practice requires.** Deposited data behind the figures.

**Assessment.** Gap: no source data are attached to the arXiv record.

**Claims affected.** None.

**What would close it.** A data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | calibration and uncertainty | departs | Topic 2 |
| P-3 | control settings and nulls | complies | B-01; B-02 |
| P-4 | processing and scan selection | not enough detail to tell | Topic 1, 3 |
| P-5 | evidence excludes other mechanisms | departs | Topic 5; C-04 |
| P-6 | internal consistency | departs | C-05, C-07; synthesis section 4 |
| P-7 | devices, cooldowns, frequency | not enough detail to tell | Topic 3 |
| P-8 | threshold fit and intercept | departs | B-06 |
| P-9 | temperature dependence and rounding | departs | Topic 4; E-02 |
| P-10 | moving-wall alternative | departs | C-01 |
| P-11 | frequency-locking test | departs | C-03; E-04 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 recomputed the table (07_verification.md).
