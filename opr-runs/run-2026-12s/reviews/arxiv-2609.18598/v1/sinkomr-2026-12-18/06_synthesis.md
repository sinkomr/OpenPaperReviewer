# Review of "Hypothesis-Driven Autonomous Materials Synthesis with Multimodal LLM Agents"

| | |
|---|---|
| Paper | arXiv:2609.18598, v1 (16 Sep 2026) |
| Notices on the paper | none found on the arXiv landing page (checked 2026-12-18) |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (phases 0–6); Claude Sonnet 5.5 (claude-sonnet-5-5); effort: 10 (phase 7, fresh context; value as shown to the model by the tool) |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial: of the nine outside sources the review cites, one was read in full text (C-001) and is confirmed, one (C-005) was read as an abstract and is confirmed, one (C-008) was read as an abstract and corrected, and six remain unverified (C-002, C-003 and C-007, C-009 not beyond the record; C-004 and C-006 abstract only, which does not settle the statement). The statements that rest on the unverified sources are marked as such below; no Major finding rests on one.

## 1. Summary

The paper presents SynAgent, a GPT-5.5-based multi-agent system that plans, runs and interprets an 18-run RF-sputtering campaign for LiCoO2 (001) films on sapphire, varying only the substrate temperature, and that rewrites a text "understanding" after each run, alternating "verify" and "falsify" proposals. The campaign data (Table S1) show that, by the authors' XRD peak ratio I(003)/I(006), films below 650 °C have a ratio at or below 0.081, films at 650–690 °C 55–62, and films at 700–750 °C 32–41. That temperature map, and the agent's production of two analysis scripts and a readable running log, are established. What is not established is that the films are "highly crystalline" (only a scalar ratio is shown, and the one pattern displayed does not reproduce its table value), that the onset is abrupt, that the window is the optimum (single films, no temperature calibration, run order confounded with temperature), that the verify–falsify scheme caused the outcome (one campaign, no baseline), or that the "understanding" goes beyond the agent's untested hypotheses. No headline claim fails in every form; eight of the nine headline claims are narrower than written.

**In plain language.** An AI agent chose the temperatures at which a lab robot grew 18 battery-material films, and wrote a running commentary on what it learned. The results show that the films grown at about 650–690 °C gave the strongest signal in one X-ray measure and the ones below 650 °C gave almost none. But each temperature was tried once, the X-ray measure is only partly explained, and nothing shows that the agent's reasoning scheme, rather than any sensible search, found the sweet spot or that its explanations are true.

## 2. What the paper establishes

- **The campaign record (C-02, D-06, A-01, E-03).** 18 films at 18 distinct temperatures on a 10 °C grid; 15 judgements "supported" and 3 "refuted"; strictly alternating verify and falsify proposals; and the four-region map as the agent's final text, all consistent with Table S1 and Fig. 3.
- **A large, structured effect in the reported ratio (C-05, partly).** Single films at 650–690 °C have ratios of 54.9–61.6 (mean 58.0, sd 3.0); single films at 700–750 °C have 31.8–40.9 (mean 35.6, sd 3.0); films at 250–630 °C have 0.001–0.081. The difference between window and plateau is about seven times the scatter within each.
- **Predictions were committed before measurement and the first one failed (D-05, D-03).** The agent's 600 °C prediction (8.0) failed (reported 0.001), and the two best improvements (iterations 2 and 10) were falsify proposals.
- **The agent requested and obtained an SEM particle-analysis script (B-04),** and the SEM descriptors separate the 250–320 °C films from the 400–630 °C films (F-02), with values that agree with the quoted text.
- **The method is described clearly and its limits are stated.** Sputtering and instrument parameters are given completely enough to repeat; the Table lists every iteration including refuted ones; the Discussion states the single-visit, single-material, no-BO-comparison and self-test-only limits, which is why several issues below are Major rather than Critical.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form its evidence supports.

### 3.2 Major

#### I-1: The results rest on an undocumented peak ratio, and the one pattern shown does not reproduce its table value (C-01, C-03, C-04)

