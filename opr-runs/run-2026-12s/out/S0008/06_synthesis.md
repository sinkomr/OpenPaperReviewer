# Review of "Autonomous Quantum Measurement with Agentic AI"

| | |
|---|---|
| Paper | arXiv:2610.38850, version v1 (28 Oct 2026) |
| Notices on the paper | none found (arXiv listing read on 2026-12-18) |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.2 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high. Phase 7 was done by a fresh sub-agent on claude-sonnet-5-5; effort: not shown to the sub-agent |
| Tool | Claude Code 2.1.352 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper presents QUANTA, an LLM-coordinated system that plans, validates and runs transport measurements on a PPMS, and shows it on one TaP sample (qualification gates and a survey workflow) and one Co2MnGa film (a second-harmonic study and two SI examples). The system description is detailed, the safeguards and their limits are described openly in the SI, and the Co2MnGa study reaches an honest "inconclusive". The numbers I could recompute reproduce. What does not hold is the abstract's closing claim that the results "establish QUANTA as a generalizable framework": the paper's own leakage audit finds same-material precedents in the retrieval corpus (52 TaP and 8 Co2MnGa files), states that the two cases "cannot be presented as material-held-out tests of generalization", and reports no baseline or repeated runs. Two TaP demonstrations are also narrower than the main text says: the fault "recovery" restored readable output without an identified cause, and the acquisition-time study qualified no setting, although the main text says it selected a time "sufficiently long for reliable statistics". The TaP workflow in Fig. 3 shows the survey data but only quotes the agent's later steps.

**In plain language.** The authors built a program, driven by a large language model, that sets up and runs low-temperature electrical measurements and decides what to do next, with a software layer that checks every command and a person who handles the physical wiring. They show it working on two materials. The demonstrations are real and the authors are open about their limits, but two samples, with similar past measurement files available to the program, do not show that it works in general, and the demonstrations of troubleshooting and of choosing a measurement time are weaker than the text suggests.

## 2. What the paper establishes

- The platform is described in enough depth to follow: structured plans, a validator, a persistent worker owning the instruments, immutable records, and a dashboard (A-02, A-03, A-05; SI Secs 1, 2, 4).
- An agent-coordinated loop that evaluates data quality, revises plans and picks next steps is shown in instances for lock-in transport and for a nonlinear-transport study, with human steps marked (A-01, A-07, D-14, E-02). The autonomy is bounded and the paper says so.
- TaP survey data show a metallic resistance, a strong magnetoresistance of the size reported in the literature (about 1.5 to 4×10^4 % at 2 K, 9 T; C-001) and a transverse response with a large field-even part, which the paper correctly refuses to read as carrier curvature (C-01, C-02, C-05).
- The arithmetic of the gates reproduces: the 3.126 µΩ threshold, the SNR of 6.81, the 30 timing windows, the ill-conditioning of the conductance basis (condition number 4.7×10^4 against the reported 48,000), the exponents near 2 (B-06, B-08, D-02, D-08).
- In Co2MnGa, a reference-resistor test attributes a 4 % shift in the in-phase response to the current-source range and wiring, not the sample (D-12). The second-harmonic study tests current, temperature and frequency, and rightly concludes that electronic and thermoelectric origins remain open (D-09). An order-of-magnitude estimate in this review (D-09) agrees that a millikelvin-scale gradient could account for the amplitude, under stated assumptions.
- The retrieval-corpus audit is a strength: it counts same-material files and says what a held-out test would need (E-06).

## 3. Main problems

### 3.1 Critical

#### I-1: "Generalizable" is not established (E-01)

