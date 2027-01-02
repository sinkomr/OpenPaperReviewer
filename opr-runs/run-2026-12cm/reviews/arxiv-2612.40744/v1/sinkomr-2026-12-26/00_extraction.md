# Phase 0: Extraction

## 1. Bibliographic header

- Title: An Event-based Interpretation of the Strain Driven Kovacs Effect in Disordered Materials
- Authors (as printed): Antoine Faulconnier, Jules Chamoy, Noé Baup, Natan Janke, Muhittin Mungan, Damien Vandembroucq, Audrey Steinberger, Caroline Crauste-Thibierge
- Server: arXiv, cond-mat.soft. Identifier arXiv:2612.40744. Version v1 (submitted 24 Dec 2026; PDF dated December 25, 2026). Public: yes.
- Notices on the listing (https://arxiv.org/abs/2612.40744v1): none seen. Comments: "11 pages, 5 figures" (the PDF has 6 numbered figures).

## 2. Abstract (verbatim, as in the PDF; line-break hyphens joined)

"The Kovacs effect under mechanical deformations describes the non-monotonic stress relaxation following a sudden unloading strain step. Such stress-relaxations have been observed across a wide range of disordered materials and therefore suggest a common underlying mechanism. Here we present a micro-mechanical analysis of the Kovacs-effect. We perform experiments on two disordered materials, polymer sheets and knitted fabrics. We find that despite their highly different microstructure, both experiments display the characteristic non-monotonic stress relaxation of the Kovacs effect, with the time of occurrence of the stress peak exhibiting the same scaling behavior. Noting that in both materials the relaxation dynamics is controlled by localized rearrangements of the disordered structures, we formulate a simple mesoscopic elastoplastic model of the Kovacs effect, whose relaxation dynamics reproduces remarkably well the findings observed in our experiments. The analysis of our model reveals how the application of a strain step causes an aging of energy barriers along the direction of loading while at the same time rejuvenating those opposite to it, thereby tapping a fountain of youth. This direction-dependent evolution of forward and reverse barriers turns out to be responsible for the non-monotonic stress relaxation. Since our underlying model is event-based and driven by activities at the weakest sites, our results imply that neither temperature nor barrier-crossing times are essential for reproducing the experimentally observed non-monotonic stress relaxations in a broad range of disordered materials."

The listing abstract matches apart from a pair of LaTeX braces around "following a sudden unloading strain step".

## 3. Figures, tables, equations

- Fig. 1 (p. 2): two-step strain protocol and force response; defines M, W, K, P.
- Eq. (1) (p. 2): alpha_K = dF_P/dF_K = (F_P - F_K)/(F_W - F_K).
- Fig. 2 (p. 3): 3 rows (polymer, knit, model) x 4 columns (step sweep, step sweep rescaled, waiting-time sweep, rescaled). Vertical axis of rescaled panels is (F-F_K)/dF_W.
  - Model, column 4: peak positions (t-t_K)/t_W move from about 0.04 to about 0.74 (log axis, ±20 %).
  - Knit, column 4: peaks from about 0.37 to 0.8.
- Fig. 3 (p. 4): peak time dt_P and alpha_K against d-lambda (left) and t_W (right). Readings from 500-600 dpi crops.
  - Polymer, step sweep: d-lambda 0.005, 0.0075, 0.010, 0.0125, 0.015; dt_P about 37, 86, 150, 350, 750 s (±10 %, log axis); alpha_K about 0.198, 0.228, 0.240, 0.242, 0.232 (±0.005).
  - Polymer, waiting sweep: t_W = 0.25, 0.5, 0.75, 1, 2, 5, 10, 20, 100, 200 s; dt_P about 1.25, 2.3, 1.7, 2.1, 4.4, 7.4, 18, 38, 170, 370 s; alpha_K 0.08 to 0.245.
  - Knit, step sweep: d-lambda about 0.003, 0.007, 0.010, 0.015, 0.020, 0.031; dt_P about 2.6, 6, 10.5, 20.5, 34, 76 s; alpha_K 0.108 to 0.163.
  - Knit, waiting sweep: 15 points, t_W about 1.4 to 150 s; dt_P about 0.5 to 120 s; alpha_K 0.015 to 0.255.
  - Model, step sweep: d-lambda 2, 4, 6, 8, 10 (x1e-3); dt_P 0.09, 0.28, 0.55, 0.86, 1.38 (±0.02); alpha_K 0.078 to 0.282.
  - Model, waiting sweep: t_W = 0.25 to 2.75 in steps of 0.25; dt_P about 0.01, 0.07, 0.16, 0.28, 0.43, 0.68, 0.78, 1.13, 1.32, 1.72, 2.06 (±0.03); alpha_K 0.004 to 0.33.
- Eqs. (2), (3) (p. 3-4): dressed local strengths and gaps.
- Fig. 4 (p. 6): gaps g+ and g- and stress against events/N^2, t_W = 2.25. Before the step g+ = g- = 0.655; circles at lambda_2: g+ = 0.74, g- = 0.38 (±0.01); stress 0.205 to 0.007 (±0.005). Stress maximum near t = 3.6.
- Fig. 5 (p. 7): distributions of forward and reverse strengths (a-c), "P_mode" (d), half-maximum position g_05 (e, with inset of rates).
- Fig. 6 (p. 10): knit sample on biaxial frame.

## 4. Methods

- Polymer (p. 9): MAKROFOL DE 1-1 polycarbonate film, 125 um, dog-bone 12 x 7 cm, gauge width 5 cm, Instron 68SC-1, rate 7.5e-3 /s, lambda_1 = 1.035. "tW = 20 s and ∆λ = −0.0150, −0.0050, 0.0000, 0.0050, 0.0075, 0.0100, 0.0125, 0.0150, 0.0200, 0.0250". "At fixed ∆λ = 0.0050, we choose tW = 0.5, 1, 2, 5, 10, 20, 50, 100, 200 s".
- Knit (p. 9-10): polyamide monofilament 140 um, jersey, 9.74 mm per stitch, core 50 x 50 of 70 x 70 stitches, biaxial frame, strain from image analysis, L0 = 149.8 ± 0.5 mm, lambda_1 = 1.10. "∆λ = -0.011,-0.007, -0.004, 0.000, 0.003, 0.007, 0.01, 0.015, 0.02 and 0.031" at t_W = 21.3 s; at d-lambda = 0.01, "tW = 1.4, 3.4, 5.4, 11.4, 21.3, 40.3, 78.3 and 150.3 s". Five realizations per condition with a reset protocol; linear-time curves are single realizations, rescaled curves are averages.
- Model (p. 10): N = 32, mu = 10, Weibull(beta = 2, lambda = 1) thresholds, 500 realizations, poorly annealed samples per ref. [52], strain 0.05; step sweep at t_W = "2.25 s" with 0.04 <= eps_2 <= 0.06 in increments of 0.0025, "±0.0025,±0.005,±0.0075,...±0.02"; waiting sweep at d-eps = 0.01, t_W = 0.25 to 2.75.
- Samples shown: one polymer film type, one knit, one model parameter set.
- Unstated: number of polymer specimens and repeats; whether specimens are reused; temperature and humidity; knit loading rate; step (unloading) rate for either material; how polymer strain is measured; force-sensor noise and drift; how peak time is located; what the knit error bars are; the reset protocol; fit ranges and uncertainties of exponents.

## 5. Supplementary material

None supplied; no ancillary files on the listing; the text refers to none. A companion paper [62] (arXiv:2612.39561) is referred to for the mean-field analysis.

## 6. Data and code availability

No statement in the paper.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| 1 | Both materials show the Kovacs non-monotonic relaxation | abstract, p. 2-3 | 2 |
| 2 | Peak time has the same scaling behavior in both | abstract, p. 3 | 2 |
| 3 | Experiments are remarkably similar, qualitatively and quantitatively | p. 8 | 2 |
| 4 | Relaxation in both materials is controlled by localized rearrangements | abstract | 2 |
| 5 | The elastoplastic model reproduces the experimental findings remarkably well | abstract, p. 5, 8 | 2 |
| 6 | Model peak time is about proportional to waiting time | p. 5 | 2 |
| 7 | The step ages barriers along loading and rejuvenates those opposite | abstract | 2 |
| 8 | Direction-dependent barrier evolution is responsible for the non-monotonic relaxation | abstract, p. 9 | 2 |
| 9 | Temperature and barrier-crossing times are not essential | abstract | 2 |

## 8. Open questions

- Q-1: Is the model peak time in Fig. 3 linear in t_W, or closer to quadratic? (p. 4-5)
- Q-2: Why does the abstract assign aging and rejuvenation to the opposite directions from p. 6-9? (p. 1)
- Q-3: Is peak time linear in the step amplitude on the semi-log axes of Fig. 3? (p. 3)
- Q-4: Does polymer alpha_K grow monotonically with the step? (p. 3-4)
- Q-5: Where are the polymer steps 0.020 and 0.025 and t_W = 50 s; where do 0.25 and 0.75 s come from? (p. 9)
- Q-6: Why does Fig. 3 show about 15 knit waiting times when p. 9 lists 8? (p. 4, 9)
- Q-7: Are the model steps in increments of 0.0025 or 0.002; can eps_2 in [0.04, 0.06] give ±0.02? (p. 10)
- Q-8: Do the gap jumps in Fig. 4 obey g_K = g_W ± dSigma? (p. 6)
- Q-9: Which reverse sites are destabilized by the step if the reverse gap stays positive? (p. 8)
- Q-10: Does the single polyamide filament or linear viscoelasticity already give the knit and polymer response? (p. 9)
- Q-11: Is "dF_W" in Fig. 2 the dF_K of Eq. (1)? (p. 2-3)
