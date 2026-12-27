# Phase 2: Claims registry

Quotes are as extracted from the PDF text. "Co2 MnGa" is how the extraction renders the subscripted 2. Page numbers are the paper's own (main text 1/12 to 12/12, SI 1/17 to 17/17).

## Group A: Platform, architecture and autonomy

### A-01
- **Text (verbatim):** "Here we introduce Quantum Agent (QUANTA), an agentic artificial intelligence (AI) framework for autonomous quantum-materials characterization."
- **Location:** Abstract
- **Type:** method
- **Tier:** 2, a new system claiming autonomy within an established framework (self-driving laboratories)
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1; Overview, p. 2; SI 1.2 and 2.1 (SI pp. 2, 6); the demonstrations in Figs 2–4 and SI Figs 4–5
- **References cited for it:** [16], [17], [20], [26] (context)
- **Depends on:** A-07
- **Supplementary material:** partly needed; available (the archived run records are not)
- **Checklist items:** P-13, P-14, P-28, P-29

### A-02
- **Text (verbatim):** "QUANTA combines retrieval augmentation using scientific literature, experimental protocols and prior measurements with specialized agents for experimental planning, troubleshooting, and data interpretation."
- **Location:** Abstract; Intro p. 2; SI 1.2, 2.1, 6, 7
- **Type:** method
- **Tier:** 1, a system description
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1; SI Table 1; SI Sec. 6 (333 .seq files); SI Sec. 7 and Fig. 8 (token use by "specialist review" and "main-agent analysis")
- **References cited for it:** [22]
- **Depends on:** none
- **Supplementary material:** partly needed; available
- **Checklist items:** P-1, P-2

### A-03
- **Text (verbatim):** "A separate deterministic control layer validates instrument actions."
- **Location:** Abstract; Overview p. 2; Methods p. 9; SI 1.2, 4.1
- **Type:** method
- **Tier:** 1, a system description
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1; Fig. 2a (a revised plan checked by the coordinator); Methods p. 9 ("checks types, numerical bounds, requested command order and current instrument state before dispatch"); SI 1.2, 4.1; SI Table 3
- **References cited for it:** [23], [24]
- **Depends on:** none
- **Supplementary material:** partly needed; available
- **Checklist items:** P-1, P-2, P-6

### A-04
- **Text (verbatim):** "Importantly, it also enforces deterministic safety constraints learned from instrument manuals, including hard limits on allowed set points, sweep ranges and instrument actions, so that the agent cannot directly issue commands outside a predefined safe operating envelope."
- **Location:** Overview, p. 2
- **Type:** method
- **Tier:** 2, a safety claim about the system
- **Headline:** no
- **Evidence offered in the paper:** SI Sec. 4.1 and Table 3 (envelopes); SI Table 4 (fault classes); no case of a rejected request is shown
- **References cited for it:** [23], [24]
- **Depends on:** A-03
- **Supplementary material:** partly needed; available
- **Checklist items:** P-6, P-8

### A-05
- **Text (verbatim):** "Throughout the whole process, human confirmation remains required for high-risk actions and physical interventions, including changes to wiring and sample connections."
- **Location:** Overview, p. 2; Discussion p. 7
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** SI Figs 4a and 5a (yellow human steps); SI Sec. 4.2 and Table 4
- **References cited for it:** none
- **Depends on:** none
- **Supplementary material:** partly needed; available
- **Checklist items:** P-29

### A-06
- **Text (verbatim):** "QUANTA can autonomously navigate measurement workflows while keeping every action bounded, interpretable and traceable."
- **Location:** Overview, p. 2
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** SI 1.2 (durable records), 2.3 (structured decision summaries), 4.1; SI 1.2 states the system "is not a generic unattended campaign scheduler"
- **References cited for it:** none
- **Depends on:** A-03, A-04
- **Supplementary material:** partly needed; available (run records not supplied)
- **Checklist items:** P-1, P-14, P-29

