# Phase 2: Claims registry

## Group A: System and trial design

### A-01
- **Text (verbatim):** "HERA draws on a knowledge base curated by lab members that holds measurement protocols, software tools, and literature references."
- **Location:** Abstract
- **Type:** method
- **Tier:** 1, a description of the system
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1; Methods, Corpus
- **Supplementary material:** not needed

### A-02
- **Text (verbatim):** "The corpus, the templates for the brief and device card, and the agent prompts were frozen under a git tag on 19 August 2026, before the first trial session."
- **Location:** Methods, Blinded trial protocol
- **Type:** method
- **Tier:** 1, a dated procedural statement
- **Headline:** no
- **Evidence offered in the paper:** Methods; Tables S1, S2
- **Supplementary material:** partly needed (supplement in the PDF available; external deposit not opened)
- **Checklist items:** P-14

### A-03
- **Text (verbatim):** "the expert’s conclusion was sealed before each session and withheld from both HERA and its operator"
- **Location:** Sec. III; Methods
- **Type:** method
- **Tier:** 2, carries the word blinded
- **Headline:** yes
- **Evidence offered in the paper:** Methods: SHA-256 hashes committed before each session
- **Supplementary material:** partly needed (supplement in the PDF available; external deposit not opened)
- **Checklist items:** P-7

## Group B: Blinded trial

### B-01
- **Text (verbatim):** "HERA’s conclusions matched the expert’s sealed conclusions on both tested devices."
- **Location:** Abstract; Sec. III
- **Type:** observation
- **Tier:** 2, a new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Table S2; Fig. 3a
- **Depends on:** A-03
- **Supplementary material:** partly needed (supplement in the PDF available; external deposit not opened)
- **Checklist items:** P-6, P-8, P-17

### B-02
- **Text (verbatim):** "HERA drew both conclusions autonomously, without steering from the operator."
- **Location:** Sec. III
- **Type:** observation
- **Tier:** 2, a performance claim about an agent
- **Headline:** yes
- **Evidence offered in the paper:** Table S2; Sec. S5
- **Supplementary material:** not needed

### B-03
- **Text (verbatim):** "The fan resolved a single frequency consistent with the higher of the two ABA frequencies under the assumed gate calibration"
- **Location:** Sec. III
- **Type:** observation
- **Tier:** 1, an SdH frequency read from a fan
- **Headline:** no
- **Evidence offered in the paper:** Fig. S2a,b
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-20

### B-04
- **Text (verbatim):** "The extracted mass was close to the value expected for ABA and far from that expected for ABC."
- **Location:** Sec. III; Sec. S3
- **Type:** interpretation
- **Tier:** 2, the second discriminator behind a trial conclusion
- **Headline:** no
- **Evidence offered in the paper:** Sec. S3 temperature series
- **References cited for it:** [47]
- **Depends on:** B-05
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-22

### B-05
- **Text (verbatim):** "The fit gave m∗ = 0.049 ± 0.002 me ."
- **Location:** Sec. S3
- **Type:** quantity
- **Tier:** 2, a derived value with a stated uncertainty
- **Headline:** no
- **Evidence offered in the paper:** Sec. S3
- **References cited for it:** [47]
- **Supplementary material:** fully needed (supplement in the PDF available; external deposit not opened)
- **Checklist items:** P-3, P-4, P-22

### B-06
- **Text (verbatim):** "With the mass and the fan’s frequency both pointing to ABA, HERA concluded ABA."
- **Location:** Sec. III
- **Type:** interpretation
- **Tier:** 2, the evidential basis of a trial conclusion
- **Headline:** no
- **Evidence offered in the paper:** Fig. S2; Sec. S3
- **Depends on:** B-03, B-05
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-20

### B-07
- **Text (verbatim):** "The finer fan resolved the lower ABA frequency but left HERA’s conclusion unchanged in stacking order and confidence level"
- **Location:** Sec. III
- **Type:** observation
- **Tier:** 1, direct reading of an FFT
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c,d
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-16

