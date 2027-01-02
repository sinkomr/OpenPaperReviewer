# Phase 0: Extraction

## 1. Bibliographic header

- Title: Active learning molecular beam epitaxy of complex quantum materials
- Authors as printed: Raghutheja Bollampally, Soumya Sankar, Yuqi Qin, Berthold Jäck
- Server: arXiv, cond-mat.mtrl-sci; arXiv:2608.17742v1, submitted 18 Aug 2026; publicly available
- Notices: none found on https://arxiv.org/abs/2608.17742v1 (no withdrawal, no comments field). No ancillary files listed. 10 pages.

## 2. Abstract (verbatim, from the PDF)

> The integration of machine learning (ML) into materials science offers a transformative pathway toward fully autonomous synthesis workflows. For precise thin-film deposition techniques like molecular beam epitaxy (MBE), this automation is critical to overcome the time-consuming, manual navigation of high-dimensional thermodynamic phase spaces. Existing approaches for ML-assisted thin film growth predominantly rely on continuous Bayesian optimization (BO) models that assume smooth parameter landscapes. Consequently, they struggle to capture the abrupt crystallographic phase boundaries and narrow growth windows inherent to binary quantum materials. Here, we demonstrate an active learning protocol based on Sequential Model-Based Optimization (SMBO) designed specifically for the closed-loop MBE of such compounds. To overcome the limitations of continuous models while retaining the efficient exploration-exploitation logic of traditional BO, we combine a random forest surrogate model capable of capturing highly non-linear phase transitions and thermodynamics constraints of the growth process with an expected improvement function to predict optimum growth parameters. We apply this combined SMBO framework to the MBE of the topological Weyl ferromagnet Fe3 Sn, which exists as a metastable line compound. Using a small initial training set of fewer than twenty growth iterations, our active learning loop rapidly navigates a complex optimization landscape to identify an optimum growth window bounded by sharp transitions. Within only four active learning iterations, the absolute predictive error is halved to ≈ 10%. This data-efficient framework paves the way for the autonomous discovery and thin-film synthesis of functional quantum materials.

The listing abstract was compared at its opening only; no difference seen there.

## 3. Figures, tables and equations

- Fig. 1 (p. 2): schematic fitness landscape and closed-loop cycle. No data.
- Fig. 2 (p. 5): (a) inputs and targets for Growth Iteration 7: flux ratio 1.27, filament power 4.22 W, substrate quality 80.57%, EDS ratio 3.06, XRD FWHM 0.49°, RHEED quality 71.45%. (b) one θ–2θ scan, 30–50°: Fe3Sn(0002) near 41.2°, Al2O3(0006) near 41.9°, Pt(111) shoulder near 39.8°. (c) RHEED image. (d) horizontal cut. (e) vertical cut.
- Fig. 3 (p. 7): (a) SMBO schematic. (b) holistic score against filament power, 21 points, GPR mean (flat, about 64.3) with ±2σ band about 41.3–87.4, RF curve about 54–71. (c) EI map, 17 circles, star near 3.6 W and flux 0.83, dashed box about 3.4–3.8 W by 0.74–0.96; colour bar 0.0 to about 0.38. (d) importances 0.41, 0.37, 0.22.
- Fig. 4 (p. 8): (a) LOOCV predicted against actual score, N = 21, MAE = 10.16. (b) "Mean Absolute Error" for growths 18–21: about 21.2, 13.3, 13.9, 10.1.

Values read from Fig. 3(b) (p. 7), reading uncertainty about ±0.02 W and ±0.5 score: (power W, score) (3.14, 67.5), (3.20, 41.1), (3.26, 54.3), (3.31, 43.2), (3.33, 68.0), (3.35, 60.8), (3.40, 79.3), (3.40, 75.8), (3.40, 66.8), (3.40, 48.0), (3.46, 73.5), (3.46, 62.6), (3.50, 84.8), (4.10, 52.5), (4.22, 71.5), (4.43, 71.1), (4.67, 68.0), (4.93, 52.8), (5.41, 75.4), (5.41, 69.2), (5.41, 64.8).

