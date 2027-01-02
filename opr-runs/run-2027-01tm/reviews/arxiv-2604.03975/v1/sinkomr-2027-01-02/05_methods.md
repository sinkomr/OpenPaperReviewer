# Phase 5: Methods

## Topic 1: Thermoelectric transport measurement

**What the paper does.** Reports S, PF, kappa and zT from 3 to 250 K up to 13.5 T (Fig. 1d–g), field along c, gradient in plane. No apparatus, geometry, thermometry or uncertainty is described in the main text.

**What standard practice requires.** Description of technique and error sources [C-014]; the specific requirements here are reviewer judgement: thermometer field calibration, contact geometry, heat-leak estimate for kappa, same contacts or crystal for S and rho.

**Assessment.** Gap in disclosure. The data are internally consistent: PF, S and kappa reproduce zT, and rho = S²/PF is close to the 2 K Hall-bar resistivity. Geometric errors cancel in field ratios.

**Claims affected.** B-01, B-09, B-11 (precision only).

**What would close it.** A methods section with dimensions, calibration, uncertainty budget and number of crystals.

## Topic 2: Magnetotransport and two-band analysis

**What the paper does.** Mobilities from a two-band model (Fig. 1c, Note S2); rho_xx and rho_yx shown at 2 K only.

**What standard practice requires.** rho_xx(B) and rho_yx(B) with fits at the temperatures used, and the carrier densities (judgement).

**Assessment.** Gap. The 20 K curves that the S(B) analysis needs are not shown, and densities are not given.

**Claims affected.** A-05, B-07, E-03, E-01.

**What would close it.** Publish the 20 K rho_xx, rho_yx, fits and densities, and compute the multiband S(B) from them.

## Topic 3: Model fit of S(B)

**What the paper does.** S = α0ρ(B) + cB^γρ(B) (Fig. 2g). Parameters not given in the main text.

**What standard practice requires.** Stated inputs, parameters and uncertainties, and a comparison with a conventional model (judgement).

**Assessment.** Gap, and an inconsistency: the plotted normal term is not proportional to the resistivity obtained from Figs. 1d,e (claim E-03).

**Claims affected.** E-03, E-04, E-05, E-01.

**What would close it.** Release of rho(B) and fit code, and a refit.

## Topic 4: DFT and Berry curvature

**What the paper does.** Bands for collinear AFM and 45-degree canting; dOmega/dE against energy and tilt (Fig. 2a–f). No computational settings in the main text.

**What standard practice requires.** Functional, U, spin-orbit treatment, mesh, Fermi-level comparison with experiment; for transport, evaluation at the Fermi level and for the measured tensor element [C-006].

**Assessment.** Gap. The headline quantity is taken 0.13 eV below the Fermi level.

**Claims affected.** D-03, D-05, E-01, E-02.

**What would close it.** Settings, node table, and computed S_xx(B) at the Fermi level.

## Topic 5: Controls

**What the paper does.** Compares 0 T with finite field, and temperatures.

**What standard practice requires.** A comparison where the proposed mechanism is absent (judgement).

**Assessment.** Gap. No non-magnetic tritelluride, no field orientation dependence in the main text, no higher-field data.

**Claims affected.** E-01, G-01.

**What would close it.** LaTe3 or a similar non-magnetic analogue measured the same way.

## Topic 6: Samples, statistics and availability

**What the paper does.** One data set per quantity; no sample count; no data or code statement; Supplementary not with the preprint.

**What standard practice requires.** Number of independent crystals and available data (core cards).

**Assessment.** Gap.

**Claims affected.** A-03, A-04, F-01, F-03, B-01.

**What would close it.** Sample table, repeat crystal, data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available | departs | Topic 6 |
| P-2 | analysis repeatable | departs | Topic 3 |
| P-3 | uncertainties stated | departs | B-01 |
| P-4 | uncertainties propagated | departs | Topic 1 |
| P-5 | calibration in field | not enough detail to tell | Topic 1 |
| P-6 | mechanism-absent control | departs | Topic 5; E-01 |
| P-7 | alternatives tested | departs | E-01, F-03 |
| P-8 | processing described | departs | Topics 1, 3 |
| P-9 | robustness to model choice | departs | E-04, B-02 |
| P-10 | tier-3 evidence strength | departs | C-01, E-01 |
| P-11 | independent mechanism evidence | departs | D-06, E-01 |
| P-12 | conclusions match results | departs | G-02, G-03, G-04 |
| P-13 | numbers recompute and units | departs | B-04, B-05, abstract unit |
| P-14 | figures match text | departs | D-01, D-03; Fig. 2j,k labels |
| P-15 | sample number | departs | Topic 6 |
| P-16 | S and kappa method | departs | Topic 1 |
| P-17 | same crystal for S, rho | not enough detail to tell | Topic 1 |
| P-18 | rho(B) at analysis temperature | departs | Topic 2 |
| P-19 | conventional multiband first | departs | E-01 |
| P-20 | Fermi level against experiment | departs | Topic 4 |
| P-21 | Berry curvature to S_xx derived | not enough detail to tell | E-02; Note S6 |

## Effect on verdicts

No verdict changed.
