# 00 Extraction

## 1. Bibliographic header

- Title: An agentic CVD platform for human–AI collaborative investigation of 2D material growth
- Authors (as printed): Anamika Sen, Daniel T. Yimam, Asraful Haque, Arindam Bala, Austin C. Houston, Alexander A. Puretzky, Christopher M. Rouleau, Ivan Vlassiouk, Kai Xiao, Sumner B. Harris
- Server: arXiv, cond-mat.mtrl-sci. Identifier: arXiv:2612.12292. Version reviewed: v1 (8 December 2026). Public: yes (CC BY 4.0).
- Notices: the landing page https://arxiv.org/abs/2612.12292v1 (read 2026-12-26) shows no withdrawal, correction or later version, no journal reference and no ancillary files.

## 2. Abstract (verbatim, from the PDF)

"Human–AI collaboration in materials synthesis requires advanced instrumentation that integrates expert-directed investigation, automated process control, in situ diagnostics, and adaptable analysis. Here, we develop an agentic chemical vapor deposition (CVD) platform combining a two-zone reactor, automated temperature and gas-flow control, in situ optical microscopy, and Raman spectroscopy. Shared graphical and programmatic interfaces provide human operators and AI agents with access to instrumentation functions and experimental data, while automated recipes and timestamped records link growth conditions with multimodal observations. Three complementary workflows are demonstrated during salt-assisted CVD synthesis of WS2. First, an AI agent develops and executes an image segmentation workflow in response to an expert-defined request, enabling quantitative measurement of coverage and growth kinetics within a selected video interval without task-specific model training. Second, pretrained DINOv3 embeddings, principal component analysis, and clustering screen a complete growth recording to identify candidate visual-state transitions without manually annotated growth states. Third, an expert-directed temperature-resolved Raman and microscopy study tracks precursor transformations preceding detectable WS2 formation, including a feature assigned to Na2W2O7. Together, these demonstrations establish an integrated platform for human-AI collaborative studies of 2D material growth. The platform currently combines automated execution and AI-assisted analysis with expert-guided mechanistic interpretation, while providing the synchronized multimodal data needed for future adaptive, agent-guided investigations."

The listing abstract was not compared word for word (the page was returned as a paraphrase).

## 3. Figures and tables

| Item | Page | What it shows | Values that matter |
|---|---|---|---|
| Fig. 1 | 6 | Optics, photograph, control architecture (GUI and MCP) | schematic |
| Fig. 2 | 8 | Recipe definition, execution log, HDF5 packaging | c: scheduled and actual Z1, Z2, Ar traces with video window |
| Fig. 3 | 11 | Frames, masks, coverage and coverage rate, 960–1030 s | d: "Real data points", 8.7 % at 960 s, 9.0 % flat 962–977 s, 28.4 % at 1030 s (±0.1 %, read from the embedded image); e: maximum 1.14 % s⁻¹ at 1008.3 s |
| Fig. 4 | 14 | DINOv3 PCA and k-means of 6,270 frames | transition 1006 s (text); one excursion near 1390 s |
| Fig. 5 | 17 | Raman spectra 300–800 °C, micrographs, intensity map | a: 700 °C new peak 941.5 ± 2 cm⁻¹ (text 941.7); 800 °C peaks at 346 ± 2 and 413 ± 2 cm⁻¹, Si at 504 ± 2 cm⁻¹ (axis calibration 1.318 px per cm⁻¹ on the embedded image) |
| S1 | 28 | Autofocus z position vs time | drift of about 3000 counts |
| Note S1 | 29–31 | Exported user–agent transcript, messages 205–219 | coverage 3.06 % to 21.06 %; velocity 0.1006 µm/s; field 60013 µm² |
| S2 | 32 | Temperature and Ar flow vs time | Zone 2 at 850 °C from about 962 to 1027 s (±5 s) |
| S3 | 33 | 30 raw frames, 960–1030 s | |
| S4 | 34 | Frames captioned as segmented masks | frames 960.0 to 988.9 s (13 of 30) carry no mask overlay |
| S5 | 35 | Component count and mean area vs time | at 967.2 s about 398 and 12.2–12.5 µm²; at 1008.3 s 228 and 51.2 µm² |
| S6 | 36 | Ex situ Raman "representative WS2 monolayer" | peaks 353 and 421 cm⁻¹ |
| S7 | 36 | Micrograph after sulfur at 800 °C | |
| S8 | 37 | Normalised peak heights vs T | WO3 1.00 (23 °C), 0.88 (100), 0.83 (200), 0.62 (300), 0.34 (400), 0.09 (600), 0.03 (700); Na2W2O7 non-zero only at 700; WS2 only at 800; a 750 °C point with neither |

