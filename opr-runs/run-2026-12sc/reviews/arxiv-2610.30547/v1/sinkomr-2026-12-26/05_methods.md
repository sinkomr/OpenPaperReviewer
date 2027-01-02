# Phase 5: Methods

Labels: [fact] stated in the paper or a source; [calc] worked here; [spec] the review's hypothesis.

## Topic 1: Thermopower measurement and its error budget

**What the paper does.** Steady-state S with manganin–constantan differential thermocouples, about 0.5 K/mm, lead subtraction, SRM 3451 calibration; two mounts (x and y) per crystal (Sec. II).

**What standard practice requires.** Management of measurement uncertainty [C-021] (abstract level only, high-temperature scope); repeated mounts and attention to contact and geometry errors are unverified judgement.

**Assessment.** Sound: calibration against a standard reference and a pure-crystal a/b control, which few such studies show. Gap: no error bars; thermocouple spacing not given; the eutectic crystal (2.5:1) and the control (near square) differ in shape, so the y mount's short, wide heat path has no matched control. [calc] The ratio S_y/S_x cancels the absolute calibration, so placement and thermal-gradient errors are what matter.

**Claims affected.** B-01, B-02, B-04.

**What would close it.** Several remounts, or two equal bars cut along x and y; a control of the same shape.

## Topic 2: Microstructure

**What the paper does.** Optical micrograph, 2 % area fraction, 1:10 aspect (Sec. II–III). No chemical analysis (stated).

**What standard practice requires.** Statistics over the measured volume (unverified judgement).

**Assessment.** Gap: one field; orientation and aspect distributions not shown; depth distribution unknown (stated).

**Claims affected.** A-02, A-04.

**What would close it.** SEM/EBSD maps with orientation and size histograms.

## Topic 3: DFT and Boltzmann transport

**What the paper does.** PBE with spin–orbit, 30³ k, constant relaxation time, above 100 K.

**What standard practice requires.** Comparison with experiment where the approximation is doubtful [C-012] [C-009].

**Assessment.** Sound: computational settings are stated in full and the elastic constants and Poisson ratios check against [C-010] ([calc] inverting the full tensor gives ν_xy = 0.39, ν_xz = 0.21). Gap: constant-τ theory misses the magnitude in unstrained Sr2RuO4 by a factor of about four at low T [C-012] and fails near the van Hove point in La-doped crystals [C-009]; whether it fails under strain is untested. [calc] Calculated unstrained S/T ≈ 0.034 µV/K² at 100 K against measured pure ≈ 0.17, a factor of about five. [spec] A momentum-dependent τ under strain could change the size or sign of the anisotropy; assumption: scattering anisotropy matters as it does in [C-009] and [C-013]; a measurement of S under applied uniaxial strain would falsify it.

**Claims affected.** C-01, E-02, E-05.

**What would close it.** Measured S(ε) on pure Sr2RuO4, or DMFT-level transport.

## Topic 4: Strain model

**What the paper does.** Plane FEM with rigid inclusion, λ = −0.68 %, C11, C12, C66 (Eqs. 1–10); ε[001] = −0.21 ε[100]; ε[010] from a linear fit for the transport tables (Appendix C).

**What standard practice requires.** A stated plane condition consistent with the out-of-plane strain, and variation of the mismatch (unverified judgement).

**Assessment.** Gap. (i) The stiffness matrix with ε_zz omitted is a plane-strain form, while ε[001] is taken from a uniaxial-stress relation; [calc] a plane-stress surface would use C11 − C13²/C33 = 208 GPa and C12 − C13²/C33 = 82 GPa. (ii) λ rests on expansions to 2000 K (D-01). (iii) [calc] For elasticity linear in λ with a rigid inclusion, strains scale with λ, so halving the effective mismatch halves them and, near ε = 0 where Fig. 6(a) is roughly linear, roughly halves the FEM anisotropy. The sensitivity study varies geometry and boundary only. Sound: the geometry variants are shown with maps.

**Claims affected.** D-01, D-02, E-01.

**What would close it.** FEM with λ varied, a consistent out-of-plane condition, finite inclusion stiffness.

## Topic 5: Composite transport average

**What the paper does.** Series/parallel rules (Eqs. 11–14), uniform thermal conductivity implied.

**What standard practice requires.** A limit check and a stated order of combination (unverified judgement; the paper cites [C-019], abstract only).

**Assessment.** Sound: the two-component limit reproduces independently ([calc] 0.994, or 0.986 with the other combination order). Gap: the order of series and parallel combination is not stated; Ru thermal-conductivity contrast is neglected (stated); Ru S is unverified (F-06) but has little leverage.

**Claims affected.** D-04, D-06.

**What would close it.** State the algorithm; compare with a full coupled thermoelectric FEM.

## Topic 6: Consistency of scales between model and experiment

**What the paper does.** Compares anisotropy ratios only (Fig. 4(b), Fig. 8).

**Assessment.** Gap. [calc, from Fig. 1(f) at 100 K, ±0.005 µV/K²] eutectic/pure-mean: x = 0.117/0.172 = 0.68, y = 0.150/0.172 = 0.87. FEM/unstrained: x = 0.0315/0.034 = 0.93, y = 0.0344/0.034 = 1.01–1.02. The ratio agreement hides that the model does not produce the suppression seen. Cross-crystal comparison: the factors carry perhaps ±0.1.

**Claims affected.** E-02, E-03.

**What would close it.** Component-by-component comparison and a test of shunting or connectivity on the same crystal.

## Topic 7: Sample number and data availability

**What the paper does.** One eutectic and one pure crystal (stated as a limit); data on request.

**Assessment.** Gap, stated by the paper for sample number. No repository.

**Claims affected.** B-01.

**What would close it.** A second eutectic crystal; deposited S(T) files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Uncertainties on quantities | departs | Topic 1; B-01 |
| P-3 | Calibration | complies | Topic 1 |
| P-4 | Matched control | departs | Topic 1; B-04 |
| P-5 | Alternatives measured | departs | E-02, E-04 |
| P-6 | Processing described | not enough detail to tell | A-03 |
| P-7 | Statements match results | departs | B-02, E-05 |
| P-8 | Independent strain evidence | departs | E-02, E-05 |
| P-9 | Internal consistency | departs | B-06, C-03 |
| P-10 | Sample number | departs (stated) | Topic 7 |
| P-11 | Control anisotropy over all T | departs | B-02 |
| P-12 | CRTA near van Hove point | departs (partly stated) | Topic 3 |
| P-13 | Strain-model inputs | departs | Topic 4 |
| P-14 | Composite rules | not enough detail to tell | Topic 5 |

## Effect on verdicts

No verdict changed.