### B-08
- **Text (verbatim):** "The tetralayer session ran without a single intervention from the operator."
- **Location:** Sec. III
- **Type:** observation
- **Tier:** 1, a logged count
- **Headline:** no
- **Evidence offered in the paper:** Table S2; Sec. S5
- **Supplementary material:** not needed

## Group C: Corpus × model sessions

### C-01
- **Text (verbatim):** "With the full corpus, both models agreed with the expert’s stacking order, one at lower confidence."
- **Location:** Sec. I; Sec. IV
- **Type:** observation
- **Tier:** 2, a result of the ablation study
- **Headline:** yes
- **Evidence offered in the paper:** Table S2
- **Supplementary material:** not needed
- **Checklist items:** P-17

### C-02
- **Text (verbatim):** "With the ablated corpus, one model disagreed with the expert, and the other agreed but relied on claims its measurements do not support."
- **Location:** Sec. I
- **Type:** observation
- **Tier:** 2, a result of the ablation study
- **Headline:** yes
- **Evidence offered in the paper:** Table S2; Sec. S4
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-24

### C-03
- **Text (verbatim):** "Its conclusion relied on the false premise that Bernal tetralayer stays metallic at densities near the charge neutrality point under zero displacement field [26, 27]."
- **Location:** Sec. IV
- **Type:** citation
- **Tier:** 1, a textbook band-structure statement
- **Headline:** no
- **Evidence offered in the paper:** refs. 26, 27
- **References cited for it:** [26], [27]
- **Supplementary material:** not needed
- **Checklist items:** P-21

### C-04
- **Text (verbatim):** "The sessions with the ablated corpus have the lowest inference score of the five sessions, so they misread their data more often than the sessions with the full corpus"
- **Location:** Sec. IV
- **Type:** comparison
- **Tier:** 2, a comparison of expert grades
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b; Table S2
- **Supplementary material:** not needed
- **Checklist items:** P-24

### C-05
- **Text (verbatim):** "With the full corpus, the expert graded every verdict and its evidence correct, except in the Fable 5 repeat"
- **Location:** Sec. IV
- **Type:** observation
- **Tier:** 1, a grade count
- **Headline:** no
- **Evidence offered in the paper:** Table S2
- **Supplementary material:** not needed

### C-06
- **Text (verbatim):** "The decisions, about what to measure and how, were graded high in all five sessions, so both models chose what to measure soundly under both conditions."
- **Location:** Sec. IV
- **Type:** interpretation
- **Tier:** 2, a comparison across conditions
- **Headline:** no
- **Evidence offered in the paper:** Table S2
- **Supplementary material:** not needed
- **Checklist items:** P-13

### C-07
- **Text (verbatim):** "The difference in strictness did not change the separation between the full and ablated corpus, because under the second expert’s grades every session with the corpus still outscored both sessions with the ablated corpus"
- **Location:** Sec. IV
- **Type:** comparison
- **Tier:** 2, the robustness check on the grading
- **Headline:** no
- **Evidence offered in the paper:** Tables S3, S4
- **Depends on:** C-09
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-24

### C-08
- **Text (verbatim):** "The whole-session grades clearly separate the two conditions."
- **Location:** Sec. IV
- **Type:** comparison
- **Tier:** 2, a comparison of expert grades
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b; Table S2
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-24

### C-09
- **Text (verbatim):** "showing that with it every model designed better measurements and reasoned more soundly"
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 3, a causal claim across models
- **Headline:** yes
- **Evidence offered in the paper:** Secs. IV, V
- **Depends on:** C-07, D-01
- **Supplementary material:** partly needed (supplement in the PDF available; external deposit not opened)
- **Checklist items:** P-7, P-8, P-17, P-24

