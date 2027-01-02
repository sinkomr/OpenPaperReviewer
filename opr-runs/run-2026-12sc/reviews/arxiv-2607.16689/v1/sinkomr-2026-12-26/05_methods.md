# Phase 5: methods

## Topic 1: Samples
**What the paper does.** Arc-melted polycrystals (Sec. 5); Cp data imported from Ref. 51; doped composition quoted as 0.25 and 0.18.
**What standard practice requires.** All probes on the same or demonstrably equivalent material, with composition and Tc per pellet [C-001 shows the difference].
**Assessment.** Gap: Ref. 51 annealed its pellets; pristine Tc 2.4 K vs 1.5-1.8 K. Ir3Si5 secondary phase in the doped sample with no fraction given.
**Claims affected.** C-06, C-08, C-11, A-08.
**What would close it.** Cp and composition analysis on the µSR pellets.

## Topic 2: Single-crystal XRD
**What the paper does.** One ~20 µm crystal per composition, 80-280 K; two models for ScIr2.
**What standard practice requires.** Test of all group-subgroup candidates, twinning and absolute structure.
**Assessment.** Sound: the cubic model is clearly rejected at 80 K. Gap: inversion symmetry is not tested.
**Claims affected.** A-03, A-04, A-06, D-04, D-09, E-04.
**What would close it.** R-3m refinement, Flack parameter, CIF files.

## Topic 3: TF-µSR analysis
**What the paper does.** Single Gaussian, field-independent σ-λ conversion at 30 mT, six gap models.
**What standard practice requires.** Field-dependent conversion when κ is modest and Hc2 is not far above the field [C-002]; several fields to separate nodes [C-003].
**Assessment.** Sound: field-cooled data to 0.3 K, normal-state subtraction in quadrature, raw spectra shown. Gap: conversion biases λ0 and the ScIr2 T-dependence; lowest T/Tc for ScIr2 is 0.18. Applying the Brandt factor with GL Hc2(T) and refitting (T/Tc<0.8), the doped s-wave gap rises from 2.16 to 2.41 kBTc and ScIr2 from 1.91 to 2.67; s+s (SSE 0.068) still fits ScIr2 better than s+d (0.083). This estimate is the review's own and depends on the assumed Hc2(T).
**Claims affected.** C-02, B-06, C-07, E-03.
**What would close it.** Refit with b(T); second field.

## Topic 4: Specific heat
**What the paper does.** Phonons from γ+βT²+δT⁴; α-model, no residual term, no error bars.
**What standard practice requires.** Error-weighted fits, residual γ, entropy balance, same-sample data.
**Assessment.** Gap. Entropy balance from the plotted points is high by about 6% (ScIr2) and 1-2% (doped). β differs eightfold between the two compositions (1.6(4) vs 0.20(3) mJ/mol-K⁴; Debye temperatures about 150 and 310 K for 3 atoms per mole), and Ref. 51 found a non-Debye normal state in its doped sample [C-001]. The s+s fit with a small gap matches or beats s+d (claim C-08; figure below), also with relative-error weighting. Table 1's s+p and s+s Cp values break nesting.
**Claims affected.** C-06, C-07, C-08.
**What would close it.** Publish data and fit code; same-pellet Cp below 0.1 Tc with field-measured normal state.

![Refit of Fig. 4](figures/refit_cp.png)

## Topic 5: ZF-µSR
**What the paper does.** Two temperatures per sample, KT fits.
**What standard practice requires.** Temperature series through Tc.
**Assessment.** Sound as a bound at about 0.01 µs⁻¹.
**Claims affected.** C-13, C-14.
**What would close it.** Λ(T).

## Topic 6: DFT
**What the paper does.** PBE+SOC, 15³ mesh; Wannier Fermi surfaces and surface map.
**What standard practice requires.** Stated treatment of substitutional disorder, structures used, convergence.
**Assessment.** Sound for orbital character and trends. Gap: doping method and input coordinates not given.
**Claims affected.** D-03, D-08, D-09, D-10, E-01.
**What would close it.** Input files and the doping model.

## Topic 7: Availability
**What the paper does.** Data on request; no code.
**What standard practice requires.** Deposited data and structure files.
**Assessment.** Gap; SI not available to this review.
**Claims affected.** A-01, A-05, A-07, E-05.
**What would close it.** Repository with spectra, Cp table, CIFs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code | departs | Topic 7 |
| P-2 | uncertainties | departs | C-02, B-06, Topic 4 |
| P-3 | controls against alternatives | departs | C-06, C-07 |
| P-4 | processing described | not enough detail to tell | Topics 3, 4 |
| P-5 | evidence in proportion | departs | C-06, E-01 |
| P-6 | consistent samples and values | departs | C-09, C-11, D-06 |
| P-7 | fit statistics | departs | C-05, C-08 |
| P-8 | σ-λ validity | departs | C-02 |
| P-9 | low-T reach | departs | C-07, Topic 3 |
| P-10 | Cp practice | departs | C-08, C-11 |
| P-11 | inversion tested | departs | A-04 |
| P-12 | topology computed | departs | D-09, D-10 |
| P-13 | TRS and nodes logic | departs | C-14 |

## Effect on verdicts
No verdict changed.
