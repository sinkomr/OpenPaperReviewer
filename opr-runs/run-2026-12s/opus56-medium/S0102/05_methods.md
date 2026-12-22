# Methods deep-dive

## Topic 1: Zero-field measurements and what a pulsed source can see

**What the paper does.** ZF spectra on EMU (Ho) and HIFI (Gd) at ISIS, 2-100 K and 5-50 K (p. 2, Fig. 2).

**What standard practice requires.** Compare the expected precession frequency with the source bandwidth, about 6 MHz at ISIS [C-002].

**Assessment.** Sound for locating transitions: the loss of 70-78 % of the asymmetry and the rate peaks are clear in both compounds. Gap for the ordered state: the paper's own fields (0.78-5.1 kG, 10.5-69 MHz) are all above the limit, so the signal carrying the field distribution is not recorded in either compound. Statements about a broad (Ho) or narrow (Gd) static distribution are read from the remnant.

**Claims affected.** B-06, C-02, C-05, E-04, E-06.

**What would close it.** ZF runs at a continuous source.

## Topic 2: Multi-component fitting and backgrounds

**What the paper does.** Two exponentials (Ho) or exponential plus Gaussian (Gd) with a fixed background; amplitudes and rates free at each point. Backgrounds are 0.907 % (ZF), 1.5 % (LF) and about 2.4 % (2000 G) for Ho, 11 % for Gd (pp. 3-7).

**What standard practice requires.** Fit quality, alternative functions, and shared parameters where components covary (C-PROCESSING 3).

**Assessment.** Gap. The amplitude split at 60 K changes from 13.6/8.0 % at zero field to 3.1/18.1 % at 25 G. The slow rate at 2000 G differs five- to ninefold between Figs. 7 and 8 at 4-10 K. The covariance is acknowledged on p. 8 but not tested. Showing error bars on amplitudes and rates is good practice and lets a reader see part of this.

**Claims affected.** A-02, B-04, B-07, C-08, D-06, D-09, D-10.

**What would close it.** Global fits with shared amplitudes and one background; the correlation matrix; chi-squared against a stretched exponential.

## Topic 3: Amplitude ratio as a test of geometry

**What the paper does.** Compares A1/A2 with 2:1 (Ho) and 1:2 (Gd) (p. 5, Fig. 4).

**What standard practice requires.** A derivation from site multiplicity, occupation and the powder 2/3:1/3 split [C-011].

**Assessment.** Gap. No derivation is given, and the Gd sites found on p. 9 are both 24l, which gives 1:1.

**Claims affected.** C-06, C-07, C-08.

**What would close it.** The derivation, or removal of the argument.

## Topic 4: Redfield analysis

**What the paper does.** Fits Eq. (4) to the slow rate at five temperatures (p. 7, Fig. 7, Table I).

**What standard practice requires.** Fast fluctuations [C-004]; uncertainties; parameters that reproduce the curve.

**Assessment.** Gap. Zero-field rate predicted from Table I with 0.08516 rad per microsecond per G:

| T (K) | γH (rad/µs) | γHτ | Predicted λ(0) (1/µs) | Curve in Fig. 7 (1/µs) | Ratio | Field implied by the curve (G) |
|---|---|---|---|---|---|---|
| 5 | 126.7 | 2.72 | 690 | 0.61 | 1130 | 44 |
| 10 | 120.3 | 1.50 | 362 | 0.835 | 433 | 68 |
| 30 | 93.9 | 0.57 | 108 | 0.387 | 278 | 66 |
| 50 | 71.7 | 0.39 | 57 | 0.313 | 181 | 63 |
| 60 | 66.5 | 0.35 | 47 | 0.276 | 170 | 60 |

The frequency column of Table I is the inverse of the correlation time, as it should be. Limiting the fit to the component with a regular field dependence is stated openly.

**Claims affected.** D-05, D-06, D-07, D-11, E-03.

**What would close it.** The fit script with units, and a refit.

## Topic 5: LF decoupling as evidence of inhomogeneity

**What the paper does.** Reads incomplete recovery at up to 3000 G as coexisting static and fluctuating regions (pp. 5-7).

**What standard practice requires.** Compare with the recovery expected for a uniform static field, and with a uniform dynamic state.

**Assessment.** Sound for the presence of dynamics; gap for the spatial inference. For a static field of 1488 G in a powder, averaging over directions gives 84 % recovery at 3000 G (33 % at zero field). At 5 K about half the asymmetry is recovered, so larger fields or dynamics are present, in line with the paper. Neither requires separate regions. No LF data were taken on the Gd compound.

**Claims affected.** D-01, D-02, D-03, C-09, F-01.

**What would close it.** Volume fractions, and the same LF scan on Gd.

## Topic 6: Muon sites and dipolar fields

**What the paper does.** Electrostatic sites from MEOWN, dipolar sums for K1, K2 and Gd (p. 9, Fig. 9).

**What standard practice requires.** DFT+mu or a measured frequency to validate the sites; the MEOWN paper itself defers to DFT+mu where hyperfine effects matter [C-003].

**Assessment.** Gap. Stating coordinates, Wyckoff letters and grid settings is good practice. But the two Ho sites are about 1.0 Å apart, no energies are given, the Gd magnetic structure is not stated, the Ho moments are 8.1 K values (nearly saturated, by Ref. [18]) and the Gd one is the effective moment, and validation is circular for these compounds. Coordinates and fields agree with the MEOWN paper.

**Claims affected.** E-01 to E-06.

**What would close it.** DFT+mu relaxations with energies; moments at the measured temperature; a cited Gd structure.

## Topic 7: Samples and availability

**What the paper does.** Cites a recipe; gives no characterization and no data statement (p. 2).

**What standard practice requires.** Phase purity of the measured batch, and accessible data (C-AVAILABILITY 1).

**Assessment.** Gap, of minor weight for the transitions. ISIS data usually become public after an embargo; the paper cites the proposal numbers, which helps.

**Claims affected.** A-01.

**What would close it.** A diffraction pattern, and dataset identifiers.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Sample characterization and number | not enough detail to tell | A-01; Topic 7 |
| P-2 | Same value in every place | departs | D-06, D-09, C-07; Topics 2, 4 |
| P-3 | Like-for-like control | departs | C-09, F-02; Topic 5 |
| P-4 | Uncertainties and recomputation | departs | D-05, D-06; Topic 4 |
| P-5 | Field scale against rate or width | departs | C-02, D-05, E-06; Topics 1, 4 |
| P-6 | Robustness to fit choices | departs | B-07, D-10; Topic 2 |
| P-7 | Frequencies within source bandwidth | departs | B-06, E-06; Topic 1 |
| P-8 | Static Gaussian properly identified | departs | C-02; Topic 1 |
| P-9 | Redfield validity, uniform dynamics excluded | departs | D-05, D-07, D-03; Topics 4, 5 |
| P-10 | Amplitudes linked to multiplicity | departs | C-06, C-07; Topic 3 |
| P-11 | Sites validated, inputs correct | departs | E-01, E-02; Topic 6 |
| P-12 | Data and code available | departs | Topic 7 |
| P-13 | Conclusions no stronger than results | departs | F-01, F-02, D-07 |
| P-14 | Values beyond established limits | departs | E-02 (ordered Gd moment of 7.94 against 7.0) |

## Effect on verdicts

No verdict changed.