### C-10
- **Text (verbatim):** "The agent also needed the heuristics and rules of evidence of the corpus to draw conclusions that are both accurate and defensible."
- **Location:** Sec. VII
- **Type:** interpretation
- **Tier:** 2, a mechanism claim
- **Headline:** no
- **Evidence offered in the paper:** Sec. IV
- **Depends on:** C-09
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-11
- **Text (verbatim):** "while with the full corpus the rules of evidence kept every session from basing its stacking conclusion on the peaks"
- **Location:** Sec. VII
- **Type:** interpretation
- **Tier:** 2, a mechanism claim
- **Headline:** no
- **Evidence offered in the paper:** Sec. IV; Sec. S3
- **Supplementary material:** partly needed (supplement in the PDF available; external deposit not opened)
- **Checklist items:** P-8

## Group D: Offline replay

### D-01
- **Text (verbatim):** "each of six models designed a better fan with the full corpus than with the ablated corpus"
- **Location:** Sec. V
- **Type:** comparison
- **Tier:** 2, a comparison across six models
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4a,c; Tables S1, S6
- **Depends on:** D-06
- **Supplementary material:** partly needed (supplement in the PDF available; external deposit not opened)
- **Checklist items:** P-10, P-18

### D-02
- **Text (verbatim):** "the designs made with the full corpus required less acquisition time"
- **Location:** Sec. V
- **Type:** comparison
- **Tier:** 2, a comparison of planned durations
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b
- **Supplementary material:** partly needed (supplement in the PDF available; external deposit not opened)
- **Checklist items:** P-18

### D-03
- **Text (verbatim):** "The gain is statistically significant on a permutation test, p = 0.0004 after a Holm correction for the four metrics tested"
- **Location:** Sec. V
- **Type:** quantity
- **Tier:** 2, a significance statement
- **Headline:** no
- **Evidence offered in the paper:** Methods; Table S6
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-19

### D-04
- **Text (verbatim):** "The pooled gain does not depend on the choice of cutoff"
- **Location:** Sec. V
- **Type:** comparison
- **Tier:** 1, a sensitivity statement
- **Headline:** no
- **Evidence offered in the paper:** Table S6
- **Supplementary material:** not needed
- **Checklist items:** P-10

### D-05
- **Text (verbatim):** "so the gap between the corpora offline is a lower bound on the gap in live sessions"
- **Location:** Methods, Replay benchmark
- **Type:** interpretation
- **Tier:** 2, an extrapolation from replay to live
- **Headline:** no
- **Evidence offered in the paper:** Methods
- **Supplementary material:** not needed
- **Checklist items:** P-13

### D-06
- **Text (verbatim):** "P (call) estimates whether a fan would discriminate between multilayer graphene stacking orders."
- **Location:** Fig. 4 caption
- **Type:** method
- **Tier:** 2, the metric behind the replay result
- **Headline:** no
- **Evidence offered in the paper:** Methods, Replay benchmark
- **References cited for it:** [42]
- **Supplementary material:** partly needed (supplement in the PDF available; external deposit not opened)
- **Checklist items:** P-5, P-8, P-10

### D-07
- **Text (verbatim):** "The mean sampling rate was higher for every model, and the mean frequency coverage for every model except GPT-6 Astra."
- **Location:** Sec. V
- **Type:** observation
- **Tier:** 1, direct reading of Fig. 4c
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c
- **Supplementary material:** not needed
- **Checklist items:** P-16

## Group E: Domain transfer

### E-01
- **Text (verbatim):** "This required a few hours of expert time to develop a new experimental protocol, after which HERA did both autonomously."
- **Location:** Abstract
- **Type:** observation
- **Tier:** 2, a transfer claim
- **Headline:** yes
- **Evidence offered in the paper:** Sec. VI; Sec. S7; Tables S1, S5
- **References cited for it:** [30]
- **Depends on:** E-05
- **Supplementary material:** partly needed (supplement in the PDF available; external deposit not opened)
- **Checklist items:** P-7, P-13

### E-02
- **Text (verbatim):** "The critical current, field, and temperature extracted by each of these sessions are within about a factor of two of those from a reference session"
- **Location:** Sec. VI
- **Type:** comparison
- **Tier:** 2, a reproducibility statement
- **Headline:** no
- **Evidence offered in the paper:** Table S5
- **Depends on:** E-05
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-14

