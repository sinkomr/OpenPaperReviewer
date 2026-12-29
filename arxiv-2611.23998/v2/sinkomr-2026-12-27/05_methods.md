# Phase 5: Methods deep-dive

## Topic 1: Time-resolved THz polarimetry

**What the paper does.** NIR pump, THz probe, two wire-grid polarizers, difference of Ey between pump polarizations [110] and [1̅10] (p. 3–4).

**What standard practice requires.** Subtraction of pump-independent offsets, and a geometry that separates electron from hole anisotropy, as in the Si study [C-001].

**Assessment.** Sound for detecting anisotropy (the difference measurement and the 2D maps are good practice). Gap: no hole-only geometry for Ge.

**Claims affected.** B-07, B-08.

**What would close it.** Pump along [100]/[010] with the probe at 45°.

## Topic 2: Relaxation-time fitting

**What the paper does.** Double exponential convolved with a Gaussian (p. 4); times plotted without error bars (Fig. 2d, 3f).

**What standard practice requires.** Uncertainties, fit window, residuals, repeat scans.

**Assessment.** Gap. The headline 10 ps is one point. The data show a bump near 2.8–3 ps (Figs. 2c, 3c, 3e); its delay is close to the round trip in a 100 µm Ge wafer (2 × 4.0 × 100 µm / c ≈ 2.7 ps), so an internal reflection is a likely cause (review calculation; the main text does not discuss it). The fit in Fig. 3(e) follows the bump, so an extra term may be described in the missing SM.

**Claims affected.** B-04, B-08, D-07.

**What would close it.** Stated fit model including any echo term, uncertainties, window dependence.

## Topic 3: Scattering calculations

**What the paper does.** Eqs. (1)–(4) at fixed carrier energy (p. 17); Monte Carlo for MIR drive (p. 19).

**What standard practice requires.** Deformation-potential rates as in [C-011] (abstract only reached), averaged over the carrier distribution.

**Assessment.** The functional forms are dimensionally consistent. Gap: no thermal average; parameters are in the missing SM. Thermal average of Fig. 2(e) gives an electron out-scattering time near 1.8 ps against Monte Carlo decay times of 2.5–3.6 ps and measured 3.6–10 ps.

**Claims affected.** B-05, B-06, D-08.

**What would close it.** Parameter table and a distribution-averaged valley-decay time.

## Topic 4: Two-pulse control

**What the paper does.** Orthogonal MIR pulses 0.87 ps apart (Fig. 3d).

**What standard practice requires.** Each pulse alone under identical settings, then both (unverified judgement, linear-response logic).

**Assessment.** Gap. The digitized two-pulse trace differs from the superposition of the single-pulse trace (figure in the synthesis; claim D-06).

**Claims affected.** D-06, E-04.

**What would close it.** The three traces with matched fluences.

## Topic 5: DC photovoltage

**What the paper does.** Hall bar, bias along [100], lock-in, offset subtraction, pump angle and fluence dependence (Appendix B).

**What standard practice requires.** Bias sweep and reversal, zero-bias null, absolute voltage (unverified judgement).

**Assessment.** The angle and fluence sweeps and the choice of a bias direction free of the Sasaki effect are sound. Gap: bias controls and absolute scale.

**Claims affected.** C-05, C-07, C-08.

**What would close it.** Bias dependence, a rotated crystal, volts.

## Topic 6: Energy estimate and availability

**What the paper does.** Drude estimate in the SM (p. 7). No data or code statement.

**What standard practice requires.** Stated inputs; accessible data.

**Assessment.** Gap: SM not supplied; data availability not stated.

**Claims affected.** E-01, E-02, E-03, D-02, D-03.

**What would close it.** Publish the SM and the traces.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data, code, SM | departs | Topic 6 |
| P-2 | Values consistent | departs | D-05 |
| P-3 | Derived numbers reproducible | not enough detail to tell | E-01, B-06 |
| P-4 | Figures show the text | departs | D-05, C-01 |
| P-5 | Null controls | departs | B-07, C-05 |
| P-6 | Alternatives measured | departs | C-05, D-06 |
| P-7 | Evidence in proportion | departs | B-08, E-04 |
| P-8 | Conclusions match results | departs | E-02, E-07 |
| P-9 | Processing described | not enough detail to tell | Topic 2 |
| P-10 | Sample and scatter | not enough detail to tell | B-04 |
| P-11 | Uncertainties | departs | Topic 2 |
| P-12 | Hole-only geometry | departs | B-07 |
| P-13 | Superposition check | departs | D-06 |
| P-14 | Bias controls | departs | C-05 |
| P-15 | Thermal averaging | departs | B-06 |

## Effect on verdicts

No verdict changed.
