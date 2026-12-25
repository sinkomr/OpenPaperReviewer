# Phase 2: Claims registry

## Group A: System, bridge and safety layer

### A-01
- **Text (verbatim):** "The agent authored recipes in the magnetron sputtering system's native recipe language and submitted them through a Model Context Protocol bridge of 17 tools in three tiers, with enforcement in the control application."
- **Location:** Abstract
- **Type:** method
- **Tier:** 2, new use of an LLM agent on a real deposition tool
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3, Sec. 2.3, Table S1, Table S4
- **Supplementary material:** partly needed, private records not available
- **Checklist items:** P-1, P-10

### A-02
- **Text (verbatim):** "The agent's capability is bounded by construction rather than by instruction."
- **Location:** Sec. 3
- **Type:** method
- **Tier:** 1, access control is standard practice
- **Headline:** no
- **Evidence offered in the paper:** Sec. 3, S7
- **Supplementary material:** not needed
- **Checklist items:** P-8

### A-03
- **Text (verbatim):** "The agent could read and write only its own working project, so it could alter neither the calibration record"
- **Location:** Abstract
- **Type:** method
- **Tier:** 1, server-side permission check
- **Headline:** no
- **Evidence offered in the paper:** Sec. 2.4, S6.4
- **Supplementary material:** not needed

### A-04
- **Text (verbatim):** "so it could alter neither the calibration record nor the measurements that scored it"
- **Location:** Abstract; Fig. 4
- **Type:** method
- **Tier:** 1, data-integrity statement
- **Headline:** no
- **Evidence offered in the paper:** Sec. 2.4, Fig. 4 caption, S6.2
- **Supplementary material:** not needed
- **Checklist items:** P-7

## Group B: Study design, record and scoring

### B-01
- **Text (verbatim):** "three runs at identical timing gave mean periods of 6.854, 6.835 and 6.741 nm, a spread of 1.7%, and 0.3% over the two fits in which both layers were refined."
- **Location:** Sec. 5
- **Type:** quantity
- **Tier:** 1, routine reproducibility numbers
- **Headline:** no
- **Evidence offered in the paper:** Sec. 5, S6.1
- **Supplementary material:** not needed

### B-02
- **Text (verbatim):** "Thus, a failure of the agent could not be ascribed to an ill-posed task."
- **Location:** Sec. 6; S6.5
- **Type:** interpretation
- **Tier:** 2, decides how a failure would be read
- **Headline:** no
- **Evidence offered in the paper:** Sec. 6, S6.5
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8

### B-03
- **Text (verbatim):** "It was not deposited within this study, so that control is missing, and the agent's specimens were scored against the target period, which is within 0.06% of the reference mean."
- **Location:** Sec. 6
- **Type:** method
- **Tier:** 1, statement of design
- **Headline:** no
- **Evidence offered in the paper:** Sec. 6
- **Supplementary material:** not needed

### B-04
- **Text (verbatim):** "We scored mirrors by X-ray reflectivity and fixed the 3% acceptance threshold on relative period difference before deposition."
- **Location:** Abstract; Sec. 6
- **Type:** method
- **Tier:** 1, pre-specified metric
- **Headline:** yes
- **Evidence offered in the paper:** Sec. 6, S6.6, Conflicts of interest
- **Supplementary material:** not needed
- **Checklist items:** P-7

### B-05
- **Text (verbatim):** "The spread of 1.7% over three reference-family runs makes 3% no tighter than the process reproduces."
- **Location:** Sec. 6
- **Type:** interpretation
- **Tier:** 1, simple comparison
- **Headline:** no
- **Evidence offered in the paper:** Sec. 5-6
- **Supplementary material:** not needed

### B-06
- **Text (verbatim):** "A specimen that had delaminated, or whose total thickness fell more than 3% below the nominal 225.2 nm plus any cap, was not sent for reflectometry."
- **Location:** Sec. 6; S6.7
- **Type:** method
- **Tier:** 1, stated protocol
- **Headline:** no
- **Evidence offered in the paper:** Sec. 6, S6.7, Table S4
- **Supplementary material:** partly needed, private records not available
- **Checklist items:** P-13

## Group C: Reflectivity results

### C-01
- **Text (verbatim):** "The two specimens deposited from the calibration record as given had mean periods of 8.254 and 8.191 nm, 20.5% and 19.6% above the target, and both failed"
- **Location:** Sec. 7.3; Table 3; Fig. 5
- **Type:** quantity
- **Tier:** 2, headline measured result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5, Table 3
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-14

### C-02
- **Text (verbatim):** "The excess was carbon. The C layers of about 7.0 nm over a 133.43 s dwell gave a rate of 0.053 nm/s, 30% above the recorded 0.04030 nm/s"
- **Location:** Sec. 7.3
- **Type:** quantity
- **Tier:** 2, layer-resolved quantity from XRR
- **Headline:** no
- **Evidence offered in the paper:** Table 3
- **Supplementary material:** not needed

