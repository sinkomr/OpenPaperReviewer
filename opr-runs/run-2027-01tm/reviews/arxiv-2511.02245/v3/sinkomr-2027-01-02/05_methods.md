# Phase 5: Methods deep-dive

## Topic 1: Core-level spectroscopy and fits
**What the paper does.** Te 3d, Ni 2p and Te 3p at 1.5 and 6.5 keV, fitted with asymmetric main peaks and constrained spin-orbit ratios and splittings (Figs. 1, 2; Tables I, II).
**What standard practice requires.** Stated lineshapes, constraints, background and calibration.
**Assessment.** Sound. EF calibration with Au and the constraints are stated; two photon energies agree. Small point: captions give 20 K, Sec. II gives 25 K.
**Claims affected.** A-02 to A-05.
**What would close it.** Nothing needed.

## Topic 2: Resonant PES and the Cini–Sawatzky estimate
**What the paper does.** 849.25 eV spectrum, Shirley background from 5 eV, self-convolution, difference to the satellite at 851.75 eV (Fig. 5).
**What standard practice requires.** A construction valid for the band filling, or a stated correction; the partial DOS isolated from other orbitals; an uncertainty budget [C-007].
**Assessment.** Gap. The Ni shell is not full; no Te 5p contribution is removed; one satellite photon energy is used; the ±0.5 eV in the figure has no derivation.
**Claims affected.** B-04, B-05, D-03.
**What would close it.** Cini line-shape calculation with variations of background, Te 5p weight and photon energy.

## Topic 3: Cluster-model parameters and fitting
**What the paper does.** Three-configuration NiTe6 cluster; Udd fixed; ∆, Teg, 10Dq varied by eye, one at a time (Figs. 7–9).
**What standard practice requires.** All parameters listed, including the core-hole potential; a fit measure; sensitivity to each optimized value.
**Assessment.** Gap. Udc and broadening widths are not given; no residual; Udd never varied against NiTe2 spectra; NiO curves are nearly degenerate. The sign of ∆ is well supported by Fig. 8a.
**Claims affected.** C-01 to C-07, D-02.
**What would close it.** A residual map over (Udd, ∆, Teg) with Udc stated.

## Topic 4: From cluster results to band topology
**What the paper does.** Infers the necessity of Udd for the Dirac semimetal from Udd > |∆| and a schematic (p. 10).
**What standard practice requires.** A calculation with momentum dependence, with the interaction switched as the claim requires.
**Assessment.** Gap. A single-site cluster cannot test band inversion; published DFT without added U already gives it [C-002], [C-003].
**Claims affected.** D-03, D-04.
**What would close it.** DFT+U or DFT+DMFT with U scanned from zero.

## Topic 5: Consistency of reported numbers
**What the paper does.** Parameters appear in Table III, the text and captions.
**What standard practice requires.** One value per quantity.
**Assessment.** Gap, of a minor kind: dn 9.04 from the weights against 9.1; NiO dn 9.1 in the text against 8.14; Teg 1.2 eV (p. 8) against 1.8 eV; NiO Teg 2.5 (Fig. 11) against 2.4; ∆ = 1.5 for −1.5 eV; "0.4.2%"; "nearly" against "more than" one electron.
**Claims affected.** C-08, C-10.
**What would close it.** Correcting the text.

## Topic 6: Data and code availability
**What the paper does.** No statement; no deposited spectra or QUANTY input.
**What standard practice requires.** Data and inputs for the main results.
**Assessment.** Gap.
**Claims affected.** none.
**What would close it.** Deposit spectra and input files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | analysis repeatable | departs | Topic 3 |
| P-3 | one value per quantity | departs | Topic 5; C-10 |
| P-4 | uncertainties on headline values | departs | B-04, C-02 |
| P-5 | processing robustness | not enough detail to tell | B-03, B-04 |
| P-6 | resonant PES practice | complies | B-01, B-02 |
| P-7 | Cini–Sawatzky applicability | departs | B-04; Topic 2 |
| P-8 | like-for-like comparison | departs | B-05, D-02 |
| P-9 | core-level calibration and fits | complies | Topic 1 |
| P-10 | cluster parameters listed | departs | Topic 3 |
| P-11 | fit measure and sensitivity | departs | C-02, C-05, C-07 |
| P-12 | Slater reduction justified | departs | C-04 |
| P-13 | magnetism consistency | departs | D-01 |
| P-14 | independent lines of evidence | departs | D-01, D-05 |
| P-15 | tier-3 evidence | departs | D-03 |
| P-16 | literature statements match | departs | E-01 to E-07 |

## Effect on verdicts

No verdict changed.
