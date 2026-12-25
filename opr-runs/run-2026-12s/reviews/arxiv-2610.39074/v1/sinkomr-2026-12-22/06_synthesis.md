# Review of "HERA: Assessing an Autonomous Agent for Quantum Device Measurement"

| | |
|---|---|
| Paper | arXiv:2610.39074v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The reviewing model is made by Anthropic, whose models run the agent under review.

## 1. Summary

The paper presents HERA, an LLM agent that runs cryogenic transport measurements on graphene devices, and tests it with a sealed trial, a corpus ablation, offline replays and a superconductivity search. The record of what happened in the sessions is detailed and mostly consistent: HERA's stacking orders matched the expert's on two devices, and in one autonomous session it characterized superconductivity. The general statements go further than the tests. The main reason is that the comparisons behind them are small and not independent of the development of the system: two devices both judged Bernal, one or two graded sessions per condition with a grader who co-wrote the knowledge base, a per-model replay result that depends on the cutoff and on dropping unfinished replays, and a transfer success reached after the recipe was corrected on the same device.

**In plain language.** An AI agent was given instructions written by a lab and asked to work out the structure of two graphene samples; it reached the same answers as the lab's expert. With the instructions removed it did worse, but only a few runs were compared and the expert judging them helped write those instructions. It also found superconductivity in another sample, after people had twice fixed its instructions, once by telling it where to look. These results are promising, not yet general.

## 2. What the paper establishes

- The trial conclusions were sealed by hash and withheld (A-03), agreed with the expert on two devices (B-01) and were reached without scientific steering (B-02, B-08).
- The trilayer fan and the operator's finer fan show what the text says (B-03, B-07), and the mass favours ABA over ABC (B-04).
- The session outcomes of the ablation are as reported: agreement with the full corpus, one disagreement without it, lower inference grades without it (C-01, C-02, C-04, C-05, C-08).
- The pooled replay gain is significant for the starting state tested (D-03), and sampling rates rose for every model (D-07).
- Session 6 found and characterized superconductivity (E-05); one operator message recovered session 2 (E-03).
- HERA can carry a campaign from brief to conclusion in the instances shown (F-02).

Methods done well, as the paper shows them: hashed sealed conclusions, a protocol requiring publication of every trial session, a second grader with reported κ and sealed predictions including a failed one, pre-registered replay metrics and cutoffs, and full tables of interventions.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The reasoning comparison is narrower than "every model ... reasoned more soundly" (C-09, C-07)

Reasoning was graded for two models in five sessions on one device (C-09). The ablated runs also had a different brief and confidence vocabulary, and the first grader co-wrote the recipes. Under the second grader the gap between the lowest full-corpus and highest ablated session on the shared claims is 0.002, against 0.130 under the first (Table S4), so the statement that strictness "did not change the separation" holds for the ranking, not its size (C-07). Every full-corpus session still ranked above both ablated ones, and neither expert flagged a claim as recognized. The ablation also removed many components together (C-10, minor). Resolution: replicates on several devices, matched briefs, outside graders, component ablations.

#### I-2: "Each model designed a better fan" depends on analysis choices (D-01, D-06)

Fable 5's gain is -0.13 at 9 h and -0.02 at 12 h (Table S6), which Methods disclose; the abstract and Sec. V do not qualify "each". Replays that ended without a fan were dropped, 59 of 178 with the full corpus against 2 of 122 without; counting them as zero reverses Fable 5 (about 0.25 against 0.35) and Opus 5.5 (about 0.78 against 0.80), my calculation from Table S1 and Fig. 4a. The pooled gain stays positive (0.23 to 0.45, as Methods state). The score itself is a heuristic for one device, calibrated on a few fans, with metrics selected for separating the corpora on development data, and it tends to favour the uniform 1/B grid the corpus prescribes (D-06). Methods state these limits, and report that ablated fans using that grid also scored high. Resolution: per-model results with all replays, and measured validation of the score.

#### I-3: Transfer success followed corrections on the test device (E-01)

