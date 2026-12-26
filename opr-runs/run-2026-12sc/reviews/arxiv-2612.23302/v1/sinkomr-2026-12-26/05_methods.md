# Phase 5: Methods deep-dive

## Topic 1: muSR decomposition of the ambient and pressure data

**What the paper does.** Four magnetic components with fractions summing to 1, two high-field lines 5-10 mT apart, one low-field line, one non-precessing term (Eq. 2; Figs. 3, 4).

**What standard practice requires.** Relaxation rates, fit quality, constraints and the covariance of overlapping components reported with the fractions (reviewer judgement; general muSR analysis [C-016]).

**Assessment.** Sound: the powder average and the background term are stated; the high-statistics GPS data show two maxima at 50 and 90 K. Gap: no relaxation rates, fm, chi-square or bounds. f1 reads 0.020 at 130, 135, 145 and 150 K in Fig. 3(b), identical values as a bound would give, and no bound is stated. f1 and f2 move oppositely at 20-31 K and at 120 K. Unfitted structure near 95-115 mT in Fig. 2(d),(e).

**Claims affected.** A-01, A-04, B-02, B-04, B-05, G-06

**What would close it.** All fit parameters versus temperature and pressure, constraints, residuals, and a refit with 1313-associated fields.

## Topic 2: Definition of the crossover temperature

**What the paper does.** Zero of a line through part of f1(T) (Figs. 3b, 4d-f).

**What standard practice requires.** A stated, reproducible rule with its sensitivity to the fit range (P-10, P-19).

**Assessment.** Gap: the range is not stated; with a floor in f1 the endpoint and the midpoint differ by 25-45 K; zero crossings vary by tens of K with the window (claim B-03).

**Claims affected.** B-03, B-07, C-05

**What would close it.** A single functional form with floor, applied to all data sets.

## Topic 3: Sensitivity of the null result at Tρ

**What the paper does.** Visual comparison of fields and f1, f2 with Tρ(p).

**What standard practice requires.** A detection limit for a null result (reviewer judgement).

**Assessment.** Gap: scatter of 0.03-0.05 in the fractions, no quantitative limit, f3, f4 and rates under pressure not shown. Sound: Bint is measured densely at three pressures and is smooth, which limits any field step to a few mT.

**Claims affected.** D-01, D-02, D-03

**What would close it.** Test for a step at Tρ(p) with stated limit.

## Topic 4: Resistivity and combined pressure fits

**What the paper does.** Parabolic fit at the minimum; seven pressures; combined with Ref. 9.

**What standard practice requires.** Definition of the anomaly, measurement geometry, pooled data justified.

**Assessment.** Sound: large monotonic shift that does not depend on the definition; curves shown. Gap: two of seven curves not shown; contacts, current and sweep direction not stated; the two data sets give slopes of -20.1 and -25.7 K/GPa.

**Claims affected.** C-01, C-02

**What would close it.** Per-set slopes and all curves.

## Topic 5: Sample and phase content

**What the paper does.** One polycrystalline sample, delta = 0.01(1), 4% La4Ni3O10, characterised in Ref. 10.

**What standard practice requires.** All known phases accounted for in a volume-sensitive local-probe decomposition.

**Assessment.** Gap: Ref. 10 v1 reports a 10-15% 1313 polymorph seen by muSR [C-002]. Sec. II.C mentions minority-phase responses identified separately in Ref. 10, but does not name the polymorph or say how it is treated here. Structure refined there as Cmcm, not Am2m.

**Claims affected.** A-01, F-05, G-04

**What would close it.** State the phase content and include it in the fits.

## Topic 6: Theory

**What the paper does.** DFT plus two-orbital Hartree-Fock with a staggered potential for Am2m, U = 1.65 eV.

**What standard practice requires.** Inputs listed; a structural comparison should test a prediction that differs.

**Assessment.** Sound: the paper says the mean field overestimates the pressure effect, underestimates the moment differentiation and does not uniquely decide the symmetry. Gap: potential value, parameter range, moments and band comparison are not in the main text; inequivalence in Am2m is an input.

**Claims affected.** F-01, F-02, F-03, F-05

**What would close it.** Supplement with parameters and code.

## Topic 7: Availability

**What the paper does.** Supplemental Material referred to with a placeholder URL and "Ref. [? ]"; no data or code statement.

**What standard practice requires.** Sharing of data and methods is recommended for reuse and reproducibility [C-017, C-018]; a statement of availability is the reviewer's expectation.

**Assessment.** Gap.

**Claims affected.** B-08, F-03

**What would close it.** Attach the supplement; deposit spectra, fit files and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 7 |
| P-2 | Analysis repeatable | departs | Topics 1, 2, 6 |
| P-3 | Uncertainties stated | departs | B-01; Topic 2 |
| P-4 | Uncertainties carried through | departs | B-07, C-02 |
| P-5 | Calibration described | complies | A-02 |
| P-6 | Comparison without effect | complies | B-02, C-01 |
| P-7 | Alternatives tested | departs | F-05, G-04 |
| P-8 | Fitting steps and constraints | departs | Topic 1 |
| P-9 | Unprocessed data shown | departs | A-05; Topic 1 |
| P-10 | Robust to processing choices | departs | B-03 |
| P-11 | Evidence matches claim size | departs | F-05 |
| P-12 | Independent measurements | complies | D-04 |
| P-13 | Conclusions match results | departs | C-05, D-01, F-05 |
| P-14 | Same samples and values | departs | A-01, C-02, G-01 |
| P-15 | Numbers recomputable | complies | B-07, C-02 |
| P-16 | Figures show what text says | departs | B-03, B-04 |
| P-17 | Sample size and replication | not enough detail to tell | one sample per technique; Topic 1 |
| P-18 | Effect sizes for null results | departs | Topic 3 |
| P-19 | Analysis choices disclosed | departs | Topic 2 |
| P-20 | Scatter fits error bars | departs | B-04, D-01 |
| P-21 | muSR rates and covariance | departs | Topic 1 |
| P-22 | Powder average and background | complies | A-03 |
| P-23 | Detection limit for null | departs | Topic 3 |
| P-24 | Anomaly definition robustness | complies | C-01 |
| P-25 | Theory tests a prediction | departs | F-05 |

## Effect on verdicts

No verdict changed.
