# Methods deep-dive

## Topic 1: High-pressure XRD and phase identification

**What the paper does.** Powder in 4:1 methanol-ethanol to 35 GPa, Le Bail fits (Sec. II, Fig. 1); USPEX candidate (Sec. III).

**What standard practice requires.** Fit measures, stated composition and comparison of candidates; a fit index alone does not validate a model [C-011].

**Assessment.** Sound for the rhombohedral lattice parameters and equation of state below the transition, with a pressure marker in the chamber. Gap for the high-pressure phase: no R factors, no R-3m or alternative fits, no composition or positions.

**Claims affected.** A-04, A-05, A-06.

**What would close it.** Structure file, competing fits, decompression data.

## Topic 2: Pressure environment and consistency between probes

**What the paper does.** Methanol-ethanol for XRD and XMCD, Daphne oil for XES; ruby or gold pressure.

**What standard practice requires.** Media that stay close to hydrostatic in the range used; methanol-ethanol solidifies near 10.6 GPa at 300 K [C-007] and media broaden at low temperature [C-006].

**Assessment.** Gap. Transitions, the 100 K step and the low-temperature data all lie above or across solidification. No pressure uncertainties or gradients are reported, and an independent helium study sees no transition [C-002].

**Claims affected.** A-01, B-03, B-04, E-02.

**What would close it.** Helium or neon loadings; pressure before and after each point.

## Topic 3: Fe Kβ XES

**What the paper does.** Seven pressures at 300 K, IAD (Sec. IV).

**What standard practice requires.** A stated IAD recipe and reference spectra to convert to spin [C-010].

**Assessment.** The two-group separation is clear and well shown, including difference curves. Gap: normalisation to the end points hides the size of the change; no spin value.

**Claims affected.** B-02.

**What would close it.** Absolute IAD with high- and low-spin references.

## Topic 4: Fe K-edge XMCD

**What the paper does.** 1.3 T along c, three temperatures, area of the pre-edge feature scaled to 2 µB (Fig. 3).

**What standard practice requires.** K-edge amplitudes are hard to make absolute [C-008]; field dependence is needed to separate orientation from saturation.

**Assessment.** Showing every spectrum is sound. Gaps: no field loops; no ambient-pressure check against magnetometry, which the 30 K value fails [C-003]; integration window, baseline and errors of Fig. 3d unstated (Fig. 2b draws unexplained bars on the 300 K values); the shaded areas give a 30 K/300 K ratio of about 0.5–0.7 against 0.4 plotted. Noise estimate: rms of five signal-free 5 eV windows per spectrum against the 5 eV signal window, about a quarter of the signal at 300 K.

**Claims affected.** C-01, C-02, C-05, C-06, C-10, C-12.

**What would close it.** Field loops near ambient pressure at 30 and 300 K, tabulated areas with errors, repeat loadings.

## Topic 5: DFT

**What the paper does.** GGA with compression at fixed c/a; exchange tensor at two volumes; MAE (Sec. VI).

**What standard practice requires.** Volumes and states matched to the experimental claims (unverified judgement).

**Assessment.** Ambient lattice agrees well. Gaps: volume change misstated; c/a fixed; only the rhombohedral phase; no ground state of the spin Hamiltonian; no VASP cutoff or k-mesh; MAE normalisation unstated.

**Claims affected.** D-01, D-04, D-05, D-06, D-10, D-11.

**What would close it.** Relaxed c/a, high-pressure phase, K1 and K2 against volume.

## Topic 6: Sample, replication and availability

**What the paper does.** Names powder and single crystals; no synthesis, characterisation, number of loadings or data statement.

**What standard practice requires.** These are needed to repeat the work (C-AVAILABILITY).

**Assessment.** Gap. It matters because powder and single-crystal results on this compound differ in the literature [C-002].

**Claims affected.** A-01.

**What would close it.** Synthesis and characterisation details, loading count, data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | uncertainties and calibration | departs | A-03, C-12; Topic 4 |
| P-3 | control measurements | departs | C-05; Topic 4 |
| P-4 | ordinary alternatives tested | departs | A-01, C-05 |
| P-5 | processing described | departs | C-12; Topics 3, 4 |
| P-6 | conclusions match results | departs | E-03 |
| P-7 | internal consistency | departs | D-01, D-12, B-04, C-12 |
| P-8 | replication and scatter | not enough detail to tell | C-02; Topic 6 |
| P-9 | phase assignment quality | departs | A-04 to A-06 |
| P-10 | IAD calibration | departs | B-02 |
| P-11 | K-edge quantitative caveats | departs | C-01 |
| P-12 | hydrostaticity | departs | Topic 2 |
| P-13 | DFT matches claims | departs | D-01 to D-12 |

Figure panels of Fig. 3a–c show distinct noise; no duplicated traces were seen by eye.

## Effect on verdicts

No verdict changed.
