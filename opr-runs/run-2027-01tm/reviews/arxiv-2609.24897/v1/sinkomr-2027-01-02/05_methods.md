# Phase 5: Methods

## Topic 1: Samples and bulk characterization

**What the paper does.** CVT crystals, XRD (not shown), χ, Cp, ρ, M(H) (p.3-4, Figs. 1, 2).

**What standard practice requires.** Number of crystals, composition, dimensions and geometry errors [C-008].

**Assessment.** Bulk data are mutually consistent and recompute (T_C, Curie-Weiss, γ, Θ_D): sound. Gap: no crystal count, composition or uncertainties.

**Claims affected.** A-01, B-05.

**What would close it.** Refinement and EDX data, number of crystals, geometry uncertainty.

## Topic 2: Anomalous Hall extraction and scaling

**What the paper does.** Linear fit of ρxy at 6 to 8 T (Eq. 1); σ from Eq. 2; Fert-Levy form with M(8 T) fitted above 150 K (Eq. 3).

**What standard practice requires.** Spontaneous or zero-field anomalous term and magnetization below T_C, σxy against M and σxx, separation of ρ and ρ^2 terms [C-001, C-002].

**Assessment.** Below about 100 K the extraction is sound (saturated M, linear ρxy). Gaps: ρA (a 6 to 8 T intercept) is compared with M at 8 T rather than with the M intercept over the same range, which drives the apparent departure near and above T_C; the scaling compares only a linear-in-ρ form; σ/M is never plotted. No Hall antisymmetrization is described.

**Claims affected.** B-04, B-06, C-02, C-04, G-01, G-02.

**What would close it.** Plot σA/M; fit a(M)ρ + b(M)ρ^2; Arrott analysis.

## Topic 3: Temperature-dependent ARPES processing

**What the paper does.** Normalizes EDCs at −0.18 to −0.12 eV, divides by Fermi-Dirac, integrates ±10 meV (p.7-8, Fig. 8).

**What standard practice requires.** Stated resolution, resolution-convolved Fermi function or symmetrization, cycling check for aging [C-003; unverified judgement for cycling].

**Assessment.** Sound: normalization window away from E_F, three momentum windows, a flat control window, smooth trends. Gaps: no resolution, no function, no raw EDCs, no error bars, no zero on Fig. 8e, no cycling, Fig. 9 does not say which window it plots. A simulation (flat temperature-independent DOS, Gaussian resolution, bare Fermi-Dirac division, mean over ±10 meV) gives W(20 K)/W(160 K) = 1.3, 2.4, 5.6, 7.7 at 5, 10, 20, 30 meV FWHM, and ≤1.04 at 91 K/160 K. This shows sensitivity of the low-T end, not that the paper did this. The flat window 3 and the small observed 30 to 20 K step (0.94 to 1.00) argue that it is not the main source of the rise.

**Claims affected.** E-03, E-04, G-01, G-02.

**What would close it.** Raw EDCs, resolution, convolved division, repeated cleaves, temperature cycle.

## Topic 4: Resonant ARPES and comparison with DFT

**What the paper does.** Photon-energy series across U 5d-5f, difference maps, DFT overlays (Figs. 4, 6).

**What standard practice requires.** On/off resonance comparison with stated normalization (unverified judgement).

**Assessment.** The resonance series is a clear demonstration of 5f character: sound. Gaps: max-intensity normalization of difference maps; no k_z or surface analysis.

**Claims affected.** D-01 to D-04.

**What would close it.** Flux-normalized differences; hν-dependent k_z map.

## Topic 5: DFT and Berry curvature

**What the paper does.** SOC DFT with Wannier interpolation (Fig. 5); details in the supplement.

**What standard practice requires.** Settings, convergence, computed moment, functional/U sensitivity, decomposition of σint [C-009 for the method; sensitivity is unverified judgement].

**Assessment.** The symmetry labelling of the crossing is a sound element. Gaps: settings unavailable; no moment, no U test, no decomposition. The paper itself cautions on the node energy.

**Claims affected.** F-01 to F-04, G-03.

**What would close it.** Supplement with settings; DFT+U or DMFT; k-resolved Ω sum.

## Topic 6: Availability and reporting

**What the paper does.** No data statement; supplement cited at "***".

**What standard practice requires.** Data and analysis availability [C-010].

**Assessment.** Gap: STM data, intermediate spectra, full isotherms and calculation details cannot be checked.

**Claims affected.** A-01, E-02, E-06, F-01, F-02.

**What would close it.** Deposit the supplement and data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Analysis and supplement available | departs | Topic 6 |
| P-3 | Uncertainties stated | departs | Topics 1, 3; B-05, E-03 |
| P-4 | Uncertainties propagated | departs | Topics 2, 3 |
| P-5 | Calibration described | departs | Topic 3 |
| P-6 | Null or control region | complies (window 3, partial) | E-05 |
| P-7 | Alternatives tested | departs | C-02, C-04, G-02 |
| P-8 | Processing described | not enough detail to tell | Topic 3 |
| P-9 | Unprocessed data shown | departs | E-02, E-04 |
| P-10 | Robust to processing choices | not enough detail to tell | Topics 3, 4 |
| P-11 | Evidence fits tier-3 claims | departs | G-01 to G-03 |
| P-12 | Independent methods | departs | G-02, G-03 |
| P-13 | Conclusions match results | departs | B-04, G-01, G-02 |
| P-14 | Values beyond limits | complies | B-05, B-09 |
| P-15 | Consistent values | departs (minor) | B-02, B-03 |
| P-16 | Numbers recompute | complies | A-02, A-03, A-05, B-05 |
| P-17 | Figures show what text says | departs (minor) | D-03, E-01, D-04 |
| P-18 | Separate panels, separate data | complies (no duplication seen) | Figs. 4-8 |
| P-19 | Sample count | departs | Topic 1 |
| P-20 | Analysis choices disclosed | complies in part (fit ranges stated) | Topic 2 |
| P-21 | Scatter fits measurement | not enough detail to tell | Topic 3 |
| P-22 | AHE separation and σ vs M | departs | B-04, B-06 |
| P-23 | Discriminating scaling | departs | C-02, C-04 |
| P-24 | Resolution-convolved Fermi division | not enough detail to tell | E-04 |
| P-25 | Temperature cycling | departs (none reported) | E-04 |
| P-26 | DFT decomposition and sensitivity | departs | F-01 to F-04 |

## Effect on verdicts

No verdict changed.
