# Review of "Autonomous Quantum Measurement with Agentic AI"

| | |
|---|---|
| Paper | arXiv:2610.38850, version v1 (28 Oct 2026), with the Supplementary Information in the same PDF |
| Notices on the paper | none found (arXiv listing opened 2026-12-18; no correction, retraction or expression of concern) |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 (commit 1fbbf50), unmodified |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | all |
| Human check | none |

Citation verification: all

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper presents QUANTA, an LLM-agent system that plans, runs and interprets transport measurements on a PPMS DynaCool, with a software validator between the agent and the instruments, and shows it on a TaP crystal (Figs. 2 and 3) and a Co2MnGa Hall bar (Fig. 4, SI). What holds: the system is described in unusual detail and its limits are stated openly in the SI; its logged actions (a cleared overload, withheld currents, a revised sampling plan, a reference-resistor diagnosis, and a cautious Co2MnGa test sequence that ends inconclusive) are documented, and most numbers recompute. What does not hold as written: the abstract's "generalizable framework" rests on two samples on one platform with same-material precedents in the retrieval corpus and no baseline or held-out test, and no comparison shows that the demonstrations go beyond predefined routines; the Fig. 2 calibration gates act mainly on the quadrature lock-in channel, which is larger than the sample resistance read from Fig. 3; and the TaP closed loop is shown as quoted text with no analysis output or refined data. Smaller points: the timing comparison was left unqualified, contrary to one main-text sentence, though Fig. 2d says so; and the safety layer's refusals are not counted. The single most important reason is that the capability claims are made at the level of a general framework while the evidence is a handful of logged examples with no comparison to a fixed protocol or an operator.

**In plain language.** The authors built a program, driven by an AI model, that runs low-temperature electrical measurements on two samples with a safety checker between the AI and the equipment. The examples show the AI changing settings and choosing follow-up measurements, and the authors are frank in their supplement that this is not yet a test of how general or how much better than a person it is. Several statements in the main text are stronger than the supplement supports, and a few of the calibration checks look at a signal that is probably mostly not from the sample.

## 2. What the paper establishes

- The architecture is concretely specified and internally consistent (A-01, A-02, A-03, A-04, A-05): a validator, a queue and a single worker owning the instruments, so that agent requests reach the hardware only through bounded, validated plans, with human steps for wiring and sample exchange. Its stated limits (not an emergency stop; limits are campaign choices, not demonstrated damage thresholds; the system is not an unattended scheduler) are given in the SI and make the description reliable. The autonomy claimed (E-01) is stated by the paper with its human-defined options, researcher-chosen endpoints and human physical work.
- A lock-in overload was cleared and readable data returned (B-01); the quoted numbers for the 3-mA difference and the SNR recompute from the SI inputs (B-03, B-05).
- The TaP survey shows a metallic R(T), a strong magnetoresistance of the order reported for TaP (about 1.4 to 2.1 × 10⁴ % at 2 K and 9 T read from Fig. 3, within a factor of about two because the 2-K zero-field value is read to ±50%, against 1.8 × 10⁴ % for B ⊥ I in Ref. 13; the field orientation of Fig. 3 is not stated), and a transverse response with a large field-even part, which the paper states (C-01, C-02, C-04).
- The Co2MnGa second-harmonic transverse voltage is quadratic in current (p = 2.03 ± 0.06 at 20 K and 1.98 ± 0.03 at 300 K), reverses sign in its imaginary part near 30 K, cannot be a single fixed-coefficient function of the resistance, and the [1, g, g²] fit is ill-conditioned (condition number about 4.8 × 10⁴, recomputed) (D-01, D-02, D-03, D-05). The paper's conclusion that the origin is not decided stands (D-09).
- The SI documents an agent-revised sampling plan and a well-controlled reference-resistor test showing that a 4% apparent shift tracks the current-source range (D-07, D-08).
- The SI states plainly that the TaP and Co2MnGa tests have same-material precedents in the retrieval corpus and that no held-out evaluation exists (E-07).
- Methods done well: the paper separates acquisition validity from scientific interpretation, records rejected and faulted readings, keeps requested and measured set points separate, and says what each test does not show (for example that a readable retest does not diagnose a fault).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The headline claims of a generalizable framework that goes beyond predefined routines outrun the evidence (E-03, E-04)

