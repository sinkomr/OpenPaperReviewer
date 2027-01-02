# Methods deep-dive

## Topic 1: Time-resolved photoemission and the difference spectrum

**What the paper does.** 6.2 eV probe, 3.6-4.1 eV pump, normal emission, 80 meV resolution, negative-delay background subtracted (Exp. section; SI 1).

**What standard practice requires.** A difference signal of 0.45 % of the stationary peak needs shifts and line-shape changes of the stationary spectrum bounded. This is this review's judgement (P-23), with no outside benchmark.

**Assessment.** Gap. Raw stationary and difference spectra are shown (Fig. S1), which is sound and allows the scale to be checked. No decomposition of delayed spectra is shown.

**Claims affected.** C-02, C-04, C-05, E-01.

**What would close it.** Fit of each delayed spectrum: cut-off, gap state, added peak.

## Topic 2: Time zero, instrument response and kinetics

**What the paper does.** Global Gaussian response and time zero from the hot and P transients; Eqs. (1) and (2); F-test errors (p. 14, SI 6).

**What standard practice requires.** A time-zero reference that does not depend on the model being tested, and a kinetic model linking source and product populations (review judgement).

**Assessment.** Gap. The response width agrees with the pulse lengths and residuals are shown, which is sound. The hot-electron reference fit misses its peak and long component, and source and product are fitted independently.

**Claims affected.** E-02, E-03.

**What would close it.** Independent cross-correlation; one rate-equation model.

## Topic 3: Surface preparation, band bending and depth

**What the paper does.** O2 exposure sets work function; SPV from gap-state position (SI 2); one probe energy.

**What standard practice requires.** A band-bending magnitude, a width compared with probing depth, and a depth-sensitive measurement. The width depends on donor density and dielectric constant; rutile's static value perpendicular to c is 86 at 300 K and 111 at low temperature [C-009].

**Assessment.** Gap. The two-surface comparison is a real control against vacancy-bound states. The bending difference is not quantified, the legend of Fig. S2 contradicts the text, and donor density is not given.

Calculation (ε = 100, the inputs are assumptions):

| N (cm^-3) | Debye length at 100 K (nm) | depletion width at 0.2 V (nm) |
|---|---|---|
| 1e18 | 6.9 | 47 |
| 3e18 | 4.0 | 27 |
| 1e19 | 2.2 | 15 |
| 3e19 | 1.3 | 8.6 |
| 1e20 | 0.69 | 4.7 |

Scaling: L = sqrt(ε ε0 k T / (e² N)); W = sqrt(2 ε ε0 V / (e N)). L applies to accumulation (downward bending, n-type) and W to depletion. Both break down for degenerate or strongly non-uniform doping.

**Claims affected.** A-03, D-04, D-05.

**What would close it.** Donor density, corrected Fig. S2, probe-energy or angle series.

## Topic 4: Intensities as populations

**What the paper does.** Ratio of window integrals at their maxima (p. 8, SI 4).

**What standard practice requires.** Matrix elements and momentum acceptance constrained before populations are compared (review judgement, P-25).

**Assessment.** Gap. The raw transients are shown (Fig. S4). The assumption is stated but not tested and carries the headline share.

**Claims affected.** C-05.

**What would close it.** Probe-energy, polarization and angle dependence.

## Topic 5: Excitation conditions

**What the paper does.** Action spectrum; fluence series 397-1077 µJ/cm2 (Figs. 3, 5).

**What standard practice requires.** Linearity and an estimate of excitation density (review judgement).

**Assessment.** Sound for linearity and lack of shift. The density is not stated. Calculation: 1 mJ/cm2 at 4.1 eV is 1.5 × 10^15 photons/cm2; if the absorption depth is 10-100 nm (assumed, not from a source), with reflection neglected, the density is about 10^20 to 10^21 cm^-3. "Intrinsic" single-polaron behaviour at such density is not examined.

**Claims affected.** D-01, D-08, F-02 (caveat only).

**What would close it.** State spot size, absorption coefficient and density.

## Topic 6: Replication, uncertainty and availability

**What the paper does.** Errors on fit parameters; data on request (p. 19).

**What standard practice requires.** Number of datasets and errors on headline values; data in a repository.

**Assessment.** Gap. Fig. 6c and Fig. 2d carry errors, which is sound. No count of runs, no error on 0.3 eV or 88 %, no code.

**Claims affected.** C-03, C-05, D-01.

**What would close it.** Run counts, uncertainties, deposited spectra.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data in a repository | departs | Topic 6 |
| P-2 | Analysis repeatable | not enough detail to tell | Topic 6 |
| P-3 | Uncertainties on headline values | departs | C-05, E-08 |
| P-4 | Assumptions carried through | departs | C-05 |
| P-5 | Energy and time calibration | complies | A-02; Topic 2 |
| P-6 | Control with effect absent | complies | D-01, D-03 |
| P-7 | Alternatives tested by measurement | departs | C-04, D-04 |
| P-8 | Processing steps described | complies | Exp. section |
| P-9 | Unprocessed spectra shown | complies | Fig. S1 |
| P-10 | Robustness to fit choices | departs | E-02, E-04 |
| P-11 | Evidence matches tier-3 claims | departs | C-05, D-04, F-02 |
| P-12 | Independent methods | departs | E-01 |
| P-13 | Conclusions match results | departs | F-01 to F-07 |
| P-14 | Established limits | departs | D-02, E-06, F-03 |
| P-15 | Same values everywhere | departs | E-06, A-03 |
| P-16 | Derived numbers recompute | complies | C-05, E-04 |
| P-17 | Figures match text | departs | A-03 |
| P-18 | Separate panels, separate data | complies | D-03 |
| P-19 | Number of datasets stated | departs | Topic 6 |
| P-20 | Effect sizes with uncertainty | departs | D-03 |
| P-21 | Selection of datasets disclosed | not enough detail to tell | Topic 6 |
| P-22 | Scatter fits errors | complies | E-04 |
| P-23 | Stationary shift excluded | departs | Topic 1 |
| P-24 | Independent time zero | departs | Topic 2 |
| P-25 | Matrix elements constrained | departs | Topic 4 |
| P-26 | Width against probing depth | departs | Topic 3 |
| P-27 | Compare predicted energies | complies | E-09 |

## Effect on verdicts

No verdict changed.