The ratio is taken from "maxima selected by the skill" in windows (Fig. 2a caption); height or area, window width, background and the treatment of an absent peak are not stated. Four of the seven low values are exactly 0.001 (iterations 1, 8, 16, 18), as is one of the agent's predictions. The pattern shown for the 600 °C film (iteration 1, reported ratio 0.001) has a clear peak at the 003 position of ≈ 2.6 × 10^2 counts (±30 %, read from a 600 dpi crop; Fig. 2a) over a background of 3–10 counts; a ratio of 0.001 would need ≈ 2.6 × 10^5 counts in the 006 window, about three times the tallest peak displayed (≈ 1 × 10^5 near 91°; ≈ 8 × 10^4 near 41.7°). I cannot reconcile the figure with Table S1 from what is stated. This bears on "essentially no ordering" below 650 °C (C-03), on "ordered growth set in abruptly at 650 °C" (C-04: a step from 0.001 to 54.9 between setpoints 20 °C apart in single films, 640 °C untested), and on "highly crystalline" (C-01), for which no pattern, peak width or phase check of any ordered film is shown. Peaks at ≈ 19° and ≈ 38.5° could also come from cubic or spinel-type LiCoO2, Co3O4 or substrate lines; a source on LiCoO2 growth (C-005, abstract) reports such phases at low and intermediate growth temperature. What stands: the reported ratio steps from ≤ 0.081 at 630 °C or below to ≥ 54.9 at 650 °C, and is highest at 650–690 °C. What would resolve it: the full patterns of the 600, 630, 650 and 670 °C films, the ratio recomputed from background-subtracted integrated areas, and the skill's code.

#### I-2: The "optimal window" rests on one film per temperature, with run order confounded with temperature and no temperature calibration (C-05)

The window runs (650–690 °C) were iterations 10–17; five of the six plateau runs (700–740 °C) were iterations 2–9. Only 750 °C (iteration 14) was measured after the window was found and it is 6.4 above the earlier plateau mean (34.5), so a drift of several units between the two stretches (target, chamber, heater) is not excluded, though it would be much smaller than the 22 difference. Within the window the ratio is not monotonic (670 °C: 61.6, 680 °C: 55.0, 690 °C: 58.2), so the optimum is not resolved to better than about ±20 °C, as the Discussion concedes. The grid ends at 750 °C and the ratio rises from 35.5 (740 °C) to 40.9 (750 °C). The substrate-temperature measurement and its offset are not stated, against a 40 °C window and a 20 °C threshold bracket. What stands: the 650–690 °C films gave the highest ratios, clearly above the 700–750 °C films. What would resolve it: repeats at 660, 670, 700 and 750 °C in random order with a calibrated temperature.

#### I-3: No evidence that the verify–falsify scheme caused the outcome (D-02, D-04)

The paper states that the scheme "corrects the preconceptions that the LLM brings into a campaign and drives its understanding toward a faithful picture of the system, which in this case guided the agent to the optimal growth window" and that the two largest advances from falsify proposals were "not incidental". The evidence is one campaign, with no verify-only or falsify-only run, no non-LLM baseline (BO or a coarse scan) under the same 18-run budget, no repeat (the source cited for LLM-agent biases reports "significant run-to-run variability", C-001), and no independent check of the agent's picture (the paper says the judgements "rest on the reasoning of the LLM itself", p. 10). The two surprises came from proposals at untested temperatures in an under-sampled range, which any space-filling search also visits, and the first refutation came from a verify proposal. What stands: three refutations were followed by revisions and the campaign reached the high-ratio region. What would resolve it: repeated campaigns of verify-only, alternating, and a baseline, scored on runs to reach a ratio above 50. The authors' note that a matched comparison with BO was precluded (p. 10) limits what can be concluded, and the claims should be worded to match.

#### I-4: The "understanding" is the agent's untested hypotheses beyond a temperature map (E-01, E-05)

The empirical content of the final understanding is the four-region map (E-03). The mechanistic content (adatom mobility, Li volatility, secondary-phase segregation, "amorphous/nanocrystalline" films at 250–320 °C, defects, strain, stoichiometry on the plateau; Supplementary Note 1) is not measured: there is no phase identification, composition or structural probe, and the paper says the bright features' "composition and origin could not be determined". The agent's account was revised at each datum; at the end the 630 °C particles "likely represent segregated islands", although the 650 °C film (ratio 54.9) has a comparable bright area (4.6 % against 6.4 %). A source on LiCoO2 growth (abstract only, C-005) reports crystalline rock-salt and spinel-type films at low temperature, one alternative to the agent's "amorphous". The claims "how the substrate temperature governs crystallization" and an extension of autonomous experimentation "to testable, human-readable understanding" therefore hold for the "where" and for the readable record; the "why" is untested (the paper calls these "tentative hypotheses", p. 7, so the separate claim of "testable mechanistic hypotheses", E-02, is Minor) and one single-variable campaign does not support a general extension. What would resolve it: structural and compositional characterisation of films at 400, 600, 630, 650 and 740 °C, and a second campaign on another system in which the understanding's statements are tested by experiments the agent did not choose.

