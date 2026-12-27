# Phase 2: Claims registry

Tier reasons are given with each entry. Claims from the SI are marked "SI p.".

## Group A: Architecture and safeguards

### A-01
- **Text (verbatim):** "A separate deterministic control layer validates instrument actions."
- **Location:** Abstract; p. 2; SI Sec. 1.2, 4.1
- **Type:** method
- **Tier:** 1: a description of software behaviour, ordinary evidence is enough
- **Headline:** yes
- **Evidence offered in the paper:** SI Sec. 1.2 and 4.1 (validator, queue, worker), SI Tables 3 and 4, Fig. 2a (coordinator checks settings), SI Fig. 3
- **References cited for it:** 23, 24
- **Supplementary material:** partly needed; supplied as text, the code and run records are not supplied
- **Checklist items:** P-2, P-25

### A-02
- **Text (verbatim):** "Importantly, it also enforces deterministic safety constraints learned from instrument manuals, including hard limits on allowed set points, sweep ranges and instrument actions, so that the agent cannot directly issue commands outside a predefined safe operating envelope."
- **Location:** p. 2
- **Type:** method
- **Tier:** 2: a safety claim needs a specified mechanism and ideally tests, new within the self-driving-laboratory framework
- **Headline:** yes
- **Evidence offered in the paper:** SI Sec. 4.1, Table 3 (action envelopes), Table 4 (fault classes); no test of rejected or out-of-envelope proposals
- **References cited for it:** 23, 24
- **Depends on:** A-01
- **Supplementary material:** partly needed; SI supplied, run records not
- **Checklist items:** P-25, P-8

### A-03
- **Text (verbatim):** "Throughout the whole process, human confirmation remains required for high-risk actions and physical interventions, including changes to wiring and sample connections."
- **Location:** p. 2
- **Type:** method
- **Tier:** 1: a procedural statement
- **Headline:** no
- **Evidence offered in the paper:** SI Sec. 3.2, 4.2, Fig. S5 (human connects resistor, restores sample)
- **Supplementary material:** not needed
- **Checklist items:** P-7

### A-04
- **Text (verbatim):** "Measurement decisions, actions and results are recorded to ensure traceability."
- **Location:** p. 2
- **Type:** method
- **Tier:** 1: a procedural statement
- **Headline:** no
- **Evidence offered in the paper:** SI Sec. 1.2 (five classes of durable record), Sec. 2.3 and Table 2 (structured decision summaries)
- **Supplementary material:** partly needed; records themselves not supplied
- **Checklist items:** P-1, P-2

### A-05
- **Text (verbatim):** "QUANTA employs retrieval-augmented generation (RAG)22 to access scientific literature, instrument manuals, archived laboratory protocols and prior measurements"
- **Location:** p. 2
- **Type:** method
- **Tier:** 1: standard method, ordinary evidence
- **Headline:** no
- **Evidence offered in the paper:** SI Sec. 6 (333 .seq files); Fig. 1; no ablation or retrieval log shown
- **References cited for it:** 22
- **Supplementary material:** partly needed; retrieval logs not supplied
- **Checklist items:** P-24


## Group B: Autonomous calibration and parameter selection on TaP (Fig. 2)

### B-01
- **Text (verbatim):** "The repeated measurement returned 12 readable values, which were reported back to the main agent and confirmed successful recovery of the acquisition process."
- **Location:** p. 3; Fig. 2a
- **Type:** observation
- **Tier:** 1: a single instrument observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a inset (12 X values), SI Table 2 (12/12)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-10

### B-02
- **Text (verbatim):** "interpreted the event as an instrumental range problem rather than a material response and formulated a corrective action"
- **Location:** p. 3; Fig. 2a
- **Type:** interpretation
- **Tier:** 1: routine instrument troubleshooting
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a; SI p. 9 states the retest 'establish[ed] recovery but not the physical overload cause'
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-5

### B-03
- **Text (verbatim):** "the 3-mA run differed from the subsequent 1-mA return by 4.157 µΩ, exceeding the 3.126 µΩ comparison threshold calculated under the recorded uncertainty criterion"
- **Location:** p. 4; Fig. 2b; SI Eq. S3 to S5
- **Type:** quantity
- **Tier:** 1: a value from the paper's own data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b, SI Eq. S4 and S5 (Y/I channel)
- **Supplementary material:** partly needed; SI supplied
- **Checklist items:** P-3, P-17

