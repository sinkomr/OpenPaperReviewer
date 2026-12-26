# Review of "Partition-Resolved Self-Diagnosing Quantum Hall Arrays using Star-Mesh Topologies"

| | |
|---|---|
| Paper | arXiv:2611.41352v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper extends a criterion, SPQR, that turns terminal measurements on a quantum Hall array into a confidence that no element has lost quantization, applies it to two graphene arrays, and projects it onto three designs. The algebra, determinants, closed-form integrals and summary table reproduce. The abstract's main quantitative result does not: by the paper's own integrals, adding the star-mesh (grounded-shunt) measurement lowers the measured probability from 0.54 to 0.073, a factor of about 7, not several orders of magnitude (I-1). That probability is a prior-volume figure, not the chance that a breakdown goes undetected: with the measured windows, one element in either 39-element arm shifted by the assumed 1 Ω passes all three tests (I-2). The 5σ results are projections that depend on noise floors not reached here and on a 1 Ω fault scale that the accessible cited sources do not establish (I-3, I-4).

**In plain language.** The authors want to check a chip of many resistance elements from its outside terminals only. Their formula gives a score for how much a set of measurements could rule out. The measured score is 93 %, but the same measurements would miss a single failed element in most of the chip. The much higher scores quoted assume better instruments than were used.

## 2. What the paper establishes

- A formalism for unequal measurement windows and unequal partitions (A-01), with correct small-window and exact three-partition expressions (A-07, A-08).
- Data from a 101-element and a 79-element array (B-01), with bridge scatter of 30.5, 1.256 and 10.7 µΩ/Ω that this review reproduces from the plotted points (B-04).
- Source-measure-unit data with kΩ windows say nothing about ohm-scale faults (C-01).
- The star-mesh integral on the measured windows, Φ = 0.927, reproduces (C-03).
- A grounded-shunt measurement is very sensitive to the shunt element (C-06).
- Under the stated floors and a 1 Ω fault scale, the projected probabilities follow arithmetically (C-05, D-04; D-03 with the reservation in Sec. 4); Table S1 reproduces.

## 3. Main problems

No finding is rated Critical: each headline claim survives in a narrower form.

### 3.1 Major

#### I-1: The measured gain is about 7, not several orders of magnitude (E-02, C-04)

The abstract and conclusions say star-mesh measurements suppress the probability by several orders of magnitude. The experimental comparison in the paper is 0.5408 against 0.0730 (supplement p. 31). The "nearly three orders" figure (7.11e-4) comes from multiplying the series-only result by a ratio of determinants, which is not valid because the two sets have different windows and integration regions; the same paragraph's direct integration is 100 times larger, and it is the one that reproduces. Compared like with like, no design in Table S1 favours star-mesh by more than a factor of 45 (some variant rows are far below the Design 1 series row, mainly because they use more CCC paths). The main text's premise of similar windows in ohms (p. 9) would give about 760, but the measured windows are not similar. **What stands:** a reduction by about 7 measured. **Resolution:** quote the computed factors.

#### I-2: P(A) is not the probability of an undetected breakdown (A-02, A-03, E-01)

P(A) is the prior mass of defect states that would fall inside the windows. It does not condition on the readings, and it says little about particular faults. With the paper's own values, δ = 1 Ω in either arm gives shifts of 1 Ω (window 1.27 Ω), 1 Ω or 0 (15.75 Ω) and 40 Ω (220.82 Ω): all pass, for any of 78 of the 79 elements. So Φ = 92.7 % cannot be read as confidence that nothing has broken down, and two-terminal verification is not demonstrated. The direction of the star-mesh effect also depends on the window set: in the multi-tier design, and on the 79-element device at ideal floors, series-only paths give the smaller P(A) (partly a matter of which paths use a CCC). No measurement with a known fault is shown. **What stands:** 1 − P(A) as a figure of merit for comparing window sets under a stated prior. **Resolution:** false-pass probabilities for single-element faults, and a positive control.

#### I-3: The 1 Ω fault scale is weakly sourced, and conservative only on an unshown premise (A-05, A-06)

P(A) falls as µ^-3 for this device in the small-window regime. Of the four works cited for about 1 Ω, the accessible preprint of one defines breakdown at ρxx ≈ 0.01 Ω [C-003]; two others show no such threshold in their preprints [C-004, C-005]; the fourth could be read only as an abstract [C-006]. The supplement argues that 1 Ω is conservative because breakdown takes the resistance far beyond the ohm range. That follows if it always does, and no data here show it. Recomputed for the 79-element device:

