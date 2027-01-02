# Methods

## Topic 1: Inelastic neutron scattering coverage and normalisation

**What the paper does.** Co-aligned 58Ni crystals (10.74 g), AMATERAS, four incident energies, 0.3, 12 and 23 K, 135° rotation (p. 8). Absolute units from comparison with earlier data (Fig. S1).

**What standard practice requires.** Absolute units from a stated standard with its uncertainty, and magnetic form factor handled [C-007].

**Assessment.** Sound for the mapping: wide Q-E coverage, isotope substitution, phonons identified by their positions. Gap: the normalisation is in a figure not supplied, and integration widths for Figs. 1 and 2 are not stated.

**Claims affected.** B-01, B-14.

**What would close it.** Fig. S1 or a vanadium normalisation; integration widths.

## Topic 2: Comparing temperatures

**What the paper does.** Compares raw intensities at three temperatures (Fig. 3) and subtracts 23 K from 0.3 K (Fig. 2).

**What standard practice requires.** chi'' = (constant) x (1 - exp(-E/kT)) x S for temperature comparison [C-007]; a measured or modelled background.

**Assessment.** Gap. The factor is 0.22 (23 K) and 0.38 (12 K) at 0.5 meV and 1 at 0.3 K, comparable to the whole effect claimed. The difference maps contain negative values below about 2 meV that the colour scale shows as zero. Redrawn below from the digitised vector points of Fig. 3 (no background subtracted).

![Fig. 3 as plotted and after the thermal factor](figures/fig3_bose.png)

*Top: intensity as in Fig. 3 for three of the six wavevectors. Bottom: the same points times 1 - exp(-E/kT). Redrawn from Fig. 3 of Zheng et al., arXiv:2603.02747v1; points digitised by this review, error bars omitted, points below 0.12 meV omitted.*

**Claims affected.** B-10, C-01, C-02, E-08.

**What would close it.** Bose-corrected chi'' with an empty-can background, and signed difference maps.

## Topic 3: Theory compared with data

**What the paper does.** DFT+U bands without spin-orbit coupling, compressed by 60, then RPA (pp. 5, 9-10); DFT+DMFT susceptibility in Fig. S7.

**What standard practice requires.** Fitted parameters declared, quantitative comparison of dispersion and intensity, as in the cited work on CeCu2Si2 [C-006].

**Assessment.** Gap. The energy scale is an input; RPA interaction values are not given; comparison is by eye between arbitrary and absolute units; (0 1 L) disagrees.

**Claims affected.** D-01 to D-06, F-01.

**What would close it.** Calculations with spin-orbit coupling, common-scale cuts, a competing local-moment model.

## Topic 4: Correlated band structure and topology

**What the paper does.** DFT+DMFT (U = 6.0, J = 0.7 eV) at 290, 23, 12 K; topological Hamiltonian; Wilson loops (pp. 6-7, 10-12).

**What standard practice requires.** Gap over the whole zone, four Z2 indices [C-008], a gapped state for an insulator invariant [C-009], robustness to U and double counting.

**Assessment.** Sound in showing the temperature evolution and a nontrivial strong index within the model. Gap: no ky planes, no 3D gap value, no sensitivity test, Fig. 4D without an energy axis, no calculation below 12 K. The methods speak of a Chern number and quantum anomalous Hall coefficient (pp. 11-12) where a Z2 index is meant, and quote Im Sigma = -14 meV at 12 K next to calling it negligible at low T.

**Claims affected.** E-02, E-04, E-05, E-06, F-02.

**What would close it.** ky loops, mesh gap, U and double-counting scan.

## Topic 5: Availability

**What the paper does.** Data on request; no code; Figs. S1-S8 not in the posting.

**What standard practice requires.** Deposited data and supplied supplement.

**Assessment.** Gap.

**Claims affected.** B-01, B-05, B-12, B-13, C-03, D-02, E-07.

**What would close it.** Upload the supplement; deposit data and inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | state named consistently | departs | F-02 |
| P-2 | figures match text, axes | departs | D-05, E-04 |
| P-3 | data and code availability | departs | Topic 5 |
| P-4 | supplement available | departs | Topic 5 |
| P-5 | processing settings described | departs | E-09; Topic 1 |
| P-6 | thermal factor removed | departs | Topic 2; C-01 |
| P-7 | background and unprocessed data | departs | Topic 2; B-10 |
| P-8 | magnetic character established | complies | B-06 |
| P-9 | normalisation and form factor | not enough detail to tell | Topic 1; B-01 |
| P-10 | error bars and scatter | complies | Fig. 3 scatter is comparable to or somewhat above the plotted bars; C-01 |
| P-11 | energies with uncertainties and fits | not enough detail to tell | B-11, B-13 |
| P-12 | quantitative theory comparison | departs | Topic 3 |
| P-13 | conclusions match results | departs | F-01 to F-03 |
| P-14 | alternatives tested | departs | D-06, F-01 |
| P-15 | continuation uncertainty | departs | E-03 |
| P-16 | robustness of DMFT | departs | E-06 |
| P-17 | whole-zone gap, four indices | departs | E-04, E-05 |

## Effect on verdicts

No verdict changed.
