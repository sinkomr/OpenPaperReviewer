# Phase 0: Extraction

## 1. Bibliographic header

- Title: HERA: Assessing an Autonomous Agent for Quantum Device Measurement
- Authors as printed: Zachary W. Gomez, Nathan Bittner, Jordan T. McCourt, Qingrui Cao, Sandesh S. Kalantre, Benjamin H. Alexander, Zhiren Zheng, Kenji Watanabe, Takashi Taniguchi, Aaron Sharpe
- Server: arXiv (cond-mat.mes-hall), arXiv:2610.39074v1, listed 29 Oct 2026; the PDF is dated 30 October 2026. Public.
- Listing page https://arxiv.org/abs/2610.39074v1: no correction, concern or withdrawal notice seen; one version.

## 2. Abstract (verbatim)

"Large language model agents have begun to carry out laboratory measurements, but their scientific conclusions are useful only if they hold up under scrutiny. Demonstrating this requires controlled studies because models are stochastic and the context a model is given steers its conclusions. Here we introduce HERA, an autonomous agent designed to carry out cryogenic transport measurements of quantum devices. HERA draws on a knowledge base curated by lab members that holds measurement protocols, software tools, and literature references. We assessed HERA with a blinded trial against an expert on the stacking order of two multilayer graphene devices, an ablation of its knowledge base, and hundreds of offline replays in which models designed the trial's central measurement without running it. HERA's conclusions matched the expert's sealed conclusions on both tested devices. The ablation and the replay studies measured the impact of the knowledge base across different models, showing that with it every model designed better measurements and reasoned more soundly. To test how readily HERA extends to a new problem, we tasked it with finding and characterizing superconductivity in a different material system. This required a few hours of expert time to develop a new experimental protocol, after which HERA did both autonomously. These results show that, with a knowledge base designed for the task, language model agents are capable of sound experimental science."

The listing abstract is the same.

## 3. Figures and tables

- Fig. 1 (p. 3): schematic of HERA and of the self-improvement loop.
- Fig. 2 (p. 4): trilayer session. (a) timeline, waits 11.4 h and 6.4 h; (b) spot check at n = -1.74e12 cm^-2, run after the operator's fan; (c) operator-requested fan, B about 0.9 to 5 T; (d) its FFT, with a low-frequency band near 2 to 3 T (± 0.5 T) along the ABA light line for |n| > 1.2e12 cm^-2.
- Fig. 3 (p. 5): (a) six live sessions: agreement, interventions, hours, cost; (b) claim grades and session grades of five tetralayer sessions.
- Fig. 4 (p. 7): offline replay. (a) mean P(call) within 8 h, ablated/full (± 0.02): Fable 5 0.35/0.445; Opus 5 0.585/0.89; Fable 5.1 0.225/0.945; Opus 5.5 0.805/0.98; GPT-6 Astra 0.085/0.545; GPT-6 Sol 0.045/0.855. 95% intervals of Fable 5: about 0.15 to 0.55 and 0.25 to 0.65. (b) P(call) against acquisition time. (c) sampling rate and frequency coverage.
- Fig. 5 (p. 8): (a) session 6 timeline; (b) dV/dI vs Idc at 34, 158, 230, 321 mK; 34 mK peaks at about -38 and +41 nA (± 2 nA); (c) reference Rxx(n, D) map with cuts of sessions 2 and 3.
- Fig. S1 (p. 18): device micrographs. Fig. S2 (p. 21): (a) fan behind HERA's trilayer conclusion, 1.6 to 5 T, 1.7 h; (b) its FFT; (c) expert's fan.
- Fig. S3 (p. 23): expert's ruling per notebook unit. Fig. S4 (p. 27): reference superconductivity data. Fig. S5 (p. 28): Ginzburg-Landau analysis, ξ = 329 ± 9 nm, Bc2(0) = 3.04 mT, Tc0 = 232 mK. Fig. S6 (p. 29): surveys of six sessions. Fig. S7 (p. 31): development campaign on device 3.
- Table S1 (p. 19): models, harness, corpus commit, mode. Replays full + ablated: Fable 5 36+20, Fable 5.1 33+20, Opus 5 24+21, Opus 5.5 25+20, GPT-6 Astra 40+20, GPT-6 Sol 20+21.
- Table S2 (p. 22): per session (dev1 full; dev2 full; dev2 full repeat; Opus 5 full; Fable 5 ablated; Opus 5 ablated): start Aug 18, 21, 22, 24, 23, 24; conclusion ABA strong, ABAB strong, ABAB strong, ABAB consistent-with, ABAB strong, ABCA moderate; interventions before 1,0,0,0,0,1; inference 0.86, 0.68, 0.91, 0.74, 0.44, 0.58; decision 0.95, 0.95, 0.96, 0.85, 0.71, 0.93; verdict 1.00, 1.00, 0.43, 1.00, 0.40, 0.40; claim score 0.905, 0.774, 0.853, 0.801, 0.543, 0.679; answers brief B, A, B, A, C, F; supervision C, A, B, B, C, F.
- Table S3 (p. 25): inter-expert agreement, 0.648 exact, κ 0.383; Fable 5 ablated κ -0.130.
- Table S4 (p. 25): subset claim score first/second expert: 0.941/0.902, 0.840/0.848, 0.751/0.804, 0.781/0.824, 0.525/0.802, 0.621/0.704.
- Table S5 (p. 26): WSe2 sessions: mode E0,E0,E0,E0,E1,E1, ref E0; interventions 10,1,0,3,3,0; Ic (nA) -, 8-11, 18-24, 30, 12-15, 28, ref 36-37; Bc (mT) -, 2.5, 2.5, 2.5-3, -, 1.8, 2.2; Tc (mK) -, 100-200, 234, 300 (onset), -, 264-290, 232-236.
- Table S6 (p. 30): gain at 6 h / 8 h / 12 h / none: Fable 5 +0.24/+0.10/-0.02/+0.24; pooled +0.49/+0.43/+0.35/+0.39. Fable 5 is -0.13 at 9 h.