### A-07
- **Text (verbatim):** "Guided by incoming data, QUANTA evaluates measurement quality, revises experimental plans and selects subsequent measurements."
- **Location:** Abstract
- **Type:** method
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2 (four gate decisions); Fig. 3 (steps 3 to 6); Fig. 4 (Q1–Q4); SI Figs 4 and 5
- **References cited for it:** none
- **Depends on:** B-03, B-06, C-03, D-11
- **Supplementary material:** partly needed; available
- **Checklist items:** P-6, P-28, P-29

### A-08
- **Text (verbatim):** "The main agent retains the scientific decision of what to measure next to maximize information gain, resolve ambiguity and advance the experimental objective."
- **Location:** Overview, p. 2
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 step 4 (a menu of follow-ups, one checked); Fig. 4 (sequential Q1 to Q4); no information-gain quantity is computed or reported
- **References cited for it:** none
- **Depends on:** A-07
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-28

## Group B: Samples and instrument-level qualification (TaP, Fig. 2)

### B-01
- **Text (verbatim):** "The TaP sample was prepared according to Ref.34"
- **Location:** Methods, "Sample fabrication", p. 10
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** a citation only; no dimensions, orientation, contacts or batch are given
- **References cited for it:** [34]
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-16, P-20

### B-02
- **Text (verbatim):** "The 30nm Co2 MnGa sample was deposited by magnetron sputtering on MgO(001) and capped with 10 nm of sputtered MgO, followed by hall bar patterning with a lithography process."
- **Location:** Methods, "Sample fabrication", p. 10
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** the sentence only; no structural, magnetic or geometric characterization
- **References cited for it:** none
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-16, P-20

### B-03
- **Text (verbatim):** "At 300 K and zero field, a transport measurement with a 100 µA root mean square (RMS) excitation produced an overload (Fig. 2a)"
- **Location:** p. 3; Fig. 2a; SI Table 2
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a (OVERLOAD at 10 mV / 10 µV, 0 accepted readings); SI Table 2
- **References cited for it:** none
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-8

### B-04
- **Text (verbatim):** "…produced an overload (Fig. 2a), indicating that the signal exceeded the selected input configuration."
- **Location:** p. 3; Fig. 2a
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a; the readable retest; SI p. 8 says the retest "did not identify whether the original cause was an inappropriate range, pickup, contact behavior or another transient"; SI Table 2: "establishing recovery but not the physical overload cause"
- **References cited for it:** none
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-15

### B-05
- **Text (verbatim):** "The repeated measurement returned 12 readable values, which were reported back to the main agent and confirmed successful recovery of the acquisition process."
- **Location:** p. 3; Fig. 2a
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a (12 values, X between 0 and −50 nV); SI Table 2 ("establishing recovery but not the physical overload cause")
- **References cited for it:** none
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-18

### B-06
- **Text (verbatim):** "the 3-mA run differed from the subsequent 1-mA return by 4.157 µΩ, exceeding the 3.126 µΩ comparison threshold calculated under the recorded uncertainty criterion"
- **Location:** p. 4; Fig. 2b; SI Eqs. S3–S5
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b; SI Eqs. S4–S5 (ΔY = −4.15734 µΩ, u = 1.04200 µΩ, G = 3.12601 µΩ)
- **References cited for it:** none
- **Depends on:** none
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-4, P-17, P-23

### B-07
- **Text (verbatim):** "In this way, the agent automatically selects an excitation that preserves a consistent current–voltage response and therefore supports a reliable resistance estimate."
- **Location:** p. 4; Fig. 2b
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b and SI Sec. 2.2 (Y/I only; SI p. 7: the failed screen "did not uniquely distinguish heating, non-ohmic response, contact changes, pickup or temporal drift")
- **References cited for it:** none
- **Depends on:** B-06
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-5, P-8, P-18

### B-08
- **Text (verbatim):** "This yields a signal-to-noise ratio of 6.81 below the acceptance threshold of 10, which is heuristically set by the QUANTA agent"
- **Location:** p. 4; Fig. 2c; SI Eqs. S7–S8
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c; SI Eq. S8 (component means and uncertainties)
- **References cited for it:** none
- **Depends on:** none
- **Supplementary material:** partly needed; available
- **Checklist items:** P-4, P-17, P-22

