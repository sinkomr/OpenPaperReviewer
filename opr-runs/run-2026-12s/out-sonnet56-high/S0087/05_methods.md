# Phase 5: Methods deep-dive

## Topic 1: specific-heat analysis

**What the paper does.** Relaxation calorimetry; fits of C = γT + βT³ + δT⁵ above the transitions (6–10 K for x = 0 and 0.10, 5–10 K for x = 0.27–0.48, 8–15 K for x = 0.67; SI captions). γ, ΘD, λ and m* follow (Fig. 2g–i).

**What standard practice requires.** γ is the low-temperature limit of the electronic C/T. Where a spin glass contributes a roughly linear magnetic term [C-013], it is separated, by field or a model, and γ is compared per magnetic or transition-metal atom (the reviewer's standard; LiV2O4 holds two V per formula unit [C-003]).

**Assessment.** Gap. Sound for the two superconducting compositions with little Fe: clear jumps, and the parent γ agrees with independent work [C-006, C-009]. For x = 0.67 the fit does not describe the data below 8 K; C/T at 2 K is about half the quoted γ. No magnetic term is separated for any doped sample, and no uncertainty or window test is given. Comparisons are per formula unit of 17 transition-metal atoms.

**Claims affected.** D-03, D-05, D-06, D-07, D-08, D-09, G-01, G-02.

**What would close it.** C(T, H) to below 0.5 K for every composition, window-variation tests, per-atom normalisation.

## Topic 2: magnetometry, impurity control and MOKE

**What the paper does.** SQUID M(T), M(H) and ac susceptibility on crystals; empty-holder background measured and subtracted (SI 1.3); longitudinal Kerr loops (Fig. 3g).

**What standard practice requires.** For signals near 10⁻⁵ µB per Rh, trace analysis of magnetic elements, attention to handling contamination [C-011], several crystals, and an element-specific probe; for a spin glass, the basic experimental properties that characterise a canonical one [C-012].

**Assessment.** Sound: holder subtraction is stated; absolute M(H) loops over many temperatures are shown in the supplement, which lets a reader check the trends; ZFC/FC and frequency-dependent ac data support glassy freezing. Gap: no trace Fe analysis, cleaning protocol, repeat crystals or control; Fig. 3f normalises away the size of the signal, and the absolute loops run opposite to the text; Kerr data are in arbitrary units without a control or images; ac susceptibility at one composition only.

**Claims affected.** E-01, E-03, E-04, E-05, E-06, E-08, G-05.

**What would close it.** ICP-MS on the measured crystals, XMCD at the Rh edge, saturation moment against x for several crystals, Kerr images.

## Topic 3: composition and structure

**What the paper does.** Self-flux growth from 99.99 % elements; EDX and EPMA for composition; laboratory XRD; XPS of Rh 3d and S 2p on the pristine crystal (Fig. 1f).

**What standard practice requires.** Reported compositions with uncertainties and refined lattice parameters.

**Assessment.** Sound: single crystals oriented along (111), a refined parent pattern, XRD indexed for the most-doped sample. Gap: no EPMA numbers, no Fe-region XPS (which in any case cannot see parts per million), no lattice parameters for doped samples, no site occupancy of Fe.

**Claims affected.** B-01, B-02, B-03, B-05.

**What would close it.** A composition table and refined cell parameters across the series.

## Topic 4: transport, Hall and magnetoresistance analysis

**What the paper does.** Four-probe resistivity and Hall to 9 T, field-reversal symmetrisation, ³He runs for low Tc; single-band carrier density; −lnT fit for the upturn.

**What standard practice requires.** In a multiband metal, a two-band analysis or the term Hall number; competing laws fitted over the same window.

**Assessment.** Sound: even and odd components separated, resistive Tc trend clear, ³He check of the x = 0.67 case. Gap: single-band n feeds m*, T_F and the Uemura plot; the −lnT window is about 0.4 decade; the square-root alternative is not shown; the coherence temperature rests on a 0.1 % maximum in a dilute alloy [C-014].

**Claims affected.** C-04, C-09, C-11, C-12, D-04, D-11.

**What would close it.** Two-band fits, residual comparison, Fe-concentration scaling of the maximum.

## Topic 5: high-pressure measurements

**What the paper does.** Diamond-anvil cell, van der Pauw leads, c-BN/epoxy gasket insulation, pressure from the diamond Raman edge; synchrotron XRD on the parent.

**What standard practice requires.** Stated pressure medium or its absence, number of runs, and a diamagnetic or thermodynamic probe before bulk superconductivity is claimed (the reviewer's judgement; no benchmark opened). For Hc2, data to low temperature and comparison with orbital and paramagnetic estimates [C-016].

**Assessment.** Sound: many closely spaced pressures to about 130 GPa, zero resistance, field dependence and I–V curves, consistent behaviour in two compositions, pressure scale stated. Gap: no pressure medium or run count stated; no magnetic probe; XRD on the parent only; no points between ambient and 1.28 GPa; Hc2 data stop at 2 K.

**Claims affected.** F-01, F-05, F-07, F-08.

**What would close it.** A second run per composition, ac susceptibility under pressure, Hc2 below 0.5 K.

## Topic 6: electronic-structure calculations

**What the paper does.** WIEN2k, PBE, spin-orbit coupling, 10×10×10 k-mesh, 128 Wannier functions, WannierTools; DFT+U for moments over U = 1–8 eV (SI 1.1, S18).

**What standard practice requires.** Topological indices consistent with symmetry, with the band cut and Wannier-centre data [C-010]; U estimated for the material [C-015].

**Assessment.** Sound: code, functional, radii and mesh are stated; DOS-derived γ recomputes. Gap: the weak indices are incompatible with cubic symmetry; no Wilson loops or representations; surface claim rests on one constant-energy map; U is not computed and the DFT+U moment is compared with an effective moment; DFT+U bands are not shown.

**Claims affected.** A-05, A-06, A-07, G-06, G-07, G-10.

**What would close it.** Wannier-centre plots, representation analysis, surface spectra along paths, cRPA U.

## Topic 7: replication, uncertainties and availability

**What the paper does.** One set of curves per composition; fit-error bars on some Hall-slope points; no data files. The arXiv version has no data-availability statement.

**What standard practice requires.** Number of crystals and runs, uncertainties on derived quantities, access to the plotted data.

**Assessment.** Gap. This matters most where trends rest on one crystal (moments against x, γ against x, the pressure diagram). The residual resistivity varies irregularly with x (about 80 to 230 µΩ cm), consistent with crystal-to-crystal scatter as large as some trends.

**Claims affected.** C-01, D-05, D-09, E-04.

**What would close it.** Error bars, crystal counts and deposited data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available and where | departs | Topic 7 |
| P-2 | analysis steps repeatable | departs | D-04 |
| P-3 | uncertainties on main quantities | departs | Topic 7 |
| P-4 | uncertainties carried into derived values | departs | D-04, D-11 |
| P-5 | composition, pressure, Kerr calibration | departs | Topics 3, 5, 2 |
| P-6 | comparison where effect absent | departs | E-01, E-03 |
| P-7 | alternatives tested by measurement | departs | D-07, E-01, G-04 |
| P-8 | tier-3 evidence excludes ordinary explanations | departs | D-05, E-01 |
| P-9 | independent measurements per headline | departs | Topics 1, 5 |
| P-10 | conclusions no stronger than results | departs | Group G |
| P-11 | values beyond limits accounted for | departs | A-06, F-08 |
| P-12 | same samples and values throughout | departs | E-04, D-11, G-09 |
| P-13 | numbers recompute from inputs | not enough detail to tell | A-03, D-04, D-09, D-10 |
| P-14 | figures show what text says | departs | A-01, C-13, E-04 |
| P-15 | separate panels show different data | complies | visual check only; no duplicates noticed |
| P-16 | processing steps described | departs | E-03, Topic 2 |
| P-17 | unprocessed data for headline results | complies | SI C(T) and M(H) panels |
| P-18 | survives reasonable analysis changes | departs | D-05, F-08 |
| P-19 | number of crystals or runs | departs | Topic 7 |
| P-20 | effect sizes with uncertainties | departs | Topic 7 |
| P-21 | data and fit choices disclosed | complies | fit windows stated in SI captions |
| P-22 | scatter consistent with measurement | complies | figures show ordinary noise |
| P-23 | γ from data following the fit | departs | D-05, Topic 1 |
| P-24 | γ compared per atom | departs | D-03, D-08 |
| P-25 | ppm-level impurities excluded | departs | E-01, Topic 2 |
| P-26 | spin glass at each composition | departs | E-08 |
| P-27 | bulk superconductivity under pressure | departs | F-07 |
| P-28 | Hc2 extrapolation and WHH | departs | F-08 |
| P-29 | pressure medium and runs | departs | Topic 5 |
| P-30 | topology consistent with symmetry | departs | A-06, A-07 |
| P-31 | U justified, matched moment | departs | G-06 |
| P-32 | resistivity maximum versus coherence | departs | C-11 |

## Effect on verdicts

No verdict changed.
