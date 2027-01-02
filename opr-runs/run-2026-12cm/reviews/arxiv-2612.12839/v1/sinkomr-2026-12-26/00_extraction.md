# Extraction

## 1. Bibliographic header

- Title: Ultra-high-capacity and Stable Cathodes for Sodium-ion Batteries Discovered by Lifecycle-aware Active Learning
- Authors: Xuyu Dong, Biao Ran, Ye Wei, Yi Zhong, Mingwei Li, Chao Yang, Da Shu, Jiao Zhang, Zheng Liu, Chaopeng Fu
- Server and identifier: arXiv:2612.12839v1 (cond-mat.mtrl-sci), submitted 8 December 2026; publicly available. 25 pages.
- Notices: the listing https://arxiv.org/abs/2612.12839 shows no withdrawal, correction or comment on errors; no ancillary files (checked in this run).

## 2. Abstract (verbatim)

"Sodium-ion batteries are widely regarded as one of the most promising next-generation energy-storage technologies, yet overcoming the long-standing trade-off between capacity and cycling stability remains a central challenge in multicomponent cathode design. Trial-and-error discovery is slow in this high-dimensional space, while composition-only screening and predictions based on static DFT-relaxed structures overlook the effects of synthesis conditions and cycling protocols. A lifecycle-aware active-learning framework encodes composition, processing, and cycling protocol (CPP) descriptors to predict capacity and retention. The CPP-based model improves predictive accuracy and generalizes to unseen samples. Each closed-loop round screens ~250,000 candidates from a 20-trillion space. A phenomenological, structure-motivated atomic-structure propensity index (Ψ) narrows the high-performance set to ~400 candidates, from which four are synthesized for model updating. Across three rounds, 10 of 12 AI-selected P2 cathodes surpass the Pareto front constructed from the collected literature data. The best cathode delivers 203 mAh g-1 at 0.1 C, 98.9% retention after 100 cycles at 1 C, and 0.009% average capacity decay per cycle over 4000 cycles at 20 C. Atomic-resolution STEM reveals Cu-rich coherent atomic layers whose localized strain fields are consistent with pinning TMO2 slabs and suppressing irreversible phase transitions, providing a structural basis for long-life Na+ storage."

The listing's abstract matches.

## 3. Figures, tables and equations

- Fig. 1 (p. 5): workflow. Panel A is labelled "~ 200000000000000 candidate space" (15 digits, 2 x 10^14); the text says ~20 trillion (2 x 10^13).
- Fig. 2 (p. 7): literature dataset. 228+43 capacity and 191+29 retention records; 900 °C/12 h 162, 900 °C/15 h 78; three non-Na elements 263; five 23.
- Fig. 3 (p. 11): A, cross-validation R2 for retention only (composition-only LaSAN 0.67; CPP LaSAN 0.88, CNN 0.73). B, parity plots; representative split train/test MAPE 2.6/7.9 % (retention), 1.5/2.6 % (capacity), R2 0.98/0.94 and 0.99/0.98. C, score surfaces. D, predicted candidates. E, UMAP. F, literature Pareto front: (120 ± 1, 99) Ref. 38; (180, 93.5) Ref. 40; (182, 82) Ref. 39; (196, 69) Ref. 41; (206, 39) Ref. 8; arrows "70 %" and "155 %".
- Table 1 (p. 9): 12 AI-selected and 4 "OOD" samples with compositions, measured and predicted retention and capacity. R3-4: Na0.66Ni0.20Fe0.07Mn0.66Cu0.03Zn0.01Al0.03O2; retention 98.85 (pred. 89.29 ± 3.45); capacity 203.04 (pred. 200.20 ± 14.54).
- Fig. 4 (p. 13): A, first discharge capacity and initial Coulombic efficiency (ICE) for 12 samples; R3-4 ICE ≈ 104 ± 1 %, read from the bar. B, 100-cycle retention at 1 C, bars only. C, SHAP. D, 0.1 C, 1.5–4.5 V, 50 cycles: 89.7 % vs 79.8 %. E, rates 0.1–20 C. F, 10 C, 1200 cycles: 70.2 % vs 61.1 %. G–H, 1.5 Ah pouch cell vs hard carbon, 0.5 C, 94.2 % after 300 cycles, N/P = 1.1.
- Fig. 5 (p. 15): A, XRD of R3-4 and Cu-free (weak unlabelled reflections near 37, 38 and 43° in the Cu-free trace). B, [001] image. C–F, cross-section STEM. G, GPA map, scale ±0.5, component not named. H–I, EDS maps (one Cu-enriched line in H).
- Fig. 6 (p. 15): O K-edge mRIXS (pristine, 1st and 2nd charge to 4.5 V); ex situ Ni, Fe, Cu K-edge XANES (4.2 V, 2.0 V).
- Fig. 7 (p. 17): A, C, in situ XRD, 0.2 C, OCV–4.2–2.0 V; (002) swing marked 0.59° (R3-4) and 0.94° (Cu-free). B, D, Δc/c (plotted positive: +1.76 %, +2.35 %), Δa/a (≈ −1.7, −2.4 %), ΔV/V (−1.71, −2.79 %). E–H, Mn K-edge XANES/EXAFS pristine and after 100 cycles. I, J, microscopy after 100 cycles; panel I shows a dark linear gap in the enlarged view of R3-4.
- Eqs. (1)–(5) (pp. 19–20): Ψ = (σ²(ΔH) + λ σ²(Φ)) · S_penalty · H_penalty. λ, k, S_mid and element data are not given.