### B-04
- **Text (verbatim):** "In this way, the agent automatically selects an excitation that preserves a consistent current–voltage response and therefore supports a reliable resistance estimate."
- **Location:** p. 4; Fig. 2b
- **Type:** interpretation
- **Tier:** 2: a new capability claim within standard transport practice
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b (Y/I, one temperature, one bracket 1-3-1 mA), SI Sec. 2.2
- **Depends on:** B-03
- **Supplementary material:** partly needed; SI supplied
- **Checklist items:** P-3, P-8, P-27, P-28

### B-05
- **Text (verbatim):** "This yields a signal-to-noise ratio of 6.81 below the acceptance threshold of 10"
- **Location:** p. 4; Fig. 2c; SI Eq. S7, S8
- **Type:** quantity
- **Tier:** 1: a value from the paper's own data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c, SI Eq. S8
- **Supplementary material:** partly needed; SI supplied
- **Checklist items:** P-17

### B-06
- **Text (verbatim):** "QUANTA therefore retained the 1 mA setting, which provided a more reliably detectable signal."
- **Location:** p. 4; Fig. 2c
- **Type:** interpretation
- **Tier:** 1: routine measurement-setting choice
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c (1 mA uncertainty not stated numerically); SI Eq. S8 for 0.5 mA only
- **Depends on:** B-05
- **Supplementary material:** partly needed; SI supplied
- **Checklist items:** P-3, P-27

### B-07
- **Text (verbatim):** "The shorter setting did not reach the required precision in any of the 30 tested windows, so QUANTA retained the longer acquisition condition."
- **Location:** p. 4; Fig. 2d; SI p. 8
- **Type:** observation
- **Tier:** 1: a count from the paper's own analysis
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d; SI Sec. 2.2 (30 = 2×3×3 + 2×2×3 windows over both settings)
- **Supplementary material:** partly needed; SI supplied
- **Checklist items:** P-16, P-17

### B-08
- **Text (verbatim):** "This test allows the system to balance measurement speed against data quality, selecting an acquisition time that is sufficiently long for reliable statistics without unnecessarily prolonging the experiment."
- **Location:** p. 4; Fig. 2d
- **Type:** interpretation
- **Tier:** 2: a capability claim for the trade-off
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d; SI Sec. 2.2 and Table 2 state that no timing setting and no net time saving was qualified
- **Depends on:** B-07
- **Supplementary material:** partly needed; SI supplied
- **Checklist items:** P-14, P-21

### B-09
- **Text (verbatim):** "In the non-magnetic Weyl semimetal TaP, QUANTA qualifies measurement conditions, recovers from instrument faults and evaluates trade-offs between signal quality and acquisition time."
- **Location:** p. 2; Fig. 2
- **Type:** interpretation
- **Tier:** 2: a new capability claim within the self-driving-laboratory framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2a to d, SI Sec. 2.2, Table 2
- **Depends on:** B-01, B-04, B-06, B-08
- **Supplementary material:** partly needed; SI supplied
- **Checklist items:** P-12, P-13, P-14


## Group C: Adaptive transport characterization of TaP (Fig. 3)

### C-01
- **Text (verbatim):** "The measurements reveal three immediate features (Fig. 3, right panels): a metallic temperature dependence of the zero-field resistance, a nonlinear transverse response and a strong longitudinal magnetoresistive response to magnetic field."
- **Location:** p. 4; Fig. 3
- **Type:** observation
- **Tier:** 1: routine transport features of a known semimetal
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 right panels
- **References cited for it:** 13
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-29

### C-02
- **Text (verbatim):** "The transverse response contains a substantial field-even contribution, so its curvature alone does not establish multi-carrier transport"
- **Location:** p. 4; Fig. 3
- **Type:** interpretation
- **Tier:** 1: standard caution in Hall analysis
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 transverse panel (raw), caption, p. 9
- **References cited for it:** 13, 15
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-10

### C-03
- **Text (verbatim):** "The agent therefore selects field-symmetry and offset analysis from human-defined options (step 3). The resulting analysis then guides the next experiment."
- **Location:** p. 4; Fig. 3 steps 3 and 4; p. 9
- **Type:** observation
- **Tier:** 2: the central closed-loop step of the TaP demonstration
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 checkboxes and quoted agent text; no symmetrized or antisymmetrized curve shown; Methods p. 9 calls the analyses 'follow-up analyses rather than completed processing'
- **Supplementary material:** partly needed; the run records for steps 3 to 5 are not supplied
- **Checklist items:** P-9, P-10, P-14