| µ (Ω) | P(A), measured windows | P(A), ideal floors |
|---|---|---|
| 0.01 | > 0.999 | 5.9e-3 |
| 0.1 | 0.77 | 4.3e-5 |
| 0.3 | 0.37 | 2.2e-6 |
| 1 | 0.073 | 6.7e-8 |
| 3 | 0.0098 | 2.6e-9 |
| 10 | 0.00087 | 7.0e-11 |

**Resolution:** quote results against µ, or measure the dissipation of an element in breakdown.

#### I-4: 5σ is reached only under assumed noise floors (B-02, E-03, D-05)

The measured result, P(A) = 0.073, is about five orders above the 5σ level (about 6e-7). The projections assume 1 nΩ/Ω (CCC) and 100 nΩ/Ω (bridge); the paper's bridge runs give 1.26 to 30.5 µΩ/Ω. The three works cited for the bridge floor do not establish it in what could be read: one is a low-resistance current-comparator bridge [C-007], one an abstract about 10^9 to 10^14 Ω [C-008], one an abstract reporting agreement within 1 µΩ/Ω [C-009]. **Resolution:** demonstrated floors at each resistance, and the threshold stated as conditional.

#### I-5: Scatter is not accuracy (B-05)

A breakdown is a constant shift. The window is the scatter of repeated readings, and offsets are left to an uncertainty budget that the paper does not give. A 1 Ω shift on the 78-element path is 0.99 µΩ/Ω; the plotted mean there is +0.86 µΩ/Ω, and on the star-mesh output +6.5 µΩ/Ω. Reference-resistor uncertainties are not stated. **Resolution:** a budget per path and a test on mean deviation with its uncertainty.

## 4. Minor and cosmetic points

- A-09: the hypothesis that star-mesh is favoured by orders of magnitude holds for windows equal in ohms (a factor of 760), not for the paper's own windows: 7 measured; at the ideal floors the series-only set is lower (1.34e-8 against 7.05e-8).
- D-03: every protocol described for the five-partition ladder (Design 2A) uses internal nodes A or B, which have no contact; the shunt elements' spare contacts add one RH as current terminals and could serve only as voltage taps. Series-only sets on the external terminals still pass 5σ at the assumed floors (P ≈ 6e-9), but the 2.85× and 4.3× figures belong to the listed sets.
- D-02: many in-text P(A) values in the supplement are wrong by 10^2 to 10^4 (for example 7.68e-11 for 7.68e-8, 5.16e-16 for 5.16e-12), and "28.5-fold" should be 2.85-fold. Table S1 is right.
- A-04: the Laplace prior is more cautious than an equal-scale Gaussian, not a general upper bound.
- A-10: the cited guide was not found to discuss per-element verification of arrays.
- B-03: the pooled SMU standard deviations cannot be reconstructed; the two 51-element paths differ by about 6000 µΩ/Ω without comment.
- C-02: the series-only value uses a second 40-element path with no data shown; the number is unaffected.
- D-01: no simulation output is shown.
- E-04: the quantum-information outlook is untested.
- Not registered as claims: the supplement says both arrays were measured by bridge (the 101-element data are from the SMU); reference [13] has a different title on arXiv; [23] is from 1966, not 1996; [5] and [15] have article-number slips; [29] has a placeholder URL.

## 6. References

[13] contains the framework the paper says it extends. [7] supports the need to verify quantization; I did not find the lead-count statement in it. [26] does not support a 1 Ω breakdown scale (preprint read). [2], [27] and [28] could not be judged for that value from what was accessible. [23] does not concern a dual source bridge; [24] and [25], read as abstracts, do not state the quoted noise floor.

## 7. Methods

Sound: matrices, determinants, closed forms and Table S1 reproduce; all bridge points appear to be plotted and used; projections are labelled ideal. Gaps: no false-pass or data-conditioned measure; no drift or autocorrelation analysis, and the 78-element and star-mesh runs start with a high point; no calibration or offset budget; no control with a known fault and no independent check of the 79-element array; no sensitivity to µ or prior; no data or code statement.

## 8. What would settle the open questions