### B-09
- **Text (verbatim):** "QUANTA therefore retained the 1 mA setting, which provided a more reliably detectable signal."
- **Location:** p. 4; Fig. 2c
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c; SI Eq. S7–S8; SI Table 2 ("No mean shift was resolved, but equivalence remained unproven")
- **References cited for it:** none
- **Depends on:** B-08
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-18

### B-10
- **Text (verbatim):** "The shorter setting did not reach the required precision in any of the 30 tested windows"
- **Location:** p. 4; Fig. 2d; SI Sec. 2.2 (SI p. 8)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d (within-window u at spans 75, 160 and 323 s); SI p. 8 (30 windows = 2×3×3 + 2×2×3)
- **References cited for it:** none
- **Depends on:** none
- **Supplementary material:** partly needed; available
- **Checklist items:** P-17, P-18

### B-11
- **Text (verbatim):** "This test allows the system to balance measurement speed against data quality, selecting an acquisition time that is sufficiently long for reliable statistics without unnecessarily prolonging the experiment."
- **Location:** p. 4
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d; SI Sec. 2.2 and Table 2 ("neither a timing setting nor a net time saving was qualified")
- **References cited for it:** none
- **Depends on:** B-10
- **Supplementary material:** partly needed; available
- **Checklist items:** P-12, P-14

### B-12
- **Text (verbatim):** "In the non-magnetic Weyl semimetal TaP, QUANTA qualifies measurement conditions, recovers from instrument faults and evaluates trade-offs between signal quality and acquisition time."
- **Location:** Intro, p. 2; Fig. 2
- **Type:** method
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2a–d; SI Sec. 2.2 and Table 2
- **References cited for it:** none
- **Depends on:** B-03, B-05, B-06, B-07, B-09, B-11
- **Supplementary material:** partly needed; available
- **Checklist items:** P-13, P-14, P-20

## Group C: Adaptive transport characterization of TaP (Fig. 3)

### C-01
- **Text (verbatim):** "The measurements reveal three immediate features (Fig. 3, right panels): a metallic temperature dependence of the zero-field resistance, a nonlinear transverse response and a strong longitudinal magnetoresistive response to magnetic field."
- **Location:** p. 4; Fig. 3 (right panels)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 (zero-field resistance against T; transverse and longitudinal resistance against B at seven temperatures)
- **References cited for it:** none
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-15, P-24, P-25

### C-02
- **Text (verbatim):** "The transverse response contains a substantial field-even contribution, so its curvature alone does not establish multi-carrier transport; field-symmetry and offset analysis are needed before interpreting the intrinsic Hall response."
- **Location:** p. 4; Fig. 3 caption
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 transverse panel (raw, not antisymmetrized); Methods p. 9
- **References cited for it:** none
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-10, P-24

### C-03
- **Text (verbatim):** "The agent therefore selects field-symmetry and offset analysis from human-defined options (step 3)."
- **Location:** p. 4; Fig. 3 step 3
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 ("Available analyses" with one box checked, and an agent quotation)
- **References cited for it:** none
- **Depends on:** C-02
- **Supplementary material:** partly needed; the decision record is not supplied
- **Checklist items:** P-28, P-29

### C-04
- **Text (verbatim):** "QUANTA selects a refined field sequence (step 4) to better resolve the field-dependent response, while retaining current checks, repeat measurements and additional temperatures as alternative follow-ups if needed."
- **Location:** p. 4; Fig. 3 step 4
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 ("Follow-up options" with "Refined field sequence" checked); the refined sequence and its data are not shown
- **References cited for it:** none
- **Depends on:** C-03
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-10, P-28

### C-05
- **Text (verbatim):** "The final response therefore identifies a semimetallic, potentially multicarrier picture as a candidate"
- **Location:** p. 4; Fig. 3 step 6
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 data; the agent response quoted in the figure
- **References cited for it:** [13]
- **Depends on:** C-01, C-02
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-24

