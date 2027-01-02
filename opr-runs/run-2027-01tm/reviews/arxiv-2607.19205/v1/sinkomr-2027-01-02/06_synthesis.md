# Review of "Quantized heat flow in moiré chern bands of bilayer graphene"

| | |
|---|---|
| Paper | arXiv:2607.19205v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the thermal conductance of quantum Hall, Chern insulator and symmetry-broken states in two bilayer graphene/hBN moiré devices and reports G_Q = 2|t|κ0T for the two outgoing edges, with no heat Coulomb blockade. The transport characterization, current partition and noise calibration are shown and largely check out, the thermal signal scales clearly with |t|, and states of equal |t| but different origin agree. The precise quantization is weaker than written. Refitting the marker positions in the vector figures shows that every fit line uses only data with T_M² − T0² ≤ 2.5×10⁻³ K², with a free intercept; neither is stated, data up to about twice that temperature range are plotted beside the fits, and most slopes change by 10% or more with the limit. The blockade argument does not follow from the paper's own capacitance estimate. The abstract's statement that this heat transport was unexplored is at odds with the monolayer preprint the paper itself cites.

**In plain language.** The researchers measured how much heat the edges of a special layered carbon material carry, and found it comes in near-whole-number steps. That matches expectations, but the exact numbers depend on which part of the data is fitted, and the paper does not say which part it used. A study of a closely related material had already reported the same kind of stepwise heat flow.

## 2. What the paper establishes

- Devices with one moiré pattern each, with wavelengths that recompute (A-01).
- Chern insulator and symmetry-broken states with quantized plateaus and vanishing longitudinal resistance (B-01, B-02, B-04).
- Equal division of the edge current at the reservoir, the key check for this method (B-03).
- A noise calibration shown for each device, whose checked gain and base temperature recompute (C-02); error bars that are what the caption says, fit errors (C-03).
- Equal slopes for quantum Hall, Chern insulator and symmetry-broken states of the same |t|, under the paper's analysis and under a fit to all data (F-02).
- A correct account of the prior monolayer result (F-04), and on that basis a blockade-free value not shown before (F-05). The outlook toward fractional states is reasonable (F-07).
- With the paper's analysis, which I reproduce to about 0.01 from the fit panels' points (within 0.15 from the T_M(J_Q) points), thirteen states with |t| ≤ 5 give slopes within about 3% of 2|t|.

## 3. Main problems

### 3.1 Critical

None. Every headline claim stands in a narrower form.

### 3.2 Major

#### I-1: The quantized values depend on an unstated fit window (C-01, D-01, D-02, D-04, F-01, F-06)

The lines in Figs. 2d and 3e and the supplementary fit panels are least-squares fits with a free intercept to points with x = T_M² − T0² ≤ 2.5×10⁻³ K² (T_M below about 62 mK in Device 1, 67 mK in Device 2). The text states neither; it says the slope of J_Q against x "directly yields G_Q" (p. 6). The T_M(J_Q) panels show data to 73–90 mK, where the slope is much steeper. Examples, slope at limits of 1.5, 2.5, 3.5×10⁻³ K² and for all data (expected 2|t|):

- (−2,0), Device 1: 3.91, 4.12, 4.42, 4.87
- (−2,2), Device 1: 3.62, 4.01, 4.43, 5.00
- (−3,−2), Device 1: 5.64, 6.10, 6.42, 7.26
- (−4,0), Device 1: 8.02, 8.09, 8.33, 8.90

The (−3,−2) value at 2.5 is 5.95 from the fit panel's own points. Forcing the line through zero, as the heat balance requires, moves some values by up to 0.7.

![Fitted slope divided by 2|t| against upper fit limit for four states](figures/window.png)

*What to look at: the slope crosses the expected value and keeps rising; the dashed line is the limit that reproduces the paper. Redrawn by refitting marker positions from Figs. 2c and 3d and Supp. Fig. 6 of Samai et al., arXiv:2607.19205v1.*

