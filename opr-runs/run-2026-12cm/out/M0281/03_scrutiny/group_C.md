# Group C: Oppositely charged pair

### C-01: Each shot is assigned a distinct event class

**Claim (verbatim).** "As in a cloud chamber, we resolve each single-shot outcome into a distinct event class." (Abstract)

**Internal evidence.** ED Table 1 gives an ordered rule. The six probabilities extracted from the vector figures sum to 1.000 at each time, and SA+SS+MB equals P_connected to rounding.

**Literature.** None needed.

**Alternatives.** Class names describe final configurations, not observed processes; vacuum pairs and detection errors can move shots between classes.

**Standard practice.** P-6: the rule is given; a misclassification rate would be a useful addition.

**Strongest reading.** Every shot is assigned to one of six configuration classes.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: ED Table 1; Fig. 3e
- **Summary:** The rule set is explicit and the six probabilities sum to one at every time.

### C-02: Annihilation and junction formation

**Claim (verbatim).** "Oppositely charged spinons annihilate, or one collides with its partner's string and forms a three-pronged junction." (Abstract)

**Internal evidence.** SA and SS classes reach about 2 % and 5 % at Δx = a. The Δx = 7a run gives only 6 connected shots over all times, so chance connection from vacuum pairs is small. 'Annihilate' and 'collide' are read from final configurations; the same TDVP that contains these processes reproduces the trends.

**Literature.** Xu and Zhang predict merging of opposite-charge strings [C-001].

**Alternatives.** Vacuum-pair bridges also connect strings (ED Fig. 10c, string alone reaches about 5 % to site 1).

**Standard practice.** P-4: the 7a run is a good null.

**Strongest reading.** Connected configurations of the types expected from annihilation and junction formation occur.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, e; ED Fig. 9; C-001
- **Summary:** The configurations occur far more often at overlapping than at non-overlapping cones; the process is inferred from final snapshots.

### C-03: Connection probability falls with cone overlap

**Check.** From the figure's vector data, the mean P_connected over 0.2-1.0 µs is 0.055, 0.036, 0.007 and 0.001 for Δx = a, 3a, 5a, 7a.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Mean post-quench values fall from 0.055 to 0.036 to 0.007 to 0.001 from a to 7a.

### C-04: No connecting cluster at the largest separation

**Check.** The Δx = 7a panel has markers near 0.005 to 0.006 at 0.35, 0.60 and 0.65 µs; with about 400 shots per point that is 2 shots each, 6 in all. This is a small background, which should be reported because it is about a tenth of the Δx = 5a signal.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d, orange markers at 0.35, 0.60 and 0.65 µs
- **Would settle it:** State the number of connected shots at Δx = 7a.
- **Summary:** Fig. 3d shows non-zero points at three times, about two shots each.

### C-05: Number of shots behind the Δx data

**Claim (verbatim).** "For d-f, solid lines denote the TDVP simulations and all markers are experimental data from 1000 shots." (Fig. 3 caption)

**Internal evidence.** Marker positions were taken from the PDF's vector graphics and converted with the axis ticks. Where counts are large enough to fix N, the six class probabilities at each time are consistent with integers over one N between about 370 and 430 (residual 0.001 to 0.012 counts), except Δx = a at 1.0 µs, which fits N = 600. The error bars at Δx = a (±0.016 at 0.11) also match N ≈ 400. All data are restricted to defect-free arrays, about half of realizations (p. 13), which probably explains it: 1000 attempted, about 400 kept. That reply covers the number of shots taken, not the number entering each marker. The same check was not made for Figs. 2 and 4.

**Literature.** None.

**Alternatives.** 1000 retained shots with a different error definition cannot give the 1/400 steps.

**Standard practice.** P-11: report retained counts.

**Strongest reading.** The data come from a run of shots of which typically about 400 per time point enter the Δx analysis.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3 caption; Fig. 3d, e; ED Fig. 12; SI Atom rearrangement (p. 14)
- **Would settle it:** State the number of post-selected shots at each time.
- **Summary:** 1000 may be the shots taken, but after post-selection the probabilities are mostly multiples of 1/N with N about 370-430.

### C-06: Simulation reproduces multi-spinon trends

**Claim (verbatim).** "reproducing the principal multi-spinon trends" (Methods, p. 11)