The recipe was amended to state where superconductivity was expected, and again to require full gate coverage after a wrong negative call. Sessions 1 to 4 ran with the operator executing each cell. One session, the sixth, ran autonomously with no intervention (Table S5). The body reports the corrections and says the location was in a paper the recipe cited; the abstract mentions neither correction. Resolution: run the frozen recipe on an unseen device without the location.

#### I-4: The general conclusion outruns the tests (F-01)

Both trial devices were judged Bernal, the more stable order, so agreement does not show that HERA tells the orders apart when the answer is rhombohedral. Evaluation and development share people, and in the replay and transfer studies also devices. Fig. S7 notes that three repeat development sessions on a trilayer, before the freeze, varied between ABA and ABC, attributed there to a band below resolution on that device. Supported narrower statement: in this lab, this agent and knowledge base produced conclusions its developers' expert accepted in several instances. Resolution: a frozen trial with rhombohedral and non-superconducting cases judged outside the group.

## 4. Minor and cosmetic points

- A-02: Table S2 dates the device 1 session 18 August; Methods put the freeze tag, "before the first trial session", on 19 August.
- C-03: the premise called false (Bernal tetralayer metallic near neutrality at zero displacement field) agrees with the cited source [C-001]; the error in that session concerned finite field.
- E-02: session 5's critical current is 2.4 to 3.1 times below the reference, not "within about a factor of two".
- C-06: decisions scored 0.71 in one ablated session, and higher without the corpus (0.93) than with it (0.85) for Opus 5.
- C-10: the non-tool corpus as a whole was ablated, so the heuristics and rules of evidence are not isolated.
- C-11, D-05: the attribution to rules of evidence and the lower-bound argument are untested.
- B-05, B-06: the mass error bar is fit-only; at the time of the trilayer conclusion the frequency alone did not separate the orders.
- D-02: shorter designs holds pooled; Fable 5's full-corpus median is at least 9.4 h.
- E-04, E-06, F-03: corpus differences between transfer sessions, the session 4 model and the deposit contents could not be confirmed.
- D-04 (cosmetic): the pooled gain's sign, not its size, is independent of cutoff.

## 6. References

Refs. 30 and 42 support their use (42 in part). Ref. 26 supports the band description. Ref. 27 contradicts the zero-field wording in Sec. IV. Record checks on references with identifiers found only differences between preprint and journal years. Ref. 29 was not record-checked.

## 7. Methods

SdH design is sound, with the light frequency unresolved in the trilayer fan and no tetralayer data shown. Sealing is sound; the secondary endpoints in Methods (a fused Raman verdict and an adjudication) are not reported as results, the second having been replaced by the sealed conclusion. The mass fit ignores electron-temperature saturation in its error, though the ABC exclusion survives a reviewer estimate. Grading is documented well but not independent. The replay benchmark is frozen and pre-registered but unvalidated. The superconductivity evidence is sound; no interference pattern was seen.

## 8. What would settle the open questions

1. A frozen-system trial on new devices of both stacking classes, judged by someone outside the group (I-4).
2. Replicated, component-wise ablations with outside grading (I-1).
3. Per-model replay results counting every replay, and measurement of sampled designs (I-2).
4. The finalized superconductivity recipe on an unseen device (I-3).
5. Fused Raman verdicts, per-contact verdicts, tetralayer fans, the amplitude-temperature data and an explanation of the 18/19 August dates.

