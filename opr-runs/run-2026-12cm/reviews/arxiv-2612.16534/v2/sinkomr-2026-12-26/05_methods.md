# Methods deep-dive

The analyses in Topics 2 and 3 were done by this review on numbers read from the vector graphics of the PDF (marker centres and line vertices of Figs. 2a, 2b, 3 and S2). They are approximate: unweighted fits, my own kernel smoothing, and no α threshold beyond the plotted line windows (the paper excluded points with α > 0.58, which may matter at the two most attractive couplings).

## Topic 1: Spectroscopy and conversion to probabilities

**What the paper does.** Raman injection and ejection with Blackman pulses; heuristic desaturation (Eq. S1) then golden rule (Eq. S4). App. B, SM I.

**What standard practice requires.** Linear response, or a correction that is validated [C-001 assumes spectral functions].

**Assessment.** Sound in outline: the collapse in Fig. S1 is shown and the pulse widths recompute (4.4 and 7.2 kHz). Gap: the correction reaches a factor of about 2.3 at the cut, and its uncertainty and that of Ω, EF and background are not carried into ΔF. The sum rule ∫P dW = 1 is not reported for either direction.

**Claims affected.** B-01, B-03, C-01.

**What would close it.** Two drive strengths giving one P(W); reported sum rules.

## Topic 2: The test of the exponential relation

**What the paper does.** β is fixed from the thermometry; one amplitude (ΔF) is fitted (SM II B).

**What standard practice requires.** A test of a functional form compares the data with it, including the slope, and reports goodness of fit; the classic experimental test locates ΔF from forward and reverse work distributions [C-010].

**Assessment.** Gap. Procedure here: smooth the source spectrum (Gaussian σ = 0.082 EF), multiply by exp[∓βW], fit amplitude and β to the raw points of the other spectrum inside the plotted line window. With β fixed at 1/0.19 this reproduces the paper's ΔFfit to a mean 0.03 EF and ΔF̃fit within 0.09 EF. With β free (bootstrap 68% ranges):

| 1/kFa (inj) | β from F→B | β from B→F |
|---|---|---|
| −1.03 | 0.4 [0.1, 1.1] | 0.1 [0.1, 0.4] |
| −0.76 | 1.0 [0.2, 1.6] | 1.9 [1.5, 2.4] |
| −0.52 | 0.9 [0.4, 1.2] | 0.6 [0.2, 1.1] |
| −0.27 | 0.6 [0.1, 1.1] | 0.6 [0.1, 1.0] |
| −0.01 | 2.3 [2.0, 2.7] | 2.3 [2.0, 2.6] |
| +0.18 | 1.8 [1.4, 2.2] | 2.6 [2.4, 2.9] |
| +0.31 | 3.6 [3.3, 4.0] | 3.1 [2.7, 3.4] |
| +0.48 | 2.8 [2.4, 3.3] | 4.0 [3.7, 4.2] |

Robustness (Phase 7): single entries move by up to about 1.5 EF⁻¹ with the smoothing and weighting chosen. Across four choices, including the paper's smoothing widths (0.081 and 0.131 EF) with standard-error weights, the data values lie between 0 and 4.2 (median 1.6 to 1.9). The same procedure on ideal simulated spectra without pulse broadening returns 2.1 to 7.3, not 5.26, so these narrow windows fix β only loosely and with bias. The robust result is the comparison with simulation under identical processing (Topic 3), not any single value.

Units EF⁻¹; the thermometry value is 5.26 ± 0.83. The search floor was 0.05. The ninth coupling (+0.77) was not analysed (no usable line extracted).

**Claims affected.** A-01, B-03, B-04.

**What would close it.** The same table from the authors' raw data with their weights.

## Topic 3: Resolution, smoothing and mismatch

**What the paper does.** Simulates broadening and interaction mismatch with a determinant method (SM II C, D; Figs. S3, S4).

**What standard practice requires.** A forward model of the instrument applied to both spectra [C-002 gives the ideal relation].

