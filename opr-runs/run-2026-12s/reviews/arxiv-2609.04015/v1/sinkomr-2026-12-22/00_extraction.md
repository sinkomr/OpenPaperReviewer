# Extraction

## 1. Bibliographic header

- Title: Hierarchical automation of scanning probe microscopy through agentic orchestration and algorithmic control
- Authors as printed: Boris N. Slautin, Sheryl L. Sanchez, Aidan Swanger, Yu Liu, Gerd Duscher, Vladimir V. Shvartsman, Mahshid Ahmadi, Sergei V. Kalinin (the SI title page omits Shvartsman)
- Server: arXiv:2609.04015, version v1 (submitted 3 Sep 2026); publicly available
- Landing page https://arxiv.org/abs/2609.04015v1: no withdrawal, correction or expression of concern seen; comments "32 pages, 12 figures, 11 tables"

## 2. Abstract (verbatim)

Rapid advances in agentic artificial intelligence enable scientific systems to interpret open-ended objectives, combine heterogeneous information, invoke specialized tools, and revise experimental strategies as evidence accumulates. However, physical experimentation also contains many tasks for which agentic reasoning provides little advantage and can reduce reliability. Quantitative analysis, optimization, spatial targeting, validation, and instrument execution are often better posed as deterministic or algorithmic operations with explicit objectives and verifiable outputs. Here, we introduce a hierarchical architecture for autonomous experimentation that separates these roles. Agentic components interpret scientific intent, construct task-dependent experimental representations, evaluate accumulated evidence, and select high-level actions, whereas deterministic algorithms perform numerical analysis, coordinate selection, validation, and physical execution. We implement this architecture in piezoresponse force microscopy. Starting from a broad scientific question concerning the relation between local domain structure and polarization switching, the system constructs spatial descriptors from multichannel imaging, selects and analyzes local hysteresis measurements, adapts the spectroscopy waveform, and terminates the experiment when additional measurements cease to provide new evidence. The autonomous trajectory also identifies a confounding relationship between polarization state and domain-wall proximity and recognizes that the requested contrast is not independently represented within the available field of view. These results demonstrate a route toward scientific autonomy in which agents determine what evidence is required while algorithms determine how that evidence is acquired reproducibly and within validated physical constraints.

The listing abstract matches.

## 3. Figures and tables

- Fig. 1 (p.4): schematic of human and automated workflows.
- Fig. 2 (p.5): analysis graph (agent and algorithm nodes).
- Fig. 3 (p.7): channel assessment. Overall confidence over 4 runs 0.77, 0.75, 0.77, 0.78; grain-boundary task 0.60 in all runs.
- Fig. 4 (p.8): generated criteria; semantic categories 4, 4, 4, 2, 2 of 4 runs.
- Fig. 5 (p.9): seven off-field loops. Bias axes (read from labels, p.9): I ±2.3 V, II ±10 V, III ±2 V, IV ±5 V, V ±7 V, VI ±8 V, VII ±10 V.
- Fig. 6 (p.11): confidence against quadrature residual and height/noise; theme matrices.
- Fig. 7 (p.12): 15 x 15 um scan, criteria, validity map, 13 loop sites, criterion histograms (polarization state: low 18%, mid 14%, high 68% of frame; two narrow peaks near 0.1 and 0.7).
- Fig. 8 (p.14): decision trail, V_DC 3.5, 4.0 then 4.5 V, novelty per loop (first three mean 0.41, last three 0.12), confidence against height/noise (read from 8D, about +/-0.3: loops 1-13 = 7.5, 12.8, 19.4, 12.6, 8.4, 18.1, 19.0, 14.6, 24.3, 11.6, 12.3, 14.7, 19.2), 13 loops.
- Fig. 9 (p.16): (A) tied pixels: 1 except loop 10 (73) and 11 (44); (B) displacement without validity map; (C) joint occupancy of polarization state and wall proximity; (D) offset vs polarization state, Spearman +0.82, p = 0.0006; (E) width vs wall proximity, Spearman -0.16, p = 0.60, panel title "Trend unresolved"; (F) wall proximity vs phase heterogeneity, r 0.64 frame, 0.91 sampled.
- Tables S1-S11 (pp.24-32): run-folder contents; channel recommendation; criteria names; pixel correlations (composite score before safety mean r = 0.02; wall criterion 0.40-0.42; safety 0.96 full image, 0.13 in common-safe region); loop invariance; off/on-field descriptors; repeatability (Loop I: noisy, ferroelectric-like "no", confidence 0.829); theme fractions (Loop I: ferroelectric-like 1.0, clean measurement 0.7); decision trail (S10); loop descriptors (S11: width 4.45 V at 3.5 V, 5.20 at 4.0 V, 5.54-7.23 at 4.5 V; all off-field loops counter-clockwise, all on-field clockwise).
- Note S1 (p.31): final digest; "last 3 loops moved the pooled medians by imprint_v 14%, loop_width_v 15%, loop_height_m 24% of their IQR"; frame 76% measurable.
- No numbered equations.

