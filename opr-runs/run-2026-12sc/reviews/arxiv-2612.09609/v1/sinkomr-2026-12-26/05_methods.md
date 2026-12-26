# Phase 5: Methods deep-dive

## Topic 1: Flux-compensation measurement of the transfer function

**What the paper does.** A feedback current holds the read-out SQUID flux constant while ICL is swept at 4.2 K; cascaded RC filters were added (p. 3).

**What standard practice requires.** Stated noise or repeatability, and calibration of the current sources. No outside benchmark was opened for this topic.

**Assessment.** Sound in principle: compensation makes the output independent of the SQUID's nonlinear voltage–flux response, and the data are smooth over several periods. Gap: no noise figure, sweep parameters or repeat sweeps.

**Claims affected.** B-10.

**What would close it.** Residuals of the Eq. (1) fit over the full range and an overlay of repeated sweeps.

## Topic 2: Fitting and normalisation

**What the paper does.** Fits Eq. (1); normalises one period and fits a logistic function (pp. 3, 5).

**What standard practice requires.** The fit function, all free parameters and their uncertainties.

**Assessment.** The Eq. (1) fits are reproduced by this review from the plotted points (sample 1: α 0.354, σ −1.010; sample 2: α 0.370, σ −1.075). Gap: Eq. (3) as written has one free parameter, but the quoted rms values are reproduced only with centre, amplitude and offset also free; the inset midpoints are at x = 0.524 and 0.468.

**Claims affected.** B-04, B-05, B-12.

**What would close it.** State the four-parameter form or re-normalise the period so that the midpoint is at 0.5, and compare with theory fitted identically.

## Topic 3: Isolating the cause of crosstalk suppression

**What the paper does.** Changes SQUID orientation, input coupling, arm lengths, control-line layer and line width between prototypes; compares with and without CL* on an older design (Fig. 3).

**What standard practice requires.** One change at a time, or a direct measurement of the coupling [C-001 gives the method].

**Assessment.** The CL* comparison on one sample is a sound control. Gaps: no control for orthogonalisation or for the Ω shape; Msq not reported for samples 1 and 2.

**Claims affected.** C-05, C-06.

**What would close it.** Sister devices differing in one feature; Msq measured with the neuron arms opened.

## Topic 4: Inductance extraction and screen simulation

**What the paper does.** 3D-MLSI for Fig. 4 (p. 5), wxLL for design (p. 3).

**What standard practice requires.** Validation at the size of the coupling quoted, mesh and screen settings [C-001].

**Assessment.** Arm inductances are validated in earlier work [C-001, C-008]. Gap: screen-mediated Msq is validated only to an order of magnitude at the fH level, and Fig. 4(c) quotes 0.4 and 0.05 fH without settings or convergence.

**Claims affected.** C-09, C-10, C-11.

**What would close it.** Mesh and truncation convergence for Msq; a measured off-axis coupling.

## Topic 5: Samples and data availability

**What the paper does.** Two new devices and one previous-design device; no data or code statement; no inductance values.

**What standard practice requires.** Designed and extracted inductances for each device, and deposited sweeps.

**Assessment.** Gap: the design cannot be reproduced or checked from the paper.

**Claims affected.** A-04, A-06, B-08.

**What would close it.** A table of inductances and couplings per device and the raw sweeps.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 5 |
| P-2 | Analysis repeatable | departs | Topic 2; A-04 |
| P-3 | Same samples and values | departs | abstract names one sample, three measured; Topic 5 |
| P-4 | Numbers recomputable | complies | A-02, B-03, B-11 |
| P-5 | Figures match text | complies | Figs. 2–4 |
| P-6 | Separate data are separate | complies | the two inset curves and Fig. 3 curves differ |
| P-7 | Comparison without the effect | departs | C-04, C-05, C-06 |
| P-8 | Guard against expectation | not enough detail to tell | fits |
| P-9 | Alternatives measured | departs | C-05, C-06 |
| P-10 | Evidence in proportion | departs | C-05, C-06, C-11 |
| P-11 | Independent lines of evidence | departs | B-01 has two devices; C-11 simulation only |
| P-12 | Conclusions match results | departs | C-11 |
| P-13 | Values within limits | complies | slight negative slope noted, B-03 |
| P-14 | Processing described | departs | Topic 2 |
| P-15 | Unprocessed data shown | departs | only normalised sample 1 staircase |
| P-16 | Robust to processing choices | departs | B-05 |
| P-17 | Sample numbers stated | departs | devices shown, number fabricated not stated |
| P-18 | Effect sizes with uncertainty | departs | sample 1 has none |
| P-19 | Analysis choices disclosed | not enough detail to tell | fit ranges |
| P-20 | Scatter fits noise | not enough detail to tell | Topic 1 |
| P-21 | Uncertainties given | departs | B-02 |
| P-22 | Propagation | departs | A-06 |
| P-23 | Calibration described | departs | Topic 1 |
| P-24 | Extractor validated at this size | departs | Topic 4 |
| P-25 | Simulation settings stated | departs | Topic 4 |
| P-26 | Slope separated from crosstalk | departs | B-02, C-05 |
| P-27 | Same fit form in theory and data | departs | B-05 |

## Effect on verdicts

No verdict changed.