The abstract says the results "establish QUANTA as a generalizable framework". The evidence is three campaigns on two samples, on one platform. The retrieval corpus holds 52 TaP and 8 Co2MnGa sequence files out of 333, and SI Sec. 6 (p. 13) concludes the cases "cannot be presented as material-held-out tests of generalization", that indirect leakage is not excluded, and that no held-out evaluation was completed; SI 7.1 repeats it. The Methods (p. 10) describe a human-against-agent comparison and no result is given (E-05). No repeated agent runs and no scripted or human baseline are reported, and the gates in Fig. 2 are threshold comparisons that a rule set could apply (B-12). So the claim is not shown, though it may be true. What the evidence does establish is a demonstration, not generalization: QUANTA ran three campaigns on two materials on one PPMS platform with logged decisions (E-02, A-07), and with same-material precedents in the corpus even this cannot be read as transfer to a new material.

What would resolve it: the pre-specified evaluation SI Sec. 6 itself describes, with material-held-out and protocol-held-out retrieval splits, human and scripted baselines, repeated agent runs, and results with and without same-material precedents.

### 3.2 Major

#### I-2: The TaP qualification demonstrations are narrower than the main text states (B-11, B-12)

The claim that QUANTA "qualifies measurement conditions, recovers from instrument faults and evaluates trade-offs between signal quality and acquisition time" (B-12) holds in a narrower form. (a) Timing: the main text says the agent selected "an acquisition time that is sufficiently long for reliable statistics" (B-11), while Fig. 2d's own box reads "faster timing not qualified", SI p. 8 says "All windows remained inconclusive" and Table 2 (p. 9) says "neither a timing setting nor a net time saving was qualified". The compared settings were at equal averaging span, and the three-times-longer time constant giving lower scatter is what the lock-in filter gives without a test. (b) Recovery: after the overload the 12 values are "readable", not shown valid (B-05); an input range of 10 mV against an expected sample signal near 10 nV (about 10^-6 of the range) means the cause was not the sample's resistive signal if the channel is the one plotted in Fig. 3 (the channel is not stated), and the SI itself says the retest did not identify the original cause (B-04). (c) Current and detectability gates: the current test is on the out-of-phase component Y/I, about 3.5 times the in-phase zero-field resistance at 100 K (B-07), and the SNR test is made at 0 T where the in-phase signal is about 1.6 µΩ against about 7 µΩ of noise (B-09). Each step is conservative and none is harmful, and the SI is candid; the main text states results more strongly than the SI allows.

What would resolve it: the gates applied to X/I at the measurement field, the overload trace and the retest value against the known 300 K resistance, and a time-to-precision comparison for the two settings with settling time counted.

#### I-3: The adaptive half of the TaP workflow is shown only as quotations (C-08)

Fig. 3 shows the survey data (temperature series and bipolar field sweeps) and then the agent's six stated steps. The symmetrized and antisymmetrized curves, the refined field sequence, the refined data, the upturn extraction and the summary data are not shown anywhere (C-04, C-06), and the analysis and follow-up are chosen from short human-defined menus (C-03). The paper itself says the plotted curves are unprocessed. The claim that Fig. 3 "illustrates" an adaptive workflow therefore holds for steps 1 and 2 and for the agent's stated reasoning, not for the data that would show the adaptation.

What would resolve it: the plans, raw data and analysis outputs for steps 3 to 5, and the decision record for the run.

## 4. Minor and cosmetic points