The authors' reply would be that the steeper part is phonon cooling and that restricting to the linear region is their established practice: their earlier paper states a window up to about 60–70 mK [C-003], and Jezouin et al. state a low-power range [C-004]. That is reasonable, the fit panels do show where the fitted points end, and the scaling with |t| stands. But within the 60–70 mK range of that earlier paper (about 2.2–3.5×10⁻³ K² in Device 1) the (−2,2) slope still moves from about 3.9 to 4.4. Here the curve has no clear linear region that fixes the limit to the quoted precision, the limit is not stated, and no phonon term is fitted. Hence the thermal conductance is shown to follow |t| in steps, not yet to be quantized to 1–2%, and it is not yet a "stringent probe" that separates N from N − 1. The error bars also omit calibration: a 1% error in the voltage gain, or 1 mK in T0, moves G_Q by about 2% or more.

To resolve: state the window and intercept, show G_Q against the limit, and fit a phonon term determined independently.

#### I-2: Absence of heat Coulomb blockade is not established (E-01, E-02, E-05)

At the paper's window, slopes for |t| ≤ 4 equal 2|t| and not 2|t| − 1. That is real evidence. Three things limit it.

1. Fitting all plotted points with an added power-law cooling term and a free offset, 2|t| − 1 channels describe each of the 15 states with equal or slightly lower residual than 2|t|, with exponents of 4.5–6 (2|t| needs 7 or more). Without the offset, 2|t| is slightly better for three |t| = 2 states. The differences are modest: the curves do not decide.
2. The paper attributes the absence to a large capacitance. Its own estimate, about 40 fF, predicts deficits of 0.24–0.40 channel at N = 4–8 in the fit window [C-002, formula as written in C-001]. About 200 fF, five times the estimate, would be needed to bring the N = 8 deficit to 0.1 or below. The predicted deficit is 5–6% of G_Q, so the mismatch is firm only if calibration is better than that; no calibration uncertainty is stated.
3. That larger capacitance allows at most about 0.2 channel at N = 16, yet the shortfalls of 0.58 ± 0.17 (N = 12) and 1.17 ± 0.23 (N = 16) are attributed to blockade. I found no single capacitance that gives both.

The attribution at N = 12 and 16 is hedged in the paper, and is rated Minor on its own. The formula assumes an ideal island; a different effective capacitance for different states or fields is not excluded, but is not argued. To resolve: measure E_C and fit all states together.

#### I-3: The bath-temperature test does not match the base-temperature curve (E-03)

Fig. 2e reports (−4,0) near 8.0 up to a 50 mK bath (T0 = 56 mK). A smooth heat-balance function fitted to the Fig. 2c data for the same state predicts, for a window of the same width, about 8.2 at T0 = 37.6 mK rising to about 9.1–9.2 at 56 mK. The reported value is lower by about 1.2, or by about 0.5 if the window stops near 62 mK at every temperature. Different windows or conditions could explain it; the data behind Fig. 2e are not shown. The series also barely tests blockade: with 40 fF the predicted N = 8 deficit changes only from 0.40 to 0.33 over this range. To resolve: show the four data sets and their windows.

#### I-4: Heat transport in Hofstadter states was not unexplored (F-03)

The abstract says it "has remained unexplored". The cited preprint [39] reports heat flow set by the topological invariant for quantum Hall, Chern insulator and symmetry-broken states in a monolayer graphene/hBN superlattice, with one channel suppressed by blockade [C-001]. What is new here is the bilayer system and the claim of unsuppressed values. The introduction says this correctly; the abstract should too.

## 4. Minor and cosmetic points

- The 7 nm reservoir–gate spacing is inferred from an etch depth, not measured (A-02).
- The main text writes (−5, 5/6); the supplement and the map require (−5, −5/6), and "2tκ0T" should use |t| (D-03).
- The |t| = 6 shortfall depends on the window: with all data (−6,−2) gives 12.26 (D-05).
- Blockade is described as expected above t = 3; with the paper's numbers it is already partial at t = 2 (E-04).
- (−6, 4) has s = 4, which the introduction classes as quantum Hall, not Chern insulator.
- The wiring used at negative magnetic field is not described.
- Circuit values differ between the drawing (~350 µH, ~100 pF) and caption (365 µH, 125 pF) of Supp. Fig. 3.
- Data are available on request only; no code is given.

## 5. Concerns raised at intake

None (standard review; the run was automated).

## 6. References