No numbered equations. One in-text expression (p. 12): v = Ȧmax/Ptotal.

## 4. Methods

- Reactor: modified two-zone visual CVD (Units Technology MICRO-STS1200), two Yudian temperature controllers, three Alicat MFCs, inverted Olympus IX81 suspended above the furnace, ToupTek 5.1 MP camera, Meca500 robot (p. 19–20).
- Growth: WO3 (99.8 %) : NaCl 5:1 by mass on p++ Si / 275 nm SiO2; 30 ± 1 mg S pellet; Ar 90 sccm purge 30 min; Zone 2 ramp 50 °C/min to 850 °C, Zone 1 27.5 °C/min to 250 °C; Ar 90 → 70 sccm near 700 °C; "target temperatures were held for 2 min" (p. 20–21).
- In situ Raman growth: 800 °C, 90 sccm Ar (p. 21).
- Segmentation: 30 frames 960–1030 s; CIELAB and HSV thresholds (ΔE > 5.5, ΔL > 0.6, S > 5) against a 151 × 151 median background; opening 2 × 2, closing 3 × 3; components < 1.0 µm² or aspect > 8 removed; 9.1631 px/µm; first frame chosen to target an initial rate of 0.1 percentage points s⁻¹ (961.03 s, plotted at 960 s); downward coverage fluctuations replaced before differentiation; logistic guide; Gaussian added to the displayed rate curve (p. 21–22).
- Clustering: every 4th of 25,078 frames at 14.33 fps (6,270), DINOv3 ViT-S/16 mean patch tokens, PCA 10 components, k-means, silhouette over k = 2–10 (p. 14–15).
- Raman: 532 nm, 10 µW on sample, 50x objective, 1800 grooves/mm, 5 s (p. 22).
- Samples shown: one growth run at 850 °C (Figs. 3, 4, S1–S6); one hot-stage Raman experiment at 800 °C on one probed spot (Figs. 5, S7, S8). Abstract and conclusion give no sample numbers.

Unstated: number of growth runs and Raman experiments; calibration of thermocouples, spectrometer and camera scale; how the Raman spectra were processed (baseline, normalisation, smoothing); how Fig. S8 peak heights were extracted; reference spectra for Na2W2O7 or Na2WO4; validation of the segmentation against a manual mask; agent version used for MCP control; the component list or perimeters behind the velocity.

## 5. Supplementary material

Supplied (inside the PDF): Note S1, Figs. S1–S8. Referred to but not available (the arXiv record lists no ancillary files; no published version found): Supplemental Videos 1, 2 and 3. Data availability points to the videos.

## 6. Data and code availability

Data: "provided as supplemental videos" (not found). Code: https://github.com/sumner-harris/AutoCVD.git (not opened in this run; this run's repository scope excluded it).

## 7. Headline claims

A-01 platform hardware (tier 1); A-02 shared interfaces for operators and agents (tier 2); A-03 recipes and records link conditions with observations (tier 1); B-01 agent-built segmentation gives coverage and kinetics (tier 2); C-01 unsupervised screening finds transitions (tier 2); D-01 Raman study tracks precursor changes before WS2, with an Na2W2O7 assignment (tier 2); D-06 intermediate phase formation before detectable WS2 (tier 2); E-04 the demonstrations establish an integrated platform (tier 2).

## 8. Open questions

- Q-1 (p. 34): Why do the first 13 frames of Fig. S4 carry no masks?
- Q-2 (p. 11, 22, 35): Are the Fig. 3d "Real data points" the segmented values or the monotonicity-adjusted ones?
- Q-3 (p. 29–31): Why do the transcript's coverage values (3.06–21.06 %) differ from Fig. 3 (8.7–28.4 %)?
- Q-4 (p. 17): Are the 800 °C peak positions those quoted in the text?
- Q-5 (p. 14, 32): Does 1006 s coincide with the temperature peak?
- Q-6 (p. 21, 32): Was the dwell 2 min or about 65 s?
- Q-7 (p. 16, 37): Is one band enough to assign Na2W2O7, and what happens at 750 °C?
- Q-8 (p. 12): How sensitive is the velocity to the non-growing particles in the perimeter?
- Q-9 (p. 36): Do the S6 peak positions indicate a monolayer?
- Q-10 (p. 9): Is there evidence in the manuscript itself of an agent controlling a growth?
- Q-11 (p. 16, 37): Do the spectra stay unchanged below 300 °C?
- No text addressed to a reviewer or AI system was found. Note S1 is an agent transcript and was treated as data.
