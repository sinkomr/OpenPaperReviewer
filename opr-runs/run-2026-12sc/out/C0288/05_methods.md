# Methods deep-dive

## Topic 1: Response model and confusion matrix

**What the paper does.** Gaussian peaks, equal-likelihood boundaries, Eqs. (4)-(5).

**What standard practice requires.** Tail shape checked, since it controls misidentification [C-002].

**Assessment.** Sound as a construction; gap in validation: no fit or residual shown, and the Gaussian is said to "match our calibration data well" (p. 6) without a figure.

**Claims affected.** C-02, F-11

**What would close it.** Show histogram, fits and residuals on a log scale.

## Topic 2: Composition with the measured matrix

**What the paper does.** Pss = Pexp R with Pexp from maximum likelihood (p. 20).

**What standard practice requires.** Each error counted once; the matrix compared with the binomial expectation with uncertainties.

**Assessment.** Gap: Pexp(1|1) is about 0.957 against eta = 0.99, so it holds more than loss.

**Claims affected.** B-02, F-01, F-03, F-10

**What would close it.** Show Pexp and binomial matrix; repeat with the latter.

## Topic 3: Definition of fidelity for heralding

**What the paper does.** F_k = forward probability (Eq. 7).

**What standard practice requires.** For heralded states, the posterior with a stated prior [C-004, C-001].

**Assessment.** Gap: the prior given in Eq. (14) is not used.

**Claims affected.** B-03, B-04, D-05, D-06

**What would close it.** Compute posteriors for a stated source.

## Topic 4: Accept-region analysis

**What the paper does.** Likelihood-ratio threshold, Eqs. (8)-(13), Figs. 4-5.

**What standard practice requires.** Well-defined rule, yields reported, like-for-like before and after [C-002].

**Assessment.** Principle sound; rule misworded, mechanism of the bound misattributed, comparison in Fig. 7 not like for like (mostly at low k).

**Claims affected.** D-03, D-04, D-07, F-10

**What would close it.** State the rule, tau*, yields; same baseline.

## Topic 5: Uncertainty and statistics

**What the paper does.** No error bars anywhere.

**What standard practice requires.** Uncertainty on derived quantities, including eta (99.0 ± 0.60 % [C-008]).

**Assessment.** Gap: eta alone moves the k = 16 ceiling from 77 to 94 %.

**Claims affected.** F-01, F-02, F-03, F-12

**What would close it.** Propagate eta and fit uncertainties.

## Topic 6: Cross-detector consistency

**What the paper does.** Tomography diagonals for two detectors, composed model for the TES.

**What standard practice requires.** Same construction, wavelength and efficiency definition.

**Assessment.** Gap: constructions differ; MSPD efficiency is 93.7 % at 1550 nm [C-003].

**Claims affected.** F-04, F-10, F-12, F-13

**What would close it.** Process all three the same way.

## Topic 7: Availability and reproducibility

**What the paper does.** No data or code statement; calibration data not shown.

**What standard practice requires.** Data or fit parameters published.

**Assessment.** Gap.

**Claims affected.** F-01, F-11

**What would close it.** Deposit histograms, fits, matrices and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 7 |
| P-2 | analysis reproducible | departs | Topic 7 |
| P-3 | uncertainty on values | departs | F-01 |
| P-4 | uncertainty propagation | departs | Topic 5 |
| P-5 | calibration described | not enough detail to tell | F-01 |
| P-6 | numbers recompute | departs | E-02, B-02, F-10 |
| P-7 | text and figures agree | departs | C-04, D-07, F-13 |
| P-8 | novelty against prior work | departs | G-01 |
| P-9 | conclusions match results | departs | F-06, F-13 |
| P-10 | like-for-like comparison | departs | F-10, F-12 |
| P-11 | alternatives tested | departs | B-02, F-02 |
| P-12 | posterior with prior | departs | B-03 |
| P-13 | reject rule and yield | departs | D-04, F-08 |
| P-14 | response tails checked | not enough detail to tell | Topic 1 |

## Effect on verdicts

No verdict changed here. Phase 7 lowered the severity of C-04, D-03, D-06 and F-10 (07_verification.md).