- A-04: "learned from instrument manuals" differs from the SI account (limits come from the configuration, manufacturer, user or verified bounds); no rejected request is shown.
- A-06, A-08: "every action … interpretable" and "maximize information gain" go beyond structured summaries and a menu-based choice.
- B-10: "any of the 30 tested windows" includes 12 windows at 3 s; all 18 at 1 s exceed the 5 µΩ within-window target in Fig. 2d, while the 3-s windows fall on both sides of it.
- C-02 (a note, not a finding): the field-even transverse part at 2 K (about −6.2 mΩ) is about 17 times the longitudinal field-even part (0.355 mΩ), and the longitudinal trace is 45 % asymmetric at ±9 T; the paper gives no cause or geometry.
- C-07: no hypothesis was excluded by data in the TaP example.
- D-06, D-07, D-10: Fig. 4 D3 has no error bars, and its two largest deviations (26 and 40 K) are next to the zero crossing near 30 K; "each step rules out" overstates, since Q1 and Q4 rule out nothing by the paper's own account.
- D-13: 200 nA lies inside the displayed ±1 % margin on the 2 µA range (SI Fig. 5e), so the stated reason for rejecting it is not shown.
- D-15, E-05, E-07: the additional controls are not listed, the human-against-agent comparison has no results, and "far beyond PPMS-based transport" is a prospect without evidence.
- D-02: the current range is "0.1–1 mA" in the caption and "0.5–1 mA" in panel A1 and the SI.
- E-03, E-04: "beyond predefined measurement routines" and "open-ended scientific reasoning" are not measured; the pointer to "Supplementary Information Section 4" after the self-driving laboratory sentence leads to the safety rules (Cosmetic).
- E-08 (Cosmetic): the SI total of "approximately 2.75 billion tokens" equals the cached-input count; the three categories add to about 2.82 billion.
- Reference list: refs 31 to 33 lack volume or page data; ref. 16's author name is mistyped; ref. 28's title differs from its record and the record carries a later correction notice (background, no claim leans on it).
- Missing documentation: no data or code availability statement; the model is named only in SI 7 with no version; no prompts, no sample dimensions or contact geometry, no Co2MnGa film characterization.

## 5. Concerns raised at intake

Not applicable: this was a standard review, and no concerns were given.

## 6. References

- Ref. 13 (Arnold et al.) supports "TaP, a Weyl semimetal"; its 1.8×10^4 % magnetoresistance at 9 T below 25 K is of the size of the paper's Fig. 3 curves, and it shows that contact geometry and current jetting change measured magnetoresistance in TaP (C-001).
- Ref. 25 (Guin et al.) supports a large anomalous Nernst effect in bulk Co2MnGa; the paper applies it to a thin film, which the estimate in D-09 treats as an assumption (C-002).
- Ref. 34 (Han et al.) supports the TaP growth and thinning route (C-003).
- Ref. 28 (Szymanski et al.): its publisher page shows a later Author Correction and a title that differs from the reference list (background only; C-006).
- Refs 14, 15, 17, 20, 22 and 26 were not read; no headline claim rests on them. Refs 23 and 24 are vendor documents and were not checked.
- Two works the paper does not cite were read for context: Ma et al. (the I² and 2ω criteria for a second-order response) and Boiko et al. (an earlier LLM agent running laboratory experiments) (C-004, C-005).

## 7. Methods

The control stack, its records and its stated limits are described clearly (Topic 1). The qualification gates are arithmetically sound and honestly labelled operational, but act on the out-of-phase component and are tested at 0 T (Topic 2). The overload recovery restored readability without a cause (Topic 3). The raw TaP curves are reported with appropriate caution, with an unexplained large field-even transverse part (Topic 4). The Co2MnGa study is carefully hedged, with no error bars on its spectral figure and no device dimensions (Topic 5). Samples are uncharacterized and one of each (Topic 6). The agent, its prompts, interventions and baselines are not documented (Topic 7), and no data or code are available (Topic 8).

## 8. What would settle the open questions

Smallest set that would resolve the Critical finding (I-1) is marked (*).