Values read from Fig. 4(a) (p. 8) by pixel position, ±0.3, as (actual, LOOCV predicted):
Runs 1–17 (blue): (41.0, 55.9), (43.2, 61.6), (52.6, 68.4), (52.8, 66.5), (54.2, 55.0), (60.8, 61.4), (64.7, 64.9), (66.7, 64.8), (67.4, 46.7), (68.0, 60.3), (67.9, 72.2), (69.2, 71.7), (71.1, 60.4), (71.4, 69.5), (75.3, 67.8), (79.2, 66.2), (84.8, 63.5).
Runs 18–21 (stars): (47.9, 69.0), (75.7, 62.5), (73.4, 59.7), (62.5, 72.5).

Equations: (1) S_total = 0.50 S_RHEED + 0.25 S_EDS + 0.25 S_XRD; (2) P_RHEED = 0.40 FWHM_side + 0.20 Width_mean + 0.20 FWHM_center + 0.20 V_curve, S_RHEED = (1 − P_RHEED)·100; (3) S_EDS = 100 exp[−(r − 3.0)²/(2σ²)], σ = 0.5, with an analogous XRD Gaussian, σ = 1.5°; (4), (5) expected improvement.

## 4. Methods as stated

- Substrate: c-plane sapphire, 5 nm Pt(111), annealed 1300 K in air, degassed at ≤ 5×10^-10 mbar (p. 2–3).
- Fe and Sn co-evaporated from effusion cells at 1.2 Å/min; flux ratio JFe/JSn 0.5–1.2; heater power 3.0–4.7 W, "roughly 100–215 °C" (p. 3).
- Characterisation: post-growth RHEED, XRD, EDS (p. 3).
- Dataset: 17 historical growths and 4 AL growths (p. 3). Figs. 3(b) and 4(a) show 21 growths; Fig. 3(c) shows 17 circles.
- Model: random forest and Gaussian process compared by LOOCV; expected improvement (p. 4–6).
- Sample lists: abstract "fewer than twenty growth iterations"; methods "17 historical growth iterations" plus four; Sec. III A "sparse 17-iteration dataset"; Fig. 4 "N = 21"; conclusion "21 total iterations".

Not stated: a table of growths (inputs and scores); forest hyperparameters; GP kernel parameters and noise term; definition and calibration of the flux ratio; film thickness; growth temperature per sample; normalisation of the RHEED metrics in Eq. (2); EDS settings and uncertainty; XRD instrument width; which filament powers and flux ratios the AL runs used; the values of the inputs held fixed in Fig. 3(b),(c); any repeat growth.

## 5. Supplementary material

None supplied and none referred to. Processing details are said to be in the code repository.

## 6. Data and code availability

Stated as open at https://github.com/raghu0415/Fe3SnMLfolder.git (p. 8–9). The repository was not opened in this run: the request to add it to the session was refused by the tool's permission check.

## 7. Headline claims

| Registry id | Claim | Location | Tier |
|---|---|---|---|
| F-01 | SMBO protocol demonstrated for closed-loop MBE | Abstract | 2 |
| F-08 | Initial training set of fewer than twenty growths | Abstract | 1 |
| C-08 | RF captures non-linear transitions and constraints, with EI | Abstract | 2 |
| E-04 | Optimum window bounded by sharp transitions identified | Abstract | 2 |
| E-01 | Predictive error halved to ≈10% in four iterations | Abstract; conclusion | 2 |
| D-01 | "Plateau of Success" window | Sec. III B; conclusion | 2 |
| D-05 | Temperature and substrate quality dominate | Sec. III C; conclusion | 2 |
| F-05 | New benchmark for data efficiency | Sec. IV | 3 |

## 8. Open questions

- Q-1: Is Fig. 4(b) a mean error over anything, or the four single-sample residuals of Fig. 4(a)? (p. 8)
- Q-2: Does the random forest predict better than the mean of the other samples? (p. 6, 8)
- Q-3: Was the model comparison made on 17 or 21 samples? (p. 5–6, 8)
- Q-4: Why do Figs. 2(a), 3(b) and 3(c) show flux ratios and powers outside the stated ranges? (p. 3, 5, 7)
- Q-5: Does Eq. (1) applied to Fig. 2(a) give the score plotted at 4.22 W? (p. 4, 5, 7)
- Q-6: Where were Runs 18–21 grown, and was the starred point grown? (p. 7)
- Q-7: What calibrates the flux ratio, and how does a ratio near 0.8 give Fe3Sn films at ≤ 215 °C? (p. 3, 6)
- Q-8: Does one θ–2θ reflection establish phase purity and epitaxy? (p. 5)
- Q-9: Why does Fig. 2(c) label the film surface (111) when the film reflection is (0002)? (p. 5)