**Assessment.** Partly sound: the systematics are identified and Fig. S4 shows that the pointwise ratio is badly distorted. Gap: the simulation accounts for 0.05 of 0.13 EF. This review repeated the idea independently: s-wave functional determinant for a static impurity at T = 0.19 EF (box radius 90/kF), each side at its own 1/kFa, convolved with Blackman power spectra of widths 0.138 and 0.223 EF, sampled at the experimental frequencies, then fitted as in Topic 2 with noise matched to the data's residual scatter. Check of the calculation: at unitarity W − T ln[PF/PB(−W)] is −0.45 to −0.49 EF from W = −1.2 to 0.6. Fitted β in the simulation (same order as the table above, F→B and B→F): 3.3, 2.5; 3.2, 3.0; 3.3, 3.2; 2.8, 2.5; 3.4, 3.1; 4.4, 4.3; 4.6, 4.3; 5.7, 5.5. So resolution and smoothing do lower the apparent exponent a lot (1.9 to 5.9 over the four processing choices of Topic 2), but the data lie below the simulation in all 16 cases under each choice (68% ranges separate in 15 for the first). With β fixed and matched smoothing on both sides, the simulated mean ΔF̃ − ΔF is 0.03 to 0.07 EF, consistent with the paper's 0.05; the same processing without pulse broadening gives 0.00 to 0.05 EF.

**Claims affected.** B-03, B-04, B-05.

**What would close it.** A pipeline-level forward model including desaturation, field noise and the ejection-state temperature.

## Topic 4: Free energy, contact and excess number

**What the paper does.** ΔF from the two fits; contact from the tail; ΔN from Eq. 2 with a weighted mean ΔF.

**What standard practice requires.** Independent routes agree within stated errors, and discrepant estimates inflate the error.

**Assessment.** Tail method sound (prefactor re-derived). Gap: averaging two estimates that differ by up to 3.7 error bars gives an error smaller than their difference; χ² against theory is 113 for 13 contacts and 67 for 9 ΔN values with plotted errors. The contact from ∂ΔF/∂(1/a) is consistent but weak.

**Claims affected.** C-01, D-04, D-06, E-04.

**What would close it.** Error budgets including the two-direction spread.

## Topic 5: Preparation of the two equilibrium states

**What the paper does.** Cooling >500 ms; ejection waits 3–15 ms; stationarity shown at one coupling.

**What standard practice requires.** Both initial states thermal at one temperature [C-001].

**Assessment.** Sound for the reference state; gap for the interacting state at other couplings.

**Claims affected.** A-04, B-06.

**What would close it.** Hold-time series and temperature after the wait at several couplings.

## Topic 6: Availability

**What the paper does.** No data or code statement found.

**What standard practice requires.** Data behind the headline figures available.

**Assessment.** Gap. Single-shot points are plotted as vectors, which allowed the checks here.

**Claims affected.** none.

**What would close it.** Deposit the spectra and analysis code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Samples and values consistent | complies | A-03 |
| P-3 | Derived numbers recompute | complies | D-03, E-05, Topic 1 |
| P-4 | Figures show what is said | departs | B-03, D-04 |
| P-5 | Case where theorem should fail | departs | B-06 |
| P-6 | Alternatives for agreement tested | departs | B-03, Topic 3 |
| P-7 | Independent lines of evidence | departs | E-04, Topic 4 |
| P-8 | Conclusions match results | departs | B-04, C-04, E-04 |
| P-9 | Processing steps described | complies | SM I-II |
| P-10 | Robust to processing choices | not enough detail to tell | Topic 1 |
| P-11 | Uncertainties propagated | departs | Topics 1, 4 |
| P-12 | Shots, exclusions, goodness of fit | departs | B-03 |
| P-13 | Exponent tested, not assumed | departs | Topic 2 |
| P-14 | Matched Hamiltonians and temperature | departs | A-04, B-05 |
| P-15 | Resolution effect quantified | complies | Topic 3 |
| P-16 | Linear response verified or corrected | complies | Topic 1 |

## Effect on verdicts

No verdict changed.
