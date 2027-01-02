# Phase 5: Methods

## Topic 1: Reconstructing node voltage and coil current

**What the paper does.** V_node = V_l - R_lead I_psu; I_coil by integration from zero-voltage windows (§3.2, §4).

**What standard practice requires.** Stated uncertainties carried through to derived quantities, and channel calibration.

**Assessment.** Sound in construction: signed subtraction with the full supply current is correct, and three difference methods avoid the unknown initial current. Gap: no complete uncertainty budget (stated in §8); R_lead medians from different subsets differ by 10%; §3.5 puts the per-session drift term at about ±0.5 mA.

**Claims affected.** E-05, E-06, B-02.

**What would close it.** A per-session budget for V_node and I_sw including gain and offset.

## Topic 2: Small-current conditioning at heater on

**What the paper does.** Quotes 1.86-1.99 Ω at 0.05-0.35 V.

**What standard practice requires.** A statement of how a difference of large currents is resolved.

**Assessment.** Gap: the method for the constant-level points is not named; §7.5 says the plain difference is poorly conditioned here. The pulse and decay methods give the same 2 Ω scale.

**Claims affected.** B-02, D-01.

**What would close it.** The procedure, and error bars on Fig. 7b.

## Topic 3: Fitting and model selection

**What the paper does.** Two-parameter power laws per session; a three-parameter relation on 18 points (§5.3, §5.5).

**What standard practice requires.** Parameter uncertainties and a test on data not used to fit.

**Assessment.** Sound: three sessions with different protocols, RMS stated, the in-sample status of the relation stated. Gap: no parameter uncertainties; the boundary is quoted from one of three laws; the relation is off by about two outside its window.

**Claims affected.** C-02, D-01.

**What would close it.** Propagated uncertainty on V_p,crit and predictions at unfitted voltages.

## Topic 4: Testing the boundary

**What the paper does.** Retrospective classification of 24 segments (§5.4).

**What standard practice requires.** Outcomes on both sides close to the predicted boundary.

**Assessment.** Gap: nearest outcomes are about 0.044 and 0.095 V.

**Claims affected.** C-02, C-03.

**What would close it.** A fine-step descent, repeated, with the prediction fixed first.

## Topic 5: Field corpus selection

**What the paper does.** Five mode-channel criteria, class labels, re-analysis by a second code path, excluded examples shown (§6.3, App. A).

**What standard practice requires.** Disclosed rules and counts of exclusions.

**Assessment.** Sound: rules, the changed margin definition and both sets of margins are disclosed. Counts per exclusion class are not given. Coupled currents are not discussed [C-011], though the persistence of the offset at constant voltage argues against a fast-decaying transient.

**Claims affected.** E-07, E-08.

**What would close it.** Residual against time over minutes.

## Topic 6: Availability

**What the paper does.** Derived artifacts on request; raw archives not distributed (p.44).

**What standard practice requires.** Deposited data for main results, or a reason.

**Assessment.** Gap: no time series or code is deposited, so the fits and the 17 hold estimates cannot be recomputed. Customer confidentiality is a reason for field logs, less for the bench Avanto sessions.

**Claims affected.** E-01, E-04, D-01.

**What would close it.** The Avanto bench time series and the 18-point and 11-pair tables.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Analysis repeatable | not enough detail to tell | E-04; Topic 2 |
| P-3 | Uncertainties stated | departs | C-02; Topic 1 |
| P-4 | Uncertainties propagated | departs | E-05, C-02 |
| P-5 | Channel calibration | departs | A-01; Topic 1 |
| P-6 | Absent-effect comparison | complies | D-02; Fig. 12 baselines |
| P-7 | Choices fixed beforehand | not enough detail to tell | C-03; §3.3 |
| P-8 | Alternatives tested | not enough detail to tell | B-01, E-07 |
| P-9 | Processing described | not enough detail to tell | E-04; Topic 2 |
| P-10 | Raw data shown | departs | E-01, B-06 |
| P-11 | Robust to choices | complies | §6.3 window comparison |
| P-12 | Evidence proportionate | departs | C-02, D-01 |
| P-13 | Several lines of evidence | complies | B-02, B-03 |
| P-14 | Abstract matches results | departs | E-01, C-02 |
| P-15 | Values consistent | departs | E-01, E-10, A-05 |
| P-16 | Numbers recompute | complies | A-01, C-01, D-04 |
| P-17 | Figures match text | complies | Figs 8b (15) against §5.4 (17) noted in synthesis |
| P-18 | Panels show distinct data | complies | repeats are labelled (App. A) |
| P-19 | Independent units stated | departs | E-01; one switch for §5 |
| P-20 | Exclusions disclosed | complies | Topic 5 |
| P-21 | Scatter fits measurement | complies | Figs 7b, 10 |
| P-22 | Small current conditioned | not enough detail to tell | Topic 2 |
| P-23 | Boundary bracketed closely | departs | Topic 4 |
| P-24 | Thermal time shown short | departs | B-05 |
| P-25 | Out-of-sample test | departs | D-01, D-02 |
| P-26 | Short-time inductance | not enough detail to tell | E-07 |

## Effect on verdicts

No verdict changed.
