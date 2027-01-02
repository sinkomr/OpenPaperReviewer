# Phase 5: Methods

## Topic 1: Samples and input valence
**What the paper does.** Vapour-transport 1T-CoTe2 with XRD lattice constants (§II.A); CoO crystal reference. Number of cleaves not stated. Co2+ d7 is taken as the model basis (§III.D).
**What standard practice requires.** Structure and phase data; a tested or referenced valence assignment (unverified judgement).
**Assessment.** Samples: sound for spectroscopy (single narrow Te lines, no oxide). Gap: the valence is imported (A-02) and the XAS comparison does not establish it (D-01).
**Claims affected.** A-02, D-01, D-04.
**What would close it.** Fits from alternative bases; reference spectra.

## Topic 2: Core-level and resonant PES
**What the paper does.** HAXPES at 6.5 keV and soft x-ray PES; resonant PES at the Co L edge; fits of three core levels.
**What standard practice requires.** Calibration to a Fermi edge, stated resolution, comparison of bulk- and surface-sensitive energies.
**Assessment.** Sound. Fermi-edge calibration and resolutions are given; two photon energies; three core levels give a consistent plasmon energy, which separates the Co 2p3/2 plasmon from the 2p1/2 satellite.
**Claims affected.** B-01 to B-03, C-01 to C-04.
**What would close it.** A stated photon-energy calibration procedure.

## Topic 3: Cini-Sawatzky determination of Udd
**What the paper does.** Integral background below the 0.8 eV peak, self-convolution, difference from the satellite at 777.15 eV (Fig. 7b).
**What standard practice requires.** The original model assumes a closed valence shell [C-003]; the 3d partial DOS should hold all 3d weight; an uncertainty.
**Assessment.** Gap. The cut restricts Co 3d to below about 1.3 eV; the d7 shell is open; ±0.5 eV in the figure is not explained; the normal-Auger kinetic energy in Fig. 5d implies 3.7–3.9 eV from the paper’s numbers.
**Claims affected.** C-05, D-03, F-01, F-03.
**What would close it.** Background and DOS variations; Auger comparison on a common energy scale.

## Topic 4: Cluster modelling
**What the paper does.** Single CoL6 cluster, three configurations, QUANTY; Udd fixed; Δ, Teg, 10Dq adjusted; Fk, Gk halved for CoTe2.
**What standard practice requires.** All inputs listed; joint variation and a figure of merit; for a metal, consideration of screening beyond one cluster (unverified judgement).
**Assessment.** Partly sound: scans of Δ and the Slater factor are shown, which lets a reader judge them. Gap: by-eye, one parameter at a time, no Udd scan for CoTe2, Upd and widths missing, satellite shape not reproduced.
**Claims affected.** D-02, D-03, D-04, D-09.
**What would close it.** Joint fit with residuals and intervals; impurity model.

## Topic 5: From parameters to topology
**What the paper does.** Schematic level diagram (Fig. 12) joined to the ARPES/DFT result of ref 21.
**What standard practice requires.** A band calculation that varies the correlation.
**Assessment.** Gap: no calculation links Udd or Δ to the inversion.
**Claims affected.** F-04, F-05, F-06.
**What would close it.** DFT+U or DFT+DMFT for CoTe2.

## Topic 6: Internal consistency and availability
**What the paper does.** Tables IV, V, SM Table I. No data or code statement.
**Assessment.** Most numbers recompute. Exceptions: dn 7.83 vs 7.91 (D-12); CoO Udd 5.0 vs 5.3 for ref 48 (D-06); Δ/Teg "small variation" (D-10); HAXPES temperature 25 K (text) vs 20 K (Fig. 1); SM Table I labels |Δ|/Teg but lists CoTe2 as 1.7 while Table IV has −1.7, which is consistent with the modulus. Data and inputs are not deposited.
**Claims affected.** D-06, D-10, D-12.
**What would close it.** Corrections; deposited spectra and QUANTY input files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available | departs | Topic 6 |
| P-2 | analysis reproducible | departs | D-09 |
| P-3 | values consistent everywhere | departs | D-06 |
| P-4 | numbers recompute | departs | D-10, D-12 |
| P-5 | figures match text | complies | group C; D-02 notes misfit |
| P-6 | separate panels, separate data | complies | Figs. 2–4 differ in scatter |
| P-7 | control comparison | not enough detail to tell | CoO contrasts; no counter-case for F-06 |
| P-8 | alternatives tested | departs | D-01, F-01, F-02 |
| P-9 | independent evidence | departs | C-05, D-03 |
| P-10 | conclusions match results | departs | E-01, F-05 |
| P-11 | causal topology claim | departs | F-04, F-06 |
| P-12 | processing described | complies | Fig. 7b, §III |
| P-13 | robustness to choices | departs | C-05, D-03 |
| P-14 | uncertainties stated | departs | C-05, D-04 |
| P-15 | uncertainties propagated | departs | F-03 |
| P-16 | calibration described | not enough detail to tell | Topic 2 |
| P-17 | number of crystals | not enough detail to tell | Topic 1 |
| P-18 | closed-shell validity | departs | C-05 |
| P-19 | Auger consistency | departs | C-05 |
| P-20 | joint constraints on parameters | departs | D-04, D-09 |
| P-21 | band calculation for topology | departs | F-04 |

## Effect on verdicts
No verdict changed.