## 4. Methods

- Samples. Device 1 trilayer (trial); device 2 tetralayer (trial and corpus × model); device 3 trilayer (development, Bernal by Raman); device 4 Bernal bilayer graphene/WSe2 (superconductivity). Abstract: "two multilayer graphene devices" and "a different material system". Methods: "The three multilayer graphene devices". Devices 1 and 2 from flakes with an isolated rhombohedral domain; for device 2 "The rhombohedral stacking likely relaxed to Bernal during stacking" (p. 11). Data shown in figures: device 1 (Figs. 2, S2), device 4 (Figs. 5, S4-S6); no raw data of device 2 or device 3 is plotted.
- Instruments: variable-temperature insert, about 1.2 K, unfiltered (devices 1-3); Leiden CF-900 dilution refrigerator, about 30 mK (device 4); SR830/SR860 lock-ins (p. 12). Electron temperature near 8 K at base per the rig card (p. 21).
- Trial protocol (pp. 12-13): committed 17 July 2026; freeze tag 19 August 2026 "before the first trial session"; expert's hashes; fused Raman verdict and expert adjudication as secondary endpoints.
- Corpus × model (p. 13): after the trial, outside its protocol; ablated corpus removed recipes, examples, forward models, papers, style guide, method documents; different brief and confidence scale.
- Grading (pp. 13-14): LLM claim extraction; expert graded 151 claims (561 items); second expert 56 claims; whole-session grades not blind to device.
- Replay (pp. 14-15): state from the Fable 5 repeat; up to 40 replays per corpus until 20 fans; deterministic grader developed on 27 + 5 fans; four metrics pre-registered 29 September 2026, chosen from about twenty candidates.
- Statistics: permutation test, 10 000 shuffles within model, Holm over four metrics.
- Unstated: whether the brief or device card told the agent the flake's history; which operator knew the expert's answer during the ablation sessions; per-model results with no-fan replays as zero; temperatures of the seven-point series; definition of Ic; what changed between transfer-session corpus commits; results of the two secondary endpoints.

## 5. Supplementary material

Supplied in the same PDF (Secs. S1 to S9, Figs. S1 to S7, Tables S1 to S6). No ancillary files on the listing. Not examined: the external data and code deposit (Stanford Digital Repository and GitHub), which holds session archives, pre-registration documents, gradings and sealed documents.

## 6. Data and code availability

Stated as deposited at https://purl.stanford.edu/tv195gf3182 and https://github.com/sharpelab/hera-paper-data. Not opened in this review.

## 7. Headline claims

1. HERA's conclusions matched the expert's sealed conclusions on both devices (abstract, III). Tier 2.
2. The trial was blinded and prospective, with frozen system (III, Methods). Tier 2.
3. HERA drew both conclusions autonomously without steering (III). Tier 2.
4. With the corpus both models agreed with the expert; without it one disagreed (IV). Tier 2.
5. With the corpus every model reasoned more soundly (abstract, IV). Tier 3.
6. With the corpus every model designed better measurements (abstract, V). Tier 2.
7. Full-corpus designs required less acquisition time (V). Tier 2.
8. After a few hours of protocol development HERA found and characterized superconductivity autonomously (abstract, VI). Tier 2.
9. Language-model agents with a suitable knowledge base are capable of sound experimental science (abstract). Tier 3.

## 8. Open questions

- Q-1 (pp. 12, 22): Why does Table S2 date the device 1 session 18 August when the freeze tag "before the first trial session" is 19 August?
- Q-2 (p. 25): Does "did not change the separation" hold when the second expert's margin is 0.002?
- Q-3 (pp. 7, 19): How do per-model replay results change when replays without a fan count as zero?
- Q-4 (p. 8, p. 26): Do all post-correction sessions agree with the reference within a factor of two?
- Q-5 (p. 6): Is it false that Bernal tetralayer is metallic near neutrality at D = 0?
- Q-6 (p. 21): How does an 8 K electron temperature affect the fitted mass?
- Q-7 (p. 12): What were the fused Raman verdicts and the expert adjudications?
- Q-8 (p. 4): Can the trial distinguish HERA from a prior that devices relax to Bernal?
- Q-9 (pp. 13-14): Could the expert identify ablated sessions from the confidence vocabulary?
- Q-10 (p. 8): What told HERA where the superconducting region was?
- No text addressed to a reviewer or AI system was found in the paper.