1. Replace the "several orders of magnitude" statements with computed factors (resolves I-1; no new data needed).
2. Report the false-pass probability for one failed element in each partition.
3. Demonstrate detection on an array with a deliberately degraded element.
4. Give P(A) as a function of µ and of the prior.
5. Give an uncertainty budget per path, with Allan deviations.
6. Show the bridge floors assumed in the projections.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: criterion extended to partitioned topologies | established |
| A-02: Φ is confidence of no breakdown | established in part |
| A-03: two-terminal verification is enabled | established in part |
| C-01: SMU data give Φ → 0 | established |
| C-03: measured Y-Δ Φ = 0.927 | established (as the value of the integral) |
| E-01: star-mesh suppresses the probability | established in part |
| E-02: by several orders of magnitude | established in part (a factor of about 7 measured) |
| E-03: approaching or surpassing 5σ | established in part |
| D-05: six-decade single chips above 5σ | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Criterion extended to partitioned topologies | 2 | Supported | none | High |
| A-02 | Φ as confidence of no breakdown | 3 | Partially Supported | Major | High |
| A-03 | Two-terminal boundary verification is enabled | 3 | Partially Supported | Major | High |
| A-04 | Laplace prior gives an upper bound | 1 | Partially Supported | Minor | Medium |
| A-05 | Breakdown resistivity reported as about 1 Ω | 1 | Unsupported | Major | Medium |
| A-06 | 1 Ω is a conservative choice | 2 | Unsupported | Major | Medium |
| A-07 | Small-window formula | 1 | Supported | none | High |
| A-08 | Equal-window closed form | 1 | Supported | none | High |
| A-09 | Y-Δ favoured by orders of magnitude | 2 | Partially Supported | Minor | Medium |
| A-10 | Element-by-element testing infeasible, per [7] | 1 | Partially Supported | Minor | Medium |
| B-01 | Two devices fabricated and measured | 1 | Supported | none | High |
| B-02 | DSB noise floor under 100 nΩ/Ω | 2 | Unsupported | Major | Medium |
| B-03 | SMU standard deviations | 1 | Partially Supported | Minor | Medium |
| B-04 | DSB standard deviations | 1 | Supported | none | High |
| B-05 | Window from scatter, offsets left to a budget | 2 | Unsupported | Major | High |
| C-01 | SMU data give Φ → 0 | 1 | Supported | none | High |
| C-02 | Series-only P(A) = 0.5408 | 1 | Partially Supported | Minor | High |
| C-03 | Measured Y-Δ result Φ = 0.927 | 2 | Supported | none | High |
| C-04 | Determinant scaling to P = 7.11e-4 | 2 | Contradicted | Major | High |
| C-05 | Ideal-floor projection passes 5σ | 2 | Supported | none | High |
| C-06 | Y-Δ amplifies shunt sensitivity | 1 | Supported | none | High |
| D-01 | LTspice verification | 1 | Cannot Evaluate | Minor | High |
| D-02 | In-text P(A) values of the supplement | 1 | Contradicted | Minor | High |
| D-03 | Ladder design: 2.85× and above 5σ | 2 | Partially Supported | Minor | Medium |
| D-04 | Multi-tier design reaches similar levels | 2 | Supported | none | High |
| D-05 | Single chips with six-decade outputs above 5σ | 2 | Partially Supported | Major | High |
| E-01 | Star-mesh suppresses the probability | 2 | Partially Supported | Major | High |
| E-02 | Suppression by several orders of magnitude | 3 | Partially Supported | Major | High |
| E-03 | Approaching or surpassing 5σ | 3 | Partially Supported | Major | High |
| E-04 | Adaptable to quantum-information diagnostics | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Henry et al., arXiv:2611.26016 | full_text | confirmed |
| C-002 | CCEM companion guide, Metrologia 63, 039001 | full_text | confirmed |
| C-003 | Alexander-Webber et al., PRL 111, 096601 | full_text | confirmed |
| C-004 | Tzalenchuk et al., Nat. Nanotechnol. 5, 186 | full_text | confirmed |
| C-005 | Yang et al., PRL 117, 237702 | full_text | confirmed |
| C-006 | Jeckelmann and Jeanneret, Rep. Prog. Phys. 64, 1603 | abstract | confirmed |
| C-007 | MacMartin and Kusters, IEEE TIM 15, 212 | abstract | confirmed |
| C-008 | Henderson, J. Phys. E 20, 492 | abstract | confirmed |
| C-009 | Oe et al., Metrologia 59, 065007 | abstract | confirmed |
| C-010 | CMS Collaboration, JHEP 2013, 81 | abstract | confirmed |

The checklist cards' own benchmark sources are not relied on by any finding and are not listed.

## Appendix C: Limits of this review

- Published versions of [2], [26], [27] and [7] were not opened; arXiv v1 preprints or a PubMed Central manuscript were read. The finding on [26] rests on its preprint.
- [23], [24], [25], [28] and [30] were read as abstracts only.
- Background references were checked as records only. No search for later or uncited literature was made.
- No raw data or code is available; Fig. 4 values were read from the plot.
- That nodes A and B of Design 2A have no contact, and that the shunt elements' spare contacts can serve only as voltage taps, is this review's reading of Fig. 1c and the supplement's layout.
- Every source relied on was opened, several only as abstracts, preprints or accepted manuscripts; what their published full texts add is unchecked.
