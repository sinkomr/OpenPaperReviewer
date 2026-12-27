# Group C: Performance on held-out synthetic data

### C-01: SOFC weight-fraction scores

**Claim (verbatim).** "The model recorded coefficients of determination (R2 ) of 0.963 for LSM, 0.968 for YSZ, and 0.895 for NiO, with corresponding root-mean-square errors (RMSE) of 9.9%, 6.2%, and 7.4%, respectively." (Sec. 3.1, p. 7; Fig. 5, p. 8)

**Internal evidence.** R2 = 1 - RMSE^2/SD^2, so SD = RMSE/sqrt(1 - R2). For LSM that gives 9.9/sqrt(0.037) = 51.5 wt%. A quantity confined to 0-100 wt% cannot have an SD above 50 wt%, and rounding does not remove the conflict (9.85/sqrt(0.0375) = 50.9). The YSZ and NiO pairs imply 34.7 and 22.8 wt%, which are possible. The LSM panel of Fig. 5 is also titled "LCO".

**Literature.** None needed.

**Alternatives.** One of the two LSM numbers may come from another run or phase.

**Standard practice.** Scores that follow from the plotted points (P-17), with an uncertainty from repeated training.

**Strongest reading.** The points follow the diagonal with errors of roughly 6-10 wt%. The LSM pair of numbers cannot be right as printed.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5, p. 8
- **Would settle it:** The 2,000 target and predicted values behind Fig. 5.
- **Summary:** The LSM pair of R2 and RMSE would need a spread of 51.5 wt%, impossible on a 0-100 scale.

### C-02: battery scale-factor scores

**Claim (verbatim).** "the hardware-calibrated model achieved a uniform R2 value of 0.943 and an RMSE of 0.1%" (Sec. 3.1, p. 7; Fig. 6, p. 8)

**Internal evidence.** The four panels do not share one score. Graphite and Al show many points far below the diagonal, for example targets of 0.6-1.0 predicted at 0.1-0.4, while Cu hugs it. The coloured pixels lie an RMS distance of about 0.21 (graphite), 0.16 (Al), 0.11 (LCO) and 0.07 (Cu) from the diagonal. An RMSE of 0.1%, or 0.001 on this scale, is excluded by eye in every panel. With R2 = 0.943 it would also require a target SD of 0.001/sqrt(0.057) = 0.004, though targets span 0 to 1.

**Literature.** In the released training script the reported R2 is the mean over phases and the RMSE is pooled over phases [C-001]. One pooled score printed on each panel, with 0.1 written as 0.1%, would explain the labels.

**Alternatives.** As above. Under that reading the pooled RMSE lies between 5% and 15% of full scale, because the label is rounded to 0.1.

**Standard practice.** A score for each phase, in stated units (P-17, P-18).

**Strongest reading.** Pooled over phases, the scale factors may reach R2 near 0.94 and RMSE near 0.1. Graphite and Al are clearly worse than Cu, and this foreshadows the experimental maps (D-07).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6, p. 8; C-001
- **Would settle it:** Per-phase R2 and RMSE computed from the plotted points.
- **Summary:** Panels with visibly different scatter carry identical scores, and an RMSE of 0.1% is incompatible with every panel.

### C-03: the features keep compositional information

**Claim (verbatim).** "These results confirm that the 18-dimensional QNN feature vector reliably preserves subtle compositional diffraction signatures despite physical backend decoherence, shot noise, and gate infidelities during hardware execution on the IBM quantum processor." (Sec. 3.1, p. 7)

**Internal evidence.** Fig. 5 shows that composition can be recovered from hardware features to about 6-10 wt%. That is good evidence that the features carry composition, but errors of this size do not show that subtle signatures survive.

**Literature.** None needed.

**Alternatives.** How much is lost to noise and how much to the compression is unknown, because no noiseless result is given.

**Standard practice.** The same heads trained on noiseless, noisy-simulated and measured features (P-25).

**Strongest reading.** Hardware features preserve composition to about 6-10 wt% for synthetic three-phase patterns.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5, p. 8
- **Would settle it:** Noiseless-simulator scores for the same 20,000 patterns.
- **Summary:** Composition survives to about 6-10 wt%; "subtle" signatures and the cost of noise are not tested.

## Group C summary

- Verdicts: 0 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