Four sources were read in full, as arXiv versions. [39] supports the introduction's account and undercuts the abstract's novelty sentence. [40] supports the blockade physics, including a broad crossover. [31] supports the method and states a fit window that this paper does not restate. [28] supports the method and states its power range and phonon term. Records of all 40 references were looked up: one identifier I first supplied for [35] was wrong and was corrected; [30] and [37] carry corrections, and no claim rests on them.

## 7. Methods

Sound: two devices; partition and plateau checks; noise calibration against bath temperature on the plateaus used; quantum Hall states as an internal control. Gaps: fit window and intercept unstated; no phonon term; no independent E_C; Fig. 2e data not shown; calibration uncertainty not propagated; data not deposited.

## 8. What would settle the open questions

1. G_Q against the upper fit limit for every state, with the intercept stated (smallest set for I-1, together with item 2).
2. A phonon term pinned independently of the channel count (subtracting two channel numbers would cancel a full blockade along with the phonons).
3. A measured E_C and one blockade fit to all states.
4. Raw data and windows for the four Fig. 2e points.
5. Combined uncertainties including gain and T0; deposited data.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: G_Q quantized, set only by t | established in part |
| F-02: independent of microscopic origin | established |
| F-03: heat transport was unexplored | established in part |
| E-01: no heat Coulomb blockade | established in part |
| F-06: a stringent probe | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | One-sided alignment | 1 | Supported | none | Medium |
| A-02 | Spacing below 7–8 nm | 1 | Partially Supported | Minor | Medium |
| B-01 | Chern insulator states | 1 | Supported | none | High |
| B-02 | Symmetry-broken states | 2 | Supported | none | Medium |
| B-03 | Equal partition | 1 | Supported | none | High |
| B-04 | No bulk conduction | 1 | Supported | none | High |
| C-01 | Slope yields G_Q | 2 | Partially Supported | Major | High |
| C-02 | Gain and T0 calibration | 1 | Supported | none | Medium |
| C-03 | Error bars are fit errors | 2 | Supported | none | High |
| D-01 | 4.12 and 8.08 | 2 | Partially Supported | Major | High |
| D-02 | 4.01, 5.95, 8.01 | 2 | Partially Supported | Major | High |
| D-03 | Symmetry-broken values | 2 | Partially Supported | Minor | High |
| D-04 | All consistent with 2t | 2 | Partially Supported | Major | Medium |
| D-05 | Shortfall at 6 and 8 | 1 | Partially Supported | Minor | High |
| E-01 | No blockade | 2 | Partially Supported | Major | Medium |
| E-02 | Due to large capacitance | 2 | Unsupported | Major | Medium |
| E-03 | Flat with bath temperature | 2 | Partially Supported | Major | Medium |
| E-04 | Expected above t = 3 | 1 | Partially Supported | Minor | High |
| E-05 | Blockade explains 6 and 8 | 2 | Unsupported | Minor | Medium |
| F-01 | Quantized, set by t | 2 | Partially Supported | Major | Medium |
| F-02 | Independent of origin | 2 | Supported | none | Medium |
| F-03 | Previously unexplored | 1 | Partially Supported | Major | High |
| F-04 | Prior result | 1 | Supported | none | High |
| F-05 | Intrinsic value not shown before | 1 | Supported | none | Medium |
| F-06 | Stringent probe | 2 | Partially Supported | Major | Medium |
| F-07 | Route to fractional states | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhang et al., arXiv:2601.05694 | full_text | confirmed |
| C-002 | Sivre et al., Nat. Phys. 14, 145 | full_text | confirmed |
| C-003 | Srivastav et al., Sci. Adv. 5, eaaw5798 | full_text | confirmed |
| C-004 | Jezouin et al., Science 342, 601 | full_text | confirmed |

## Appendix C: Limits of this review

- [40], [31] and [28] were read as arXiv preprints; published versions were not opened.
- The refits rest on marker positions in the vector figures, not on the raw data, and on a T0 estimated from the lowest-power points. They reproduce the quoted values closely.
- The blockade estimates use an ideal-island formula and a 40 fF estimate taken from the paper.
- The wording of I-2 and I-3 concerns consistency; it does not show that blockade is present.
- Checklist item P-23 has no benchmark source; it is the reviewer's judgement and no verdict rests on it. The four outside sources the review relies on were opened.
- No systematic literature search was made for other prior thermal measurements.
