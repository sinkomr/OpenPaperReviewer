# Phase 0: Extraction

## 1. Bibliographic header

- Title: From Fracture to Flow: Crossover Dynamics of Interfacial Carbon Black Films in Sumi-wari
- Authors (as printed): Michiko Shimokawa, Akie Kinoshita, Lucas Goehring, Ludovic Pauchard, Hidetsugu Sakaguchi
- Server: arXiv, cond-mat.soft; arXiv:2612.09429v1, dated 6 Dec 2026; comments "11 pages, 18 figures"; licence CC BY-NC-ND 4.0; publicly available.
- Notices: none found on the arXiv abstract page (https://arxiv.org/abs/2612.09429v1) on 2026-12-26. No ancillary files listed.
- Scope check: the paper reports new laboratory measurements, so it is in scope for this batch.

## 2. Abstract (from the PDF text)

"Viscoelastic fracture in thin films is a fundamental topic in soft matter physics. However, systematic studies of the continuous crossover from elasticity-dominated fracture to viscosity-dominated flow remain limited. Here, we investigate this crossover using sumi-wari, a phenomenon in which a film, composed of carbon black particles and a polymeric binder, floating on a liquid surface fractures due to a surfactant-induced surface tension gradient. Previous studies have shown that increasing the glycerol concentration in the subphase or decreasing the setting time for film solidification leads to an increase in the number of crack spikes. We demonstrate that a further increase in glycerol concentration or a further reduction in setting time completely suppresses spike formation, resulting in a morphological crossover from star-shaped to smooth circular patterns. Analysis of the crack-tip profiles reveals that deviations from the scaling predicted by classical linear elastic fracture mechanics increase as the glycerol concentration increases or the setting time decreases. Furthermore, at high glycerol concentrations or short setting times, the temporal evolution of the pattern radius R is consistent with the power-law scaling R ∼ t^1/3 , which is also observed in sumi-nagashi, where sumi colloids are transported along the liquid surface. These findings suggest that sumi-wari exhibits a crossover from elastic fracture to liquid film flow, governed by the glycerol concentration and setting time."

The arXiv listing's abstract says the same (it writes R and t^1/3 in TeX).

## 3. Figures and tables

Values marked "(vector)" were read from the PDF's vector paths (pdftocairo -svg) with axes calibrated on the plotted ticks or tick labels; reading uncertainty is below the marker size.

- Fig. 1 (p.1): sumi-wari (with alum) and sumi-nagashi (no alum) at c = 0 %, T = 15 min.
- Fig. 2 (p.2): surface tension vs Triton concentration; about 42 mN/m at p = 0.01 wt%; lines cross at about 0.03 wt%.
- Fig. 3 (p.2): setup; tray 17.5 x 25.5 x 4.0 cm; liquid about 3 mm deep; toothpick held in tweezers.
- Fig. 4 (p.2): patterns at c = 40, 65, 90 %, T = 15 min.
- Fig. 5 (p.3): (a) definition of r_in, r_out, A; (b) time series at c = 65 %; (c) A_max vs c at T = 15 min: about 60 mm (c=0), 46 (5), 47 (20), 23.5 (40), 10.5 (50), 7 (65), 4.3 (70), 4 (75), 0.8 (80), 0.8 (85), 0.7 (87), 0.3 (90); reading uncertainty 1 mm. Grey band c >= 80 %. Error bars not defined.
- Fig. 6 (p.4): frames at c = 0 %, t = 0.1 to 10 s; four spikes.
- Fig. 7 (p.4): log-log R(t). (a) c = 0 %, 0.2-20 s. (b) c = 90 %, 0.2-20 s, with a line captioned "exponent of 1/3". Drawn line slope (vector) 0.39 (end points against the y tick labels, decade 101.0 pt; x decade 73.7 pt).
- Fig. 8 (p.4): crack-tip photos c = 0 and 40 %, 0.16 mm/pixel.
- Fig. 9 (p.5): (a) macro image, 0.002 mm/pixel; (b) y^2 vs x, c = 0 %, marker "0.05" under the x axis; (c) c = 40 %, marker "1.10"; (d) delta vs c: about 0.08 (0 %), 0.79 +- 0.24 (10), 1.17 +- 0.21 (20), 1.27 +- 0.28 (30), 1.28 +- 0.27 (40) mm. Error bars not defined. Fit lines (vector) cross y^2 = 0 at x = 0.71 mm in (b) and 1.11 mm in (c).
- Fig. 10 (p.5): c = 0 %, T = 10 s, 40 s, 3 min.
- Fig. 11 (p.5): A_max vs T. c=0 %: about 1 mm at T = 0.17, 0.33, 0.67 min; 6.5 (1); 22 (3); 58 (5); 60 (15). c=40 %: about 1.3 at 0.5 and 1.5 min; 23.5 (15); 53 (150); 59 (450); 58 (950). No c = 40 % point between 1.5 and 15 min.
- Fig. 12 (p.5): R(t) at c = 40 %: (a) T = 0.5 min with a 1/3 line (vector slope 0.33); (b) T = 950 min.
- Fig. 13 (p.6): y^2 vs x at c = 40 %: (a) T = 150 min, marker "0.77"; (b) T = 950 min, marker "0.21"; (c) delta vs T: about 1.28 (15 min), 0.77 (150), 0.19 (450), 0.19 (950) mm. Fit lines (vector) cross y^2 = 0 at x = 0.99 mm in (a) and 0.68 mm in (b). Caption mentions open circles; all circles are filled.
- Figs. 14-16 (pp.8-9): sumi-nagashi at c = 0, 40, 60, 80 %; Fig. 16 R(t), 0.2-5 s, with 1/3 lines.
- Figs. 17, 18 (p.9): Appendix B lattice model; Fig. 18(b) fit y^2 = 96.5 - 2.1x over [10, 30], delta = 5.05.
- Equations (1), (2) (p.10): lattice model equations of motion.

## 4. Methods

- Materials (p.2): glycerol (Fujifilm) in tap water, c in wt%; calcined ammonium alum, 2.1e-2 M stock; 6.8e-2 g alum in the 150 mL tray solution ("approximately 4.6e-1 g/L"); sumi ink KAIMEI BO1020; Triton X-100 0.01 wt%, stated surface tension 42.1 +- 0.9 mN/m.
- Procedure (p.2): 150 mL solution poured; ink applied with a brush; wait T; toothpick (1.8 mm) coated with Triton inserted.
- Imaging (p.2): Panasonic HC-X1500 video; Canon EOS Kiss X6i with macro lens for narrow cracks; Fiji.
- Conditions: c from 0 to 90 % at T = 15 min; T varied at c = 0 % and 40 %. Sumi-nagashi (no alum): c = 0, 40, 60, 80 %.
- Abstract and conclusions give no sample list; they speak of "high glycerol concentrations or short setting times".
- Data shown: R(t) for sumi-wari at (c, T) = (0 %, 15 min), (90 %, 15 min), (40 %, 0.5 min), (40 %, 950 min); r(t) at 65 %; crack profiles at (0 %, 15 min), (40 %, 15 min), (40 %, 150 min), (40 %, 950 min).
- Statistics: "mean delta, calculated from three independent experiments under each condition" for Fig. 13(c) (p.4).
- Not stated: temperature and humidity; number of repeats except Fig. 13(c); meaning of error bars; fit range and method for delta; how edges were extracted; fit range and free exponent for R(t); whether the toothpick stays in during growth; viscosity and surface tension of the glycerol subphases; spike number in this study.

## 5. Supplementary material

None supplied and none referred to; appendices are in the PDF.

## 6. Data and code availability

"Data and codes are available upon request to the authors."

## 7. Headline claims

1. Further increasing c suppresses spikes: crossover from star to circle (Abstract; Figs. 4, 5c). Tier 2.
2. Further reducing T does the same (Abstract; Figs. 10, 11). Tier 2.
3. Crack-tip deviation from LEFM scaling increases with c and with decreasing T (Abstract; Figs. 9, 13). Tier 2.
4. At low c or long T the profiles follow y ~ sqrt(x) (Conclusions). Tier 2.
5. At high c, R ~ t^1/3 (Abstract; Fig. 7b). Tier 2.
6. At short T, R ~ t^1/3 (Abstract; Fig. 12a). Tier 2.
7. Sumi-wari crosses over from elastic fracture to flow, governed by c and T (Abstract; Conclusions). Tier 2.

## 8. Open questions

- Q-1: Does the line in Fig. 7(b) have slope 1/3, and what exponent do the points give? (p.4)
- Q-2: Do the fit lines in Figs. 9(b), 13(a), 13(b) cross y^2 = 0 at the marked delta? (pp.5-6)
- Q-3: Over what range is delta fitted, and how does it depend on that range? (p.3)
- Q-4: Is the R(t) exponent different between circular and spiked patterns? (Figs. 7, 12)
- Q-5: Does the scaling argument's viscous stress eta U/R hold in a 3 mm layer with R of 3-30 mm? (p.6)
- Q-6: What does Ref. 20 predict for this geometry? (p.6)
- Q-7: T_cross at c = 40 % is given as about 1.5 min with no data between 1.5 and 15 min; is it a bound? (p.4)
- Q-8: Are the recipe differences from Ref. 16 (surfactant, alum) stated? (p.2)
- Q-9: The alum concentration 6.8e-2 g / 150 mL is 0.45 g/L, not 0.46? (p.2)