### C-04
- **Text (verbatim):** "The metallic temperature trend, strong field dependence and nonlinear transverse response are supported, whereas the detailed carrier contributions remain unresolved."
- **Location:** p. 4; Fig. 3 step 5
- **Type:** interpretation
- **Tier:** 1: a hedged summary of raw features
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 right panels
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-14

### C-05
- **Text (verbatim):** "the apparent low-temperature upturn depends on the zero-field extraction"
- **Location:** p. 4; Fig. 3 step 6
- **Type:** observation
- **Tier:** 1: a stated qualification
- **Headline:** no
- **Evidence offered in the paper:** none shown; the zero-field panel of Fig. 3 shows no upturn at the plotted scale
- **Supplementary material:** fully needed; not supplied (extraction not shown)
- **Checklist items:** P-10, P-11

### C-06
- **Text (verbatim):** "QUANTA progressively narrows an open-ended scientific question into increasingly constrained hypotheses through iterative measurement, analysis and follow-up, while operating autonomously."
- **Location:** p. 4
- **Type:** interpretation
- **Tier:** 2: a capability claim resting on one example
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 (one survey; steps 3 to 6 are quoted text); step 6 leaves 'carrier contributions … unresolved'
- **Depends on:** C-03, C-04
- **Supplementary material:** partly needed; run records not supplied
- **Checklist items:** P-12, P-13, P-24


## Group D: Nonlinear transverse response in Co2MnGa (Fig. 4, SI Sec. 3)

### D-01
- **Text (verbatim):** "Current sweeps over the measured range show near-quadratic scaling at both field polarities, and independent power-law fits at ... low and high temperatures give exponents close to two."
- **Location:** p. 5 to 6; Fig. 4 M1, A1; SI p. 8
- **Type:** quantity
- **Tier:** 1: standard scaling test
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 M1 and A1 (p = 2.03 ± 0.06 at 20 K, 1.98 ± 0.03 at 300 K); SI p. 8 (2.034 ± 0.056)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-23

### D-02
- **Text (verbatim):** "the imaginary component of the transverse second-harmonic voltage varies strongly and reverses sign"
- **Location:** p. 6; Fig. 4 M2, A2
- **Type:** observation
- **Tier:** 1: a measured feature
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 M2 (+1 T and −1 T traces; −1 T drift check NONPASS), A2
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-20

### D-03
- **Text (verbatim):** "QUANTA therefore treats the temperature dependence as evidence against the simplest ... transport-scaling picture, but not as sufficient for a unique microscopic assignment."
- **Location:** p. 6 to 7; Fig. 4 Q2, A2
- **Type:** interpretation
- **Tier:** 1: a hedged inference
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 M2, M4, A4
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-8

### D-04
- **Text (verbatim):** "This rules out a simple picture in which temperature merely rescales a fixed frequency response, while remaining consistent with either multiple contributions or a single process with temperature-dependent dynamics."
- **Location:** p. 7; Fig. 4 D3, A3
- **Type:** interpretation
- **Tier:** 2: an exclusion claim from one frequency sweep
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 D3 (five temperatures, no error bars), A3 ('A fixed shape is challenged; transfer/history limits remain')
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-21

### D-05
- **Text (verbatim):** "The resulting fit is therefore strongly ill-conditioned: very different combinations of the three coefficients reproduce nearly the same temperature dependence."
- **Location:** p. 7; Fig. 4 A4
- **Type:** model
- **Tier:** 1: a numerical-analysis statement checkable from stated inputs
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 A4 (basis condition about 48,000; R span 3.28%)
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-17

### D-06
- **Text (verbatim):** "QUANTA cannot reliably separate the candidate contributions from the present dataset and retains both electronic and thermoelectric origins as plausible, leaving the microscopic attribution inconclusive."
- **Location:** p. 7; Fig. 4 conclusion box
- **Type:** interpretation
- **Tier:** 2: attribution of a mechanism, though stated as inconclusive
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 Q1 to Q4; no temperature-rise or Nernst-magnitude estimate, no symmetry argument, no angular or lead-interchange test shown
- **References cited for it:** 25
- **Depends on:** D-01, D-03, D-04, D-05
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-30, P-31, P-32

### D-07
- **Text (verbatim):** "it adapts field-sweep protocols"
- **Location:** p. 2; SI Sec. 3.1, Fig. S4
- **Type:** observation
- **Tier:** 1: a recorded plan revision
- **Headline:** yes
- **Evidence offered in the paper:** SI Fig. S4 (85 points per branch revised to 25 points with six repeats)
- **Supplementary material:** partly needed; SI supplied, plan records not
- **Checklist items:** P-22, P-24

