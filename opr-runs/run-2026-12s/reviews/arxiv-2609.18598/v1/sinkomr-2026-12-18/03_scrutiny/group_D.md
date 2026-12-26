# Group D: The verify–falsify scheme

### D-01: The scheme as described

**Check.** Methods p. 12 describe it: modes alternate starting with verify; in each proposal the agent states the claim under test and commits to a numerical prediction; the reflection judges supported or refuted; the understanding is rewritten. Table S1 shows the alternation and the committed predictions, and Supplementary Note 2 reproduces three records. As a description of what the framework does, this is shown. One departure from the stated rule: Methods p. 12 and the Table S1 caption say a falsify prediction is supported "when both indicate failure", but iteration 14 (falsify, 750 °C) predicted 34.0, measured 40.9, both successes by the paper's own criterion, and is judged supported (the text says it tested whether the plateau is "robust but suboptimal", p. 8). So "failure" in falsify mode is not always failure of ordering. Whether the scheme works better than other schedules is a separate claim (D-02).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The scheme is described in the Methods and its operation is visible in Table S1.

### D-02: The scheme corrects the model's preconceptions and led to the optimal window

**Claim (verbatim).** "The verify–falsify scheme thus corrects the preconceptions that the LLM brings into a campaign and drives its understanding toward a faithful picture of the system, which in this case guided the agent to the optimal growth window." (Results, p. 9)

**Internal evidence.** One campaign, 18 runs, one material, one variable, one agent configuration. What is shown: the first prediction (600 °C, 8.0) was refuted (0.001); the agent revised its understanding; the second, a falsify proposal at 700 °C predicted to fail, gave 35.6; the tenth, a falsify proposal at 650 °C predicted to fail, gave 54.9. The agent then bracketed the 650–690 °C region. There is no verify-only or falsify-only run, no search without the scheme under the same budget, no random or grid search, and no repeat of the campaign, though the paper's own cited source reports significant run-to-run variability of such agents (C-001). The falsify proposals at 700 and 650 °C were chosen as "under-sampled" regions between or beyond the points already measured (Supplementary Note 2, pp. 23–24: "Falsify mode should probe an under-sampled region"), so what produced the advances was exploration of untested temperatures, which any space-filling or bisection search also does. The first refutation (600 °C) came from a verify proposal. "Faithful picture of the system" is not checked against anything independent of the agent's own text (no human expert review is reported, and the Discussion says the judgements "rest on the reasoning of the LLM itself", p. 10).

**Literature.** The motivation (anchoring [33], overtrust [34]) rests on simulation studies (C-001; C-004 abstract only). They do not test the scheme.

**Alternatives.** Any exploration of the 600–700 °C gap would have found 650 °C; the 18-run budget over a one-dimensional grid of 56 temperatures is small enough that a coarse scan covers it; the LLM's prior (600 °C) was simply wrong and any data would correct it. Luck in a single run is not excluded.

**Standard practice.** A claim of method efficacy needs a baseline or ablation under the same budget and replicates (P-6, P-28, P-29); the paper says that a controlled comparison "was precluded" by the sequential nature of the experiments (p. 10), which limits what can be concluded.

**Strongest reading.** In this campaign, three predictions were refuted by data, the agent's written understanding was revised after each, and the campaign reached the 650–690 °C region; that the verify–falsify scheme caused this, or that the final text is faithful, is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 9–10 (Discussion: no controlled comparison), Table S1, Supplementary Note 2; C-001
- **Would settle it:** Several repeated campaigns each of verify-only, alternating and a non-LLM baseline (BO or space-filling search) under the same 18-run budget, scored on iterations to reach ratio above 50.
- **Summary:** The narrative of refutation and revision is shown; the causal role of the scheme and the faithfulness of the picture are not.

### D-03: The two largest advances came from falsify proposals

**Check.** Table S1: iteration 2 (700 °C, 35.6) and iteration 10 (650 °C, 54.9) are falsify proposals. The statement is a fact about the record; its meaning is D-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Correct as a statement about which iterations raised the best value.

### D-04: "This is not incidental."

**Claim (verbatim).** "This is not incidental." (Results, p. 9)