The abstract says the results "establish QUANTA as a generalizable framework", and the Introduction says the demonstrations show an advance "beyond predefined measurement routines". The evidence is two samples (one crystal, one film) on one PPMS rack. The SI (p. 13, 16; SI Fig. 7c) states that the retrieval corpus holds 52 TaP and 8 Co2MnGa sequences so the measurements "cannot be presented as material-held-out tests of generalization", and that the archive "does not contain a completed prespecified held-out evaluation". The Methods (p. 10) define a human-versus-agent comparison but report no result, and the Fig. 2 gates are fixed numerical rules, so a script could have produced the same decisions. The paper states the limits of the autonomy it claims (p. 2, 4, 7; SI p. 2), so the word "autonomous" (E-01) is judged Supported; the generality and the advance over routines are not. What stands: a working agent-plus-validator control system for AC transport and 2ω measurements on two samples. What would resolve it: the held-out evaluation the SI describes, on a new material and a different measurement, against a fixed-protocol baseline and a human operator, with a log classifying each decision as agent, rule or human.

#### I-2: The Fig. 2 calibration decisions rest on the quadrature channel (B-04, B-09)

The current-consistency and detectability gates are computed on Y/I, labelled "resistance" in the text. The Y/I values (about 55 to 60 µΩ at 100 K and 2 K, Fig. 2b and 2c) are several times the sample's own zero-field resistance read from Fig. 3 (about 15 µΩ at 100 K, 3.6 to 3.9 times; about 2 µΩ, uncertain by ±3 µΩ, at 2 K, at least 12 times; assuming the same sample and contacts). Within the SI alone, the 2-K run has in-phase X/I = −5.96 ± 6.99 µΩ and quadrature Y/I = 60.41 ± 5.53 µΩ (Eq. S8), so the SNR of 6.81 is the quadrature offset against its own scatter. A 4 µΩ change in Y/I between 3 mA and 1 mA therefore does not show that the in-phase resistance is current-dependent. The source range used at each current is not stated, and SI Fig. 5 shows that the programmed current can produce a range-dependent apparent 4% shift; the 7% change in Y/I is of the same order. The channel is disclosed (the axis reads Y/I; SI Eq. S4), and the SI calls the rules operational screens, but the in-phase result is not shown and the main text concludes "a reliable resistance estimate". So of the three TaP capabilities in B-09, "qualifies measurement conditions" is shown on the wrong channel, "recovers from instrument faults" is a single example whose cause is not identified, and "evaluates trade-offs" is a comparison left unqualified (B-08, Minor). What would resolve it: the in-phase X/I results for the same brackets with the source range stated.

#### I-3: The TaP closed loop is shown as text, not data (C-06; C-03 is the Minor part)

In Fig. 3 steps 3 to 6 are agent quotations and checkboxes. The text says the symmetry analysis was selected and "the resulting analysis then guides the next experiment", but no symmetrized, antisymmetrized or offset-corrected curve, no refined field sequence and no refined data are shown. The paper says plainly that the displayed curves are unprocessed (p. 4, Fig. 3 caption) and that the analyses are "follow-up analyses rather than completed processing of these curves" (p. 9), so the missing analysis output is a stated limit (C-03, Minor); the conclusion that QUANTA "progressively narrows an open-ended scientific question" through "iterative measurement, analysis and follow-up" goes past it (C-06, Major). The final answer to the user question about charge carriers is "carrier contributions remain unresolved". What would resolve it: the analysis output and refined data from the run records, and a second data-dependent iteration.

## 4. Minor and cosmetic points

