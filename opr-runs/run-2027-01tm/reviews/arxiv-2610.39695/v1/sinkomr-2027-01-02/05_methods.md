# 05 Methods deep-dive

## Topic 1: Acquisition of the helicity maps

**What the paper does.** Static CDAD and LDAD come from one scan with a modulated XUV polarization (p. 30). The pump states s, σ+ and σ− are separate maps (Figs. 2, S2). Only zero delay is shown. No count rates, durations, order or repeats are given (pp. 17-18).

**What standard practice requires.** A delay reference where the effect must vanish, and repeated or interleaved pump states; recent double-dichroism and circular-gap work shows delay dependence [C-002, C-004].

**Assessment.** Gap. The XUV modulation is sound. The pump-state comparison has no drift control, on top of a static dichroism that saturates the scale. The lower-lobe zero crossings of Fig. 2b and 2c differ by about 0.01 Å⁻¹; re-centring on them does not remove the helicity difference, so a rigid k shift is not its only possible cause.

**Claims affected.** C-02, D-01, F-01.

**What would close it.** Helicity switching within a scan, negative-delay maps, repeats.

## Topic 2: Processing from counts to Fig. 3

**What the paper does.** Fig. 3 is said to be the difference of Fig. 2b and 2c. No other step is described.

**What standard practice requires.** Every step stated, unprocessed data shown.

**Assessment.** Gap, and the most serious one. Fig. 3a is mirror-symmetric in k_y to within rounding (mean absolute difference from its mirror image 0.003 of 255 grey levels), exactly flat outside a central region, and not what the subtraction of the Fig. 2 images gives (figures/dd_from_fig2_vs_fig3a.png). MDCs and EDC inherit this.

**Claims affected.** D-02, D-03, D-04, D-05.

**What would close it.** Arrays and script; each step (symmetrization, mask, smoothing, normalisation, windows) with its effect shown.

## Topic 3: Uncertainty, statistics and colour scales

**What the paper does.** No error bars, noise level, number of runs or numerical colour scale on any measured dichroism.

**What standard practice requires.** An uncertainty for each reported asymmetry from counts and repeats.

**Assessment.** Gap. The size of the effect, the central quantity, is never stated as a number.

**Claims affected.** C-02, C-03, D-02, D-05.

**What would close it.** Asymmetry values with counting and repeat uncertainties.

## Topic 4: Pump field at the sample

**What the paper does.** Fluence from PEEM images (p. 17); "∼4000 kV/cm" (p. 11); Fresnel fields with ε = 6.7 in the ab initio runs (p. 19); Fig. 4 at 4000 kV/cm marked as experimental.

**What standard practice requires.** Incident and in-plane fields stated separately.

**Assessment.** Fluence determination from the measured beam profile is a sound step. The field used in Fig. 4 is not the in-plane field: incident circular components are about 3000 kV/cm and the in-plane ones about 900-1200 kV/cm (claim E-03), giving a gap of 5-13 meV, not 67 meV [C-012].

**Claims affected.** E-03, E-05, F-01, F-03.

**What would close it.** Measured in-plane field (for example from laser-assisted photoemission sideband strength) and Fig. 4 recomputed.

## Topic 5: Sample, doping and equilibrium gap

**What the paper does.** One commercial monolayer sample on 4H-SiC with 5 % bilayer stripes (p. 18). Doping emulated with µ = 0.5 eV. Substrate gap explored only in simulation (Figs. S4, S5).

**What standard practice requires.** Measured Dirac-point energy and gap with resolution, before a topological phase is assigned [C-003, C-007].

**Assessment.** Gap. No measured gap or bound; the reported value for this class of sample, about 0.26 eV [C-003], exceeds the Floquet gap many times. The total resolution in this run is not stated; the instrument reaches 44 meV at best [C-008].

**Claims affected.** B-04, D-06, E-05, F-03.

**What would close it.** EDC fit at k_D; or gapless graphene.

## Topic 6: Photoemission model and controls in simulation

**What the paper does.** DFT velocity matrix elements, Floquet steady state, fitted probe dielectric constant, p-scaling and an intensity step (pp. 19-20); geometry, linear-proxy, field-scaling and effective-model checks (Figs. S6, S7).

**What standard practice requires.** State fitted parameters and compare on a common scale.

**Assessment.** The simulation checks are a sound test that geometry alone does not produce a helicity-odd signal in the model. They are not controls of the experiment. The three fitted factors limit what "ab initio" agreement shows.

**Claims affected.** B-05, B-06, C-06, E-06, E-09.

**What would close it.** Sensitivity of the DD to the fitted factors; resolution convolution.

## Topic 7: Availability

**What the paper does.** Data "will be openly available on Zenodo before publication"; no identifier, no code.

**What standard practice requires.** Deposit with identifier.

**Assessment.** Gap at this version.

**Claims affected.** D-03 (cannot be resolved from the paper alone).

**What would close it.** Deposit of the Fig. 2 and Fig. 3 arrays and scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Uncertainties and calibrations | departs | Topic 3 |
| P-3 | Controls where effect vanishes | departs (s pump and low fluence only) | C-01, C-02, Topic 1 |
| P-4 | Alternatives tested by measurement | departs | F-01, E-09 |
| P-5 | Processing steps described | departs | Topic 2 |
| P-6 | Robustness to processing | not enough detail to tell | Topic 2 |
| P-7 | Evidence for tier-3 claims | departs | F-01, F-03 |
| P-8 | Conclusions match results | departs | F-04, F-05, F-06 |
| P-9 | Text, figures, theory consistent | departs | C-05, D-03, D-05 |
| P-10 | Runs, noise and scatter | departs | Topic 3 |
| P-11 | Delay dependence | departs | Topic 1 |
| P-12 | Resolution against energy scale | departs | D-05, Topic 5 |
| P-13 | Field scaling in data | departs | C-03, E-07 |
| P-14 | Intrinsic versus matrix-element dichroism | not enough detail to tell | B-05, F-05 |
| P-15 | In-plane field and derived gap | departs | Topic 4 |
| P-16 | Substrate gap and doping | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