**Internal evidence.** The sentences that follow argue that a surprise carries information in proportion to the confidence of the predicted failure. That is a general statement about information, not a result of this campaign: two events in one run cannot distinguish a mechanism from chance, and the falsify mode here coincided with exploring unsampled temperatures (D-02). Of the nine falsify proposals (Table S1), two (iterations 2 and 10) were refuted and were the informative ones; the other seven were judged supported, among them four at 250, 320, 400 and 500 °C, which confirmed failure at temperatures far below the known successes.

**Alternatives.** Coincidence of exploration and falsify mode; luck of a single run.

**Standard practice.** An ablation or a test of how often falsify proposals produce surprises compared with verify proposals, over several campaigns (P-28, P-29).

**Strongest reading.** In this run the two largest improvements came from falsify proposals and both were surprises; that this follows from the scheme is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S1, Supplementary Note 2, p. 9
- **Would settle it:** The same repeated-campaign comparison as for D-02.
- **Severity note (Phase 7):** lowered from Major. The sentence is a rhetorical bridge; the passage that follows it (Results p. 9, "Proposals whose outcomes match their predictions refine the current picture ... the experiment is informative in proportion to the confidence with which the failure was predicted") is offered as a general argument, and its factual content (the two largest advances came from falsify proposals) is D-03, Supported. The narrowing that its failure would force, that the scheme's causal role is not shown, is carried in full by D-02 (Major, headline), so no further conclusion of the paper has to change because of D-04 itself.
- **Summary:** An argument for why falsification should help is offered; two events in one run do not show it.

### D-05: The 600 °C preconception was overturned

**Check.** Table S1 iteration 1: predicted 8.0, measured 0.001, refuted; Supplementary Note 2 records the agent's reasoning for choosing 600 °C. Whatever the exact ratio at 600 °C (see C-03, the displayed pattern might give a ratio of order 0.1–1), a prediction of 8.0 labelled "successful ordered growth" is refuted by a ratio well below 30. The wording "inherited from prior knowledge" is the paper's reading of the agent's reasoning ("common sputtered LiCoO2 mechanism"), which is plausible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The first prediction failed by any reading of the ratio.

### D-06: Alternation of modes

**Check.** Table S1: odd iterations verify, even falsify; the first is verify. Matches the text.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Confirmed from Table S1.

### D-07: "up to a factor of eight at 400 °C"

**Check.** Recomputed from Table S1 (larger over smaller of predicted and measured), for the 15 supported judgements: 1.0 (710), 8.1 (400), 1.0 (720), 11.2 (250), 1.2 (730), 50 (500), 1.1 (740), 1.2 (660), 1.2 (320), 1.1 (670), 1.2 (750), 1.1 (680), 1000 (620), 1.2 (690), 2000 (630). The caption's maximum "factor of eight at 400 °C" is exceeded by four supported judgements: 250 °C (11), 500 °C (50), 620 °C (1000) and 630 °C (2000). Table S1 contradicts its own caption (location: p. 18). The category rule itself (success or failure) is stated, so no conclusion changes; the point is how lenient "supported" is for predictions of near-zero values. The count 15/18 says little about predictive skill, since the low-temperature outcomes (failure) are easy to predict.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S1 and its caption, p. 18
- **Would settle it:** Correct the caption (the maximum is a factor of 2000), or define the factor over the non-floor values.
- **Summary:** Table S1 shows supported judgements with deviations of 11 to 2000, not at most 8.

### D-08: Reasoning that humans can trace

**Check.** Methods p. 11 say every prompt and response is logged and a history file is kept; three of 18 records are reproduced (Supplementary Note 2) and four versions of the understanding. The records are readable and tie the prediction to the outcome. That the written reasoning reflects the process that produced the decision is not shown (generated text is not a trace of the model's computation), and 15 of 18 records are not supplied; the data are "available on request".

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p. 11, Supplementary Notes 1–2, p. 13
- **Would settle it:** The full per-iteration logs deposited with the paper.
- **Summary:** The text of reasoning is recorded and readable; its fidelity to the decision and the full log are not shown.

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02 (E-05), D-05
- Registry changes made in this phase: none