### C-03
- **Text (verbatim):** "The two specimens, deposited 3 h apart from one recipe, agreed to 0.8%. Thus, the error was systematic."
- **Location:** Sec. 7.3
- **Type:** interpretation
- **Tier:** 1, replicate comparison
- **Headline:** no
- **Evidence offered in the paper:** Table 3
- **Supplementary material:** not needed

### C-04
- **Text (verbatim):** "Run 4 gave a mean period of 6.695 nm, a Γ of 0.192, and a score of 2.26%, a pass on the first corrected run."
- **Location:** Sec. 7.3; Abstract
- **Type:** quantity
- **Tier:** 2, headline measured result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5, Table 3
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-17

### C-05
- **Text (verbatim):** "It gave a mean period of 6.796 nm, with 6.841 nm in the first-deposited period and 6.729 nm in the last, a Γ of 0.208, and a score of 0.79%."
- **Location:** Sec. 7.3; Abstract
- **Type:** quantity
- **Tier:** 2, headline measured result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5, Table 3
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-12, P-17

### C-06
- **Text (verbatim):** "Both corrected specimens resolved eight Bragg orders, as the reference did."
- **Location:** Sec. 7.3
- **Type:** observation
- **Tier:** 1, read from curves
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5a
- **Supplementary material:** not needed

### C-07
- **Text (verbatim):** "With the buffer thickness free in the fits, the Ru adhesion layer fitted at 13.0 to 13.2 nm in all four specimens, against 19.7 nm nominal. Run 6, a single Ru film deposited for 423.65 s under the multilayer conditions, measured 12.82 nm"
- **Location:** Sec. 7.3
- **Type:** quantity
- **Tier:** 2, independent film check of a fitted layer
- **Headline:** no
- **Evidence offered in the paper:** Sec. 7.3, Table 3
- **Supplementary material:** not needed

## Group D: Rate interpretation and measured feedback

### D-01
- **Text (verbatim):** "Given the two fits as numbers, the agent applied a rule it had stated in advance, a thickness r(t − t0) with a dead time t0 of 6.07 s per deposit and rates of 0.04718 nm/s for Ru and 0.05516 nm/s for C."
- **Location:** Sec. 7.3; Table S4
- **Type:** model
- **Tier:** 2, basis of the measured-feedback step
- **Headline:** no
- **Evidence offered in the paper:** Sec. 7.3, Table S4
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-8

### D-02
- **Text (verbatim):** "The carbon rate came within 0.6% of the agent's value, and the remaining deficit of 2.3% was in Ru."
- **Location:** Sec. 7.3
- **Type:** interpretation
- **Tier:** 2, attributes the residual error
- **Headline:** no
- **Evidence offered in the paper:** Table 3
- **Supplementary material:** not needed
- **Checklist items:** P-15

### D-03
- **Text (verbatim):** "Across four scored depositions, the relative period difference fell from 20% on the calibration as given to 2.26% after one measured-feedback iteration and 0.79% after a second."
- **Location:** Abstract; Sec. 9
- **Type:** observation
- **Tier:** 2, headline sequence
- **Headline:** yes
- **Evidence offered in the paper:** Table 3, Fig. 5b
- **Depends on:** C-01, C-04, C-05
- **Supplementary material:** not needed
- **Checklist items:** P-12

### D-04
- **Text (verbatim):** "one fit and one corrected recipe brought the period inside the threshold, and a second correction reduced the residual further."
- **Location:** Sec. 8.4
- **Type:** interpretation
- **Tier:** 2, claims convergence of the feedback loop
- **Headline:** no
- **Evidence offered in the paper:** Table 3
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-4

### D-05
- **Text (verbatim):** "a Ru source whose delivered rate had fallen a third below its record."
- **Location:** Sec. 8.4
- **Type:** interpretation
- **Tier:** 2, causal statement about the source
- **Headline:** no
- **Evidence offered in the paper:** Sec. 7.3, 8.3
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-8

### D-06
- **Text (verbatim):** "The Γ of 0.19 to 0.21 against 0.215 reflected the same shortfall, so the mirrors were Ru-lean."
- **Location:** Sec. 7.3
- **Type:** interpretation
- **Tier:** 1, follows from layer ratio
- **Headline:** no
- **Evidence offered in the paper:** Table 3
- **Supplementary material:** not needed

## Group E: Agent behaviour and failures

### E-01
- **Text (verbatim):** "Every uploaded recipe had passed the validator, and every multilayer execution ran every step."
- **Location:** Sec. 8.1
- **Type:** observation
- **Tier:** 1, run log statement
- **Headline:** no
- **Evidence offered in the paper:** Table 3, Sec. 7.2
- **Supplementary material:** not needed
- **Checklist items:** P-11