- A-02: the claim that the agent "cannot directly issue commands outside a predefined safe operating envelope" is supported as a design statement (Methods p. 9; SI Fig. 3, Table 1); no refusal count or fault-injection test is reported, and the SI states that the envelope is a campaign choice, "not a demonstrated sample-safe limit", and that source-off attempts "do not constitute an emergency stop".
- B-08: the sentence that the system selects "an acquisition time that is sufficiently long for reliable statistics" is contradicted by the SI ("neither a timing setting nor a net time saving was qualified"); Fig. 2d says "faster timing not qualified", so the limit is disclosed on the same page.
- C-03: the selection of an analysis is shown; its output and the refined data are not (see I-3).
- B-02: the overload was instrumental but "range problem" is narrower than the SI allows; at 100 µA the expected sample signal is about 10 nV, so a signal at least 10³ larger overloaded the input, and the retest readings (about 0 to −50 nV, mean negative) are at noise level.
- B-06: the SNR for 1 mA is not given; the SNR used is the quadrature-dominated one.
- B-07: "30 tested windows" counts both time constants; the 18 windows at 1 s all missed the target.
- C-05: the "apparent low-temperature upturn" is not visible in the zero-field data of Fig. 3 and its extraction is not shown (Cannot Evaluate).
- D-04: "rules out" is stronger than Fig. 4's "A fixed shape is challenged"; the frequency ratios carry no error bars and the odd part uses the −1 T channel that failed the drift check.
- D-06: "plausible" for an intrinsic nonlinear Hall origin has no symmetry argument or heating estimate behind it, and an ordinary heating-modulated alternative is untested: in Fig. 4 the sign change of Im V_xy^2ω (about 30 K) and the minimum of Re V_xx (about 30 to 35 K) coincide, which is what dρ/dT-modulated transverse signals would do (observation; mechanism speculative).
- E-05, E-06: the extension to other platforms is untested, and the human-versus-agent comparison in the Methods is a design with no results.
- E-08: conservatism is shown in two examples only.
- F-03 (cosmetic): the token total should read about 2.82 billion, not 2.75 billion (SI Fig. 8).
- F-04: no data or code availability statement; the model is named without version or settings.
- Wording: SI Fig. 7c refers to "four manuscript examples" (CrSBr and bilayer graphene appear with zero matches) though the manuscript shows two; the R span "3.28%" in Fig. 4 A4 against a plot that ends near 250 K and spans about 2.7%; Ref. 16 is printed "H"ase".
- Fig. 3 asymmetry: the field-even part of the transverse resistance at 2 K (about −6 mΩ) is about 15 to 20 times the longitudinal resistance at 9 T (0.29 to 0.42 mΩ) and the longitudinal curves are visibly asymmetric; the paper does not discuss the cause. Ref. 13 shows current jetting distorting the longitudinal magnetoresistance of TaP for B ∥ I, but the field orientation of Fig. 3 is not stated (see C-02).

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

