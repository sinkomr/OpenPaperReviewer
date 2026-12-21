# Phase 5: Methods deep-dive

## Topic 1: Low-temperature heat capacity
**What the paper does.** Fits C = γT + βT³ + δT⁵ above Tc or Tf, over 6–10 K (x = 0, 0.10), 5–10 K (0.27, 0.34, 0.48) and 8–15 K (0.67), to data down to about 2 K (S4i–S14g).
**What standard practice requires.** γ is the T → 0 limit; spin glasses can add a broad magnetic contribution near Tf and a linear low-T term [C-007].
**Assessment.** Sound for x = 0 and 0.10 (jumps resolved, γ matches literature [C-005]) and the data follow the fits for 0.27–0.48. Gap for x = 0.67: the data below about 7 K lie far under the fit; windows differ between samples.
**Claims affected.** C-05, C-06, C-07, C-09, F-03.
**What would close it.** C/T vs T² to 0.4 K in several fields, a non-magnetic lattice reference, and one common analysis.

## Topic 2: Weak-moment magnetometry and MOKE
**What the paper does.** MPMS M(H) and M(T) with subtraction of the empty quartz holder, longitudinal MOKE, normalization M/M(2000 Oe) for the doping comparison.
**What standard practice requires.** Exclusion of contamination and handling signals at these moment levels [C-006].
**Assessment.** Holder subtraction and three-temperature MOKE are sound steps. Gap: no trace Fe analysis; normalization hides that the 300 K absolute signal is larger in Fe-doped crystals.
**Claims affected.** D-08, D-09, D-10, F-01.
**What would close it.** ICP-MS, several batches, saturation moment vs x, XMCD.

## Topic 3: Sample preparation and characterization
**What the paper does.** Self-flux crystals; EDX mapping, EPMA (no numbers), XRD for two compositions, XPS for x = 0.
**What standard practice requires.** Per-composition analysis table, lattice parameters, stated crystal count (P-7, P-8).
**Assessment.** Single-phase majority structure shown. Gap: values, uncertainties, growth temperatures (blank in the supporting file) and replication are missing.
**Claims affected.** A-02, A-03, A-04.
**What would close it.** Composition and lattice table, complete synthesis parameters.

## Topic 4: Transport analysis
**What the paper does.** Four-probe ρ, single-band Hall analysis, m* from γ and n, McMillan λ, Uemura plot.
**What standard practice requires.** Multiband treatment for a semimetal with a sign change in RH.
**Assessment.** Transition temperatures and linear-in-T windows are sound. Gap: single-band n and m*; the derived chain m* → TF → Uemura → pairing carries the assumption; one plotted m* is inconsistent.
**Claims affected.** B-04, C-04, C-08, B-09, B-10.
**What would close it.** Two-band fits, quantum oscillations.

## Topic 5: High-pressure measurements
**What the paper does.** DAC four-probe on ~30 µm pieces for x = 0.27 and 0.67 to ~130 GPa; synchrotron XRD on pristine only.
**What standard practice requires.** Magnetic screening for bulk superconductivity; structure on the measured composition; repeat loading.
**Assessment.** Dense pressure series with zero resistance and field dependence is sound for the existence of superconductivity. Gap: no bulk probe, one loading each, no XRD of doped samples; Hc2 only to 6 T.
**Claims affected.** E-01, E-03, E-04, E-06, E-07.
**What would close it.** ac susceptibility in the DAC, XRD of x = 0.67, Hc2 below 0.5 K.

## Topic 6: Electronic-structure calculations
**What the paper does.** WIEN2k PBE+SOC, Wannier model, surface states, DFT+U.
**What standard practice requires.** Symmetry-consistent invariants; independent U.
**Assessment.** Band structure and DOS are a reasonable description. Gap: Z2 weak indices violate cubic symmetry; U is tuned to the target moment.
**Claims affected.** A-07, A-08, D-12.
**What would close it.** Redo the WCC analysis; cRPA.

## Topic 7: Availability
**What the paper does.** Data on request (published version); arXiv version has no statement and no supporting file.
**What standard practice requires.** Deposited data for main results (checklist card).
**Assessment.** Gap: the arXiv posting omits the supporting file that carries the evidence.
**Claims affected.** none.
**What would close it.** Post the supporting file as ancillary material and deposit data.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 7 |
| P-2 | values consistent and recomputable | departs | C-08, F-05 |
| P-3 | figures match text | departs | A-04, E-04, E-08 |
| P-4 | impurity and disorder controls | departs | D-10, B-06 |
| P-5 | evidence matches claim size | departs | F-02, C-07 |
| P-6 | fits and normalization robust | departs | D-09, C-06 |
| P-7 | independent crystals, scatter | not enough detail to tell | Topic 3 |
| P-8 | uncertainties stated | departs | Topic 3 |
| P-9 | magnetic term in heat capacity | departs | C-06 |
| P-10 | impurity origin of weak moment | departs | D-10 |
| P-11 | Hc2 extrapolation | departs | E-07 |
| P-12 | symmetry of Z2 indices | departs | A-07 |

## Effect on verdicts
No verdict changed.