#### I-5: The claim that SEM evidence was "essential" is not tested, and the descriptors do not separate ordered from failed films (F-01)

The bright-area fraction is ≈ 0.1 % at 250–320 °C and 4.0–6.4 % at 400–630 °C (Fig. 2c, agreeing with the text), so it separates two groups that both lack a high ratio. It does not separate ordered from failed films: 4.6 % at 650 °C (ratio 54.9) and ≈ 5.3 % at 660 °C (ratio 60.2) lie within the failed films' range, and the 740 °C film (ratio 35.5) has the campaign's largest particle count (≈ 343). The agent itself concluded that "faceted bright features can coexist with very high layered ordering". No run withholds the SEM input, and the imaging settings and threshold are not given. What stands: the descriptors separate the two low-temperature groups. What would resolve it: a replay or matched campaign without SEM input, and composition (EDS) of the features.

#### I-6: Adaptive skill generation is shown once, on one agent-initiated analysis, and is not validated (B-01)

The abstract says that, "starting with no predefined analysis pipeline", the system adaptively generates analysis skills. The XRD skill computes a target that a person fixed (the ratio of the 003 and 006 peaks) and is pinned by name in the configuration; the SEM skill is the one analysis the agent initiated. Skills are tested only by running without error on the measurement at hand (the Discussion says correctness is "verified only within the scope of their self-tests"), no code is given, and the claimed agreement with manual analysis is not shown (B-02). What stands: the mechanism worked once in this campaign. What would resolve it: the skill code, a test of each against independent hand analysis on several films, and more campaigns.

## 4. Minor and cosmetic points

- **D-07 (Contradicted, Minor):** the Table S1 caption says deviations within a category were "up to a factor of eight at 400 °C"; Table S1 itself shows supported judgements with factors of 11 (250 °C), 50 (500 °C), 1000 (620 °C) and 2000 (630 °C). The 15/18 count therefore says little about predictive skill.
- **D-04 (Unsupported, Minor; lowered from Major in Phase 7):** "This is not incidental" is a rhetorical bridge whose factual content (D-03) is Supported; the paper argues it in general terms (p. 9) and its causal reading is carried by D-02 (I-3).
- **E-02 (Partially Supported, Minor; lowered from Major in Phase 7):** the paper calls the explanations "tentative hypotheses" that "did not establish the composition or phase identity" (p. 7) and says they "rest on the reasoning of the LLM itself" (p. 10); the overreaching statement is E-01 (I-4).
- **D-01 (Supported, note):** the falsify rule (supported "when both indicate failure") is not applied to iteration 14 (750 °C, predicted 34.0, measured 40.9, judged supported).
- **A-02 (Minor):** the ratio is a plausible order proxy, but its definition is incomplete and its validation rests on [14] and [38], which could not be read.
- **A-03 (Minor):** "without human intervention" is asserted; substrate loading, target changes and maintenance are not described.
- **B-02, B-03 (Minor):** agreement with manual SEM analysis is asserted without data; unchanged reuse of two skills over 17 runs shows stability, not correctness.
- **C-06 (Minor):** 61.6 at 670 °C is the highest single value, indistinguishable from 60.2 (660 °C) and 58.2 (690 °C).
- **D-08 (Minor):** the written reasoning is logged and readable; that it reflects the decision process is not shown, and 15 of 18 records are not supplied.
- **E-04 (Minor):** the plateau's lower ratios are attributed to defects, texture, strain or stoichiometry, none measured, as the text implies.
- **F-03 (Minor):** "few visible segregated particles" on the plateau holds for most films by area; the 740 °C film has the largest particle count.
- **G-01, G-03 (Cannot Evaluate, Minor):** the BO comparison and the "overtrust" citation rest on sources that could not be read; no BO numbers are given in the paper.
- **Presentation:** the final map of Supplementary Note 1 lists four regions (250–320, 400–630, 650–690, 700–750 °C) differently from the four of Fig. 3 (E-03).
- **Availability:** "available on request" for data and code; no deposit (P-1, P-2).

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

