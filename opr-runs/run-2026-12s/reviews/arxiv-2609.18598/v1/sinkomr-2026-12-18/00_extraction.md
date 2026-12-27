# Phase 0: Extraction

Page numbers are those of the arXiv PDF (24 pages: main text 1–17, Supplementary Information 18–24).

## 1. Bibliographic header

- **Title:** Hypothesis-Driven Autonomous Materials Synthesis with Multimodal LLM Agents
- **Authors as printed:** Izumi Takahara, Kazunori Nishio, Akira Aiba, Shigeru Kobayashi, Takao Nakajima, Taro Hitosugi, Teruyasu Mizoguchi
- **Venue:** arXiv preprint, cond-mat.mtrl-sci (cross-list cs.AI)
- **Identifier:** arXiv:2609.18598v1 (https://arxiv.org/abs/2609.18598v1); arXiv-issued DOI 10.48550/arXiv.2609.18598
- **Version reviewed:** v1, submitted 16 Sep 2026 (the only version on 2026-12-18)
- **Publicly available:** yes (arXiv)
- **Notices on the landing page:** none found. The abstract page (fetched 2026-12-18) shows no comment, correction, withdrawal or retraction notice, and no ancillary files (its full-text links are PDF, HTML and TeX source only).

## 2. Abstract (verbatim)

"Self-driving laboratories can explore synthesis conditions autonomously, but their decision-making layer is typically a black-box optimizer, and the output is a set of optimized samples, with the measurements reduced to predefined scalar objectives and the reasons behind success left unarticulated. Here we present SynAgent, a framework in which large language model agents operate an automated experimental system and maintain an explicit, revisable understanding of the synthesis process as the campaign's primary output. Starting with no predefined analysis pipeline, SynAgent adaptively generates analysis skills for newly acquired data and evolves this understanding through multimodal reasoning over experimental data such as X-ray diffraction patterns and electron micrographs. The evolution is guided by a verify–falsify scheme, in which the agent deliberately challenges its own hypotheses by testing conditions predicted to fail as well as those predicted to succeed. In a single campaign of 18 autonomous experiments using LiCoO2 (001) thin-film deposition as a testbed, SynAgent synthesized highly crystalline films and evolved an understanding of how the substrate temperature governs crystallization, discovering an abrupt threshold and a narrow optimal growth window at 650–690 °C. These results extend autonomous experimentation beyond optimized samples to testable, human-readable understanding."

The arXiv listing abstract (fetched 2026-12-18) is word-for-word the same.

## 3. Figures and tables

**Fig. 1 (p. 4).** Schematic of the SynAgent four-step loop (a), adaptive skill generation (b), verify–falsify evolution of the understanding (c). No data.

**Fig. 2 (p. 6).** Behaviour of the agent in the campaign.
- 2a: the two skills generated from the first experiment (600 °C): `lco_peak_ratio_xrd` and `lco_bright_particles_sem`. The XRD panel shows the 600 °C pattern on a log intensity axis (10^0–10^5 counts, 2θ 10–100°) with pink windows at the 003 and 006 positions. Read from the panel cropped at 600 dpi: a distinct peak at 2θ ≈ 18.7° whose top is at ≈ 2.6 × 10^2 counts (axis resolution: about 82 px per decade, reading uncertainty ≈ ±30%); a feature at ≈ 38–39° (006 window) at a few 10^2 counts, rising into the tallest peak of the pattern at ≈ 41.7° (top ≈ 8 × 10^4 counts, ±30%); a second tall peak at ≈ 91° (≈ 10^5 counts); background ≈ 3–10 counts. Table S1 gives I(003)/I(006) = 0.001 for this film. (Open question Q-1.)
- 2b: I(003)/I(006) against proposed substrate temperature, with symbols by mode and judgement, horizontal bars for the agent's predictions, a dashed line at 670 °C, and SEM insets at 400, 670 and 730 °C. Values match Table S1 within the plot's reading uncertainty (≈ ±1 on the ratio axis). Only one point per temperature. SEM insets: 400 °C many small bright particles; 670 °C a few larger bright particles; 730 °C textured surface with no bright particles.
- 2c: SEM-skill descriptors against temperature: bright-particle area fraction (%), particle count, mean equivalent diameter (px; 5 nm per pixel). Values read from the panels (reading uncertainty ≈ ±0.2 % on area fraction, ≈ ±10 on count): area fraction ≈ 0.1 % at 250 and 320 °C; 4.0 % at 400 °C; 5.1 % at 500 °C; 6.2 % at 600 °C; 4.8 % at 620 °C; 6.4 % at 630 °C (text of Supplementary Note 1: 6.4 %); 4.6 % at 650 °C (SI: 4.6 %); ≈ 5.3 % at 660 °C (iteration 11, ratio 60.2); ≈ 1.7 % at 740 °C (iteration 9). Particle count ≈ 263 at 600 °C, ≈ 312 at 400 °C, 128 at 630 °C, 49 at 650 °C, ≈ 343 at 740 °C (iteration 9; the largest count of the campaign), ≈ 90 at 660 °C (iteration 11); near zero at 250 and 320 °C. Mean diameter of iteration 9 ≈ 7 px; of iteration 8 (500 °C) ≈ 42 px.

**Fig. 3 (p. 8).** Top: best I(003)/I(006) up to each iteration (steps at iterations 2, 10, 11, 13; plateau ≈ 61.6 from iteration 13). Gray triangles: refuted predictions at iterations 1, 2, 10. Bottom: proposed temperature per iteration over the regions "inferred" by the agent (no-ordering, transition interval, ordered-growth window, suboptimal ordered region) and the agent's "best T_sub" (700 → 650 → 660 → 670 °C). The shaded regions are drawn from the agent's text, not from separate data.

**Table S1 (p. 18).** The 18 iterations. I(003)/I(006) predicted → measured, judgement (mode alternates verify, falsify, starting with verify): 1 verify 600 °C 8.0 → 0.001 refuted; 2 falsify 700 °C 0.001 → 35.6 refuted; 3 verify 710 34.0 → 34.8; 4 falsify 400 0.010 → 0.081; 5 verify 720 32.0 → 31.8; 6 falsify 250 0.005 → 0.056; 7 verify 730 29.0 → 34.9; 8 falsify 500 0.050 → 0.001; 9 verify 740 33.0 → 35.5; 10 falsify 650 0.200 → 54.9 refuted; 11 verify 660 52.0 → 60.2; 12 falsify 320 0.050 → 0.043; 13 verify 670 58.0 → 61.6; 14 falsify 750 34.0 → 40.9; 15 verify 680 60.0 → 55.0; 16 falsify 620 1.0 → 0.001; 17 verify 690 48.0 → 58.2; 18 falsify 630 2.0 → 0.001. All others "supported". The caption says "deviations within the same category, up to a factor of eight at 400 °C, were judged as supported". Four measured values are exactly 0.001 (iterations 1, 8, 16, 18).

**Supplementary Note 1 (pp. 19–21).** Verbatim text of the agent's "understanding" after iterations 1, 2, 10 and 18. Final map: 250–320 °C "mobility-limited amorphous/nanocrystalline continuous films; very poor ordering"; 400–630 °C "incomplete crystallization/segregation regime"; 650–690 °C "high-quality window; optimum near 660–670 °C"; 700–750 °C "good but suboptimal ... likely limited by subtle defects, texture, strain, or mild stoichiometry shifts". After iteration 10 the agent states "faceted bright features can coexist with very high layered ordering and are not automatically destructive secondary phases. Their composition remains unknown." Iteration 10 (650 °C): "49 bright particles, ~4.6% bright area fraction".

**Supplementary Note 2 (pp. 22–24).** Proposal and reflection records of iterations 1, 2 and 10 (not of the 15 supported ones). Iteration 1 reflection: "263 bright objects ... about 6.3% bright-particle area fraction"; iteration 2: "bright area fraction ~0.001 and particle count 0"; iteration 10: "49 bright particles, ~4.6% bright area fraction, and typical equivalent diameter ~36 px".

No numbered equations. Table or figure showing raw XRD patterns for any film other than the 600 °C film: none. Uncertainty on any ratio or temperature: none given.

## 4. Methods

**Samples (pp. 5, 12).** (001)-oriented LiCoO2 films on Al2O3 (0001) substrates by RF magnetron sputtering from a sintered Li1.2CoOx target. RF power 80 W; deposition time 1.5 h; total pressure 0.50 Pa (Ar 0.45 Pa, O2 0.05 Pa). Substrate temperature the only controllable variable, chosen by the agent from 200 to 750 °C in steps of 10 °C. Campaign budget: 18 iterations; 18 films, one per temperature, 18 distinct temperatures (250, 320, 400, 500, 600, 620, 630, 650, 660, 670, 680, 690, 700, 710, 720, 730, 740, 750 °C). Samples named in the abstract (18 experiments), results (18), discussion (18 films) and Table S1 (18 rows) agree. Figures show data for all 18 only as scalar descriptors (Fig. 2b, 2c, Table S1); raw patterns are shown for one film (600 °C, Fig. 2a) and SEM images for three (400, 670, 730 °C, Fig. 2b) plus one (Fig. 2a, 600 °C presumably).

**Instruments (p. 12–13).** Rigaku SmartLab XE, 2θ 10–120°, step 0.01°. JEOL JSM-IT700HR SEM at a pixel size of 5.0 nm. Platform: dLab [14], measurement data delivered as MaiML files, SEM data linked to the XRD measurement automatically.

**Agent system (pp. 11–12).** OpenAI GPT-5.5 for all agents, via the OpenAI Agents SDK; three LLM turns per iteration (proposal, reflection, understanding rewrite) in one persistent session; the three most recent SEM images are replayed as vision input, older images replaced by the agent's own text descriptions; skills = SKILL.md + analyze.py in MaiML; skill generation by a code-executing agent with a fixed tool-call budget, self-test on the measurement at hand, up to three attempts; at most one new skill per iteration; the target-computing skill is pinned by name in the configuration and generated once at the first measurement. Mode alternates verify, falsify starting with verify. Judgement of "supported/refuted" by the agent itself, with no numerical tolerance.

**Processing/statistics.** The ratio I(003)/I(006) is computed by the generated skill from maxima in windows around reference positions (Fig. 2a caption); whether peak height or integrated area is used, whether background is subtracted, the window widths and the handling of an absent peak are not stated. No repeat measurements. No uncertainty analysis. No statistics beyond counts of supported/refuted.

**Left unstated.** Peak height or area and window width for I(003)/I(006); how a ratio of exactly 0.001 arises; the substrate-temperature measurement (thermocouple, pyrometer, setpoint) and its calibration or offset; film thickness and composition; phase identification for any film; any XRD pattern except at 600 °C; SEM imaging conditions (accelerating voltage, detector, contrast/brightness settings), the brightness threshold of the SEM skill and its sensitivity; the manual analysis said to agree with the SEM skill; whether any human handling (loading substrates, target changes, maintenance) occurred during the 18 experiments; the prompts and the contents of the skills; the success/failure criterion used by the agent; run-to-run reproducibility; target and chamber conditioning history between runs.

## 5. Supplementary material

The PDF includes the Supplementary Information (Table S1, Supplementary Notes 1 and 2) on pp. 18–24, which the main text refers to, and which is complete as far as the text refers to it. Not supplied: the full logs (the paper says every prompt and response is logged per iteration), the raw XRD and SEM data, the skill code, the 15 supported iterations' proposal and reflection records, the SEM images beyond the four shown. The main text points to no supplementary item that is missing. No ancillary files on arXiv. There is no published version.

## 6. Data and code availability

"The data and code for this study are available on request to the corresponding author." (p. 13).

## 7. Headline claims

1. "SynAgent synthesized highly crystalline films" (Abstract, p. 1; Results p. 5–7). Tier 2.
2. "Starting with no predefined analysis pipeline, SynAgent adaptively generates analysis skills for newly acquired data" (Abstract; Results p. 5–6; Methods pp. 11–12). Tier 2.
3. "discovering an abrupt threshold" (Abstract; Results p. 5–9). Tier 2.
4. "a narrow optimal growth window at 650–690 °C" (Abstract; Results p. 5–9). Tier 2.
5. "evolved an understanding of how the substrate temperature governs crystallization" (Abstract; pp. 7–10). Tier 2.
6. The verify–falsify scheme corrects the model's preconceptions and guided the agent to the optimal window (pp. 3–4, 8–9, 10). Tier 2.
7. Multimodal evidence (SEM) was essential to the account (p. 10). Tier 2.
8. "The evolution is guided by a verify–falsify scheme, in which the agent deliberately challenges its own hypotheses..." (Abstract). Tier 1.
9. "These results extend autonomous experimentation beyond optimized samples to testable, human-readable understanding." (Abstract; p. 10). Tier 2.

## 8. Open questions

- Q-1 (p. 6, Fig. 2a; p. 18, Table S1): The 600 °C pattern in Fig. 2a shows a distinct peak at the 003 position (≈ 2.6 × 10^2 counts). If I(003)/I(006) = 0.001, I(006) would have to be ≈ 2.6 × 10^5 counts, above every peak displayed (tallest ≈ 8 × 10^4). How is 0.001 obtained from this pattern?
- Q-2 (p. 18): Four of the seven films with ratios below 0.1 have a measured value of exactly 0.001 (iterations 1, 8, 16, 18); the agent also predicted exactly 0.001 once. Is 0.001 a floor, default or clamp value of the skill?
- Q-3 (p. 6, p. 18): Is the ratio taken from peak heights or integrated areas, and from windows that may contain substrate-related features (the sapphire 0006 reflection at ≈ 41.7° and its leakage radiation lines)?
- Q-4 (p. 5, p. 12): What does I(003)/I(006) measure in these films (cation ordering, orientation, crystallite size, thickness), and is its use as "a measure of the crystallinity" validated beyond refs [14, 38]?
- Q-5 (p. 10): Each temperature was measured once. How large is the run-to-run variation, and is the step from 32–36 (iterations 2–9) to 55–62 (iterations 10–17) due to temperature or to drift in the target, chamber or heater, since the two groups were measured in different parts of the campaign?
- Q-6 (p. 12): How is the substrate temperature measured, and what are its accuracy and its offset to the setpoint? The "narrow" window is 40 °C and the bracketed threshold 20 °C wide.
- Q-7 (p. 10, p. 6): The grid stops at 750 °C and the ratio rises from 35.5 (740 °C) to 40.9 (750 °C). Is the "plateau" closed at its upper edge?
- Q-8 (p. 18): The caption says deviations within a category reach "up to a factor of eight at 400 °C", yet Table S1 shows factors of about 11 (250 °C), 50 (500 °C), 1000 (620 °C) and 2000 (630 °C) judged "supported". Which statement is meant?
- Q-9 (p. 7, p. 6): "few visible segregated particles" on the plateau: Fig. 2c shows ≈ 343 particles for the 740 °C film. Does the descriptor separate failed from ordered films, given ≈ 4.6 % bright area at 650 °C (ratio 54.9) against 4.0–6.4 % at 400–630 °C?
- Q-10 (p. 5): "the values they returned agreed with manual analysis of the same data": what manual analysis, on how many images, with what agreement?
- Q-11 (p. 10): Is the SEM bright-particle area fraction robust to imaging conditions and to charging of the insulating film on sapphire? Which settings were used?
- Q-12 (p. 9–10): The comparison with the earlier Bayesian-optimisation campaign [14] gives no numbers: what optimum and how many experiments did that campaign need?
- Q-13 (p. 7–9, 10): What evidence supports the mechanistic statements (adatom mobility, Li volatility, secondary-phase segregation, amorphous/nanocrystalline at 250–320 °C) beyond the agent's own text? Were any checked by a person?
- Q-14 (p. 9): No replicate campaigns, no verify-only or falsify-only run, and no baseline search under the same budget. How much of the result is due to the verify–falsify scheme and how much to exploring the 600–700 °C gap?
- Q-15 (p. 10, p. 13): "without human intervention" and "available on request": were substrates, targets or consumables handled by a person during the campaign, and can the data and code be deposited?
- Q-16 (pp. 18–21): Supplementary Note 1's final map has four regions (250–320, 400–630, 650–690, 700–750 °C), while Fig. 3 and the text use a different four (no-ordering, transition interval, window, suboptimal region). Is there one agreed list?
- Q-17 (p. 12–13): Is the "I(003)/I(006)" peak of a film with Co3O4, cubic LiCoO2 or substrate-related lines at the same 2θ (≈ 19° and ≈ 38.5°) excluded?
- Q-18 (text addressed to a reviewer or AI system): none found.