### C-06
- **Text (verbatim):** "the apparent low-temperature upturn depends on the zero-field extraction"
- **Location:** p. 4; Fig. 3 step 6
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** a quotation of the agent's response in Fig. 3; no upturn is visible in the plotted zero-field resistance; no extraction is shown
- **References cited for it:** none
- **Depends on:** C-04
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-9, P-10

### C-07
- **Text (verbatim):** "In this way, QUANTA progressively narrows an open-ended scientific question into increasingly constrained hypotheses through iterative measurement, analysis and follow-up, while operating autonomously."
- **Location:** p. 4
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3; text pp. 4–5
- **References cited for it:** none
- **Depends on:** C-03, C-04, C-05
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-12, P-13, P-14

### C-08
- **Text (verbatim):** "Fig. 3 illustrates how QUANTA converts a scientific question into an adaptive measurement-and-analysis workflow, using our in-house transport measurements of TaP, a Weyl semimetal13, as an example."
- **Location:** p. 4; Fig. 3
- **Type:** method
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3 (agent quotations at six steps and raw survey data); text pp. 4–5
- **References cited for it:** [13]
- **Depends on:** C-01, C-03, C-04, C-05
- **Supplementary material:** fully needed; not available (the refined data and analysis outputs)
- **Checklist items:** P-9, P-10, P-13, P-28, P-29

### C-09
- **Text (verbatim):** "using our in-house transport measurements of TaP, a Weyl semimetal13"
- **Location:** p. 4
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** [13]
- **References cited for it:** [13]
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-24

## Group D: Nonlinear transverse response in Co2MnGa (Fig. 4, SI Sec. 3)

### D-01
- **Text (verbatim):** "Co2 MnGa exhibits a large anomalous Nernst response from the thermal effects25"
- **Location:** p. 5
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** [25]
- **References cited for it:** [25]
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-26, P-27

### D-02
- **Text (verbatim):** "Current sweeps over the measured range show near-quadratic scaling at both field polarities, and independent power-law fits at low and high temperatures give exponents close to two."
- **Location:** pp. 5–6; Fig. 4 M1/A1; SI Sec. 2.3
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 M1 and A1 (p = 2.03 ± 0.06 at 20 K, 1.98 ± 0.03 at 300 K); SI p. 8 (p = 2.034 ± 0.056)
- **References cited for it:** none
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17, P-19, P-26

### D-03
- **Text (verbatim):** "The field-odd transverse component likewise follows approximately … This confirms a robust second-order response but does not identify its origin"
- **Location:** p. 6; Fig. 4 A1 (the exponent is I², typeset as a superscript)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 A1 (|Im V_odd| scales as I^p)
- **References cited for it:** none
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-26

### D-04
- **Text (verbatim):** "the imaginary component of the transverse second-harmonic voltage varies strongly and reverses sign"
- **Location:** p. 6; Fig. 4 M2/A2
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 M2 (20 to 80 K, zero crossing near 30 K) and A2 (−284.7 nV at 20 K; +666.5 nV at 300 K); M2 note "−1 T drift check: NONPASS"
- **References cited for it:** none
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-9, P-19, P-23

### D-05
- **Text (verbatim):** "QUANTA therefore treats the temperature dependence as evidence against the simplest transport-scaling picture, but not as sufficient for a unique microscopic assignment."
- **Location:** pp. 6–7; Fig. 4 Q2/A4
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 M2, M4, A4; the normalization itself is not plotted
- **References cited for it:** none
- **Depends on:** D-04
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-9, P-26, P-27

### D-06
- **Text (verbatim):** "after normalization at a common reference frequency, the spectra do not collapse onto a single curve. Instead, their shapes change substantially with temperature."
- **Location:** p. 7; Fig. 4 D3/A3
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 D3 (five temperatures, 17.8 to 3555 Hz, no error bars)
- **References cited for it:** none
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-11, P-23