## 4. Methods

- Sample: 7/65/35 PLZT relaxor ferroelectric ceramic, Boston Applied Technologies (p.18). One sample. Abstract: none named; Sec. 3.4: "a PLZT relaxor ferroelectric"; Sec. 5: none named.
- Instrument: Asylum Jupiter AFM, Multi 75E-G probe (~3 N/m), ambient, DART-PFM (p.18).
- Control: SPM MCP server, aespm; limits: bias 1-8 V, loop frequency 0.1-1 Hz, pulse 1-100 ms, cycles 1-3, scan 0.1-30 um, travel +/-40 um (p.18).
- Workflow: LangGraph; agent nodes Claude Sonnet 4.6, temperature 0; point picker: 3-px smoothing, strategy map x safety x spatial penalty (5% at measured pixel, recovery over 5 px), 5 px border, arg-max; cap 25 decisions (p.19).
- Waveform: 0.5 Hz, 30 ms, 3 cycles; peak bias adapted only (p.32).
- Sample sizes: 4 image-branch runs on one file (512 x 512); 7 loops x 10 reviews; 1 autonomous run (15 um, 256 px, 13 loops, 14 decisions).
- Not stated: AC drive amplitude and frequency used, cantilever and piezoresponse calibration behind "pm", how the seven loops were acquired (site, date, waveform), tie-breaking rule in arg-max, definition of the quadrature residual, height/noise, novelty and the three criterion scores (in code, not in the paper), token or time cost.

## 5. Supplementary material

Supplied: SI in the same PDF (pp.24-32). Referred to and not held: decision JSON files with full reasoning, run folders, notebook (Zenodo 10.5281/zenodo.22136469: host not reachable under this session's network settings; the data were not obtained); code (GitHub Slautin/SPM_agent_simple v1.0.0: not opened, outside this session's repository scope). arXiv lists no ancillary files.

## 6. Data and code availability

Code on GitHub (release v.1.0.0); data, decision traces and notebook on Zenodo.

## 7. Headline claims

1. The architecture separates agentic from deterministic roles (abstract; Sec. 2), tier 2.
2. It is implemented in PFM and runs end to end from a broad question (abstract; Sec. 3.4), tier 2.
3. The system adapts the spectroscopy waveform (abstract), tier 2.
4. It terminates when additional measurements cease to provide new evidence (abstract), tier 2.
5. The trajectory identifies the polarization-state / wall-proximity confound and recognizes that the contrast is absent from the field of view (abstract; Sec. 3.5, 5), tier 3.
6. The results demonstrate a route toward autonomy with reproducible, bounded acquisition (abstract), tier 2.

## 8. Open questions

- Q-1: Does the agent's own output state that the contrast is absent from the field of view, or is that the authors' later analysis? (p.15, p.20)
- Q-2: Can the single-criterion max/min/diverse action express a low-polarization and low-wall-proximity request? (p.19)
- Q-3: Is the novelty decline more than what 13 points give in any order? (p.16)
- Q-4: Why does Sec. 3.5 report a width variation that Fig. 9E calls not significant? (p.15-16)
- Q-5: Were the seven loops taken with different bias windows, two of them above the 8 V limit? (p.9, p.18)
- Q-6: Do keyword-rule theme fractions count negated mentions? (p.20, p.30-31)
- Q-7: Are loops at 4.5 V saturated? (p.13-14, p.32)
- Q-8: What breaks ties for loops 10 and 11? (p.14-16)
- Q-9: Section numbering 2.2 appears twice, "2.3" and "2.2.1" do not exist, there is no 3.3; Figure 9 panel letters in the text do not match the panels. (p.5, p.15, p.28, p.31)
- No text addressed to a reviewer or AI system was found.