### D-08
- **Text (verbatim):** "investigates unexpected responses through reference measurements"
- **Location:** p. 2; SI Sec. 3.2, Fig. S5
- **Type:** observation
- **Tier:** 1: a documented diagnostic sequence
- **Headline:** yes
- **Evidence offered in the paper:** SI Fig. S5 (reference resistor at 20 µA and 2 µA ranges)
- **Supplementary material:** partly needed; SI supplied
- **Checklist items:** P-6, P-28

### D-09
- **Text (verbatim):** "examines nonlinear Hall signals without assuming their microscopic origin"
- **Location:** p. 2; Fig. 4
- **Type:** observation
- **Tier:** 2: depends on the Fig. 4 test sequence
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4 Q1 to Q4; conclusion 'attribution is inconclusive'
- **Depends on:** D-01, D-03, D-04, D-05
- **Supplementary material:** not needed
- **Checklist items:** P-8


## Group E: Autonomy, generalization and significance

### E-01
- **Text (verbatim):** "an agentic artificial intelligence (AI) framework for autonomous quantum-materials characterization"
- **Location:** Abstract
- **Type:** method
- **Tier:** 2: a new capability claim within the self-driving-laboratory framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2 to 4, SI Sec. 1.2, 3, 4 (human-defined options, researcher-selected endpoint, no unattended campaign scheduler)
- **References cited for it:** 17, 20, 26
- **Depends on:** A-01, A-03, B-09, C-06, D-09
- **Supplementary material:** partly needed; SI supplied
- **Checklist items:** P-7, P-12, P-24

### E-02
- **Text (verbatim):** "Guided by incoming data, QUANTA evaluates measurement quality, revises experimental plans and selects subsequent measurements."
- **Location:** Abstract
- **Type:** method
- **Tier:** 2: a capability claim, existence form
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2a (revised settings), SI Fig. S4 (revised sampling), Fig. 4 Q1 to Q4 (sequential choices)
- **Depends on:** B-01, D-07, D-09
- **Supplementary material:** partly needed
- **Checklist items:** P-13, P-14, P-22

### E-03
- **Text (verbatim):** "These results establish QUANTA as a generalizable framework for evidence-driven, safeguarded and closed-loop quantum-materials characterization."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 3: a generality claim well beyond two samples on one platform
- **Headline:** yes
- **Evidence offered in the paper:** Two materials, one PPMS platform; SI Sec. 6 (same-material precedents, no held-out evaluation)
- **Depends on:** A-02, B-09, C-06, E-02, E-07
- **Supplementary material:** partly needed
- **Checklist items:** P-12, P-13, P-14, P-24

### E-04
- **Text (verbatim):** "These demonstrations show how agentic AI can advance quantum-materials characterization beyond predefined measurement routines"
- **Location:** p. 2
- **Type:** significance
- **Tier:** 3: a claim of advance over existing practice
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2 to 4; no human-operated or fixed-protocol baseline; SI Sec. 6 retrieval corpus with 52 TaP and 8 Co2MnGa files
- **Depends on:** E-02, E-06, E-07
- **Supplementary material:** partly needed
- **Checklist items:** P-7, P-12, P-24

### E-05
- **Text (verbatim):** "The same architecture of QUANTA could extend far beyond PPMS-based transport."
- **Location:** p. 7
- **Type:** significance
- **Tier:** 1: a prospective statement
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-12

### E-06
- **Text (verbatim):** "A quantitative comparison defines the same starting information, sample access and stopping criterion for agent-guided and human-operated campaigns."
- **Location:** p. 10 (Methods)
- **Type:** method
- **Tier:** 1: a procedural statement
- **Headline:** no
- **Evidence offered in the paper:** a design only; no comparison results are reported
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-22, P-24

### E-07
- **Text (verbatim):** "The TaP and Co2 MnGa measurements therefore have direct same-material precedents and cannot be presented as material-held-out tests of generalization."
- **Location:** SI p. 13; SI Fig. 7c
- **Type:** observation
- **Tier:** 1: the paper's own corpus count
- **Headline:** no
- **Evidence offered in the paper:** SI Fig. 7c (52 TaP, 8 Co2MnGa path-name matches)
- **Supplementary material:** not needed
- **Checklist items:** P-24

