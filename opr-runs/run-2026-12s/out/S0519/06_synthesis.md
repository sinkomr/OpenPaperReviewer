# Review of "Hierarchical automation of scanning probe microscopy through agentic orchestration and algorithmic control"

| | |
|---|---|
| Paper | arXiv:2609.04015, v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper describes a workflow in which language-model agents choose what to measure and deterministic code computes, picks coordinates and drives a piezoresponse force microscope, and shows one autonomous run of 13 hysteresis loops on a PLZT ceramic. The workflow, its end-to-end execution, the bias adaptation and the absence of a particular combination of local conditions in the scanned frame are supported. The statements that the experiment stopped when new evidence ran out, that the system itself recognized the missing contrast, and that loop width varies with wall proximity are not supported as written. The most important reason is that the evidence offered for the system's judgement does not separate it from what would happen anyway: the falling novelty curve is what the same points give in almost any order, and the agent's own reasoning is not shown.

**In plain language.** The authors built software that lets an AI decide which spots on a material to probe while ordinary programs do the measuring. It ran once from start to finish. The paper does not yet show that the AI stopped at the right moment or understood what its data could not tell it. Running it several times, comparing it with random choice of spots and printing the AI's stated reasons would settle most of this.

## 2. What the paper establishes

- A documented split between agent decisions and deterministic execution (A-02), run end to end from a one-sentence task (D-01), with the peak bias raised from 3.5 to 4.5 V and then held (D-02).
- Loop descriptors are computed identically on repeat (C-01); the quality and ferroelectric-like labels repeat unanimously and the spread of agent confidence is small (C-03, C-04), and confidence mostly rises with signal quality for the seven test loops (C-02, with one large exception).
- Channel recommendations are stable for phase, height and frequency (B-01), grain-boundary confidence is lowest (B-02), and three criterion concepts recur in four of four runs (B-03, B-04).
- The validity map changes where measurements go (D-07). Within the scanned frame no admissible pixel combines low polarization score with low wall proximity (E-01), and the quoted coupling between wall proximity and phase heterogeneity recomputes (E-03).
- The SI reports unfavourable numbers, such as the near-zero run-to-run correlation of the combined criterion score (Table S4), and masks the artifact band that would otherwise inflate agreement. Table S10 gives every decision and pixel, which made several checks here possible.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The stopping decision is not shown to coincide with exhausted evidence (D-03, D-04)

Falling novelty is the offered sign of saturation. Reordering the same 13 criterion vectors at random gives a decline in 99.5% of 100,000 orders, and one as large as observed in 43% (computed from Table S10). The paper's final digest, which calls this 'settled' without a threshold, shows the last three loops still moved the pooled medians of three descriptors by 14 to 24% of their interquartile range (Note S1). No stopping criterion was fixed and nothing was measured after the stop. The paper argues that more loops could not supply the missing low-low state (Sec. 3.5); that holds for that one contrast (E-01), not for the other open questions. A baseline curve from random or max-min sampling, and a run continued to the cap or replayed on a dense grid, would resolve it.

#### I-2: The system's recognition of the missing contrast rests on text not shown (E-02)

The absence of the low-low combination is established by a whole-frame analysis (E-01). Sec. 3.5 says in the authors' words that the agent recognized the dependence and kept the missing contrast as a limitation, but no agent output is quoted. The decision node does not see images (S4.1), and the action it can take names one criterion with max, min or diverse (Sec. 6.2), which cannot request low polarization together with low wall proximity. The verdict is Cannot Evaluate: the decision files are in the deposit, which this review did not read. Printing the reasoning for decisions 7, 8, 12 and 14 and the full digest would settle it.

#### I-3: One run does not show reproducible autonomous acquisition (A-04)

The end-to-end experiment was run once, with no scripted or random baseline. Sites were picked from generated criterion and validity maps, and such maps differ between code draws: mean pixel correlation 0.42 for the wall-proximity criterion and 0.13 to 0.26 for the validity map outside commonly excluded regions (Table S4). A repeat could therefore choose different sites. The paper lists consistency across repeated runs as future evaluation (Sec. 4), but the abstract's claim is unqualified. The supported narrower statement is that the workflow can be executed, with repeatable scalarization and mostly repeatable coordinate selection given fixed maps.

## 4. Minor and cosmetic points

