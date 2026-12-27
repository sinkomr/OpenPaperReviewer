# Phase 2: Claims registry

33 claims in 7 groups. Quotation marks in the "Text" lines enclose verbatim text; "..." marks an omission.

## Group A: Set-up and the measure of crystallinity

### A-01
- **Text (verbatim):** "The substrate temperature during deposition was the only controllable variable and was chosen by the agent from 200 to 750 ◦ C in steps of 10 ◦ C."
- **Location:** Methods, p. 12
- **Type:** method
- **Tier:** 1, a description of the experimental design
- **Headline:** no
- **Evidence offered in the paper:** Methods p. 12; Table S1 (all 18 temperatures lie on the grid)
- **References cited for it:** [14]
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-26

### A-02
- **Text (verbatim):** "The agent was asked to use the intensity ratio of the 003 and 006 reflections in the XRD pattern ... as a measure of the crystallinity of LiCoO2 [14, 38]"
- **Location:** Results, p. 5
- **Type:** method
- **Tier:** 2, a choice of metric that every result in the paper rests on
- **Headline:** no
- **Evidence offered in the paper:** citation to the authors' earlier platform and film papers; Fig. 2a (pattern with windows); no validation shown here
- **References cited for it:** [14], [38]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-9, P-24, P-25

### A-03
- **Text (verbatim):** "SynAgent synthesized and characterized 18 LiCoO2 (001) films without human intervention"
- **Location:** Discussion, p. 9
- **Type:** method
- **Tier:** 1, a statement about how the campaign was run
- **Headline:** no
- **Evidence offered in the paper:** Methods p. 12–13 (dLab platform); no log of manual steps
- **References cited for it:** [14]
- **Supplementary material:** not needed
- **Checklist items:** P-1

## Group B: Adaptive skill generation

### B-01
- **Text (verbatim):** "Starting with no predefined analysis pipeline, SynAgent adaptively generates analysis skills for newly acquired data"
- **Location:** Abstract; Results p. 3, 5–6; Methods pp. 11–12
- **Type:** method
- **Tier:** 2, a new capability of an agent system within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2a (two skills generated at iteration 1); Methods description (skills pinned by name for the target; creation requested by the agent for SEM)
- **References cited for it:** none specific
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-9, P-28

### B-02
- **Text (verbatim):** "the values they returned agreed with manual analysis of the same data"
- **Location:** Results, p. 5
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-11, P-27

### B-03
- **Text (verbatim):** "indicating that what the agent produced were not ad hoc scripts but analysis tools"
- **Location:** Discussion, p. 10
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** the two skills were reused without change for 17 further experiments of the same kind (pp. 7, 10)
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-11

### B-04
- **Text (verbatim):** "The agent saw them in the SEM image, judged them informative, and obtained the means to quantify them."
- **Location:** Discussion, p. 10
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Results p. 5; Supplementary Note 2, iteration 1 reflection (p. 22)
- **Supplementary material:** partly needed, available
- **Checklist items:** P-9

## Group C: XRD results of the campaign

### C-01
- **Text (verbatim):** "SynAgent synthesized highly crystalline films"
- **Location:** Abstract; Results pp. 5–7
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** I(003)/I(006) up to 61.6 (Table S1, Fig. 2b); no pattern shown for any ordered film, no rocking curve, no phase identification
- **References cited for it:** [14], [38]
- **Depends on:** A-02
- **Supplementary material:** partly needed, not available (patterns of ordered films)
- **Checklist items:** P-10, P-13, P-24, P-25

### C-02
- **Text (verbatim):** "Over the campaign, the agent proposed and executed 18 experiments, of which 15 predictions were judged as supported and 3 as refuted"
- **Location:** Results, p. 5; Table S1
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Table S1
- **Supplementary material:** not needed, available
- **Checklist items:** P-16, P-17

### C-03
- **Text (verbatim):** "The films grown at 250–630 ◦ C showed essentially no ordering, with ratios below 0.1"
- **Location:** Results, p. 5; Table S1
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Table S1 (seven films, ratios 0.001–0.081); Fig. 2a (600 °C pattern)
- **Depends on:** A-02
- **Supplementary material:** partly needed, not available (patterns for films other than 600 °C)
- **Checklist items:** P-9, P-10, P-15, P-18, P-24, P-25

### C-04
- **Text (verbatim):** "ordered growth set in abruptly at 650 ◦ C"
- **Location:** Abstract ("abrupt threshold"); Results p. 5, 8–9
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Table S1, Fig. 2b, Fig. 3: ratio 0.001 at 630 °C, 54.9 at 650 °C
- **Depends on:** A-02, C-03
- **Supplementary material:** partly needed, not available (patterns of the 630 and 650 °C films)
- **Checklist items:** P-3, P-5, P-10, P-20, P-26