Opened in this run: [33] (arXiv version, full text) supports the statement it is cited for (G-02): "the agent can sometimes be misled by its own prior choices when exploring the optimization space", in a simulation, as the paper itself notes (C-001). [37] (abstract) supports that LiCoO2 cation ordering depends on deposition conditions (C-005). Not readable from this session: [14] (platform, ratio, BO comparison; C-002, record only), [38] (ratio as crystallinity measure; C-003, record found, source not reached), [34] (abstract only, which does not mention overtrust of prior knowledge; C-004). The record check of 35 references with identifiers found 32 matches, two form differences ([19] ReAct, arXiv year 2022 against the cited ICLR 2023; [26] a name form) and one record I could not find with an identifier I supplied ([36]); [4] and [10] carry correction notices on their records and no claim here leans on them.

## 7. Methods

Sound: complete deposition and instrument parameters; pre-committed predictions; a complete Table S1 including refuted predictions; clearly stated limitations. Gaps: an undocumented peak ratio and a floor value, no temperature calibration or repeats, run order confounded with temperature groups, SEM conditions unstated, no baseline or ablation for an agent campaign, the proposer judging its own predictions, and no deposited data or code. See 05_methods.md (nine topics and the close-out of 29 items).

## 8. What would settle the open questions

1. The XRD patterns of the 600, 630, 650, 670, 700 and 750 °C films, with the ratio recomputed from background-subtracted integrated areas, and the skill code. **(Smallest set resolving I-1.)**
2. Repeat films at 660, 670, 700 and 750 °C in random order with a calibrated substrate temperature, and at least one run above 750 °C. **(Resolves I-2.)**
3. Repeated campaigns of verify-only, alternating and a non-LLM baseline under the same 18-run budget, scored on runs to reach ratio above 50. **(Resolves I-3.)**
4. Structural and compositional characterisation (full patterns, rocking curves, EDS) of films at 400, 600, 630, 650 and 740 °C. **(Resolves I-4 and I-5 in part.)**
5. A replay with the SEM input withheld; imaging conditions and threshold sensitivity. **(I-5.)**
6. Skill code, independent validation, and the full per-iteration logs. **(I-6, D-08, B-02.)**
7. The optimum, best ratio and run count of the BO campaign in [14] set beside Table S1. **(G-01.)**

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: adaptive generation of analysis skills from no predefined pipeline | established in part |
| C-01: synthesized highly crystalline films | established in part |
| C-04: ordered growth set in abruptly at 650 °C | established in part |
| C-05: a narrow optimal growth window at 650–690 °C | established in part |
| D-01: the verify–falsify scheme as described | established |
| D-02: the scheme corrects preconceptions and guided the agent to the optimal window | established in part |
| E-01: evolved an understanding of how substrate temperature governs crystallization | established in part |
| E-05: extends autonomous experimentation to testable, human-readable understanding | established in part |
| F-01: multimodal (SEM) evidence was essential | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Temperature grid and the single control variable | 1 | Supported | none | High |
| A-02 | I(003)/I(006) as the measure of crystallinity | 2 | Partially Supported | Minor | Low |
| A-03 | No human intervention | 1 | Partially Supported | Minor | Medium |
| B-01 | Adaptive generation of analysis skills from no predefined pipeline | 2 | Partially Supported | Major | Medium |
| B-02 | Agreement with manual analysis | 1 | Unsupported | Minor | Medium |
| B-03 | Skills are analysis tools, not ad hoc scripts | 1 | Partially Supported | Minor | Medium |
| B-04 | The agent noticed and quantified the bright particles | 1 | Supported | none | High |
| C-01 | Highly crystalline films | 2 | Partially Supported | Major | Medium |
| C-02 | 18 experiments, 15 supported and 3 refuted | 1 | Supported | none | High |
| C-03 | No ordering at 250–630 °C, ratios below 0.1 | 2 | Partially Supported | Major | Medium |
| C-04 | Abrupt onset of ordered growth at 650 °C | 2 | Partially Supported | Major | Medium |
| C-05 | Narrow optimal window at 650–690 °C | 2 | Partially Supported | Major | Medium |
| C-06 | 61.6 at 670 °C is the highest value | 1 | Partially Supported | Minor | High |
| D-01 | The scheme as described | 1 | Supported | none | High |
| D-02 | The scheme corrects the model's preconceptions and led to the optimal window | 2 | Partially Supported | Major | High |
| D-03 | The two largest advances came from falsify proposals | 1 | Supported | none | High |
| D-04 | "This is not incidental." | 2 | Unsupported | Minor | Medium |
| D-05 | The 600 °C preconception was overturned | 1 | Supported | none | Medium |
| D-06 | Alternation of modes | 1 | Supported | none | High |
| D-07 | "up to a factor of eight at 400 °C" | 1 | Contradicted | Minor | High |
| D-08 | Reasoning that humans can trace | 1 | Partially Supported | Minor | Medium |
| E-01 | An understanding of how substrate temperature governs crystallization | 2 | Partially Supported | Major | High |
| E-02 | Testable mechanistic hypotheses stating where and why | 2 | Partially Supported | Minor | High |
| E-03 | The four regions of Fig. 3 | 1 | Supported | none | Medium |
| E-04 | Attribution of the plateau's lower ratios to subtler causes | 1 | Unsupported | Minor | High |
| E-05 | Extending autonomous experimentation to testable, human-readable understanding | 2 | Partially Supported | Major | Medium |
| F-01 | Multimodal evidence was essential | 2 | Partially Supported | Major | Medium |
| F-02 | 4–6 % bright-particle area at 400–630 °C | 1 | Supported | none | High |
| F-03 | Few segregated particles on the plateau | 1 | Partially Supported | Minor | Medium |
| G-01 | The same optimum as the BO campaign | 2 | Cannot Evaluate | Minor | Low |
| G-02 | Anchoring on early exploration choices [33] | 1 | Supported | none | Medium |
| G-03 | Overtrust of prior knowledge [34] | 1 | Cannot Evaluate | Minor | Low |
| G-04 | Most SDLs use Bayesian optimisation | 1 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yanguas-Gil, Performance of AI agents based on reasoning language models on ALD process optimization tasks (arXiv:2601.09980; J. Vac. Sci. Technol. A 44, 2026) | full text (arXiv version) | confirmed |
| C-002 | Nishio et al., A digital laboratory with a modular measurement system and standardized data format, Digital Discovery 4, 1734 (2025) | metadata | unverified |
| C-003 | Nishio et al., Bottom-current-collector-free thin-film batteries using LiNi0.8Co0.2O2 epitaxial thin films, J. Power Sources 416, 56 (2019) | metadata (record found in Phase 7) | unverified |
| C-004 | Cissé et al., Can we automate scientific reasoning in closed-loop experiments using large language models?, Digital Discovery 5, 1132 (2026) | abstract | unverified (abstract does not address the statement) |
| C-005 | Antaya et al., In situ growth of layered, spinel, and rock-salt LiCoO2 by laser ablation deposition, J. Appl. Phys. 76, 2799 (1994) | abstract | confirmed |
| C-006 | Reimers and Dahn, Electrochemical and in situ X-ray diffraction studies of lithium intercalation in LixCoO2, J. Electrochem. Soc. 139, 2091 (1992) | abstract (does not address the ratio) | unverified |
| C-007 | Holder and Schaak, Tutorial on powder X-ray diffraction for characterizing nanoscale materials, ACS Nano 13, 7359 (2019) | metadata | unverified |
| C-008 | Thornton, Influence of apparatus geometry and deposition conditions on the structure and topography of thick sputtered coatings, J. Vac. Sci. Technol. 11, 666 (1974) | abstract | corrected (the review had attributed phase formation to it; the abstract concerns microstructure of metal coatings) |
| C-009 | Schneider, Rasband and Eliceiri, NIH Image to ImageJ: 25 years of image analysis, Nat. Methods 9, 671 (2012) | metadata | unverified |

## Appendix C: Limits of this review

- Not read: [14], [38] and the full text of [34] and [37]; the publisher sites were not reachable from this session. The claims G-01 and G-03 are Cannot Evaluate for that reason, and A-02 has Low confidence.
- The paper's raw XRD and SEM data, the skill code, the prompts and 15 of 18 iteration records are not supplied ("available on request"); the C-03, C-04 and F-01 findings are from the figures and tables printed in the paper. Values read from Fig. 2a and 2c carry the stated reading uncertainties (about ±30 % on counts read from a log axis; ±0.2 % on bright-area fractions).
- Of the ad hoc checklist benchmarks, C-006 and C-008 were read as abstracts and C-007 and C-009 not beyond the record (Phase 7); they are unverified or corrected judgements and no verdict rests on them.
- The review rests on the paper's own data for every Major finding; no Critical or Contradicted-with-outside-source basis is used. The one Contradicted verdict (D-07) rests on Table S1 and its caption.
- The cited literature on LLM-agent campaigns [25]–[32], [35] and the Bayesian-optimisation papers [8, 9, 11–13] was not opened.
