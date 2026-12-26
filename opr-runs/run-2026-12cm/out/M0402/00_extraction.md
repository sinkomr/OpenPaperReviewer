# Phase 0: Extraction

## 1. Header

- Title: Nanoscale two-component structural relaxation in the fragile metallic glass Pd42.5Ni7.5Cu30P20 revealed by five-dimensional scanning transmission electron microscopy
- Authors: Katsuaki Nakazawa, Hidemi Kato, Tetsu Ichitsubo, Shinji Kohara, Kazutaka Mitsuishi, Koichi Tsuchiya
- Venue: arXiv preprint (cond-mat.soft), arXiv:2611.35661v1, 26 Nov 2026; 9-page letter plus 26-page Supplemental Material (21 figures, 1 table) in the same PDF. Publicly available.
- Landing page (https://arxiv.org/abs/2611.35661v1): no correction, withdrawal or journal reference.

## 2. Abstract

"Measurements without nanoscale spatial resolution have shown that the structural relaxation of metallic glasses can consist of multiple components, but it remains unclear whether these components coexist locally or appear only after averaging over regions that each relax with one component. Using in situ five-dimensional scanning transmission electron microscopy with a sub-nanometer probe, we measured the local relaxation of the fragile metallic glass Pd42.5Ni7.5Cu30P20 near its glass transition temperature and tested at each position whether one or two Kohlrausch–Williams–Watts components are required. At 558 K most positions require two components, so the relaxation within nanometer-scale volumes consists of two distinct processes rather than one process. As the temperature is increased toward the glass transition, the fraction of positions requiring two components decreases, and the local relaxation changes from two-component to one-component. Positions with a higher degree of structural order show a larger contribution from the slow component, which indicates that the two-component relaxation is linked to the local atomic structure."

The listing abstract matches.

## 3. Figures, tables, equations

- Eqs. (1)-(2), p. 2: two-time correlation function over 4.4-4.6 nm^-1 and its average g(r,t). Eq. (3): sum of two KWW functions, tau_fast <= tau_slow, fraction f, no baseline. Eq. (4): speckle contrast V. Eqs. (5)-(6): symmetry order.
- Fig. 1, p. 3: two example g(r,t) at 558 K. (a) one-component sufficient, tau = 457 s, gamma = 0.46. (b) two required, tau_fast = 40 s, tau_slow = 637 s, f = 0.48; the one-component curve starts near 0.73 while data start near 0.96 (read from the plot, +/- 0.02).
- Fig. 2, p. 3: (a) two-component fraction and synthetic false-positive rate against T. (b) mean residuals at 558 K; two-component residual +0.043 at 1.9 s, minimum about -0.009 near 15-25 s, maximum about +0.004 near 85 s (read at 300 dpi, +/- 0.002).
- Fig. 3, p. 4: maps of tau_fast, tau_slow, f, tau_s at 558 K and their distributions; tau_slow has a secondary group near 2-3 x 10^4 s.
- Fig. 4, p. 5: (a) fraction and mean f against T; truncated-data triangles. (b) Arrhenius plot; fits 558-568 K (tau_fast, tau_slow), 558-578 K (tau_s).
- Fig. 5, p. 7: structural-parameter maps at 558 K. Fig. 6, p. 8: partial Spearman correlations.
- Fig. S1: EELS thickness, diffraction patterns. Fig. S2: thickness dependence at 533 K (fraction 0.64-0.79, median f 0.23-0.39, 15-65 nm).
- Fig. S3: (tau, gamma) scatter at 558 K; many points at gamma = 2.0 (both components) and at gamma = 0.2 (slow), tau_slow up to the 10^7 s bound.
- Table S1: fraction (BIC) 0.61, 0.27, 0.11, 0.05, 0.02 at 558-578 K; F-test 0.65, 0.31, 0.14, 0.08, 0.04; uncorrected BIC 0.81, 0.47, 0.26, 0.14, 0.04; n_eff 63, 56, 48, 59, 89; rho1 0.64, 0.67, 0.50, 0.41, 0.24; false positives 0.0, 0.2, 0.5, 0.0, 0.0 %. N = 2500.
- Fig. S4: structural correlation time tau_V = 346 s (558 K) to 12 s (573 K). Fig. S5: f-V correlation in time segments. Figs. S6-S12: all fit maps 558-588 K. Figs. S13-S19: structural maps. Fig. S20: crystallization. Fig. S21: correlations before and after controlling V.

## 4. Methods

- Sample: one metallic glass, Pd42.5Ni7.5Cu30P20, m about 58.5, Tg about 570 K; FIB-prepared TEM sample; 50-60 nm; 10 nm amorphous carbon on each face. Sample lists: abstract, methods and conclusion name the one alloy; the supplement also names a data set "PNCP 003" at 533 K. All figures show this sample.
- Instrument: JEM-ARM200F, cold FEG, 4DCanvas camera, 200 kV, 1.6 mrad, 8.9 pA, probe 0.8 nm FWHM, depth of focus about 500 nm, step 0.27 nm, 60 x 180 positions, dwell 133 us, 264 x 264 pixels of 0.058 nm^-1 binned 4 x 4, frame interval 1.9 s, Protochips Fusion holder, 558-578 K (supplement also 533-588 K). 600 frames up to 563 K, 300 from 568 K.
- Analysis: fits by trust-region reflective algorithm; bounds tau 1 to 10^7 s, gamma 0.2-2.0, f 0-1; one-component with baseline |B| <= 0.1; BIC with n_eff = n(1-rho1)/(1+rho1); longest delay is half the measurement (554 s or 277 s).
- Statistics: synthetic null (600 per T); Spearman correlations, toroidal-shift surrogate, false-discovery-rate correction.
- Left unstated: specimen drift and any correction for it; electron fluence and any beam-effect check; equilibration time at each temperature and temperature order or heating rate; whether all temperatures use the same field; temperature calibration; how the 2500 analyzed positions were chosen; the BIC expression and parameter count; fit starting values.

## 5. Supplementary material

Included in the PDF; all cited items are present.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. At 558 K most positions require two components (abstract, III A, V). Tier 2.
2. Relaxation within nanometer-scale volumes consists of two distinct processes (abstract, V). Tier 3.
3. The two-component fraction decreases toward Tg (abstract, III C). Tier 2.
4. The local relaxation changes from two-component to one-component (abstract, V). Tier 2.
5. Higher structural order goes with a larger slow contribution (abstract, III D, V). Tier 2.
6. The two-component relaxation is linked to local atomic structure (abstract, V). Tier 2.

## 8. Open questions

- Q-1: Would a one-component KWW with an unbounded constant offset do as well as two components? (pp. 2-3)
- Q-2: Was specimen drift over about 1100 s measured or corrected? (p. 2)
- Q-3: What fluence did each position receive, and do the times depend on dose rate? (p. 2)
- Q-4: Does a single process whose rate changes during the measurement pass the BIC test? (pp. 3, 7; supplement III)
- Q-5: Why does the text call the two-component residual flat when Fig. 2b shows structure? (p. 3)
- Q-6: How many fits sit on parameter bounds? (Fig. S3)
- Q-7: Is ref. [9] an XPCS study? (pp. 1, 5)
- Q-8: Is the nearest-neighbor correlation of f more than probe overlap? (p. 4)
- Q-9: Can two components be detected at all at 578 K with this time resolution? (p. 4)
- Q-10: The F-test is called nested in the main text but the models are called not nested in the supplement. (p. 3; supplement II)
- No text addressed to a reviewer or an AI system was found.
