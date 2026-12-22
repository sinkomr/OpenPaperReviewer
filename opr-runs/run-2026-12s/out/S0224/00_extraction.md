# Phase 0: Extraction

## 1. Bibliographic header

- Title: Scalable machine learning framework for multiphase identification from powder X-ray diffraction
- Authors as printed: Xinyang Tong, Ethan Jin, Jiahan Xu, Aditya Rao, Pengcen Jiang, Nathan J. Szymanski
- Venue: arXiv preprint (cond-mat.mtrl-sci); identifier arXiv:2609.06908; version v1 (submitted 7 Sep 2026); public.
- Notices: none found on https://arxiv.org/abs/2609.06908v1 (read 2026-12-22). No ancillary files listed.
- 66 pages: main text pp. 1-33, Supplementary Information from p. 34.

## 2. Abstract (verbatim)

"X-ray diffraction (XRD) is the primary tool for identifying crystalline phases following synthesis, but automated phase identification remains challenging, particularly for multiphase samples with overlapping peaks and experimental artifacts. While deep-learning methods have been proposed to improve upon classical search-match algorithms, most formulate phase identification as a single closed-set classification problem, requiring one shared model to discriminate among all candidate phases. Here we introduce GALAXI, which instead decouples the identification task into independent one-versus-all binary classifiers that each specialize in recognizing a single phase. These pre-trained classifiers first narrow the search space to a small set of plausible phases, which are then evaluated through Rietveld refinement to identify the combination of phases that best explains the full diffraction pattern. On a curated set of experimental patterns, GALAXI identifies the correct phases with a micro-F1 score of 0.935, outperforming classical search-match and prior deep-learning models. The method remains robust to common experimental artifacts, including low impurity phase fractions, small crystallite size, peak shifts, sample displacement, and texture, and performs well when applied to time-resolved in-situ XRD data from solid-state reactions. Moreover, because the phase-specific models are independent, GALAXI can expand to large reference libraries without retraining existing models. This modular architecture enables us to train classifiers for 64,594 structures from the Crystallography Open Database and deploy them through a public web interface at https://galaxi-xrd.com."

The arXiv listing abstract matches apart from the URL rendering.

## 3. Figures, tables, equations

- Fig. 1 (p. 5): workflow schematic.
- Fig. 2a (p. 6): pattern counts read from bars (±0.3): pristine 1/2/3/4-phase 14/16/17/14 (=61); impurity <5, 5-10, 10-20 wt% 9/6/6; ball milling 4; uniform shift <0.5°/0.5-1.0° 15/9; displacement 8/8; texture 4 (stress total 69).
- Fig. 2b-f (p. 6): example patterns.
- Fig. 3a (p. 8): top-k accuracy. At k=15: GALAXI 0.82, XCA 0.475, peak search-match 0.33, XRD-AutoAnalyzer 0.28, XQueryer 0.246 (±0.01).
- Fig. 3b (p. 8): micro-F1 at k=15 with DARA. GALAXI 0.963/0.971/0.930/0.797 for 1-4 phases; four-phase baselines 0.255-0.535.
- Fig. 4 (p. 10): CNN probability of the correct phase vs. impurity wt% (7 levels), uniform shift (0, 0.1, 0.2, 0.3, 0.5, 0.75, 1°; no 0.4°), displacement (0, 0.1, 0.3, 0.5, 0.75, 1, 1.5 mm; no 0.2 mm). Caption names Fe2O3 in panel a; the legend shows Fe3O4.
- Fig. 5a,b (p. 13): in-situ BiFeO3 heatmap and refined weight fractions. Read from 5b (±1 wt%): Fe2O3 ≈24 at 50 °C, ≈28 at 500-525, 0 at 550, ≈45 at 575 with Bi2O3 = 0, ≈29 at 600; Bi2O3 ≈56 at 550; at 625 BiFeO3 ≈11.7; at 800 BiFeO3 ≈54, Bi2Fe4O9 ≈27, Bi25FeO39 ≈19.
- Fig. 6a,b (p. 15): micro-F1 and time vs. catalog size 21-365. CNN+DARA 0.947→0.935; DARA 0.929→0.817; CNN 0.71→0.304; time CNN+DARA 5.1→24.5 s, DARA 15.4→862.4 s.
- Fig. 7 (p. 16): element counts and crystal systems of the 64,594-phase library.
- Fig. S1 (p. 43): F1 and parameter-count grids over channels and FC size. From the colour scale (±0.003): [8,8,8] with FC 8/16/32/64 gives F1 ≈0.736/0.766/0.730/0.806; [8,8,8]/32 is in the 0.34-0.56 M parameter bin, /8 and /16 below 0.33 M.
- Fig. S2 (p. 44): per-phase-count precision/recall/F1. With DARA: precision 0.930/0.915/0.931/0.904; recall 1.000/0.970/0.952/0.846; F1 0.962/0.942/0.941/0.875. CNN only: precision 0.145/0.255/0.201/0.283; recall 1/1/1/0.957 (±0.003, pixel positions on a 300 dpi render).
- Fig. S3, S4 (pp. 45-46): grouping statistics; one six-member spinel-like group.
- Fig. S5 (p. 47): MoO3 probability 0.05, 1.00, 1.00, 1.00 at 0, 1, 5, 20 min (axis says ball milling; caption says SpeedMixer).
- Fig. S6 (p. 48): CaTiO3 in situ. CaCO3 = 100 wt% and rutile = 0 at 275 °C, between points at ≈60-67 wt% CaCO3.
- Fig. S7 (p. 49): CaCu3Ti4O12 in situ; single phase at 1025 °C; CaTiO3 and Ca4Ti3O10 ≈4 % near 975-1000 °C.
- Fig. S8 (p. 50): four-phase fit (MnO2 + LiFePO4 + LiMn2O4 + TiO2). Observed pattern has no intensity at MnO2 28.7° or at LiFePO4 17.2°, 29.7°, 32.2°, 35.6°; it has peaks at ≈35.0° and ≈40.6° that match the MnO (s.g. 225) sticks in the legend.
- Fig. S9, S10 (pp. 51-52): fits for the Fe3O4 omission and the retained spurious phase (legend: "Li2TiO2"; text and caption: LiTiO2).
- Fig. S11 (p. 53): precision/recall vs. catalog size. CNN+DARA precision 0.934-0.966; recall 0.917-0.938.
- Fig. S12 (p. 54): mean CNN candidates ≈20 at 365 phases.
- Fig. S13-S16 (pp. 55-58): timing and library statistics. Fig. S17 (p. 59): architecture, FC layer of 8.
- Table S1 (pp. 60-65): one-factor-at-a-time sweeps on 57 patterns / 200 phases, CNN only. Baseline F1 0.7703, P 0.6337, R 0.982.
- Equations (pp. 20-27): strain, Debye-Waller, pseudo-Voigt, Caglioti/Scherrer/strain widths, displacement Δ2θ = -2z cosθ/R, background, March-Dollase, SNIP, noise gating, micro-averaged metrics.

