# Phase 5: Methods deep-dive

## Topic 1: Magnetic volume fraction from weak TF

**What the paper does.** Eq. 3 with room-temperature asymmetry as reference; substrate and plate subtracted; reference level from TRIM.SP (pp. 5, 14).

**What standard practice requires.** Stopping fractions and non-sample signals determined and checked, as by the energy scans of ref. [23] [C-001].

**Assessment.** Sound in concept and the temperature dependence is direct. Gap: no inputs, uncertainty or check for the reference levels; x = 10% and 25% give 0.61 and 0.47 with equal caps; several data exceed their level.

**Claims affected.** A-03, C-01, F-01

**What would close it.** Per-sample stopping fractions with uncertainties and energy scans.

## Topic 2: ZF stretched-exponential analysis

**What the paper does.** Single stretched exponential plus background line (Figs. 1, S4, S5).

**What standard practice requires.** Parameters tabulated, constraints stated; beta near 2 at high temperature read as the paramagnetic limit [C-001].

**Assessment.** Gap: no amplitudes or rates reported; beta is non-monotonic at x = 5 and 25% and close to 2 where the text says below 2. The raw spectra are sound evidence of added relaxation on cooling.

**Claims affected.** B-02, B-03, B-04

**What would close it.** Table of fit parameters.

## Topic 3: LF dynamic Kubo-Toyabe fits

**What the paper does.** Global fit of Eq. 5 at two fields for x = 10, 15, 25% (Figs. 4, 5).

**What standard practice requires.** Shared and fixed parameters, constant term and fit quality stated; magnetic and non-magnetic fractions separated.

**Assessment.** Gap: none of these is stated; some points lack error bars; 40 K data describe a partly frozen sample; the static width falls on cooling in two samples. Field range (2.5 and 10 mT) is only up to about 3-5 times the fitted widths.

**Claims affected.** E-04, E-05, H-02

**What would close it.** Fit description and a two-component model.

## Topic 4: Sampling in temperature and composition

**What the paper does.** One mosaic per composition with differing caps and thickness; one temperature below Tc0.

**What standard practice requires.** Replication for trends and several points across a transition for a null.

**Assessment.** Gap for the Tc null and the doping trends; sound for the existence of freezing at every composition.

**Claims affected.** F-04, F-05, D-03, H-01

**What would close it.** Dense low-temperature scans and replicate mosaics.

## Topic 5: Consistency of records and availability

**What the paper does.** Run log in SI D; no data or code statement.

**What standard practice requires.** Consistent sample and setting lists; data availability stated.

**Assessment.** Departures: LF sample x = 5% in the text against 10% elsewhere; 45 K against 40 K; 2.25 and 2.75 keV against 'all 3 keV'; Table IV gives B = 0 mT for the x = 10% wTF runs and Table V 100 mT at 300 K, presumably typos. Table IV lists no 7.5 or 12.5 K wTF run for x = 15%, although Fig. 2d shows points there. Run numbers on musruser.psi.ch are a real strength.

**Claims affected.** A-02, E-01

**What would close it.** Corrected tables, a data statement and analysis files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Scatter against errors | complies | Figs. 1-5 read; no anomaly |
| P-2 | Arguments recomputable | departs | F-02; Topic 1 |
| P-3 | Reference level uncertainty | departs | A-03 |
| P-4 | Consistent samples and conditions | departs | E-01 |
| P-5 | Consistent instrument settings | departs | A-02 |
| P-6 | Uncertainty on extracted values | departs | C-02, D-01 |
| P-7 | Fits described | departs | Topics 2, 3 |
| P-8 | Robustness to model choice | not enough detail to tell | E-04 |
| P-9 | Stopping and background fractions | not enough detail to tell | A-03 |
| P-10 | Static versus dynamic separated | departs | B-02, D-02 |
| P-11 | Independent samples | departs | Topic 4 |
| P-12 | Extrinsic sources tested | departs | F-01 |
| P-13 | Spin-glass identification | departs | C-03 |
| P-14 | Trends resolved | departs | D-03, E-05 |
| P-15 | Null at Tc covered | departs | F-04 |
| P-16 | Matched comparisons | departs | G-03 to G-05 |
| P-17 | Alternative mechanisms tested | departs | H-02, H-03 |
| P-18 | Data and code available | departs | Topic 5 |

## Effect on verdicts

No verdict changed in this phase. Phase 7 changed E-04, G-03, G-04 and G-05 (see 07_verification.md).