## 4. Methods

- Samples: 12 AI-selected P2 oxides (Table 1: R1-1…R3-4); one Cu-free control Na0.66Ni0.2Fe0.07Mn0.69Zn0.01Al0.03O2 (p. 12); four further "OOD" compositions in Table 1 only. Abstract: "10 of 12 AI-selected P2 cathodes"; results: "twelve resulting materials"; conclusion: "ten cathodes that surpass". Data shown: all 12 in Fig. 4A, B; R3-4 and Cu-free in Figs. 4–7.
- Synthesis (p. 20): solid state, 550 °C 2 h, 900 °C 15 h, air; 3 % excess Na2CO3, 5 % excess LiOH.
- Cells (pp. 20–21): 80:10:10 electrode, ≈2 mg cm-2, CR2032 against Na metal, 1 M NaClO4 EC:PC + 5 % FEC, 30 °C. 1 C = 140 mA g-1.
- Model (pp. 18–19): 18 descriptors; separate models for capacity (0.1 C) and 100-cycle retention (1 C); 10-fold cross-validation.
- Characterisation (p. 21): SEM, TEM, Cu-Kα XRD 2°/min, ICP, XAS (SSRF), XPS, EELS.
- Not stated: voltage windows used for the 12 samples and for the 1 C and 20 C tests; number of cells per result; the pouch cell's construction, hard carbon, presodiation and electrolyte amount; mRIXS instrument; STEM/EDS/GPA, GITT and in situ XRD settings; LaSAN hyperparameters; DANTE settings; grid of the search space; how four samples were chosen from ~400; the Ψ constants; fold construction.

## 5. Supplementary material

The paper lists Notes S1–S2, Figs. S1–S45 and Tables S1–S16. None is in the arXiv submission and there are no ancillary files; there is no published version to check. Headline claims that depend on it: 20 C / 4000 cycles (figs. S39–S40), 1 C curves (figs. S31–S33), phase purity (tables S1–S12).

## 6. Data and code availability

"The data are available from the corresponding authors on reasonable request. Source data are provided with this paper" (p. 25; no source data are in the submission; code is not mentioned).

## 7. Headline claims

| Claim | Location | Tier |
|---|---|---|
| CPP inputs improve accuracy | Abstract; p. 7 | 2 |
| Model generalizes to unseen samples | Abstract; p. 8 | 2 |
| 10 of 12 surpass the literature front | Abstract; p. 10 | 2 |
| 203 mAh/g at 0.1 C | Abstract; p. 18 | 3 |
| 98.9 % after 100 cycles at 1 C | Abstract; p. 12 | 3 |
| 0.009 %/cycle over 4000 cycles at 20 C | Abstract; p. 12 | 3 |
| Cu-rich coherent layers | Abstract; p. 14 | 2 |
| Strain fields consistent with pinning and suppressing irreversible transitions | Abstract; p. 14, 16 | 2 |

## 8. Open questions

- Q-1 (p. 9): How is the first charge of R3-4 (203/1.04 ≈ 195 mAh/g) larger than its Na content allows (≈173 mAh/g)?
- Q-2 (p. 12): What voltage window and how many cells underlie the values in Fig. 4?
- Q-3 (p. 8): The text's R2/MAPE values for the representative split do not match Fig. 3B?
- Q-4 (p. 5/9): Is the search space 2 x 10^13 (text) or 2 x 10^14 (Fig. 1A)?
- Q-5 (p. 10): "70 % higher capacity" than the best reported, when the plotted front reaches 206 mAh/g?
- Q-6 (p. 10): Is comparing measured values with model-predicted literature values like for like?
- Q-7 (p. 17): Why does Fig. 7B show c expanding when the text says contraction?
- Q-8 (p. 17): Fig. 7I shows a gap in R3-4, while the text says no microcracks?
- Q-9 (p. 15): Are the extra reflections in the Cu-free XRD impurity phases?
- Q-10 (p. 9): What are the "OOD" rows of Table 1? The text does not explain them.
- Q-11 (p. 10): Are the 12 predictions in Table 1 made before synthesis?
- Q-12 (p. 15): Which strain component and sign does Fig. 5G show?
- Q-13 (p. 24): Ref. 42 is listed but not cited in the text?

No text addressed to a reviewer or an AI system was found.