## 4. Methods (as stated)

- Candidates: COD, ≤200 atoms per cell, solids, ambient conditions, grouped by StructureMatcher; scoring groups by 0.90 profile similarity (365 CIFs → 317 groups) (pp. 19-20, 28).
- Training: synthetic patterns with strain, thermal, broadening, displacement, background, texture; 50,000 impurity profiles; 90/5/5 split; BCE, RMSprop, early stopping (pp. 20-26).
- CNN: 3 conv layers, 8 channels, kernels 27/15/11, pooling 2/2/1, mask-modulated attention, FC 8, 7001-point input (p. 25); "approximately 0.46 million trainable parameters" (p. 17).
- DARA modified: downsampling, early stopping, new score normalisation, overlap-aware extra peaks, grouping by profile similarity (pp. 26-27).
- Baselines retrained on the 365-phase catalog; XRD-AutoAnalyzer only its first CNN pass; custom peak search-match (p. 28).
- Samples: commercial powders (p. 29). Shimadzu XRD-6000, Cu, 10-80°, 12°/min, 0.02°; displacement on Bruker D8 (p. 29). Mixtures on SpeedMixer; impurity 1-20 wt%; uniform shift applied numerically to measured patterns; ball milling 1 h at 500 rpm; MoO3 drop-cast (p. 30). In situ: D8 with HTK 1200N, 50 °C start, 25 °C steps, 31/37/43 patterns (p. 30).
- Sample lists: abstract "a curated set of experimental patterns"; p. 5 "130 experimental patterns spanning 15 phases" with 61 pristine and 69 stress; methods list chemicals but no list of mixtures or weight fractions of the pristine set.
- Unstated: composition of each pristine mixture and its weighed fractions; how ground truth was checked; goniometer radius; baseline training data and hyperparameters; hardware for timing; repeat training seeds.

## 5. Supplementary material

Supplied in the same PDF (Notes S1-S4, Figs. S1-S17, Table S1). Nothing referred to is missing.

## 6. Data and code availability

Code and test patterns on GitHub (Szymanski-Group/galaxi), models on figshare. Not opened: the GitHub repository is outside this session's repository scope; figshare and galaxi-xrd.com were refused by the network policy.

## 7. Headline claims (tier)

1. Micro-F1 0.935 on experimental patterns (abstract) (2).
2. Outperforms search-match and prior deep-learning models (abstract) (2).
3. Robust to impurity fraction, crystallite size, shifts, displacement (abstract) (2).
4. Robust to texture (abstract) (2).
5. Performs well on in-situ data (abstract) (2).
6. Expands to large libraries without retraining (abstract) (1).
7. Classifiers trained for 64,594 structures (abstract) (1).
8. Deployed through a public web interface (abstract) (1).

## 8. Open questions

- Q-1 (p. 44 vs. p. 7): can pooled precision 0.941 follow from per-phase-count precisions that are all ≤0.931?
- Q-2 (p. 50): does the four-phase pattern contain MnO2 and LiFePO4 at all, and why are MnO peaks present?
- Q-3 (p. 12-13): do the refined weight fractions conserve Fe in the BiFeO3 series?
- Q-4 (p. 48): what happened at 275 °C in the CaTiO3 series?
- Q-5 (p. 7, 8): does the baselines' top-15 range match Fig. 3a?
- Q-6 (p. 9): are top-15 scores "slightly below" native ones (two-phase 0.971 vs. 0.941)?
- Q-7 (p. 12 vs. p. 13): BiFeO3 at 800 °C, 47.8 % (text) or ≈54 % (figure)?
- Q-8 (p. 14 vs. p. 53): are CNN+DARA precision and recall within the stated ranges?
- Q-9 (p. 17 vs. p. 25): does 0.46 M parameters match an FC layer of 8?
- Q-10 (p. 28): are baselines compared under the same training and tuning conditions?
- Q-11 (p. 24): is the noise σ computed on the same scale as the max-normalised signal it gates?
- Q-12 (p. 10): why are the 0.4° and 0.2 mm levels not plotted?