1. (*) A pre-specified held-out evaluation: material-held-out and protocol-held-out retrieval splits, a scripted and a human baseline, repeated agent runs, reported with and without same-material precedents (E-01, E-05).
2. The TaP gates repeated on X/I at the measurement field, with the overload trace and a retest against the known resistance, and a time-to-precision comparison (B-04, B-05, B-07, B-09, B-11).
3. The TaP plans, raw data and analysis outputs for Fig. 3 steps 3 to 5 and the decision record (C-04, C-06, C-08).
4. For Co2MnGa: error bars on the spectral figure, the complex magnitude in each normalization, the device dimensions and a heater or reference-device control (D-06, D-09).
5. A data and code archive with an identifier, the prompts and the number of human interventions per campaign (Topics 7 and 8).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: an agentic framework for autonomous characterization | established (bounded autonomy, as the paper defines it) |
| A-02: retrieval plus specialist agents | established |
| A-03: a deterministic control layer validates actions | established |
| A-07: guided by data, evaluates quality, revises plans, selects next measurements | established (in instances) |
| B-12: TaP qualification, fault recovery, trade-offs | established in part |
| C-08: TaP workflow as adaptive | established in part |
| D-14: Co2MnGa protocol adaptation, reference tests, nonlinear signal study | established |
| D-09: electronic and thermoelectric origins both remain plausible | established |
| E-01: a generalizable framework | not established |
| E-02: evidence-driven, safeguarded, closed-loop | established (for this platform) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | QUANTA as a framework for autonomous characterization | 2 | Supported | none | Medium |
| A-02 | retrieval plus specialist agents | 1 | Supported | none | Medium |
| A-03 | separate deterministic control layer | 1 | Supported | none | Medium |
| A-04 | hard limits so that the agent cannot issue out-of-envelope commands | 2 | Partially Supported | Minor | Medium |
| A-05 | human confirmation for physical interventions | 1 | Supported | none | Medium |
| A-06 | autonomous navigation with every action bounded, interpretable and traceable | 2 | Partially Supported | Minor | Medium |
| A-07 | decisions guided by incoming data | 2 | Supported | none | Medium |
| A-08 | the agent chooses what to measure to maximize information gain | 2 | Partially Supported | Minor | Medium |
| B-01 | TaP sample preparation | 1 | Supported | none | Medium |
| B-02 | Co2MnGa film preparation | 1 | Supported | none | Medium |
| B-03 | overload at 100 µA RMS | 1 | Supported | none | High |
| B-04 | the signal exceeded the input configuration | 1 | Partially Supported | Minor | Medium |
| B-05 | successful recovery of the acquisition process | 1 | Partially Supported | Minor | Medium |
| B-06 | the 3 mA gate comparison | 1 | Supported | none | Medium |
| B-07 | selects an excitation that supports a reliable resistance estimate | 2 | Partially Supported | Minor | Medium |
| B-08 | SNR of 6.81 | 1 | Supported | none | Medium |
| B-09 | the 1 mA setting is more reliably detectable | 1 | Partially Supported | Minor | Medium |
| B-10 | the shorter setting never met the precision | 1 | Partially Supported | Minor | Medium |
| B-11 | a balanced choice of acquisition time | 2 | Unsupported | Major | High |
| B-12 | qualifies conditions, recovers from faults, evaluates trade-offs (TaP) | 2 | Partially Supported | Major | Medium |
| C-01 | three features in the survey data | 1 | Supported | none | High |
| C-02 | field-even component of the transverse response | 1 | Supported | none | High |
| C-03 | the agent selects the symmetry analysis from human-defined options | 1 | Supported | none | Medium |
| C-04 | a refined field sequence is selected | 2 | Cannot Evaluate | Minor | Medium |
| C-05 | a semimetallic, potentially multicarrier picture as a candidate | 1 | Supported | none | Medium |
| C-06 | the low-temperature upturn depends on the zero-field extraction | 1 | Cannot Evaluate | Minor | Low |
| C-07 | progressive narrowing into constrained hypotheses | 2 | Partially Supported | Minor | Medium |
| C-08 | Fig. 3 as an adaptive measurement-and-analysis workflow | 2 | Partially Supported | Major | Medium |
| C-09 | TaP is a Weyl semimetal [13] | 1 | Supported | none | High |
| D-01 | large anomalous Nernst response in Co2MnGa [25] | 1 | Supported | none | High |
| D-02 | near-quadratic current scaling, exponents close to two | 1 | Supported | none | Medium |
| D-03 | the field-odd component also follows I² | 1 | Supported | none | Medium |
| D-04 | the imaginary component varies strongly and reverses sign | 1 | Supported | none | Medium |
| D-05 | evidence against the simplest transport-scaling picture | 2 | Supported | none | Medium |
| D-06 | the frequency spectra do not collapse | 1 | Partially Supported | Minor | Medium |
| D-07 | this rules out a fixed-shape frequency response | 2 | Partially Supported | Minor | Medium |
| D-08 | the conductance-basis fit is ill-conditioned | 1 | Supported | none | High |
| D-09 | both electronic and thermoelectric origins remain plausible | 2 | Supported | none | Medium |
| D-10 | each step rules out progressively simpler explanations | 2 | Partially Supported | Minor | Medium |
| D-11 | the field-sweep protocol was revised from 85 points to 25 × 6 | 1 | Supported | none | Medium |
| D-12 | the reference resistor reproduces the shift on the 20 µA range | 1 | Supported | none | Medium |
| D-13 | 200 nA was not qualified | 1 | Partially Supported | Minor | Medium |
| D-14 | adapts protocols, investigates via reference measurements, examines signals without assuming origin (Co2MnGa) | 2 | Supported | none | Medium |
| D-15 | identifies the additional controls needed | 1 | Unsupported | Minor | Medium |
| E-01 | QUANTA established as a generalizable framework | 2 | Unsupported | Critical | High |
| E-02 | evidence-driven, safeguarded and closed-loop characterization | 2 | Supported | none | Medium |
| E-03 | advances beyond predefined measurement routines | 2 | Partially Supported | Minor | Medium |
| E-04 | extends self-driving laboratory concepts toward open-ended scientific reasoning | 2 | Partially Supported | Minor | Medium |
| E-05 | the human-versus-agent quantitative comparison | 2 | Unsupported | Minor | Medium |
| E-06 | same-material path-name matches in the retrieval corpus | 1 | Supported | none | High |
| E-07 | the architecture could extend far beyond PPMS transport | 1 | Unsupported | Minor | Medium |
| E-08 | token usage totals | 1 | Partially Supported | Cosmetic | High |
| E-09 | motivation | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Arnold et al., Nat. Commun. 7, 11615 (2016), doi:10.1038/ncomms11615 | full_text | confirmed |
| C-002 | Guin et al., NPG Asia Mater. 11, 16 (2019), doi:10.1038/s41427-019-0116-z | full_text | confirmed |
| C-003 | Han et al., Nat. Commun. 11, 6167 (2020), doi:10.1038/s41467-020-19850-2 | full_text | confirmed |
| C-004 | Ma et al., Nature 565, 337 (2019), doi:10.1038/s41586-018-0807-6 | full_text | corrected (attribution narrowed in Phase 7) |
| C-005 | Boiko, MacKnight, Gomes, arXiv:2304.05332 (2023) | full_text | confirmed |
| C-006 | Szymanski et al., Nature 624, 86 (2023), doi:10.1038/s41586-023-06734-w | abstract | confirmed |

## Appendix C: Limits of this review

- The archived evidence bundle (code, run databases, raw exports, decision summaries) and the TaP refined data were not supplied; claims resting on them are Cannot Evaluate (C-04, C-06) or limited to what the figures show.
- The agent's decision records were not available, so whether each decision in the figures was made by the LLM or applied by a rule is not established.
- No benchmark standard for evaluating autonomous experiment agents was opened; the two agent-evaluation checklist items (P-28, P-29) are judgements.
- Values read off plots carry the reading uncertainties given in the phase files; the Joule-heating estimate in D-09 rests on assumed device dimensions and thermal properties and is a calculation, not a measurement.
- Refs 14, 15, 17, 20, 22, 23, 24 and 26 were not opened; refs 4, 11, 12, 18, 23, 24, 26 and 30 to 33 were not checked against a record.
- The sample was not examined beyond the paper; no author information was sought.