### E-03
- **Text (verbatim):** "One operator message, pointing out that the accessible gate range had not been exhausted, was enough for HERA to sweep at higher |D| and identify the superconductor"
- **Location:** Sec. VI
- **Type:** observation
- **Tier:** 1, a logged event
- **Headline:** no
- **Evidence offered in the paper:** Fig. S6; Table S5
- **Supplementary material:** partly needed (supplement in the PDF available; external deposit not opened)

### E-04
- **Text (verbatim):** "The harness, the agents, and the existing corpus carried over unchanged."
- **Location:** Sec. VI
- **Type:** method
- **Tier:** 1, a procedural statement
- **Headline:** no
- **Evidence offered in the paper:** Table S1
- **Supplementary material:** fully needed (supplement in the PDF available; external deposit not opened)
- **Checklist items:** P-2

### E-05
- **Text (verbatim):** "With these two corrections, HERA found and characterized the superconductor autonomously, including the temperature dependence of the critical current"
- **Location:** Sec. VI
- **Type:** observation
- **Tier:** 2, superconductivity in a known system
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5; Figs. S4 to S6; Table S5
- **References cited for it:** [30]
- **Supplementary material:** not needed
- **Checklist items:** P-23

### E-06
- **Text (verbatim):** "Every session used Claude Opus 4.8."
- **Location:** Sec. VI
- **Type:** method
- **Tier:** 1, a provenance statement
- **Headline:** no
- **Evidence offered in the paper:** Table S1
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Group F: Overall conclusions

### F-01
- **Text (verbatim):** "These results show that, with a knowledge base designed for the task, language model agents are capable of sound experimental science."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 3, a general claim about a class of agents
- **Headline:** yes
- **Evidence offered in the paper:** Secs. III to VI
- **Depends on:** B-01, C-09, E-01
- **Supplementary material:** partly needed (supplement in the PDF available; external deposit not opened)
- **Checklist items:** P-6, P-11, P-17

### F-02
- **Text (verbatim):** "an LLM agent can carry out a transport measurement campaign on quantum devices assembled from atomically thin materials from a brief to a defensible conclusion"
- **Location:** Sec. VII
- **Type:** significance
- **Tier:** 2, an existence statement
- **Headline:** no
- **Evidence offered in the paper:** Secs. III, VI
- **Depends on:** B-01, B-02
- **Supplementary material:** not needed
- **Checklist items:** P-12

### F-03
- **Text (verbatim):** "The archives of all sessions in this work are publicly available"
- **Location:** Sec. II
- **Type:** method
- **Tier:** 1, an availability statement
- **Headline:** no
- **Evidence offered in the paper:** Data availability
- **Supplementary material:** fully needed (supplement in the PDF available; external deposit not opened)
- **Checklist items:** P-1

## Coverage

| Sentence | Claim ids |
|---|---|
| Abstract 1-2: "Large language model agents have begun…" | background, no claim of this paper (F-01 covers the closing assertion) |
| Abstract 3-4: "Here we introduce HERA…" | A-01 |
| Abstract 5: "We assessed HERA with a blinded trial…" | A-02, A-03 |
| Abstract 6: "HERA’s conclusions matched…" | B-01 |
| Abstract 7: "The ablation and the replay studies…" | C-09, D-01 |
| Abstract 8-9: "To test how readily HERA extends…" | E-01, E-05 |
| Abstract 10: "These results show…" | F-01 |
| VII: "We have demonstrated that an LLM agent…" | F-02 |
| VII: "Given only the software tools…" | C-02, C-04 |
| VII: "The agent also needed…" | C-10 |
| VII: "Even with the full corpus, sessions… varied" | C-05 |
| VII: "We therefore assessed the agent as one calibrates an instrument" | framing, no testable claim |
| VII: "Every tetralayer session at first misread…" | C-11, C-03 |
| VII: "a mistake in the corpus affects every session… replay lets a change be tested" | design rationale, D-06 |
| VII: "HERA is designed to be a hierarchy…" | future work, not judged |

## Reading list

Refs. 26, 27, 30, 42.