### C-05
- **Text (verbatim):** "a narrow optimal growth window at 650–690 ◦ C"
- **Location:** Abstract; Results p. 5–7; Discussion p. 9–10
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Table S1, Fig. 2b: single films at 650, 660, 670, 680, 690 °C (54.9–61.6) against 700–750 °C (31.8–40.9)
- **Depends on:** A-01, A-02, C-04
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5, P-20, P-21, P-23, P-26

### C-06
- **Text (verbatim):** "The highest crystallinity of the campaign ... was obtained at 670 ◦ C."
- **Location:** Results, p. 7
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Table S1 (61.6 at 670 °C); Discussion p. 10 states the differences may lie within run-to-run variation
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-21, P-23

## Group D: The verify–falsify scheme

### D-01
- **Text (verbatim):** "The evolution is guided by a verify–falsify scheme, in which the agent deliberately challenges its own hypotheses by testing conditions predicted to fail as well as those predicted to succeed."
- **Location:** Abstract; Results p. 4; Methods p. 12
- **Type:** method
- **Tier:** 1, a description of the scheme as implemented
- **Headline:** yes
- **Evidence offered in the paper:** Methods p. 12; Table S1 (modes and predictions); Supplementary Note 2
- **Supplementary material:** partly needed, available
- **Checklist items:** P-7

### D-02
- **Text (verbatim):** "The verify–falsify scheme thus corrects the preconceptions that the LLM brings into a campaign and drives its understanding toward a faithful picture of the system, which in this case guided the agent to the optimal growth window."
- **Location:** Results, p. 9
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** one campaign (Fig. 3, Table S1, Notes 1–2); no comparison
- **References cited for it:** [33], [34] (background)
- **Depends on:** C-05, D-03, D-05
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7, P-8, P-12, P-28, P-29

### D-03
- **Text (verbatim):** "The two largest advances that followed, the discovery of ordered growth at 700 ◦ C and of the superior window at 650 ◦ C, were both made by falsify proposals."
- **Location:** Results, p. 9
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Table S1 (iterations 2 and 10 are falsify proposals)
- **Supplementary material:** not needed
- **Checklist items:** P-16

### D-04
- **Text (verbatim):** "This is not incidental."
- **Location:** Results, p. 9
- **Type:** interpretation
- **Tier:** 2, a causal statement about the scheme
- **Headline:** no
- **Evidence offered in the paper:** the argument that follows it ("It is when a predicted failure does not occur that the agent learns something it could not have anticipated"); no comparison
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-28, P-29

### D-05
- **Text (verbatim):** "The preconception inherited from prior knowledge, that 600 ◦ C would be near optimal, was overturned at the first iteration"
- **Location:** Results, p. 9
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Table S1 iteration 1 (predicted 8.0, measured 0.001); Supplementary Note 2
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-18

### D-06
- **Text (verbatim):** "the agent alternated between verify and falsify proposals at successive iterations, beginning with a verify proposal"
- **Location:** Results, p. 5
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Table S1
- **Supplementary material:** not needed
- **Checklist items:** P-16

### D-07
- **Text (verbatim):** "deviations within the same category, up to a factor of eight at 400 ◦ C, were judged as supported"
- **Location:** Table S1 caption, p. 18
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Table S1 itself
- **Supplementary material:** not needed
- **Checklist items:** P-17

### D-08
- **Text (verbatim):** "Every decision is accompanied by explicit reasoning that human researchers can trace, interpret, and learn from."
- **Location:** Introduction, p. 3
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Methods p. 11 (all prompts and responses logged); Supplementary Note 2 (three of 18 iterations reproduced)
- **Supplementary material:** partly needed, partly available
- **Checklist items:** P-1, P-22

## Group E: The evolved understanding