- **Loops (D-05).** No saturation, read-bias or AC-amplitude test is shown, although PFM loops can arise from charge injection and electrostatic forces [C-001, C-002]. Width is larger at 4.5 V than at 3.5 and 4.0 V, but the lower windows are one site each. This does not show the loops are non-ferroelectric; it limits what their coercive voltages and offsets mean. The trend of confidence with signal quality rests on the two noisy loops.
- **Loop-review themes (C-04).** Loop I is labelled not ferroelectric-like in all ten repeats (Table S7) but scores 1.0 on the 'ferroelectric-like' theme (Table S9), as keyword rules that count negated phrases would give. Consistency of the labels themselves stands.
- **Offset trend (E-04).** The association with polarization score is real in the 13 points (Spearman 0.82), but the three large offsets are also the three low-wall-proximity sites (offset against wall proximity: Pearson -0.95, Spearman -0.61). The paper's coupling caveat covers this; the trend should not be read as due to polarization state.
- **Width clause (E-05, Contradicted).** The text reports systematic variation of loop width across wall-proximity regimes; Fig. 9E gives Spearman -0.16, p = 0.60, and its caption says there is no significant trend. The clause should be removed; no other conclusion depends on it.
- The cited works on language-model brittleness concern mathematics, planning and code, not physical experiments (A-01).
- The claim that an agent layer is superficial and less efficient than code has no comparison (A-03).
- Amplitude is named a primary channel in Sec. 3.1 but not in Table S2 (B-01).
- Agreement on regions to avoid is essentially the one large artifact band (B-05).
- The seven test loops use different bias windows, up to 10 V against a stated 8 V bound, without explanation (C-02, D-08).
- The 11/13 selector reproduction and the enforcement of bounds cannot be checked from the paper; the tie rule for 73 and 44 tied pixels is not stated (D-06, D-08).
- The SI holds a summary of the decision trail, not the full traces that Sec. 3.5 says it provides (D-09).
- Section numbering and Figure 9 panel references are wrong in places (methods Topic 6).

## 6. References

The deep-dives (refs 23, 40, 41, 42, 49, 50) found the method references (49, 50) and ref 23 support their use; refs 40 to 42 support it in part, for non-experimental tasks. Only ref 23 was read beyond its abstract. Relevant work not cited: the non-ferroelectric PFM literature [C-001, C-002] and a related LLM-evaluator PFM loop [C-010].

## 7. Methods

Loop acquisition holds one waveform for comparability, which is sound, but lacks tests of what the hysteresis is (Topic 1). Selection is recorded and the validity map was ablated, but there is no baseline and no joint-criterion action (Topic 2). Criterion reproducibility is reported openly but the score definitions are not in the paper (Topic 3). Label repeatability is sound; keyword themes are not (Topic 4). Trend statistics ignore confounding (Topic 5). Deposits are identified but were not read here (Topic 6).

## 8. What would settle the open questions

The first two would resolve the largest findings; none is Critical.