### D-07
- **Text (verbatim):** "This rules out a simple picture in which temperature merely rescales a fixed frequency response, while remaining consistent with either multiple contributions or a single process with temperature-dependent dynamics."
- **Location:** p. 7; Fig. 4 Q3
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 D3/A3
- **References cited for it:** none
- **Depends on:** D-06
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-11

### D-08
- **Text (verbatim):** "Rxx changes by only a few percent over the measured temperature range, so g and g2 vary almost identically. The resulting fit is therefore strongly ill-conditioned"
- **Location:** p. 7; Fig. 4 M4/A4 and caption
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 M4 (R varies by 3.28 %) and A4 (basis condition about 48,000)
- **References cited for it:** none
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-17

### D-09
- **Text (verbatim):** "…retains both electronic and thermoelectric origins as plausible, leaving the microscopic attribution inconclusive."
- **Location:** p. 7; Fig. 4 caption (p. 8) and agent conclusion
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4 (Q1–Q4); SI p. 8–9
- **References cited for it:** [25]
- **Depends on:** D-02, D-04, D-07, D-08
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-14, P-26, P-27

### D-10
- **Text (verbatim):** "Each step rules out progressively simpler explanations, while the remaining evidence is still insufficient to distinguish uniquely between electronic and thermal origins."
- **Location:** p. 7
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 and its caption
- **References cited for it:** none
- **Depends on:** D-03, D-05, D-07, D-08
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-14

### D-11
- **Text (verbatim):** "After reviewing an initial 300 K survey with 85 points per field branch, the agent revised the sampling strategy to 25 points with six repeats per point, preserving the full field span while redistributing acquisition effort toward repeated measurements."
- **Location:** SI Sec. 3.1, p. 10; SI Fig. 4
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** SI Fig. 4a–e
- **References cited for it:** none
- **Depends on:** none
- **Supplementary material:** fully needed; available
- **Checklist items:** P-10, P-22, P-29

### D-12
- **Text (verbatim):** "With the reference resistor connected by a human operator, a comparable response was observed using the 20-µA current-source range. Repeating the test with the narrower 2-µA range reduced the observed variation to within the displayed ±1% comparison margin."
- **Location:** SI Sec. 3.2, p. 10; SI Fig. 5c–d
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** SI Fig. 5b–d
- **References cited for it:** none
- **Depends on:** none
- **Supplementary material:** fully needed; available
- **Checklist items:** P-3, P-6, P-8

### D-13
- **Text (verbatim):** "The resulting evidence supported retaining 100 nA excitation, whereas 200 nA was not qualified for subsequent measurements."
- **Location:** SI Sec. 3.2, p. 10; SI Fig. 5e
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** SI Fig. 5e (the ±1 % margin is shown); no further criterion is stated
- **References cited for it:** none
- **Depends on:** D-12
- **Supplementary material:** fully needed; available
- **Checklist items:** P-3, P-22

### D-14
- **Text (verbatim):** "In magnetic topological material Co2 MnGa, it adapts field-sweep protocols, investigates unexpected responses through reference measurements and examines nonlinear Hall signals without assuming their microscopic origin."
- **Location:** Intro, p. 2; Fig. 4; SI Sec. 3
- **Type:** method
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4; SI Figs 4 and 5
- **References cited for it:** none
- **Depends on:** D-02, D-09, D-11, D-12
- **Supplementary material:** partly needed; available
- **Checklist items:** P-13, P-14, P-28, P-29

### D-15
- **Text (verbatim):** "QUANTA therefore carries this uncertainty into its final conclusion and identifies the additional controls needed for a more definitive assignment."
- **Location:** p. 7
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence in the main text; the controls are not listed (Fig. 4 A4: "thermal subtraction not validated")
- **References cited for it:** none
- **Depends on:** D-09
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-6, P-8

## Group E: Evaluation, generalization and significance