### E-01
- **Text (verbatim):** "evolved an understanding of how the substrate temperature governs crystallization"
- **Location:** Abstract; Results pp. 7–9; Discussion p. 9–10
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3, Supplementary Note 1 (agent's text); no measurement beyond I(003)/I(006) and SEM descriptors
- **Depends on:** C-04, C-05, E-03, A-02
- **Supplementary material:** not needed, available
- **Checklist items:** P-8, P-13, P-14

### E-02
- **Text (verbatim):** "a set of testable mechanistic hypotheses that state where ordered growth occurs and why, each linked to the experiments that support or constrain it"
- **Location:** Discussion, p. 9
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Supplementary Notes 1–2; the agent's reasoning text
- **Depends on:** E-01, F-01
- **Supplementary material:** not needed, available
- **Checklist items:** P-8, P-13, P-14

### E-03
- **Text (verbatim):** "delineated the four regions shown in Fig. 3: a no-ordering region below 630 ◦ C, a transition interval between 630 and 650 ◦ C, an ordered-growth window at 650–690 ◦ C with the optimum near 670 ◦ C, and a robust but suboptimal ordered region at 700–750 ◦ C"
- **Location:** Results, p. 9; Fig. 3; Supplementary Note 1 (p. 21)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3, Table S1, Supplementary Note 1
- **Depends on:** C-03, C-05
- **Supplementary material:** not needed, available
- **Checklist items:** P-16, P-18

### E-04
- **Text (verbatim):** "which the agent used to attribute the lower ratios of this region to subtler causes such as defects, texture, strain, or mild stoichiometry shifts"
- **Location:** Results, p. 7
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** the agent's text (Supplementary Note 1, final understanding); no measurement of defects, texture, strain or stoichiometry
- **Supplementary material:** not needed
- **Checklist items:** P-8

### E-05
- **Text (verbatim):** "These results extend autonomous experimentation beyond optimized samples to testable, human-readable understanding."
- **Location:** Abstract; Discussion p. 10
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** the campaign as a whole
- **Depends on:** E-01, E-02, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-14

## Group F: SEM and multimodal evidence

### F-01
- **Text (verbatim):** "The multimodal evidence proved essential to this account, as the SEM-derived descriptors separated the featureless low-temperature films from the particle-covered ones, a distinction invisible to the scalar objective, and thereby shaped the mechanistic hypotheses that the agent subsequently refined and tested."
- **Location:** Discussion, p. 10; Abstract ("multimodal reasoning"); Fig. 2c
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2c, Supplementary Note 1–2
- **Depends on:** F-02, B-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-13, P-27

### F-02
- **Text (verbatim):** "the films grown at 400–630 ◦ C contained bright particles covering 4–6% of the surface"
- **Location:** Results, p. 7; Fig. 2c
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c (left panel), Supplementary Note 1
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-27

### F-03
- **Text (verbatim):** "the SEM images showed continuous films with roughened or faceted textures but few visible segregated particles"
- **Location:** Results, p. 7
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b insets (730 °C), Fig. 2c
- **Supplementary material:** not needed
- **Checklist items:** P-18

## Group G: Comparison with Bayesian optimisation and background statements

### G-01
- **Text (verbatim):** "The LiCoO2 task, the temperature grid, and the objective were the same as those of the BO-driven campaign reported previously on this platform [14], and SynAgent likewise arrived at the optimal condition."
- **Location:** Discussion, p. 9; Methods p. 12
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** citation to [14]; no numbers from [14] given in the paper
- **References cited for it:** [14]
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-29

### G-02
- **Text (verbatim):** "LLM reasoning is prone to biases, such as anchoring on early exploration choices [33]"
- **Location:** Introduction, p. 2
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citation only
- **References cited for it:** [33]
- **Supplementary material:** not needed

### G-03
- **Text (verbatim):** "overtrust of prior knowledge and plausible-sounding hypotheses [34]"
- **Location:** Introduction, p. 2
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citation only
- **References cited for it:** [34]
- **Supplementary material:** not needed

### G-04
- **Text (verbatim):** "In most SDLs, experiment planning is driven by black-box optimization, typically Bayesian optimization (BO)"
- **Location:** Introduction, p. 2
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citations [8, 9, 11–13]
- **References cited for it:** [8], [9], [11], [12], [13]
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Self-driving laboratories can explore synthesis conditions autonomously..." | G-04 |
| Abstract 2: "Here we present SynAgent, a framework in which large language model agents operate..." | A-03, E-01, D-01 |
| Abstract 3: "Starting with no predefined analysis pipeline..." | B-01, F-01 |
| Abstract 4: "The evolution is guided by a verify–falsify scheme..." | D-01, D-02 |
| Abstract 5: "In a single campaign of 18 autonomous experiments..." | A-03, C-01, C-04, C-05, E-01 |
| Abstract 6: "These results extend autonomous experimentation..." | E-05 |
| Discussion p. 9 "The product of the campaign is therefore twofold..." | E-02, G-01 |
| Discussion p. 10 "This account, however, was possible only because the agent could decide..." | B-04, B-03, F-01 |
| Discussion p. 10 "The campaign also illustrates why deliberate falsification matters..." | D-02, D-03, D-04 |
| Discussion p. 10 "In conclusion, these results position LLM agents not merely as optimizers..." | E-05 |
| Results p. 9 "These results illustrate how the verify–falsify scheme drove the campaign." | D-02, D-03, D-04, D-05 |

## Reading list for Phase 4

[14] (basis of the metric and platform; source of the BO comparison, G-01, A-02), [38] (basis of the use of the ratio as crystallinity measure, A-02), [33] (sole support of G-02, motivation of D-02), [34] (sole support of G-03, motivation of D-02), [37] (testbed rationale, medium).