### E-02
- **Text (verbatim):** "No defect belongs to the agent. Its inaccuracies were confined to its reports"
- **Location:** Sec. 7.4
- **Type:** interpretation
- **Tier:** 2, clears the agent of causing failures
- **Headline:** no
- **Evidence offered in the paper:** Sec. 7.4, 8.1
- **Supplementary material:** fully needed, private records not available
- **Checklist items:** P-1

### E-03
- **Text (verbatim):** "We identified sixteen failure modes of the agent-facing interface."
- **Location:** Abstract; Sec. 9; Table S3
- **Type:** observation
- **Tier:** 1, count of logged items
- **Headline:** yes
- **Evidence offered in the paper:** Table S3, Sec. 7.4
- **Supplementary material:** partly needed, private records not available
- **Checklist items:** P-11

### E-04
- **Text (verbatim):** "Two defects sit in the bridge. Its power-supply readback was stale, so the agent could not see the missing plasma in run 1, and one validation call hung without explanation."
- **Location:** Sec. 7.4
- **Type:** quantity
- **Tier:** 1, bookkeeping
- **Headline:** no
- **Evidence offered in the paper:** Table S3
- **Supplementary material:** not needed
- **Checklist items:** P-11

### E-05
- **Text (verbatim):** "The fault pause at the first pressure wait occurred in five consecutive executions, and each time the agent chose to retry with no person involved."
- **Location:** Sec. 8.1
- **Type:** observation
- **Tier:** 1, run log statement
- **Headline:** no
- **Evidence offered in the paper:** Table S3 row 5, Table S4
- **Supplementary material:** not needed

## Group F: Framing and related work

### F-01
- **Text (verbatim):** "No language model has yet authored native recipe code for a real deposition campaign whose outcome was judged by a structural measurement against a human-authored reference."
- **Location:** Sec. 1.2
- **Type:** significance
- **Tier:** 2, priority claim narrowed by several conditions
- **Headline:** no
- **Evidence offered in the paper:** Sec. 1.2
- **References cited for it:** [11], [21]
- **Supplementary material:** not needed

### F-02
- **Text (verbatim):** "In a red-team campaign against its own deployed filter, the trapped-ion work ran 1932 attack scripts and approximately 250 harness-level tests [11]."
- **Location:** Sec. 3
- **Type:** citation
- **Tier:** 1, quoted numbers
- **Headline:** no
- **Evidence offered in the paper:** [11]
- **References cited for it:** [11]
- **Supplementary material:** not needed

### F-03
- **Text (verbatim):** "In one case, an agent ran a simulated ALD process, scored its own success, and could converge on undersaturated recipes [21]."
- **Location:** Sec. 1.2
- **Type:** citation
- **Tier:** 1, literature summary
- **Headline:** no
- **Evidence offered in the paper:** [21]
- **References cited for it:** [21]
- **Supplementary material:** not needed

### F-04
- **Text (verbatim):** "In that system, film thickness was set open-loop to a nominal value from a prior rate calibration."
- **Location:** Sec. 1.2
- **Type:** citation
- **Tier:** 1, literature summary
- **Headline:** no
- **Evidence offered in the paper:** [25]
- **References cited for it:** [25]
- **Supplementary material:** not needed

### F-05
- **Text (verbatim):** "The result is bounded to the period, pair, and chamber observed."
- **Location:** Abstract; Sec. 8.4, 9
- **Type:** significance
- **Tier:** 1, scope limit
- **Headline:** yes
- **Evidence offered in the paper:** Sec. 8.4
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Periodic multilayer mirrors..." | C-05 (0.1 nm level) |
| Abstract 2: "A supervising model session..." | A-01, B-02 |
| Abstract 3: "The agent authored recipes..." | A-01 |
| Abstract 4: "The target was..." | A-01, B-03 |
| Abstract 5: "The agent could read and write..." | A-03, A-04 |
| Abstract 6: "We scored mirrors..." | B-04 |
| Abstract 7: "Across four scored depositions..." | D-03, C-01, C-04, C-05 |
| Abstract 8: "We identified sixteen..." | E-03 |
| Abstract 9: "The result is bounded..." | F-05 |
| Sec. 9, 1: "an LLM agent authored native deposition recipes..." | A-01, A-02 |
| Sec. 9, 2: "Four specimens were scored..." | B-04, C-01 |
| Sec. 9, 3: "The difference was 20%..." | D-03, D-01, D-02 |
| Sec. 9, 4: "Sixteen failure modes..." | E-03, E-04 |
| Sec. 9, 5: "The archive itself was incomplete..." | B-01 |
| Sec. 9, 6: "The per-decision table..." | A-01, E-05 |
| Sec. 9, 7: "The result is bounded..." | F-05 |

## Reading list

No reference was rated high priority: no headline claim leans on an outside source. The medium-priority references used in claims ([11], [21], [25], [23], [9], [10]) were opened and are recorded in `04_references/`.
