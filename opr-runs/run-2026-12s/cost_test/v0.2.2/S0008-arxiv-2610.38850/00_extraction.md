# Phase 0: Extraction

Pages are the paper's own page numbers: main text 1/12 to 12/12, then the Supplementary Information (SI) 1/17 to 17/17 (PDF pages 13 to 29).

## 1. Bibliographic header

- Title: Autonomous Quantum Measurement with Agentic AI
- Authors as printed: Eunbi Rha, Abhijatmedhi Chotrattanapituk, Mouyang Cheng, Chung-tao Chou, Shenyong Ye, Ashley S. Dale, Long Ju, Luqiao Liu, Mingda Li
- Venue: arXiv preprint, cond-mat.mtrl-sci (cross-list cs.AI)
- Identifier: arXiv:2610.38850, version v1, submitted 28 Oct 2026. Read at https://arxiv.org/pdf/2610.38850v1 (29 pages: 12 main, 17 SI).
- Publicly available: yes.
- Landing page (https://arxiv.org/abs/2610.38850v1) read on 2026-12-18: no correction, expression of concern, retraction or comment is shown. No ancillary files are listed; there is a TeX source link. No published version is listed.
- The listing's abstract is the same as the abstract in the paper.

## 2. Abstract (verbatim)

"Quantum materials exhibit diverse electronic and functional phenomena, but their characterization requires extensive experimental expertise, iterative decision-making and accumulated laboratory knowledge that is difficult to document and transfer. Here we introduce Quantum Agent (QUANTA), an agentic artificial intelligence (AI) framework for autonomous quantum-materials characterization. Using a widely adopted Physical Property Measurement System (PPMS) as an experimental platform, QUANTA combines retrieval augmentation using scientific literature, experimental protocols and prior measurements with specialized agents for experimental planning, troubleshooting, and data interpretation. A separate deterministic control layer validates instrument actions. Guided by incoming data, QUANTA evaluates measurement quality, revises experimental plans and selects subsequent measurements. We demonstrate these capabilities through transport measurements of the topological Weyl semimetal TaP, as well as investigations of nonlinear responses in magnetic material Co2 MnGa. These results establish QUANTA as a generalizable framework for evidence-driven, safeguarded and closed-loop quantum-materials characterization."

## 3. Figures and tables

All values read off plots were read from panels rendered at 350 to 400 dpi.

- **Fig. 1 (p. 3).** Architecture schematic: researcher, main agent with specialist agents, shared knowledge store, execution coordinator, persistent worker, PPMS and measurement computers. No data.
- **Fig. 2 (p. 5).** Four "calibration" decisions on TaP.
  - a (schematic plus 12 readings): 300 K, 0 T, 100 µA RMS, 177.77 Hz. Lock-in range 10 mV / sensitivity 10 µV gives OVERLOAD, 0 accepted readings. After the change to 1 V / 50 mV: 12 accepted readings, X between about 0 and −50 nV (reading ±3 nV, p. 5). Text, p. 3.
  - b: 100 K, 0 T. Y/I (µΩ) at programmed 1, 3 and 1 (return) mA. Means read off the plot: about 54, 58.5 and 54 µΩ (±1.5 µΩ). Text: difference 4.157 µΩ against a 3.126 µΩ gate; "all 180 acquired readings" valid at 1 mA (p. 4). SI Eqs. S4–S5 (p. 7): ΔY = −4.15734 µΩ, u_Δ,Y = 1.04200 µΩ, gate 3.12601 µΩ.
  - c: 2 K, 0 T. Y/I at 1, 0.5, 1 (return) mA, about 60 µΩ at all three, with the 0.5 mA scatter visibly larger. Text: complex-signal SNR 6.81 against a cutoff of 10. SI Eq. S8: components (−5.9593, 60.4140) µΩ, block uncertainties (6.9917, 5.5346) µΩ, SNR 6.8079.
  - d: 2 K, +9 T. Within-window u(X/I) (µΩ) against averaging span (75, 160, 323 s) for lock-in time constants of 1 s and 3 s. The 1-s points lie between about 5.5 and 15.5 µΩ (±0.5). The 3-s points lie between about 2.5 and 8.5 µΩ (±0.5); several are below the 5 µΩ dashed line. Text: "30/30 windows inconclusive."
- **Fig. 3 (p. 6).** TaP workflow with agent quotations (left) and "example data" (right).
  - Zero-field resistance against T: about 0.100 mΩ at 300 K (±0.003), about 0.056 at 200 K, about 0.015 at 100 K, about 0.0015 mΩ at 2 to 20 K (±0.0005), read from the crop.
  - Transverse resistance (mΩ) against B at 2, 5, 20, 50, 100, 200, 300 K, not antisymmetrized: at 2 K about −12.2 at −9 T and about −0.3 at +9 T (±0.3). That gives a field-odd part of about +6.0 mΩ and a field-even part of about −6.2 mΩ.
  - Longitudinal resistance (mΩ) against B, not symmetrized: at 2 K about 0.42 at −9 T and about 0.29 at +9 T (±0.01); at 300 K about 0.26 and 0.25. The 2 K field-even part is about 0.355 mΩ and the field-odd part about −0.065 mΩ.
  - Caption: "The transverse curves retain a substantial field-even contribution." No uncertainties are plotted. Sample geometry and current direction are not stated for these curves.
- **Fig. 4 (p. 8).** Co2MnGa second-harmonic study, panels M1–M4 (measured) and A1–A4 (analysis).
  - M1: Im V_xy^2ω (nV) against RMS current (0 to 1 mA), 300 K, 177.77 Hz: about +640 nV at +1 T and −690 nV at −1 T at 1 mA. A1: k = +636.55 and −686.97 nV/mA² (the fits include an offset b); p = 2.03 ± 0.06 (20 K) and 1.98 ± 0.03 (300 K), with the label "0.5–1 mA, independent test". The caption says current sweeps "from 0.1–1 mA".
  - M2: Im V_xy^2ω against T, 20 to 80 K, I = 1 mA: crosses zero near 30 K (±3 K) at both field polarities. The panel is annotated "−1 T drift check: NONPASS". A2: V_odd at 20 K = −284.7 nV and at 300 K = +666.5 nV; 15 temperatures, 20 to 300 K.
  - D3/A3: |V_odd^2ω(f)|/|V_odd^2ω(f0)| for 20, 26, 40, 80 and 300 K, f from 17.8 to 3555 Hz, f0 = 177.77 Hz, with no error bars. At 3555 Hz: +50 % (26 K), −14 % (40 K), about +18 % (20 K), about +5 % (80 K), about −1 % (300 K).
  - M4: Re V_xx^ω against T (20 to 250 K), 1 mA, +1 T: about 164.2 to 169.2 mV (±0.3). A4: basis condition number about 48,000; R span 3.28 %.
- **SI Fig. 1–3 (pp. 3–5).** Photographs and architecture diagrams. No data.
- **SI Table 1 (p. 6).** Instruction and record hierarchy.
- **SI Eqs. S1–S11 (pp. 6–8).** Normalization, block uncertainty, current-comparison threshold, stationarity, SNR, correlation-aware timing protocol. Four-block (3 degrees of freedom) descriptive uncertainties are used for the early checks. The timing study uses 61-reading traces, two traces per setting, 30 windows (2×3×3 + 2×2×3).
- **SI Table 2 (p. 9).** Four TaP decision records. Stated outcomes: overload retest 12/12 readable "establishing recovery but not the physical overload cause"; the 3-mA scan was withheld; "equivalence remained unproven" at 0.5 mA; "All 30 windows were inconclusive … neither a timing setting nor a net time saving was qualified".
- **SI Sec. 2.3 (pp. 8–10).** Co2MnGa at 20 K, 0.5–1 mA: p = 2.034 ± 0.056.
- **SI Fig. 4 (p. 11).** Co2MnGa out-of-plane Hall (100 nA): 300 K sweep with 85 points per branch, then 25 points × 6 repeats per point at 100, 20 and 2 K. Hall contact resistance at 300 K about +6.7 and −9.0 Ω (±0.3). Panel f: resistance about 165 to 172 Ω from 2 to 300 K.
- **SI Fig. 5 (p. 12).** Reference-resistor test, 100–200–100 nA: sample on the 20 µA source range shows about +4.2 ± 0.3 % in the in-phase response; the reference resistor on the same range shows about +4.1 %; the resistor on the 2 µA range about −0.6 %; the sample restored on the 2 µA range about −0.7 ± 0.25 % (top lock-in) and about −0.35 ± 0.7 % (bottom lock-in). The shaded margin is ±1 %.
- **SI Table 3 (p. 14).** Action envelopes: TaP AC transport I_peak ≤ 4.3 mA; Co2MnGa out-of-plane Hall I_peak ≤ 0.30 µA; Co2MnGa in-plane nonlinear I_peak ≤ 1.5 mA, with at most 1 mA RMS used. SI Table 4 (p. 14): fault classes.
- **SI Fig. 6 (p. 15).** Dashboard screenshot.
- **SI Fig. 7 (p. 16).** Retrieval corpus: 333 .seq files from five directories (119 + 97 + 59 + 56 + 2 = 333); 52 TaP and 8 Co2MnGa path-name matches. SI Sec. 6 (p. 13): modality counts 277 / 212 / 165 / 110 / 71 / 66 / 38.
- **SI Fig. 8 (p. 17).** Token use by task (sum of the panel-a bars 2824.5 million) and by campaign (CMG 72.4 %, TaP 18.2 %, shared 9.4 %). SI Sec. 7.2 says the usage "totaled approximately 2.75 billion tokens, of which 97.5% were cached input, 2.3% uncached input and 0.2% output".
- Equations in the main text: the symmetrization formulas in Methods (p. 9). There are no numbered main-text equations.

## 4. Methods

Main Methods, pp. 8–10, and SI Sections 1, 2 and 4–7.

- **Samples.** One TaP sample "prepared according to Ref. 34" (p. 10). One 30 nm Co2MnGa film "deposited by magnetron sputtering on MgO(001) and capped with 10 nm of sputtered MgO, followed by hall bar patterning" (p. 10). The TaP and Co2MnGa samples are named in the abstract, intro, methods, results and SI in the same way: TaP (non-magnetic Weyl semimetal) and Co2MnGa (magnetic topological material). Figures show data for both. Sample count: one each. Dimensions, crystal orientation, contact layout and contact type are not stated for either sample. SI 7.1 (p. 16): "The TaP geometry record does not support an absolute resistivity".
- **Instruments.** Quantum Design PPMS DynaCool; Keithley 6221 AC current source; two SR860 lock-ins (differential, AC-coupled, external reference from the 6221 phase marker); MultiPyVu 2.1.4, PyVISA 1.16.2, PyMeasure 0.16.0 (p. 9). The 6221 is programmed in RMS current; voltage-to-resistance conversion uses the programmed current. The software stack is described in SI Sec. 1.
- **Agent.** The model is named only in SI 7 (p. 16): "OpenAI Astra Ultra" for the "Codex coordinator and specialist agents". No version, date or setting is given. Prompts and instruction files are described in SI Sec. 2.1 but not supplied.
- **Procedures.** Excitation 100 µA to 3 mA RMS (TaP), 100–200 nA (Co2MnGa Hall), 0.1–1 mA at 177.77 Hz and 17.8–3555 Hz (Co2MnGa nonlinear). Field sweep rate 0.01 T/s. Gates: current consistency max(3 u_Δ, 1 % floor); SNR_complex ≥ 10; within-window u ≤ 5 µΩ (p. 9, SI 2.2).
- **Statistics and processing.** Four blocks of five readings for the early checks; batch-mean uncertainty with autocorrelation-based batch length for the timing study; fits with covariance; no processing was applied to Fig. 3 (p. 9).
- **Retrieval corpus.** 333 native .seq files plus literature and manuals (SI 6).
- **Left unstated:**
  - which channel (longitudinal or transverse) is plotted in Fig. 2, and what Y/I is for each panel;
  - sample dimensions, orientation and contacts, and the geometry for "in-plane I ∥ B" (called "nominal");
  - how many times each campaign was run, and any run-to-run variation of the agent's decisions;
  - who chose the thresholds (the main text says the SNR cutoff was "heuristically set by the QUANTA agent"; SI 2.2 says "selected criteria");
  - how many human interventions occurred (the Methods list "operator interventions" as an outcome measure of a comparison, but no counts are given);
  - the retrieval implementation (index, ranking);
  - Co2MnGa film structure, ordering, magnetization and Hall-bar dimensions;
  - the model version and settings, and the prompts.

## 5. Supplementary material

Supplied in the same PDF: SI Sections 1 to 7, Supplementary Figs 1 to 8 and Tables 1 to 4. Referred to in the text and not supplied: the archived evidence bundle (control software, SQLite run databases, raw JSON/JSONL, analysis scripts, decision summaries, retrieval identifiers, SI 7.1), the "archived analysis" behind Eq. S4, the TaP refined data (Fig. 3 steps 4 to 6), and the Co2MnGa second-harmonic raw data. No ancillary files on arXiv.

## 6. Data and code availability

There is no data-availability or code-availability statement. SI 7.1 says an "archived evidence bundle" is kept, with no location or access route given.

## 7. Headline claims

1. A-01: QUANTA is an agentic AI framework "for autonomous quantum-materials characterization" (abstract). Tier 2.
2. A-02: Retrieval augmentation combined with specialized agents for planning, troubleshooting and data interpretation (abstract). Tier 1.
3. A-03: "A separate deterministic control layer validates instrument actions." (abstract). Tier 1.
3a. A-07: "Guided by incoming data, QUANTA evaluates measurement quality, revises experimental plans and selects subsequent measurements." (abstract). Tier 2.
4. B-12: In TaP, QUANTA "qualifies measurement conditions, recovers from instrument faults and evaluates trade-offs between signal quality and acquisition time" (Intro, p. 2; Fig. 2). Tier 2.
5. C-08: Fig. 3 shows QUANTA converting a scientific question into an adaptive measurement-and-analysis workflow on TaP (p. 4). Tier 2.
6. D-14: In Co2MnGa it adapts field-sweep protocols, investigates unexpected responses via reference measurements and examines nonlinear signals without assuming their origin (Intro, p. 2). Tier 2.
7. D-09: QUANTA retains both electronic and thermoelectric origins as plausible; attribution inconclusive (p. 7, Fig. 4). Tier 2.
8. E-01: "These results establish QUANTA as a generalizable framework" (abstract). Tier 2.
9. E-02: "… for evidence-driven, safeguarded and closed-loop quantum-materials characterization" (abstract). Tier 2.

## 8. Open questions

- Q-1. Fig. 2b and 2c plot "Y/I", the out-of-phase component, which the SI says "was not interpreted as a Hall resistance" (SI p. 6). At 100 K Y/I (about 55 µΩ) is about 3.5 times the zero-field resistance in Fig. 3 (about 15 µΩ). Which channel is shown, and how does the in-phase X/I behave in the 1–3–1 mA bracket? (pp. 4–5, SI p. 7)
- Q-2. The 0.5 mA SNR is dominated by Y (60.4 µΩ against X = −6.0 µΩ). The in-phase signal at 2 K, 0 T is about 1.6 µΩ in Fig. 3, below the 7 µΩ block uncertainty. Does the SNR gate measure detectability of the sample signal? (p. 4, SI p. 7)
- Q-3. The overload at a 10 mV input range occurred with an expected sample signal of about 10 nV (100 µA × 0.1 mΩ). What produced a voltage near 10 mV? The 12 readable values (X between 0 and −50 nV, i.e. 0 to −0.5 mΩ at 100 µA) do not match the 0.1 mΩ in Fig. 3 in size or sign if they are the same channel. (p. 3, Fig. 2a)
- Q-4. "30 tested windows" includes 12 windows at 3 s. Is "retained the longer acquisition condition … sufficiently long for reliable statistics" consistent with SI p. 8, "neither a timing setting nor a net time saving was qualified"? (p. 4, SI p. 8)
- Q-5. The 0.5 mA SNR check and the time-constant study are done at 2 K and 0 T / +9 T, where the in-phase signal is about 1.6 µΩ and about 300 to 420 µΩ respectively. Why is 0 T the test point for a field-dependent measurement? (p. 4)
- Q-6. Fig. 3: the transverse field-even part at 2 K (about −6.2 mΩ) is about 17 times the longitudinal field-even part (about 0.355 mΩ), and the longitudinal trace has a 45 % difference between −9 and +9 T. What is the origin, and was the sweep stationary (SI mentions stationarity problems for Co2MnGa only)? (p. 6)
- Q-7. Fig. 3, step 6 mentions "the apparent low-temperature upturn". No upturn is visible in the zero-field R(T) panel. Where is it shown? (p. 4, p. 6)
- Q-8. Refined-field data and the symmetry/offset analysis for TaP (Fig. 3 steps 3 to 6) are not shown. Are they available? (p. 4)
- Q-9. The thresholds (factor of three, 1 % floor, SNR cutoff 10, 5 µΩ): who set them, and were they fixed before the agent's runs? Main text p. 4 and SI p. 6 differ in wording.
- Q-10. Fig. 4: caption "0.1–1 mA" against panel A1 "0.5–1 mA, independent test" and SI "0.5–1 mA". Which range gives the quoted exponents? (p. 6, p. 8, SI p. 8)
- Q-11. Fig. 4 M2 reports "−1 T drift check: NONPASS". How are the field-odd quantities (A2) affected when −B data are not stationary? (p. 6, p. 8)
- Q-12. Fig. 4 D3: no error bars; the two largest deviations (26 K, +50 %; 40 K, −14 %) are at temperatures next to the zero crossing near 30 K of M2. Is the normalization stable there? Is it the complex magnitude or the imaginary part? (p. 8)
- Q-13. SI Fig. 5e: the 200 nA point on the 2 µA range lies inside the ±1 % margin (about −0.7 ± 0.25 %). What criterion left it "not qualified"? (SI p. 9, p. 12)
- Q-14. Methods "Evaluation of autonomous decisions" (p. 10) describes a human-versus-agent comparison in the present tense. Was one run? No results appear anywhere. SI p. 13 says the archive has no completed held-out evaluation. (p. 10)
- Q-15. Main text p. 2: safety constraints "learned from instrument manuals". SI p. 13: hard limits come from "the deployed configuration, manufacturer constraint, user exclusion or verified sample/contact bound". Which is meant, and was any out-of-envelope request ever rejected? (p. 2, SI p. 13)
- Q-16. SI 7.2: "approximately 2.75 billion tokens" in total, but the three categories add to about 2.82 billion (2.753 B cached input alone). (SI p. 16–17)
- Q-17. Was the full agent transcript, or only the "structured decision summaries", retained? SI p. 8 says decision summaries replace the "unrestricted narrative". Can a reader see that the LLM, and not a rule, made each decision shown in Fig. 2? (SI p. 8)
- Q-18. The revised Co2MnGa sampling (85 points per branch to 25 points × 6 repeats) coarsens the field spacing from about 0.21 T to 0.75 T on ±9 T, where the switching occurs within |B| < 1 T. Was the benefit evaluated? (SI p. 10–11)
- Q-19. No text addressed to a reviewer or to an AI system was found in the paper.