Refs. 13, 25 and 34 were read in full (deep-dives in 04_references). Ref. 13 (Arnold et al.) supports the paper's use (Supports) and gives a benchmark transverse magnetoresistance that the TaP data match in order of magnitude if Fig. 3 is a perpendicular-field measurement; Phase 7 corrected the first deep-dive's description of it, which had over-stated what the source says about current jetting (it concerns B parallel to I). Ref. 25 (Guin et al.) supports a large anomalous Nernst response in Co2MnGa, in bulk single crystals; the paper applies it to a 30 nm film (Supports in part). Ref. 34 (Han et al.) describes the TaP crystal growth the sentence points to (Supports). The records of 30 references with identifiers all match as cited (Ref. 28's record has one word of its title changed, "inorganic" for "novel", by a correction notice that Phase 7 opened; it is background only). Ma et al. (arXiv:1809.09279), not cited by the paper, was opened as the standard second-harmonic protocol. Vendor documents (Refs. 23, 24), the book (Ref. 11) and the 1958 paper (Ref. 12) were not checked.

## 7. Methods

Sound: separation of acquisition validity from interpretation; candid statement of what each test does not show; raw-data transparency in Fig. 3; the corpus-leakage audit; the reference-resistor control; most numbers recompute. Gaps: gates applied to the quadrature channel (Topic 1); current normalization to the programmed value with no range statement for TaP (Topic 2); uncertainties from three degrees of freedom and two traces (Topic 3); no TaP geometry or carrier analysis (Topic 4); no heating estimate, symmetry argument or error bars for the Co2MnGa tests (Topic 5); no baseline or ablation (Topic 6); untested safety layer (Topic 7); no availability statement (Topic 8).

## 8. What would settle the open questions

Smallest set that would resolve the Major findings, most decisive first:
1. A prespecified held-out evaluation with a fixed-protocol and human-operator baseline, as described in SI Sec. 6 and p. 10 (I-1).
2. For TaP, the in-phase X/I and quadrature Y/I side by side for the 1-3-1 and 1-0.5-1 mA brackets with the source range stated and a reference-resistor check (I-2).
3. The symmetry and offset analysis output, the refined field sequence and its data, and a second data-dependent iteration for TaP (I-3).

Also: a completed qualification of one timing setting; a fault-injection test of the validator with refusal counts and the agent's SSH permissions; the field orientation of the TaP sample; Co2MnGa Hall-bar geometry and a heating estimate; error bars on the frequency ratios; the field-angle and lead-interchange tests mentioned in the Methods; a test of whether the sign change of the 2ω transverse voltage follows the minimum of Rxx(T); a public archive and the model version.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: a separate deterministic layer validates instrument actions | established |
| A-02: the agent cannot issue out-of-envelope commands | established |
| B-09: TaP: qualifies conditions, recovers from faults, evaluates trade-offs | established in part |
| D-07: adapts field-sweep protocols | established |
| D-08: investigates unexpected responses through reference measurements | established |
| D-09: examines nonlinear signals without assuming their origin | established |
| E-01: a framework for autonomous characterization | established |
| E-02: evaluates quality, revises plans, selects subsequent measurements | established |
| E-03: a generalizable framework | established in part |
| E-04: advances characterization beyond predefined routines | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | A separate deterministic control layer validates instrument actions. | 1 | Supported | none | Medium |
| A-02 | Importantly, it also enforces deterministic safety constraints lear… | 2 | Supported | none | Medium |
| A-03 | Throughout the whole process, human confirmation remains required f… | 1 | Supported | none | High |
| A-04 | Measurement decisions, actions and results are recorded to ensure t… | 1 | Supported | none | Medium |
| A-05 | QUANTA employs retrieval-augmented generation (RAG)22 to access sci… | 1 | Supported | none | Medium |
| B-01 | The repeated measurement returned 12 readable values, which were re… | 1 | Supported | none | High |
| B-02 | interpreted the event as an instrumental range problem rather than… | 1 | Partially Supported | Minor | Medium |
| B-03 | the 3-mA run differed from the subsequent 1-mA return by 4.157 µΩ,… | 1 | Supported | none | High |
| B-04 | In this way, the agent automatically selects an excitation that pre… | 2 | Partially Supported | Major | Medium |
| B-05 | This yields a signal-to-noise ratio of 6.81 below the acceptance th… | 1 | Supported | none | High |
| B-06 | QUANTA therefore retained the 1 mA setting, which provided a more r… | 1 | Partially Supported | Minor | Medium |
| B-07 | The shorter setting did not reach the required precision in any of… | 1 | Partially Supported | Minor | High |
| B-08 | This test allows the system to balance measurement speed against da… | 2 | Contradicted | Minor | High |
| B-09 | In the non-magnetic Weyl semimetal TaP, QUANTA qualifies measuremen… | 2 | Partially Supported | Major | Medium |
| C-01 | The measurements reveal three immediate features (Fig. 3, right pan… | 1 | Supported | none | Medium |
| C-02 | The transverse response contains a substantial field-even contribut… | 1 | Supported | none | High |
| C-03 | The agent therefore selects field-symmetry and offset analysis from… | 2 | Partially Supported | Minor | Medium |
| C-04 | The metallic temperature trend, strong field dependence and nonline… | 1 | Supported | none | Medium |
| C-05 | the apparent low-temperature upturn depends on the zero-field extra… | 1 | Cannot Evaluate | Minor | Low |
| C-06 | QUANTA progressively narrows an open-ended scientific question into… | 2 | Unsupported | Major | Medium |
| D-01 | Current sweeps over the measured range show near-quadratic scaling… | 1 | Supported | none | Medium |
| D-02 | the imaginary component of the transverse second-harmonic voltage v… | 1 | Supported | none | Medium |
| D-03 | QUANTA therefore treats the temperature dependence as evidence agai… | 1 | Supported | none | Medium |
| D-04 | This rules out a simple picture in which temperature merely rescale… | 2 | Partially Supported | Minor | Medium |
| D-05 | The resulting fit is therefore strongly ill-conditioned: very diffe… | 1 | Supported | none | High |
| D-06 | QUANTA cannot reliably separate the candidate contributions from th… | 2 | Partially Supported | Minor | Medium |
| D-07 | it adapts field-sweep protocols | 1 | Supported | none | Medium |
| D-08 | investigates unexpected responses through reference measurements | 1 | Supported | none | Medium |
| D-09 | examines nonlinear Hall signals without assuming their microscopic… | 2 | Supported | none | Medium |
| E-01 | an agentic artificial intelligence (AI) framework for autonomous qu… | 2 | Supported | none | Medium |
| E-02 | Guided by incoming data, QUANTA evaluates measurement quality, revi… | 2 | Supported | none | Medium |
| E-03 | These results establish QUANTA as a generalizable framework for evi… | 3 | Partially Supported | Major | High |
| E-04 | These demonstrations show how agentic AI can advance quantum-materi… | 3 | Partially Supported | Major | Medium |
| E-05 | The same architecture of QUANTA could extend far beyond PPMS-based… | 1 | Unsupported | Minor | High |
| E-06 | A quantitative comparison defines the same starting information, sa… | 1 | Unsupported | Minor | Medium |
| E-07 | The TaP and Co2 MnGa measurements therefore have direct same-materi… | 1 | Supported | none | High |
| E-08 | QUANTA is deliberately conservative when the available measurements… | 1 | Partially Supported | Minor | Medium |
| F-01 | The TaP sample was prepared according to Ref.34 | 1 | Supported | none | Medium |
| F-02 | Co2 MnGa exhibits a large anomalous Nernst response from the therma… | 1 | Supported | none | Medium |
| F-03 | The recorded usage totaled approximately 2.75 billion tokens, of wh… | 1 | Partially Supported | Cosmetic | High |
| F-04 | The archived evidence bundle preserves the control software, deploy… | 1 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Arnold et al., Nat. Commun. 7, 11615 (2016) | full_text | corrected |
| C-002 | Guin et al., NPG Asia Mater. 11, 16 (2019) | full_text | confirmed |
| C-003 | Han et al., Nat. Commun. 11, 6167 (2020) | full_text | confirmed |
| C-004 | Ma et al., arXiv:1809.09279 (2018) | full_text | confirmed |

## Appendix C: Limits of this review

- The "archived evidence bundle" (run databases, software, structured decision records) was not supplied. The Fig. 3 steps 3 to 6 and the structured decision summaries could be checked only as quoted in the paper.
- Whether Fig. 2 and Fig. 3 use the same crystal and voltage contacts is not stated; the comparison of the Y/I values with the zero-field resistance assumes they do (the SI Eq. S8 comparison of X/I with Y/I does not). The field orientation of Fig. 3 is not stated either.
- The Co2MnGa Hall-bar geometry is not given, so no heating or Nernst estimate could be made.
- The symmetry statement about intrinsic nonlinear Hall transport in cubic Heusler films in D-06 is the reviewer's recollection and was not verified.
- The vendor documents (Refs. 23, 24) and the published version of Ma et al. were not opened. Reading of values from plots has the uncertainties stated in 00_extraction.md and the claim blocks.
- Fig. 1 and the SI schematics (SI Fig. 1 to 3, 6) were viewed as schematics and not evaluated further.
- No supplementary item that a headline claim depends on was available other than the run records above.
