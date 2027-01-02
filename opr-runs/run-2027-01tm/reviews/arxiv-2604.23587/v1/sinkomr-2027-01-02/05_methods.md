# Phase 5: Methods deep-dive

## Topic 1: Transport and device geometry

**What the paper does.** Four-terminal lock-in at 0.2–1 nA, symmetrized Rxx, antisymmetrized Rxy, contact conductances shown (p.16, S3).

**What standard practice requires.** The same, plus a stated geometry factor when σxy is computed.

**Assessment.** Sound for Rxx and Rxy; the contact check is a good feature. Gap: one device per angle, one contact set, twist angle uncertainty and geometry factor not given.

**Claims affected.** E-11, B-02, B-05.

**What would close it.** A second contact pair or device; the factor used for σxy.

## Topic 2: Hall decomposition

**What the paper does.** Rxy = RLH + RAH + RTH with RAH following RMCD (Fig. 4H,I).

**What standard practice requires.** An anomalous term that depends on ρxx, ρAH = a(M)ρxx + b(M)ρxx² [C-010], magnetization and transport under the same conditions, and tests against two-component AHE [C-001, C-004].

**Assessment.** Gap. Rxx changes about fivefold over the fields where the residual is defined; fit window and coefficients are not given.

**Claims affected.** E-03, E-05, E-06, E-07, F-02.

**What would close it.** Refit with ρxx dependence at one temperature; temperature series and minor loops.

## Topic 3: RMCD and Curie-Weiss analysis

**What the paper does.** RMCD slope near zero field as χ, linear fit of 1/χ from 1.7 to 14 K (p.4, S9, S10). Hysteresis loops and a stated TC criterion.

**What standard practice requires.** A stated fit window and a constant background term when the Weiss temperature is small compared with the window (reviewer judgement).

**Assessment.** Loops and TC are sound. TCW near ν = -1 is not resolved from zero; photon energy and temperature of Fig. 4C are not stated.

**Claims affected.** C-05, C-07, C-06, C-03.

**What would close it.** Window and χ0 variation; lower temperatures.

## Topic 4: nanoSQUID imaging

**What the paper does.** Point map in (ν, D) and five spatial maps at 40 mT, 1.6 K (S16).

**What standard practice requires.** Channel outline on the maps and the region probed by transport (reviewer judgement).

**Assessment.** The imaging itself is a strong independent probe; the homogeneity conclusion does not follow from the maps shown.

**Claims affected.** E-04, E-05.

**What would close it.** Outlined maps and a distribution of M in the probed region.

## Topic 5: Model-to-data comparison

**What the paper does.** Continuum model fitted to DFT at zero D and one D value; Hartree-Fock at 4.8°, 300 mV/nm, ν = -0.995, Zeeman term only, 30×30 grid, ε printed as 50 (p.19–20).

**What standard practice requires.** Matched D and ν, field in tesla, dependence on ε and grid (reviewer judgement).

**Assessment.** Gap: no convergence or ε dependence; D, ν and field axis not matched; C = 0 polarized state against observed C = -1.

**Claims affected.** E-08, E-09, E-10, E-11, E-07.

**What would close it.** Phase diagram at experimental parameters with a stated g-factor.

## Topic 6: Data and code availability

**What the paper does.** "We have included the data in the main text and supplementary materials cited." (p.10).

**What standard practice requires.** Numerical data in a repository and analysis code [card C-AVAILABILITY].

**Assessment.** Gap: only plots are given; this review had to digitize them.

**Claims affected.** none directly.

**What would close it.** Deposit the traces behind Fig. 4 and the fit code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis detail | departs | Topic 6 |
| P-2 | Uncertainties stated and carried | departs | C-05, E-06 |
| P-3 | Calibration and σxy geometry | not enough detail to tell | Topic 1 |
| P-4 | Control where effect absent | complies | A-04, ν and D maps |
| P-5 | Alternatives tested | departs | E-05, F-01 |
| P-6 | Processing described | departs | Topic 2 |
| P-7 | Evidence matches tier | departs | C-07, E-07 |
| P-8 | Conclusions match results | departs | D-05, F-02 |
| P-9 | Internal consistency | departs | C-06, E-04 |
| P-10 | Devices and repeatability | departs | B-05, Topic 1 |
| P-11 | ρxx scaling of AHE | departs | E-05 |
| P-12 | Inhomogeneous AHE excluded | departs | E-03, E-04 |
| P-13 | M and Rxy at same conditions | departs | Topic 3, E-05 |
| P-14 | Order-sensitive probe | departs | C-07, C-09 |
| P-15 | Model matched to data | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