No finding is Critical, so no set is marked for one.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: expert's conclusion sealed and withheld | established |
| B-01: conclusions matched the expert on both devices | established |
| B-02: trial conclusions drawn autonomously | established |
| C-01: full-corpus sessions agreed with the expert | established |
| C-02: ablated sessions disagreed or were unsupported | established |
| C-09: every model reasoned more soundly with the corpus | established in part |
| D-01: each of six models designed a better fan | established in part |
| E-01: transfer after a few hours, then autonomous | established in part |
| E-05: superconductor found and characterized | established |
| F-01: agents with a knowledge base can do sound science | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Corpus contents | 1 | Supported | none | Medium |
| A-02 | Freeze date | 1 | Contradicted | Minor | Medium |
| A-03 | Sealing of the expert's conclusions | 2 | Supported | none | Medium |
| B-01 | Agreement with the expert | 2 | Supported | none | Medium |
| B-02 | Autonomy of the trial sessions | 2 | Supported | none | Medium |
| B-03 | Single resolved frequency | 1 | Supported | none | Medium |
| B-04 | Mass compared with the models | 2 | Supported | none | Medium |
| B-05 | Fitted mass and its error | 2 | Partially Supported | Minor | Medium |
| B-06 | Both discriminators point to ABA | 2 | Partially Supported | Minor | Medium |
| B-07 | Operator's finer fan | 1 | Supported | none | High |
| B-08 | No intervention on device 2 | 1 | Supported | none | High |
| C-01 | Full corpus agreement | 2 | Supported | none | Medium |
| C-02 | Ablated corpus outcomes | 2 | Supported | none | Medium |
| C-03 | Premise of the ABCA answer | 1 | Contradicted | Minor | High |
| C-04 | Lower inference grades when ablated | 2 | Supported | none | Medium |
| C-05 | Full-corpus verdict grades | 1 | Supported | none | High |
| C-06 | Decisions equally sound | 2 | Partially Supported | Minor | High |
| C-07 | Second grader and the separation | 2 | Partially Supported | Major | Medium |
| C-08 | Whole-session grades | 2 | Supported | none | Medium |
| C-09 | Sounder reasoning in every model | 3 | Partially Supported | Major | High |
| C-10 | Which part of the corpus mattered | 2 | Partially Supported | Minor | Medium |
| C-11 | Peaks kept out of the conclusion | 2 | Partially Supported | Minor | Medium |
| D-01 | A better fan from every model | 2 | Partially Supported | Major | High |
| D-02 | Shorter acquisition | 2 | Partially Supported | Minor | High |
| D-03 | Significance of the pooled gain | 2 | Supported | none | Medium |
| D-04 | Cutoff independence | 1 | Partially Supported | Cosmetic | High |
| D-05 | Offline gap as a lower bound | 2 | Unsupported | Minor | Medium |
| D-06 | What P(call) estimates | 2 | Partially Supported | Major | Medium |
| D-07 | Sampling rate and coverage | 1 | Supported | none | High |
| E-01 | Autonomous transfer after a few hours | 2 | Partially Supported | Major | High |
| E-02 | Agreement within a factor of two | 2 | Contradicted | Minor | High |
| E-03 | One message recovered the search | 1 | Supported | none | Medium |
| E-04 | Corpus carried over unchanged | 1 | Cannot Evaluate | Minor | Medium |
| E-05 | Superconductor found and characterized | 2 | Supported | none | Medium |
| E-06 | Model used in transfer | 1 | Partially Supported | Cosmetic | High |
| F-01 | Capable of sound experimental science | 3 | Partially Supported | Major | Medium |
| F-02 | Campaign from brief to conclusion | 2 | Supported | none | Medium |
| F-03 | Public session archives | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Shi et al., PRL 120, 096802 (read as preprint) | full_text | confirmed |
| C-002 | Koshino and McCann, arXiv:1104.0794 | full_text | confirmed |
| C-003 | Grushina et al., arXiv:1501.06764 | full_text | confirmed |
| C-004 | Zhang et al., Nature 613, 268 (read as preprint) | full_text | confirmed |
| C-005 | Halder et al., arXiv:2607.25757 | full_text | confirmed |
| C-006 | Datta et al., arXiv:1610.00314 | full_text | confirmed |

## Appendix C: Limits of this review

- The data and code deposit was not opened: adding the authors' GitHub repository to the session was refused by the session's permission check, and the deposit was not fetched by another route. Session transcripts, notebooks, sealed documents, gradings and corpus diffs are therefore unexamined.
- Ref. 47 (Lifshitz-Kosevich) and most background references were not opened; the review relies on none of them, and checked them at most as records.
- "All" verification refers to the six outside sources in Appendix B, which are the ones the review relies on, not to every reference of the paper.
- The mass estimate assumes a temperature spacing the paper does not give.
- No person has checked this review.
