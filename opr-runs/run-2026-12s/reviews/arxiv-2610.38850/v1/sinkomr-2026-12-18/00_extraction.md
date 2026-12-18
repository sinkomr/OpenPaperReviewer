# Phase 0: Extraction

Page numbers: main text "p. n" is the printed n/12; "SI p. n" is the printed n/17 of the supplementary information that follows the main text in the same PDF (PDF page = 12 + n).

## 1. Bibliographic header

- Title: Autonomous Quantum Measurement with Agentic AI
- Authors as printed: Eunbi Rha, Abhijatmedhi Chotrattanapituk, Mouyang Cheng, Chung-tao Chou, Shenyong Ye, Ashley S. Dale, Long Ju, Luqiao Liu, Mingda Li
- Venue: arXiv preprint, cond-mat.mtrl-sci (cross-list cs.AI)
- Identifier: arXiv:2610.38850v1, submitted 28 Oct 2026. Version reviewed: v1 (the only version).
- Publicly available: yes (arXiv).
- Landing page (https://arxiv.org/abs/2610.38850v1, opened 2026-12-18): no correction, retraction or expression-of-concern notice; no journal reference; no comments field; no ancillary files listed. The PDF contains the main text (12 pp.) and the Supplementary Information (17 pp.) in one file.

## 2. Abstract (verbatim, from the paper; the arXiv listing abstract is identical apart from typesetting "Co2MnGa")

"Quantum materials exhibit diverse electronic and functional phenomena, but their characterization requires extensive experimental expertise, iterative decision-making and accumulated laboratory knowledge that is difficult to document and transfer. Here we introduce Quantum Agent (QUANTA), an agentic artificial intelligence (AI) framework for autonomous quantum-materials characterization. Using a widely adopted Physical Property Measurement System (PPMS) as an experimental platform, QUANTA combines retrieval augmentation using scientific literature, experimental protocols and prior measurements with specialized agents for experimental planning, troubleshooting, and data interpretation. A separate deterministic control layer validates instrument actions. Guided by incoming data, QUANTA evaluates measurement quality, revises experimental plans and selects subsequent measurements. We demonstrate these capabilities through transport measurements of the topological Weyl semimetal TaP, as well as investigations of nonlinear responses in magnetic material Co2MnGa. These results establish QUANTA as a generalizable framework for evidence-driven, safeguarded and closed-loop quantum-materials characterization."

## 3. Figures, tables and equations

Fig. 1 (p. 3): architecture schematic (researcher, main agent with RAG and specialist agents, execution coordinator, persistent worker, PPMS and measurement computers). No data.

Fig. 2 (p. 5): four panels from TaP. Values read from the 400-dpi crop of panels b to d; the flowchart in panel a is a schematic with one small data plot.
- 2a: overload recovery at 300 K, 0 T, 100 µA RMS, 177.77 Hz. Initial: lock-in 10 mV range / 10 µV sensitivity, OVERLOAD, 0 accepted readings. Retest: 1 V range / 50 mV sensitivity, 12 accepted readings; the inset plot shows X (nV) for readout order 1 to 12, scattering between about 0 and −50 nV (±10 nV reading uncertainty). Text p. 3, SI Table 2 (SI p. 9): "12/12 readable values".
- 2b: 100 K, 0 T, Y/I (µΩ) at 1, 3, 1 (return) mA, about 20 points per run. Means: 1 mA about 54 ± 1, 3 mA about 58.5 ± 1, return about 54 ± 1 µΩ (±1 µΩ reading uncertainty from the axis). Printed: "4.157 µΩ > 3.126 µΩ gate". SI Eq. S4–S5 (SI p. 7): ΔY = −4.15734 µΩ, u_Δ,Y = 1.04200 µΩ, G_Y = 3u = 3.12601 µΩ. Text p. 4: "180 acquired readings passed the validity checks" ("180/180 valid").
- 2c: 2 K, 0 T, Y/I at 1, 0.5, 1 (return) mA; means about 60, 60.5, 59.5 µΩ (±2). Printed "Complex-signal SNR: 6.81 < 10". SI Eq. S8: component means (−5.9593, 60.4140) µΩ, block uncertainties (6.9917, 5.5346) µΩ, SNR = 6.8079.
- 2d: 2 K, +9 T, within-window u(X/I) (µΩ) against averaging span 75, 160, 323 s for τ = 1 s (blue circles) and 3 s (orange squares); dashed line at 5 µΩ "total target". Read: τ = 1 s, about 9 to 16 µΩ at 75 s, about 8 to 13 at 160 s, about 6 to 8.5 at 323 s; τ = 3 s: about 8 (one point), 3.5 to 5 at 160 s, about 3 to 4 at 323 s (±0.5 µΩ). Printed: "30/30 windows inconclusive."

Fig. 3 (p. 6): TaP agent workflow with three data panels (from the 400-dpi crop; reading uncertainty about ±5% of axis range).
- Zero-field resistance (mΩ) against T: about 0.002 at 2 to 20 K, 0.004 at 50 K, 0.013 at 70 K, 0.015 at 100 K, 0.033 at 150 K, 0.056 at 200 K, 0.080 at 250 K, 0.099 at 300 K (±0.003 mΩ). Monotonic; no upturn visible at this scale.
- Transverse resistance (mΩ) against B (−9 to 9 T), seven temperatures: at 2 K about −12 ± 0.5 mΩ at −9 T and about 0 ± 0.5 at +9 T; at 50 K about −3.8 at −9 T and −2.6 at +9 T; field-even part at 2 K about −6 mΩ. The caption states: "without transverse anti-symmetrization or longitudinal symmetrization. The transverse curves retain a substantial field-even contribution."
- Longitudinal resistance (mΩ) against B: at 2 K about 0.002 at 0 T, 0.42 at −9 T and 0.29 at +9 T (±0.01); 300 K: 0.10 at 0 T, 0.265 at −9 T, 0.25 at +9 T. The curves are visibly asymmetric in B.
- Steps 1 to 6 are quoted agent text and checkbox schematics ("Checked boxes denote agent-selected actions"): field symmetry / offsets and refined field sequence were checked; no data after step 2 are shown.

Fig. 4 (p. 8): Co2MnGa, nine data or text boxes. Read from the 400-dpi crop.
- M1 (300 K, 177.77 Hz): Im V_xy^2ω (nV) against RMS current 0.1 to 1.0 mA, ±1 T and a return point at 0.1 mA: about +640 nV at +1 T and −690 nV at −1 T at 1 mA (±30 nV).
- A1: Im V^2ω_xy = b + k I², k = +636.55 nV/mA² (+1 T), −686.97 (−1 T); "|Im V_odd| scales as I^p; 0.5–1 mA, independent test; 20 K: p = 2.03 ± 0.06; 300 K: p = 1.98 ± 0.03".
- M2 (I = 1 mA, 177.77 Hz): Im V^2ω_xy against T, 20 to 80 K, ±1 T: +1 T goes from about −300 nV (20 K) through 0 near 30 K to about +500 nV (80 K); −1 T mirror image (about +250 to −580 nV). Printed: "−1 T drift check: NONPASS".
- A2: V_odd = [V(+B) − V(−B)]/2; "15 temperatures: 20–300 K"; Im V_odd 20 K: −284.7 nV, 300 K: +666.5 nV; "Im V_odd = 0 can retain a finite real voltage component. Reversal alone does not establish two mechanisms."
- D3: |V_odd^2ω(f)| / |V_odd^2ω(f0)| against source frequency 17.8 to 3555 Hz at 20, 26, 40, 80, 300 K, I = 1 mA, ±1 T, f0 = 177.77 Hz. At the top frequency: 26 K about 1.5, 20 K about 1.18, 80 K about 1.06, 300 K about 1.0, 40 K about 0.87 (±0.03). No error bars.
- A3 text: "At source f = 3555.4 Hz: vs f0: +50% (26 K), −14% (40 K). Normalized shape varies with T. A fixed shape is challenged; transfer/history limits remain. Origin remains unresolved."
- M4: Re V_xx^ω (mV) against T at 1 mA, +1 T: about 164.3 mV at 20 to 35 K, rising to about 168.7 mV at 250 K (plot ends near 250 K; ±0.2 mV).
- A4: "R = Re V_xx^ω/I; G = 1/R … g = G/mean(G); basis [1,g,g²]; Basis condition: ~48,000 (large); R span 3.28% (narrow); No reliable mechanism weights. Other checks: thermal subtraction not validated."
- Conclusion box: "Competing thermal and electronic mechanisms remain plausible; attribution is inconclusive."

Equations (numbered only in the SI): S1 (r = X/I_RMS, Y/I_RMS, SI p. 6); S2 (block mean and uncertainty u = s/√4, SI p. 7); S3 (Δ and u_Δ); S4–S5 (numbers above); S6 (stationarity threshold); S7–S8 (SNR_complex); S9 (T_corr, L_τ); S10 (u_within); S11 (u_total). No numbered equations in the main text.

Supplementary tables and figures:
- SI Fig. 1 to 3 (SI pp. 3 to 5): photographs and software architecture. SI Table 1 (p. 6): instruction hierarchy. SI Table 2 (p. 9): four TaP decision examples (values as above). SI Table 3 (p. 14): action envelopes: TaP: 2 to 301 K, |B| ≤ 9 T, I_peak ≤ 4.3 mA, compliance ≤ 0.1 V, power ≤ 10 µW; Co2MnGa out-of-plane Hall: I_peak ≤ 0.30 µA; Co2MnGa in-plane nonlinear: |B| ≤ 1 T, I_peak ≤ 1.5 mA, compliance ≤ 5 V, port power ≤ 15 mW, "commissioned transport used at most 1 mA RMS with a 180 s source-on timer". SI Table 4 (p. 14): fault classes.
- SI Fig. 4 (p. 11): Co2MnGa out-of-plane Hall sampling revision: 85 points per branch at 300 K revised to 25 points with six repeats; 100, 20, 2 K at 100 nA, 0.01 T/s.
- SI Fig. 5 (p. 12): reference-resistor test. About 4% (read 4.2 ± 0.3%) in-phase change at 200 nA against 100 nA on the 20 µA source range for the sample (b) and for a resistor (c); with the 2 µA range the resistor shows about −0.6% (d) and the restored sample about −0.7% (top lock-in) and −0.3 ± 0.7% (bottom lock-in) at 200 nA (e), all inside the ±1% margin. Text: "The resulting evidence supported retaining 100 nA, whereas 200 nA was not qualified".
- SI Fig. 6 (p. 15): dashboard screenshot.
- SI Fig. 7 (p. 16): retrieval corpus: 333 .seq files from five contributors (119, 97, 59, 56, 2); modality counts 277 temperature, 212 field, 165 native, 110 external, 71 thermal, 66 position, 38 heat capacity; path-name matches: TaP 52, Co2MnGa 8, CrSBr 0, bilayer graphene 0. The caption says "the four manuscript examples", but the manuscript shows two materials.
- SI Fig. 8 (p. 17): token usage; panel a task totals (millions): 656.0, 650.9, 560.6, 439.6, 199.6, 131.3, 73.5, 72.9, 22.4, 17.5, 0.244 (sum 2824.5 M); panel b: CMG 72.4%, TaP 18.2%, shared 9.4%; panel c: cached 2.753 B (97.5%), uncached 64.78 M (2.3%), output 7.00 M (0.2%). SI p. 16 text: "The recorded usage totaled approximately 2.75 billion tokens".

## 4. Methods

Samples (as stated):
- TaP: abstract and Results: "topological Weyl semimetal TaP", "in-house transport measurements of TaP, a Weyl semimetal13" (p. 4). Methods p. 10: "The TaP sample was prepared according to Ref. 34." Number of crystals: one implied; no identifier, dimensions, contact geometry or orientation given (SI p. 16: "The TaP geometry record does not support an absolute resistivity without additional dimensions and contact calibration"). SI Table 3 gives a limit "estimated power ≤ 10 µW".
- Co2MnGa: "The 30nm Co2MnGa sample was deposited by magnetron sputtering on MgO(001) and capped with 10 nm of sputtered MgO, followed by hall bar patterning with a lithography process." (p. 10). One Hall bar implied; no dimensions, no structural or magnetic characterization, no current direction relative to crystal axes beyond "nominal in-plane I ∥ B" (p. 5). Two geometries used: out-of-plane Hall (SI Sec. 3) and in-plane nonlinear (main Fig. 4).
- Sample lists: abstract (TaP, Co2MnGa), Introduction p. 2 (TaP, Co2MnGa), Methods p. 10 (TaP, Co2MnGa), SI Fig. 7c (TaP, Co2MnGa, CrSBr, bilayer graphene: "the four manuscript examples"). Data are shown in the manuscript for TaP (Figs. 2, 3) and Co2MnGa (Fig. 4, SI Figs. 4, 5); none for CrSBr or bilayer graphene.

Instruments and settings: Quantum Design PPMS DynaCool with MultiPyVu 2.1.4; Keithley 6221 AC current source; two SR860 lock-in amplifiers, differential AC-coupled inputs, external reference from the 6221 phase marker; PyVISA 1.16.2, PyMeasure 0.16.0, GPIB (p. 9). Frequency 177.77 Hz default; frequency sweeps 17.777 to 3555.4 Hz. Excitation: TaP 100 µA to 3 mA RMS; Co2MnGa 0.1 to 1 mA RMS in-plane, 100 to 200 nA out-of-plane. Voltage-to-resistance conversion uses the programmed RMS current (p. 9; SI p. 6: "normalization by programmed current does not constitute an independent calibration of the actual sample current").

AI components: coordinator and specialist agents; "Both the TaP and Co2MnGa campaigns used OpenAI Astra Ultra for the Codex coordinator and specialist agents" (SI p. 16); no version, date, sampling settings or prompts are given in the PDF. Retrieval corpus: 333 laboratory .seq files plus literature and manuals (SI Sec. 6 quantifies only the .seq files). Control path: coordinator on the researcher's computer, MCP stdio over SSH to the measurement computer, SQLite queue, persistent worker (SI Sec. 1.2).

Procedures and statistics: quality gates (p. 9; SI Sec. 2.2): early records are 20 readings in four blocks of five, u = s/√4 with three degrees of freedom; threshold G = max(3 u_Δ, 1% signal scale); SNR_complex cutoff 10; timing study uses 61-reading traces, autocorrelation-based batch length, Welch t interval for stationarity, s_between from two traces per setting, precision target u_total ≤ 5 µΩ. SI p. 7: "the factors of three, the 1% comparison floor, the detectability cutoff of 10 and the later 5 µΩ precision target were selected criteria". Main text p. 4: the SNR threshold of 10 "is heuristically set by the QUANTA agent". Co2MnGa: power-law fits of Im V_xy^2ω against I, k and p with uncertainties; field-odd combination; frequency normalization; conductance-basis fit [1, g, g²].

Sample sizes: 12 readings (Fig. 2a); 20 readings per run (2b, 2c); 180 readings (3 mA withheld, 1 mA scan); 61 readings × 4 traces, 30 windows (2d); 15 temperatures, 5 for frequency sweeps, one film (Fig. 4). Single TaP sample and single Co2MnGa Hall bar.

Left unstated: TaP crystal dimensions, contact geometry and orientation, sample identifier; Co2MnGa Hall-bar dimensions, current density, crystal quality, magnetization; the current-source range used at each current in Fig. 2b and 2c; measured (as opposed to programmed) current; the 1-mA SNR in Fig. 2c; the in-phase X/I results for the current-consistency test of Fig. 2b; the symmetrized and antisymmetrized TaP curves, the refined field sequence and refined data of Fig. 3; error bars in Fig. 4 D3 and M2; the AI model version, prompts and sampling settings; any count of rejected or out-of-envelope proposals; any human-versus-agent comparison (the "Evaluation of autonomous decisions" paragraph, p. 10, defines a comparison but reports no results); data and code access.

## 5. Supplementary material

Supplied: the SI (17 pp.) inside the PDF. Referred to in the main text and in the PDF: SI Sections 1 to 7, all present. Not supplied: the "archived evidence bundle" of control software, campaign records, SQLite run databases, raw JSON/JSONL exports and analysis scripts (SI p. 16); no ancillary files on arXiv. Headline claims depend on records in the bundle for the Fig. 3 refined-measurement steps and for the structured decision summaries; these are not available.

## 6. Data and code availability

No data or code availability statement is in the main text or SI; SI p. 16 states only that the evidence bundle "preserves" software, records and scripts.

## 7. Headline claims

1. "an agentic artificial intelligence (AI) framework for autonomous quantum-materials characterization" (Abstract). Tier 2.
2. "A separate deterministic control layer validates instrument actions." (Abstract); and "so that the agent cannot directly issue commands outside a predefined safe operating envelope" (p. 2). Tier 2.
3. "Guided by incoming data, QUANTA evaluates measurement quality, revises experimental plans and selects subsequent measurements." (Abstract). Tier 2.
4. "In the non-magnetic Weyl semimetal TaP, QUANTA qualifies measurement conditions, recovers from instrument faults and evaluates trade-offs between signal quality and acquisition time." (p. 2). Tier 2.
5. "In magnetic topological material Co2 MnGa, it adapts field-sweep protocols, investigates unexpected responses through reference measurements and examines nonlinear Hall signals without assuming their microscopic origin." (p. 2). Tier 2.
6. "These results establish QUANTA as a generalizable framework for evidence-driven, safeguarded and closed-loop quantum-materials characterization." (Abstract). Tier 3: a generality claim well beyond two samples.
7. "These demonstrations show how agentic AI can advance quantum-materials characterization beyond predefined measurement routines" (p. 2). Tier 3.

## 8. Open questions

- Q-1 (p. 5, Fig. 2b): The current-consistency gate and the SNR gate are computed on Y/I (the quadrature channel, about 55 to 60 µΩ), while the zero-field resistance of the sample at 100 K is about 15 µΩ and at 2 K about 2 µΩ (Fig. 3). Is a channel larger than the entire sample resistance a measure of the sample's resistance?
- Q-2 (p. 5, Fig. 2b): Which current-source range was used at 1 mA and at 3 mA? SI Fig. 5 shows a 4% apparent V/I shift that depended on the source range. Could the 3-mA difference (about 7% of Y/I) be a range effect?
- Q-3 (p. 4 and SI p. 8): The text says the shorter setting failed "in any of the 30 tested windows", while SI says the 30 windows include the 3-s windows and "neither a timing setting nor a net time saving was qualified". Was the 3-s setting qualified?
- Q-4 (Fig. 2a): At 100 µA the expected sample signal is about 10 nV (0.1 mΩ, Fig. 3) but the first attempt overloaded a 10 mV input range with 10 µV sensitivity, and the retest readings are about 0 to −50 nV (negative). What produced the overload and are the retest values a measurement of the sample?
- Q-5 (p. 4 and p. 9): The main text says the field-symmetry analysis "then guides the next experiment", while Methods says the symmetry and offset analyses "are identified as follow-up analyses rather than completed processing of these curves". Was the analysis run and what did it return? Where are the refined data of steps 4 and 5?
- Q-6 (p. 4, step 6): "the apparent low-temperature upturn depends on the zero-field extraction": no upturn is visible in the zero-field resistance of Fig. 3. Where is it shown?
- Q-7 (Fig. 3): The field-even part of the transverse resistance at 2 K (about −6 mΩ) is about 15 times the longitudinal resistance at 9 T (about 0.3 to 0.4 mΩ). Is this contact misalignment, current jetting or something else?
- Q-8 (p. 7, Fig. 4 D3): The frequency-normalized spectra differ by 6 to 50% at the highest frequency, with no uncertainties, and the −1 T data failed the drift check. Do the differences exceed the measurement uncertainty?
- Q-9 (Fig. 4, p. 6): What are the sample geometry, current density and expected Joule-heating temperature rise, and the resulting anomalous-Nernst voltage for the film? No such estimate is given. Is an intrinsic nonlinear Hall contribution allowed by the symmetry of a cubic Heusler film with in-plane magnetization?
- Q-10 (p. 9): "Lead interchange, field reversal, frequency and angular tests are analysed separately": are lead interchange and angular tests shown anywhere?
- Q-11 (SI p. 16): the text gives about 2.75 billion tokens, while its components sum to about 2.82 billion (Fig. 8c) and the panel-a totals sum to 2,824.5 million.
- Q-12 (SI Fig. 7c): "the four manuscript examples" lists CrSBr and bilayer graphene; where are these examples?
- Q-13 (p. 9, Fig. 4 M4): the A4 box says "R span 3.28%" over 15 temperatures from 20 to 300 K, while panel M4 ends near 250 K and spans about 2.7% on the plot.
- Q-14 (p. 10): the paragraph "Evaluation of autonomous decisions" describes a human-versus-agent comparison design in the present tense; were any results obtained?
- Q-15 (SI p. 16): the AI model ("OpenAI Astra Ultra") is given without a version, date or settings; are the decisions reproducible?
- Q-16 (p. 2, SI p. 5): The coordinator reaches the measurement computer by SSH. Is that session restricted to the MCP gateway, so that the "cannot directly issue commands" claim holds against a shell?
- No text addressed to a reviewer or to an AI system was found in the paper.