### E-01
- **Text (verbatim):** "These results establish QUANTA as a generalizable framework"
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, a claim of generality from two cases
- **Headline:** yes
- **Evidence offered in the paper:** Figs 2–4; SI Sec. 6 (leakage audit); Methods p. 10 (the evaluation protocol)
- **References cited for it:** none
- **Depends on:** A-07, B-12, C-08, D-14, E-06
- **Supplementary material:** partly needed; available
- **Checklist items:** P-12, P-13, P-14, P-20, P-28

### E-02
- **Text (verbatim):** "…for evidence-driven, safeguarded and closed-loop quantum-materials characterization."
- **Location:** Abstract (the end of the final sentence)
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs 2–4; SI Secs 1, 2, 4
- **References cited for it:** none
- **Depends on:** A-01, A-03, A-04, A-07
- **Supplementary material:** partly needed; available
- **Checklist items:** P-13, P-14, P-28, P-29

### E-03
- **Text (verbatim):** "These demonstrations show how agentic AI can advance quantum-materials characterization beyond predefined measurement routines, combining scientific reasoning, evidence-guided adaptive measurements and safeguarded experimental control to enable more systematic exploration of complex quantum phenomena."
- **Location:** Intro, p. 2
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Figs 2–4; no comparison with a scripted or human routine is reported
- **References cited for it:** none
- **Depends on:** A-07, B-12, C-08, D-14
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-13, P-14, P-28

### E-04
- **Text (verbatim):** "This combination of agentic reasoning, automated experimentation and safeguarded control extends self-driving laboratory concepts17, 20, 26 toward open-ended scientific reasoning"
- **Location:** Discussion, p. 7 (pointing to SI Sec. 4)
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** [17], [20], [26] and a pointer to SI Sec. 4 (which holds the safety rules)
- **References cited for it:** [17], [20], [26]
- **Depends on:** A-07, E-03
- **Supplementary material:** partly needed; available
- **Checklist items:** P-14

### E-05
- **Text (verbatim):** "A quantitative comparison defines the same starting information, sample access and stopping criterion for agent-guided and human-operated campaigns."
- **Location:** Methods, "Evaluation of autonomous decisions", p. 10
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** none; no comparison result appears in the main text or the SI
- **References cited for it:** none
- **Depends on:** none
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-6, P-7, P-28

### E-06
- **Text (verbatim):** "Case-insensitive path-name matching finds 52 TaP sequences and 8 Co2 MnGa sequences (Supplementary Fig. 7c)."
- **Location:** SI Sec. 6, p. 13; SI Fig. 7 (p. 16)
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** SI Fig. 7a–c
- **References cited for it:** none
- **Depends on:** none
- **Supplementary material:** fully needed; available
- **Checklist items:** P-16, P-17

### E-07
- **Text (verbatim):** "The same architecture of QUANTA could extend far beyond PPMS-based transport."
- **Location:** Discussion, p. 7
- **Type:** significance
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** none; refs [29]–[33] concern other instruments and other systems
- **References cited for it:** [29]–[33] (adjacent)
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-14

### E-08
- **Text (verbatim):** "The recorded usage totaled approximately 2.75 billion tokens, of which 97.5% were cached input, 2.3% uncached input and 0.2% output."
- **Location:** SI Sec. 7.2, p. 16; SI Fig. 8 (p. 17)
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** SI Fig. 8 (2.753 B cached; 64.78 M uncached; 7.00 M output)
- **References cited for it:** none
- **Depends on:** none
- **Supplementary material:** fully needed; available
- **Checklist items:** P-17

