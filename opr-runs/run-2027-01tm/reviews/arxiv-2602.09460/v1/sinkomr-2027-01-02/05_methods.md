# Phase 5: Methods deep-dive

## Topic 1: Nernst and Seebeck transport

**What the paper does.** Meander device for the Nernst voltage, Hall bar for Seebeck, on-chip Au thermometer beside the Hall bar, field to 3 T out of plane (p.3-4, p.19-20).

**What standard practice requires.** A calibrated gradient for each geometry, stated antisymmetrization, and an uncertainty budget (unverified judgement).

**Assessment.** Sound in part: E_y is linear in gradient (Fig. S1e), the zero-gradient field sweep is flat (Fig. S1f), and several gradients were used at 300 K. Gap: no thermometer calibration, no statement of how the meander gradient relates to the Hall-bar thermometer, no antisymmetrization statement, error bars of unstated origin, Seebeck fits with non-zero intercepts (Fig. S1d), and a 10 % disagreement at 300 K between Fig. 1f and Figs. S1, S2.

**Claims affected.** B-01, B-04, B-05, C-12.

**What would close it.** Gradient calibration for both devices, raw V(H) at each temperature, one reconciled S(T) table.

## Topic 2: Derived quantities and consistency

**What the paper does.** alpha = sigma_xx S_xy + sigma_xy S_xx; S_I and S_II split; S_xy/S_xx.

**What standard practice requires.** Values that recompute and carry uncertainties.

**Assessment.** alpha recomputes at 300 K (0.93 against 0.87-0.9 A/mK, from rho_xx 112 uohm cm, sigma_xy 490 S/cm) and the angle recomputes at 175 and 300 K. Gaps: uncertainties are not carried; the introduction calls the 0.43 uV/K signal a "resistivity"; SI section numbers are miscited (TNE "Section 2", Fermi surface "section 3"); two figures are both numbered S3; Fig. 2g has the wrong conductivity unit.

**Claims affected.** C-01, C-06, C-11, C-16, E-05.

**What would close it.** Tabulated inputs with uncertainties and a proofread SI.

## Topic 3: Topological-signal extraction

**What the paper does.** Subtracts ordinary (proportional to H) and magnetization-proportional terms (p.13; Fig. S2 at 300 K); further details not given.

**What standard practice requires.** M(H) from the same film and geometry at each temperature, and tests against multi-component or inhomogeneous responses [C-002].

**Assessment.** Gap. Fit ranges, scaling factor and ordinary slope are absent; M(H) is shown only at 300 K; out of plane is the hard direction with multistep loops [C-001], so S_xy need not scale with the projected M even without any spin texture.

**Claims affected.** E-01, E-02, E-04.

**What would close it.** Full procedure, angle-dependent measurements, minor loops, imaging.

## Topic 4: First-principles ANC and comparison

**What the paper does.** PBE+U (0.45 eV), Wannier model, Eq. 2, curves for shifts of -20 to +20 meV.

**What standard practice requires.** Stated magnetization direction, k-mesh and interpolation convergence for the Berry curvature, tensor component matched to the film, one chemical potential (unverified judgement).

**Assessment.** The symmetry analysis and band structure are sound. Gaps: no k-mesh or Wannier-fit information for alpha, no magnetization direction here, no projection onto the (11-21) film geometry [C-001], no fixed chemical potential, no k-resolved decomposition.

**Claims affected.** D-04, D-06, D-07, D-08.

**What would close it.** Decomposed alpha for the actual geometry with convergence tests.

## Topic 5: Scaling analyses

**What the paper does.** alpha/T against ln T; alpha/sigma against known topological magnets.

**What standard practice requires.** Wide temperature window and a model fit [C-006]; alpha/sigma treated as an indication, not a proof [C-004].

**Assessment.** The data fit ln T from 150 to 300 K (better than linear in T), a factor-of-two window. Neither analysis separates intrinsic from extrinsic terms.

**Claims affected.** C-07, C-08, C-09, C-10.

**What would close it.** Films of varied disorder and a calculated alpha(T) overlay.

## Topic 6: Samples, replication and availability

**What the paper does.** One film family (50 nm); growth and structure deferred to ref. [16]. No data or code statement.

**What standard practice requires.** Number of films and devices stated; data available.

**Assessment.** Gap: numbers not stated and no data or code statement.

**Claims affected.** B-05, E-01.

**What would close it.** A statement of devices measured and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available | departs | Topic 6 |
| P-2 | procedures repeatable | departs | E-05; Topic 4 |
| P-3 | null control | departs | E-04 (only zero-gradient sweep) |
| P-4 | alternatives measured | departs | E-04, C-04 |
| P-5 | processing described | departs | E-05 |
| P-6 | raw data shown | complies | Fig. S1; Topic 1 (partly) |
| P-7 | residual robust | not enough detail to tell | E-01 |
| P-8 | evidence matches tier | departs | D-08, E-04 |
| P-9 | independent evidence | departs | D-07, E-03 |
| P-10 | abstract matches body | departs | C-11, D-06 |
| P-11 | benchmarks referenced | departs | C-14, B-06 |
| P-12 | one value per quantity | departs | B-04, B-05 |
| P-13 | numbers recompute | complies | C-12, Topic 2 |
| P-14 | figures match text | departs | C-16, D-09, D-03 |
| P-15 | panels distinct data | complies | Fig. 1e and S1f are different sweeps |
| P-16 | number of samples | departs | Topic 6 |
| P-17 | analysis choices disclosed | departs | E-02, D-06 |
| P-18 | scatter against errors | not enough detail to tell | Topic 1 |
| P-19 | uncertainty on headline values | departs | B-05 |
| P-20 | propagated uncertainty | departs | Topic 2 |
| P-21 | thermometer calibration | departs | Topic 1 |
| P-22 | M on same film and geometry | not enough detail to tell | Topic 3 |
| P-23 | multi-component test | departs | E-04 |
| P-24 | tensor component and geometry | departs | D-06 |
| P-25 | one chemical potential | departs | D-06 |
| P-26 | ln T tested | departs | C-08 |
| P-27 | intrinsic beyond bound | departs | C-10 |

## Effect on verdicts

No verdict changed.
