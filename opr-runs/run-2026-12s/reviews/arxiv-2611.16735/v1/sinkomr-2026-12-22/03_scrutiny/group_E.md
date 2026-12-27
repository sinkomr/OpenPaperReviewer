# Phase 3, group E: Dispersion and reproducibility

### E-01: Separation of backward and forward fields

**Claim (verbatim).** "the backward and forward depinning fields remain separated by approximately 0.1 to 0.2 mT over the entire range investigated (i.e. being HB 15% − 50% higher than HF )" (III.C.3, p.7, Fig. 9)

**Internal evidence.** Read from Fig. 9 (±0.01 mT): differences at matched bx are 0.13 (9.1 µm), 0.18 (10), 0.22 (12.1), 0.26–0.29 (15) and 0.16 mT (16.8), i.e. 19% to 60%. Backward data exist only from bx = 9.1 µm up; forward data from 5.4 µm, so the overlap is 9.1–16.8 µm.

**Literature.** —

**Alternatives.** —

**Standard practice.** Quote the range with its extent (P-3).

**Strongest reading.** H_B exceeds H_F by 0.13–0.29 mT (about 20–60%) for bx = 9–17 µm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 9
- **Would settle it:** Tabulate H_F and H_B at each matched bx.
- **Summary:** The sign holds; the range is wider and covers less of bx than stated.

### E-02: Dispersion versus periodic array

**Claim (verbatim).** "its magnitude is approximately one order of magnitude smaller than that observed in the periodic array shown in the figure and remains two to three times smaller than the difference between the backward and forward depinning fields" (III.C.3, p.7, Fig. 9)

**Internal evidence.** The graded "dispersion" of about 0.07 mT is the gap between the two branches at one bx (two values; pink pairs differ by 0.03–0.08 mT, pooled standard deviation about 0.04 mT). The periodic figure is the full range of all values of one array at one bx (seven distinct points, 0.39–1.04 mT, standard deviation about 0.25 mT). A range grows with sample size, so the two ranges are not like for like. Without the two lowest periodic points the periodic range is 0.14 mT (standard deviation about 0.06 mT). The ratio to the H_B − H_F difference is 2–4 for this array.

**Literature.** —

**Alternatives.** The two low periodic values may be edge-row events of the kind excluded from graded arrays.

**Standard practice.** Compare the same statistic over matched numbers of events with the same exclusions (P-7, P-8).

**Strongest reading.** In this one pair of arrays the two half-loops of the graded array agree to within 0.08 mT, while the periodic array has some rows far from the rest.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 9
- **Would settle it:** Per-row standard deviation over many loops for both array types, same row exclusions.
- **Summary:** Ranges of two points and of a whole array are compared; the order-of-magnitude factor rests on two outliers.

### E-03: Reduced stochasticity and reproducibility

**Claim (verbatim).** "density-graded arrays substantially reduce the stochastic variability of depinning fields observed in periodic arrays, resulting in highly reproducible DW motion" (Abstract)

**Internal evidence.** Support is the one comparison of E-02. Other graded data in the paper scatter much more. Fig. 7 (cooperative C array, b = 2.5 µm): the lower wall leaves row 4, a row not among the excluded ones, at about 0.61 mT on one branch and 0.83 mT on the other. Fig. 11, b = 2.5 µm D arrays, where three neighbouring rows share one bx: values of about 0.49, 0.61 and 0.81 mT at 1/bx = 0.16 µm⁻¹. E-type values at 0.138 µm⁻¹ run from 0.45 to 0.78 mT. These spreads of 0.2–0.3 mT are as large as the H_B − H_F difference. The authors could reply that Methods reports that additional loops on some arrays gave equivalent results; those loops are not shown, and the spreads above are within the loops that are.

**Literature.** Ref. 14 [C-007] could not be opened.

**Alternatives.** The small scatter in the C-type b = 5 µm array may be specific to it (large holes, each row a different bx, so thresholds are well separated and each is met in turn).

**Standard practice.** Reproducibility needs repeated loops and a distribution per geometry (P-7, P-12).

**Strongest reading.** In graded arrays the wall often advances row by row with fields that track bx, and in the b = 5 µm C array the two branches agree closely. A general, substantial reduction of stochastic variability is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 7, 9, 11
- **Would settle it:** Many field cycles on periodic and graded arrays; per-row switching-field distributions for matched bx and b.
- **Summary:** Shown for one array pair; other graded data in Figs. 7 and 11 scatter by 0.2–0.3 mT.

### E-04: Cause of reduced stochasticity

**Claim (verbatim).** "The reduced stochasticity observed in these density-graded arrays originates from the systematic variation of hole density, which fixes the available magnetic length between holes" (III.C.3, p.7)

**Internal evidence.** A periodic array also fixes the length between holes: bx is the same in every row. So fixing the length cannot by itself distinguish the two; what differs is the systematic variation the sentence also names, and no test ties the tighter values to it.

**Literature.** —

**Alternatives.** A gradient separates the thresholds of successive rows by more than the disorder width, so the wall must stop at each row and no avalanche or order-of-arrival effect remains; or the comparison reflects unequal row exclusion.

**Standard practice.** Test by varying gradient steepness against disorder width (P-6).

**Strongest reading.** A gradient is associated with tighter values in one array; the mechanism is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: III.A, III.C.3, Figs. 9, 11
- **Would settle it:** Depinning-field width versus per-row threshold step, including steps near zero.
- **Summary:** No test of the proposed mechanism is offered; the conclusions do not rest on it.

### E-05: Deterministic control

**Claim (verbatim).** "engineered density gradients provide an effective route to deterministic control of DW propagation, with potential applications in spintronic and neuromorphic devices" (Abstract)

**Internal evidence.** The gradient does set which wall moves and in what order rows of different spacing switch (Figs. 7, 8). Fields are not sharply determined (E-03), competing arrays end in a sudden reversal whose position varies between branches (Fig. 8), and the final step in Fig. 4-type arrays is not controlled. Device applications are a prospect, not tested.

**Literature.** —

**Alternatives.** —

**Standard practice.** Determinism for devices needs error rates over many cycles (P-12).

**Strongest reading.** Density gradients give control of propagation direction and order; deterministic thresholds are not demonstrated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 7, 8, 11
- **Would settle it:** Cycle-to-cycle statistics of wall position versus field.
- **Summary:** Direction is controlled; threshold determinism is not demonstrated.

## Group E summary

- Verdicts: 0 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
