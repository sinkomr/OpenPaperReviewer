# Phase 5: Methods deep-dive

## Topic 1: Fault model and the meaning of P(A)

**What the paper does.** Independent two-sided Laplace priors of scale µ on partition defects; P(A) is the prior mass inside the windows (Eqs. 1-2).

**What standard practice requires.** A fault test is judged by its false-pass probability for stated faults, or by a posterior with prior weight on "no fault" (reviewer's judgement, not sourced).

**Assessment.** Gap. P(A) is neither. The integral itself is correct (Monte Carlo agrees).

**Claims affected.** A-02, A-03, C-03, E-01.

**What would close it.** False-pass probability for one failed element in each partition, including noise and offset.

## Topic 2: Bridge time series and the observation window

**What the paper does.** ε is the sample standard deviation of 9, 13 and 23 readings times nominal (Fig. 4).

**What standard practice requires.** Type A evaluation that considers autocorrelation and drift, plus Type B components [C-002].

**Assessment.** Gap. The quoted values reproduce from the plots. But the 78-element and Y-Δ runs start with a high point (dropping the first reading of each run gives 32.6, 0.69 and 7.96 µΩ/Ω), the Y-Δ run drifts down after about 350 min, no Allan or autocorrelation analysis is shown, and no exclusion rule is stated. All points appear to be shown and used, which is a sound choice.

**Claims affected.** B-04, C-02, C-03.

**What would close it.** Allan deviation for each run, a stated settling rule, and the window defined from expanded uncertainty.

## Topic 3: Calibration and offsets

**What the paper does.** Fluke 742A standards measured "around the time" of the runs; offsets left to an uncertainty budget that is not given.

**What standard practice requires.** Calibration values with uncertainties propagated into each result [C-002].

**Assessment.** Gap. A 1 Ω fault is 0.99 µΩ/Ω on the 78-element path; without the offset budget it cannot be excluded.

**Claims affected.** B-05, A-03.

**What would close it.** An uncertainty budget per path.

## Topic 4: Independent verification of the tested arrays

**What the paper does.** Magnetoresistance sweeps of the 101-element array (Fig. 2). No sweep, Rxx or comparison for the 79-element array.

**What standard practice requires.** Rxx and contact-pair checks to establish quantization [C-002].

**Assessment.** Gap. The criterion is never compared with a known state, quantized or faulty.

**Claims affected.** A-03, C-03.

**What would close it.** A positive control with one degraded element, and a plateau sweep of the 79-element array.

## Topic 5: Noise floors and fault scale in the projections

**What the paper does.** 1 nΩ/Ω (CCC) and 100 nΩ/Ω (DSB), µ = 1 Ω.

**What standard practice requires.** Floors demonstrated or sourced; sensitivity to assumed scales.

**Assessment.** Gap. Cited works do not establish the DSB floor [C-007, C-008, C-009]; one cited work uses 0.01 Ω as breakdown threshold [C-003]. The projections are labelled as ideal, which is sound.

**Claims affected.** A-05, A-06, B-02, C-05, D-03, D-05, E-03.

**What would close it.** Tables against µ and ε.

## Topic 6: Arithmetic and internal consistency

**What the paper does.** Gives matrices, windows and results in the main text, SM and Table S1.

**Assessment.** Sound for matrices, determinants, closed forms and Table S1, all of which reproduce. Gaps: supplement exponents and the "28.5-fold" (D-02), and the determinant scaling (C-04). The Design 2A protocols use internal nodes A and B, which have no contact in Fig. 1c or the SM layout; the shunt elements' spare contacts could serve only as voltage taps (D-03).

**Claims affected.** C-04, D-02, D-03, D-05.

**What would close it.** Correction of the SM; a contact list per measurement.

## Topic 7: Data and code availability

**What the paper does.** No statement.

**Assessment.** Gap, small for reproduction of the integrals (inputs are printed), larger for the raw bridge and SMU readings.

**Claims affected.** B-03, B-04.

**What would close it.** Deposit of readings and scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Recomputable, consistent numbers | departs | C-04, D-02; Topic 6 |
| P-3 | Control with known fault | departs | A-02, A-03; Topic 4 |
| P-4 | Conclusions matched to results | departs | E-02, E-03, D-05 |
| P-5 | Processing steps described | departs | B-03; Topic 2 |
| P-6 | Window statistic justified | departs | B-04; Topic 2 |
| P-7 | Uncertainties and calibration | departs | B-05; Topic 3 |
| P-8 | Budget, drift, autocorrelation | departs | Topics 2, 3 |
| P-9 | Independent quantization check | departs (79-element); partial sweeps for 101-element | Topic 4 |
| P-10 | Noise floors sourced | departs | B-02; Topic 5 |
| P-11 | Data-conditioned probability, prior sensitivity | departs | A-02, A-04; Topic 1 |
| P-12 | Fault scale supported and varied | departs | A-05, A-06; Topic 5 |

## Effect on verdicts

No verdict changed.