1. Publish the agent's decision reasoning and full digests (I-2).
2. Repeat the whole run several times with random and max-min baselines, continuing past the agent's stop (I-1, I-3).
3. Bias-window and read-bias tests on representative sites (D-05).
4. Replace keyword themes with structured or hand-coded ones (C-04).
5. Sample sites where polarization score and wall proximity vary independently (E-04).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: agents decide, algorithms execute | established |
| D-01: end-to-end run from a broad question | established |
| D-02: adapts the spectroscopy waveform | established |
| D-03: stops when new evidence ceases | established in part |
| E-02: identifies and recognizes the confound | not established |
| A-04: route to reproducible, bounded autonomy | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Agents add little for many physical-experiment tasks | 1 | Partially Supported | Minor | Medium |
| A-02 | Hierarchical division of labour | 2 | Supported | none | Medium |
| A-03 | Agent layer is superficial for well-defined operations | 2 | Unsupported | Minor | High |
| A-04 | Route toward autonomy with reproducible, bounded acquisition | 2 | Partially Supported | Major | Medium |
| B-01 | Channel assignments | 1 | Partially Supported | Minor | High |
| B-02 | Lower confidence for grain boundaries | 1 | Supported | none | High |
| B-03 | Recurring criterion categories | 1 | Supported | none | High |
| B-04 | Concepts more reproducible than pixel maps | 1 | Supported | none | Medium |
| B-05 | Agreement on regions to avoid only | 1 | Partially Supported | Minor | High |
| C-01 | Deterministic scalarization is invariant | 1 | Supported | none | High |
| C-02 | Confidence follows signal quality (seven loops) | 2 | Partially Supported | Minor | High |
| C-03 | Repeat-to-repeat spread of confidence | 1 | Supported | none | Medium |
| C-04 | Consistent use of evidence in loop reviews | 2 | Partially Supported | Minor | Medium |
| D-01 | End-to-end run from a broad question | 2 | Supported | none | Medium |
| D-02 | Waveform adaptation | 2 | Supported | none | High |
| D-03 | Stops when new evidence ceases | 2 | Partially Supported | Major | High |
| D-04 | Falling novelty indicates saturation | 2 | Unsupported | Major | High |
| D-05 | Loops suitable for interpretation; confidence tracks quality | 2 | Partially Supported | Minor | Medium |
| D-06 | Selector reimplementation matches 11/13 | 1 | Cannot Evaluate | Minor | Medium |
| D-07 | Validity map changes the picks | 1 | Supported | none | High |
| D-08 | Bounds are enforced | 1 | Cannot Evaluate | Minor | Medium |
| D-09 | Full traces are in the SI | 1 | Contradicted | Minor | High |
| E-01 | No low-low pixel in the field | 2 | Supported | none | Medium |
| E-02 | System recognized the confound and the missing contrast | 3 | Cannot Evaluate | Major | Medium |
| E-03 | Coupling of wall proximity and heterogeneity | 1 | Supported | none | High |
| E-04 | Offset varies with polarization state | 2 | Partially Supported | Minor | Medium |
| E-05 | Loop width varies across wall-proximity regimes | 2 | Contradicted | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Vasudevan, Balke, Maksymovych, Jesse, Kalinin, Ferroelectric or non-ferroelectric: why so many materials exhibit ferroelectricity on the nanoscale, arXiv:1701.01128 (2017); Appl. Phys. Rev. 4, 021302 | full_text | confirmed |
| C-002 | Balke et al., Differentiating Ferroelectric and Nonferroelectric Electromechanical Effects with Scanning Probe Microscopy, ACS Nano 9, 6484 (2015) | abstract | confirmed |
| C-003 | Mandal et al., Evaluating large language model agents for automation of atomic force microscopy, Nature Communications 16, 9104 (2025) | full_text | confirmed |
| C-004 | Valmeekam, Marquez, Sreedharan, Kambhampati, On the Planning Abilities of Large Language Models - A Critical Investigation, arXiv:2305.15771 (2023) | abstract | confirmed |
| C-005 | Mirzadeh et al., GSM-Symbolic: Understanding the Limitations of Mathematical Reasoning in Large Language Models, arXiv:2410.05229 (2024) | abstract | confirmed |
| C-006 | Ouyang, Zhang, Harman, Wang, An Empirical Study of the Non-Determinism of ChatGPT in Code Generation, ACM TOSEM (2025) | abstract | confirmed |
| C-007 | Jesse, Baddorf, Kalinin, Switching spectroscopy piezoresponse force microscopy of ferroelectric materials, Appl. Phys. Lett. 88, 062908 (2006) | abstract | confirmed |
| C-008 | Rodriguez, Callahan, Kalinin, Proksch, Dual-frequency resonance-tracking atomic force microscopy, Nanotechnology 18, 475504 (2007) | abstract | confirmed |
| C-009 | Liang et al., Benchmarking the performance of Bayesian optimization across multiple experimental materials science domains, npj Computational Materials 7, 188 (2021) | full_text | confirmed |
| C-010 | Slautin, Pratiush, Liu, Barakati, Kalinin, LLM-Guided Open Hypothesis Learning from Autonomous Scanning Probe Microscopy Experiments, arXiv:2605.06839 (2026) | abstract | confirmed |

## Appendix C: Limits of this review

- The Zenodo deposit (10.5281/zenodo.22136469) was not reachable under the session's network settings; decision reasoning, maps, raw loops and notebook were not read. The GitHub code was not opened (outside the session's repository scope).
- Most sources were read at abstract level only; Jesse 2006 and Rodriguez 2007 among them.
- References without a DOI or arXiv id supplied, and most background references, were not checked.
- Values read from figures (Fig. 8D height/noise) carry reading uncertainty of about 0.3.
- Recomputations use rounded values from Tables S10 and S11.
- No conflict of interest is declared; no person has checked this review.
