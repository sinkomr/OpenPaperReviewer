# Phase 5: Methods deep-dive

## Topic 1: Steady-state and small-signal model

**What the paper does.** Kerr-oscillator model (Eqs. 3-22, Appendices).

**What standard practice requires.** The established KID treatment with its adiabatic limit [C-001] and Kerr-cavity results [C-005].

**Assessment.** Sound: the critical point, derivatives and eigenvalues check out. Gaps: one sign statement after Eq. 19 and a factor of 2 in the appendix chain. Dissipation is neglected by stated choice.

**Claims affected.** B-04, B-06.

**What would close it.** Correct the sentence and the prefactor.

## Topic 2: Extraction of responsivity and time constant

**What the paper does.** Fig. 7 measured panel: five resonators, inverse-variance weighted, up sweeps.

**What standard practice requires.** A stated estimator, calibration of S21 to frequency at each operating point, uncertainty and exclusion rules [C-001].

**Assessment.** Gap: none of these is given. This is the largest weakness of the paper.

**Claims affected.** C-02.

**What would close it.** A methods section: estimator, calibration, reference state, stability criterion, detector selection, meaning of ±.

## Topic 3: Noise spectroscopy and fits

**What the paper does.** Sxx at three states of one detector with a 37 Hz LED line; single-pole fits.

**What standard practice requires.** A fit model with floor and low-frequency terms and separation of noise sources [C-001, C-002].

**Assessment.** The LED line as an internal reference is a sound idea and supports the gain and the constant signal-to-floor ratio. Gap: the high-drive fit is poor, no uncertainties, noise origin not separated.

**Claims affected.** D-02, D-03, D-05, D-07.

**What would close it.** Two-pole fits with a floor; dark and temperature-swept spectra.

## Topic 4: Device parameters and scaling to physical units

**What the paper does.** Gives detunings in linewidths and power in units of Pg,c.

**What standard practice requires.** f0, Qr, Qc, film properties [C-001].

**Assessment.** Gap: no physical parameter is stated, so time scales cannot be checked and others cannot reproduce or transfer the operating points.

**Claims affected.** D-03, C-02.

**What would close it.** A table for the six resonators used.

## Topic 5: Model-data comparison

**What the paper does.** Model curves on Fig. 3; side-by-side maps in Fig. 7; no curves on Fig. 8.

**What standard practice requires.** Predictions on the data with residuals [C-001].

**Assessment.** Sound in Fig. 3; qualitative elsewhere. A rough check by this review (D-01) agrees for the middle state.

**Claims affected.** E-06.

**What would close it.** Overlay on Fig. 8 and residual map for Fig. 7.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Deposit of data behind the main results.

**Assessment.** Gap.

**Claims affected.** C-02, A-02, A-03.

**What would close it.** Deposit sweeps and time streams for the six resonators.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Code or analysis described | departs | Topic 2 |
| P-3 | Uncertainty stated | departs | C-02, D-02 |
| P-4 | Uncertainty propagated | not enough detail to tell | C-02 |
| P-5 | Calibration described | departs | Topic 2 |
| P-6 | Null or reference comparison | complies | D-01, D-04 (low-drive state) |
| P-7 | Alternatives tested | departs | D-05, D-07 |
| P-8 | Processing steps described | departs | Topic 2 |
| P-9 | Unprocessed data shown | departs | C-02 |
| P-10 | Robust to processing | departs | D-02 |
| P-11 | Evidence proportionate | complies | E-01 to E-03 |
| P-12 | Independent lines of evidence | complies | E-02 (Figs. 7, 8) |
| P-13 | Conclusions match results | departs | E-06 |
| P-14 | Beyond established limits | complies | B-07 |
| P-15 | Same samples and values | departs | Fig. 8 caption range x0 > x0,c against implied Qr x0 ≈ -0.91; arXiv abstract wording differs slightly |
| P-16 | Numbers recomputable | departs | B-04, B-06 |
| P-17 | Figures show what text says | complies | A-04, D-01 |
| P-18 | Separate data | complies | Fig. 8 traces differ |
| P-19 | Sample size stated | departs | C-02, A-03 |
| P-20 | Effect sizes with uncertainty | not enough detail to tell | C-02 |
| P-21 | Selection rules disclosed | departs | C-02 |
| P-22 | Scatter consistent | not enough detail to tell | C-02 |
| P-23 | Established model and limits | complies | Topic 1 |
| P-24 | Resonator parameters | departs | Topic 4 |
| P-25 | Noise sources separated | departs | D-05 |
| P-26 | Heating considered | not enough detail to tell | D-01, D-04 |

## Effect on verdicts

No verdict changed.