### E-08
- **Text (verbatim):** "QUANTA is deliberately conservative when the available measurements do not uniquely support an interpretation."
- **Location:** p. 7 (Discussion)
- **Type:** interpretation
- **Tier:** 1: a behavioural statement about the system
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 step 6 and Fig. 4 conclusion (two hedged outputs)
- **Supplementary material:** partly needed
- **Checklist items:** P-12, P-22


## Group F: Cited statements, sample preparation and reporting

### F-01
- **Text (verbatim):** "The TaP sample was prepared according to Ref.34"
- **Location:** p. 10 (Methods)
- **Type:** citation
- **Tier:** 1: a preparation statement
- **Headline:** no
- **Evidence offered in the paper:** Ref. 34; no dimensions, contacts or orientation given
- **References cited for it:** 34
- **Supplementary material:** not needed
- **Checklist items:** P-16

### F-02
- **Text (verbatim):** "Co2 MnGa exhibits a large anomalous Nernst response from the thermal effects25"
- **Location:** p. 5
- **Type:** citation
- **Tier:** 1: a published value
- **Headline:** no
- **Evidence offered in the paper:** Ref. 25
- **References cited for it:** 25
- **Supplementary material:** not needed
- **Checklist items:** P-31

### F-03
- **Text (verbatim):** "The recorded usage totaled approximately 2.75 billion tokens, of which 97.5% were cached input, 2.3% uncached input and 0.2% output."
- **Location:** SI p. 16; SI Fig. 8
- **Type:** quantity
- **Tier:** 1: arithmetic from the paper's own figure
- **Headline:** no
- **Evidence offered in the paper:** SI Fig. 8c (2.753 B cached, 64.78 M uncached, 7.00 M output); SI Fig. 8a (task sums)
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-17

### F-04
- **Text (verbatim):** "The archived evidence bundle preserves the control software, deployment configurations, tests, laboratory sequences, campaign records, structured plans, SQLite run databases, raw JSON/JSONL exports, analysis scripts, dashboard snapshots and final reports."
- **Location:** SI p. 16
- **Type:** method
- **Tier:** 1: an availability statement
- **Headline:** no
- **Evidence offered in the paper:** a statement only; no repository or access route
- **Supplementary material:** fully needed; the bundle was not supplied
- **Checklist items:** P-1, P-2


## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Quantum materials exhibit diverse electronic and functional phenomena…" | background statement; no claim of the paper to test |
| Abstract 2: "Here we introduce Quantum Agent (QUANTA)…" | E-01 |
| Abstract 3: "Using a widely adopted Physical Property Measurement System (PPMS)…" | A-05, A-01 |
| Abstract 4: "A separate deterministic control layer validates instrument actions." | A-01, A-02 |
| Abstract 5: "Guided by incoming data, QUANTA evaluates measurement quality…" | E-02, B-09, D-07 |
| Abstract 6: "We demonstrate these capabilities through transport measurements of the topological Weyl semimetal TaP…" | B-09, C-01, C-06, D-06, D-09 |
| Abstract 7: "These results establish QUANTA as a generalizable framework…" | E-03, A-02 |
| Discussion 1: "In this work, we developed QUANTA, an agentic framework…" | E-01, E-02 |
| Discussion 2: "Across the topological materials TaP and Co2 MnGa, QUANTA performs adaptive transport characterization and troubleshooting…" | B-09, C-06, D-08, D-09 |
| Discussion 3: "Several challenges nevertheless remain. First, QUANTA is deliberately conservative…" | E-08 |
| Discussion 4: "Automation also currently ends at operations that can be controlled electronically…" | A-03 |
| Discussion 5: "The same architecture of QUANTA could extend far beyond PPMS-based transport." | E-05 |
| Introduction 4: "We demonstrate QUANTA across distinct experimental challenges in quantum materials…" | B-09, D-07, D-08, D-09 |
| Introduction 4: "These demonstrations show how agentic AI can advance … beyond predefined measurement routines…" | E-04 |
| Overview: "…the agent cannot directly issue commands outside a predefined safe operating envelope" | A-02 |

## Reading list

For Phase 4: Ref. 25 (Guin et al.; sole support for the thermal-origin premise of the Co2MnGa investigation, F-02, D-06), Ref. 34 (Han et al.; basis of the TaP preparation, F-01), Ref. 13 (Arnold et al.; benchmark for the TaP features, C-01, C-02). The outside protocol source Ma et al. (arXiv:1809.09279) is on the checklist (P-27, P-30) and is opened as C-004 but is not a reference of the paper.