### E-09
- **Text (verbatim):** "Quantum materials exhibit diverse electronic and functional phenomena, but their characterization requires extensive experimental expertise, iterative decision-making and accumulated laboratory knowledge that is difficult to document and transfer."
- **Location:** Abstract; Intro p. 1
- **Type:** significance
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** the Introduction's examples and refs [12]–[15]
- **References cited for it:** [12]–[15]
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Quantum materials exhibit diverse electronic…" | E-09 |
| Abstract 2: "Here we introduce Quantum Agent (QUANTA)…" | A-01 |
| Abstract 3: "Using a widely adopted Physical Property Measurement System (PPMS)…" | A-02 |
| Abstract 4: "A separate deterministic control layer…" | A-03 |
| Abstract 5: "Guided by incoming data, QUANTA evaluates…" | A-07 |
| Abstract 6: "We demonstrate these capabilities through transport measurements…" | B-12, C-08, D-14, D-09 |
| Abstract 7: "These results establish QUANTA as a generalizable framework…" | E-01, E-02 |
| Intro, p. 2: "In this work, we introduce Quantum Agent (QUANTA)…" (RAG, specialist agents, coordinator, PPMS, validation, traceability) | A-01, A-02, A-03, A-05, A-06 |
| Intro, p. 2: "We demonstrate QUANTA across distinct experimental challenges…" (TaP and Co2MnGa) | B-12, D-14 |
| Intro, p. 2: "These demonstrations show how agentic AI can advance…" | E-03 |
| Overview, p. 2: "The main agent retains the scientific decision of what to measure next…" | A-08 |
| Overview, p. 2: "Importantly, it also enforces deterministic safety constraints…" | A-04 |
| Overview, p. 2: "Throughout the whole process, human confirmation remains required…" | A-05 |
| Overview, p. 2: "This hierarchical architecture … converts potentially vague … prompts…" | C-08 |
| Overview, p. 2: "QUANTA can autonomously navigate measurement workflows…" | A-06 |
| Fig. 2 section, p. 3: "QUANTA first establishes that a measurement is technically valid…" | B-12 |
| p. 3: overload paragraph | B-03, B-04, B-05 |
| p. 4: current consistency paragraph | B-06, B-07 |
| p. 4: detectability paragraph | B-08, B-09 |
| p. 4: acquisition-time paragraph | B-10, B-11 |
| p. 4: TaP workflow paragraphs ("Fig. 3 illustrates…", "The measurements reveal three…", "Rather than immediately assigning…") | C-01 to C-09 |
| p. 4: "This example highlights QUANTA's automated reasoning loop…" | C-07 |
| p. 5: Co2MnGa opening ("In Co2MnGa, both nonlinear electronic transport…") | D-01, D-14 |
| pp. 5–7: Q1 to Q4 paragraphs | D-02 to D-09 |
| p. 7: "This experiment illustrates how QUANTA handles an underdetermined measurement…" | D-10, D-15 |
| Discussion, p. 7, paragraph 1 ("In this work, we developed QUANTA…") | A-01, A-02, A-03, A-05, A-07, E-04, B-12, C-08, D-14, D-15 |
| Discussion, p. 7, paragraph 2 (conservatism; limits; human responsibility) | D-09, A-05 |
| Discussion, pp. 7–8, paragraph 3 ("The same architecture could extend…") | E-07 |
| Discussion, pp. 7–8: "Adaptive data acquisition has already been demonstrated in X-ray diffraction…" | background statements about other works; not registered |
| Methods, p. 9: Instrument control and quality gates | A-03, B-06, B-08 |
| Methods, p. 10: Sample fabrication | B-01, B-02 |
| Methods, p. 10: Evaluation of autonomous decisions | E-05 |
| SI Secs 1–2 (architecture, gates) | A-03, A-06, B-06, B-08, B-10 |
| SI Sec. 3 (Co2MnGa examples) | D-11, D-12, D-13 |
| SI Sec. 4 (safety) | A-04, A-05 |
| SI Sec. 6 (retrieval corpus) | E-06, E-01 |
| SI Sec. 7 (provenance, tokens) | A-02, E-08 |

## Reading list for Phase 4

- [13] Arnold et al. (high: the basis of C-09 and a comparison for C-01; its current-jetting discussion bears on C-02).
- [25] Guin et al. (high: the theoretical basis for the thermal alternative in D-01, D-05 and D-09).
- [34] Han et al. (high: the only source for B-01).

Refs [14], [15], [17], [20], [22], [26] were triaged as medium or low and are not on the reading list; none supports a headline or tier-3 claim as its main support.