**Internal evidence.** Δx = a at 1 µs: measured P_connected 0.09, TDVP about 0.17; SS 0.053 against 0.080; MB 0.020 against 0.056. At Δx = 5a the TDVP also lies above the data for SS and MB. The main text does not mention it. Δx = 3a agrees well.

**Literature.** None.

**Alternatives.** Detection errors breaking long connected paths, or dephasing not in the model, would lower the measured values.

**Standard practice.** P-2.

**Strongest reading.** TDVP reproduces onset times and ordering with Δx, not late-time magnitudes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, e; ED Fig. 12
- **Would settle it:** Report the ratio of measured to simulated probabilities and discuss the excess.
- **Summary:** Trends agree, but TDVP exceeds the measured connection probability at Δx = a by nearly a factor of two at 1 µs.

### C-07: Quoted channel weights

**Claim (verbatim).** "with SA, SS and MB contributing about 20 %, 47 % and 33 %, respectively (Fig. 3f)." (p. 7)

**Internal evidence.** Pooled over t ≥ 0.4 µs and three separations (N = 659 connected shots from the figure data): SA 0.196, SS 0.446, MB 0.358. An unweighted mean of the Fig. 3f markers gives 0.18, 0.46, 0.36. The averaging used by the paper is not stated.

**Literature.** None.

**Alternatives.** A different weighting or time window can move values by a few points.

**Standard practice.** P-2.

**Strongest reading.** About one fifth SA, somewhat under half SS, about a third MB.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e, f; ED Fig. 12
- **Would settle it:** Give pooled values with uncertainties and how they were averaged.
- **Summary:** Pooled counts from the figures give about 20 %, 45 % and 36 % (±2); no uncertainties are quoted.

### C-08: Weights show no dependence on cone overlap

**Claim (verbatim).** "For oppositely charged spinons, the relative weights of the encounter outcomes show no measurable dependence on cone overlap within the explored range" (Abstract)

**Internal evidence.** Pooled, t ≥ 0.4 µs, counts rebuilt with N = 400: Δx = a: 0.20/0.46/0.34 (n = 369); 3a: 0.19/0.43/0.39 (n = 241); 5a: 0.18/0.47/0.35 (n = 49). Chi-square 1.4 on 4 degrees of freedom, p ≈ 0.85. Standard errors at 5a are ±0.06 to 0.07, so differences below about 0.15 would not be seen. The claim is worded as non-detection within the explored range.

**Literature.** None.

**Alternatives.** Low power at 5a; the claim's wording allows for it.

**Standard practice.** P-2: a test or pooled table should be given; this review computed one.

**Strongest reading.** No dependence is detected at the level of about 0.05 (a against 3a) and 0.15 (5a).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f; ED Fig. 12
- **Summary:** Pooled counts agree across Δx = a, 3a, 5a (p ≈ 0.85), though Δx = 5a has only about 50 events.

### C-09: Weights consistent with local couplings

**Claim (verbatim).** "consistent with control by local gauge-string couplings." (Abstract)

**Internal evidence.** The result does not contradict a local-coupling picture. One Ω, V0 and a were used, so nothing tests it.

**Literature.** None.

**Alternatives.** Lattice combinatorics of final configurations would also give overlap-independent fractions.

**Standard practice.** P-5.

**Strongest reading.** The data are compatible with local couplings fixing the fractions, among other explanations.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Fig. 3f
- **Summary:** As a hedged statement of consistency it holds; no coupling was varied, so it is not tested (see C-10).

### C-10: Couplings govern the interaction type

**Claim (verbatim).** "Geometry thus governs whether and how often spinons interact, whereas the local gauge-string couplings govern which interaction then takes place." (Conclusions, p. 8)

**Internal evidence.** SA is described as second order (Ω²/V0) and SS as first order (Ω), so a coupling-controlled split should change with Ω/V0. No such scan is shown, in experiment or simulation. The abstract's version is hedged (C-09); this one is not.

**Literature.** None.

**Alternatives.** Path counting on the lattice could fix the fractions independently of the couplings. The authors could point to their hedged wording (abstract; p. 7, 'at the present couplings'); the conclusion's sentence drops that hedge.

**Standard practice.** P-5, P-8.

**Strongest reading.** Geometry changes how often strings connect; what sets the split is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f; p. 8
- **Would settle it:** Vary Ω/V0 (experiment or TDVP) and show that the weights move while overlap leaves them fixed.
- **Summary:** No coupling was varied, so the second half is untested.

## Group C summary

- Verdicts: 5 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
