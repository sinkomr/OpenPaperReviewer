# Phase 0: Extraction

## 1. Bibliographic header

- Title: Machine-Learning-Assisted Rapid Raman Mapping for Stacking Evaluation in Trilayer Graphene
- Authors as printed: Ryuichi Itoh, Yusuke Oshima, Shunsuke Yashima, Kenji Watanabe, Takashi Taniguchi, Tomohiro Otsuka
- Venue: arXiv preprint, cond-mat.mes-hall; identifier arXiv:2612.23727; version v1, submitted 15 Dec 2026; 21 pages
- Public: yes
- Notices: the listing https://arxiv.org/abs/2612.23727v1 (opened 2026-12-26) shows one version and no correction, concern or withdrawal notice.

## 2. Abstract

In the paper (p. 1–2):

> Rhombohedral (ABC) graphene and its moiré heterostructures offer platforms for correlated and topological phenomena, including spin- and valley-polarized states, superconductivity, and the quantum anomalous Hall effect. Studying these states in hexagonal boron nitride (hBN)-encapsulated graphene devices requires preserving ABC-stacked regions during fabrication. However, fabrication-induced mechanical deformation can alter stacking order, necessitating repeated verification of ABC-stacked regions. Raman mapping enables nondestructive assessment of stacking distributions, but repeated high signal-to-noise ratio (S/N) measurements are time-consuming. Here, we develop a convolutional neural network (CNN) approach to estimate stacking-sensitive Raman 2D-band skewness from short-acquisition, low- S/N spectra. Evaluation using measured high-S/N spectra with added simulated Gaussian noise showed that incorporating neighboring spectra improved estimation accuracy at moderate to high noise levels, whereas further expanding the spatial input provided no consistent benefit. We validated the approach using independent short-acquisition measurements on bare trilayer graphene and hBN-encapsulated trilayer graphene retained on polypropylene carbonate/polydimethylsiloxane stamps. With approximately tenfold shorter spectral acquisition times per measurement point, a central-spectrum CNN (C1) reduced mean absolute errors (MAEs) relative to direct calculation by 28.9% and 34.4% for the two sample types, respectively. Incorporating neighboring spectra using a CNN with a 3 × 3 spatial input patch (C3) further reduced MAEs by 15.5% and 9.4% relative to C1. Sensitivity and input-replacement analyses further supported the contributions of selected Raman-shift channels within the 2D band and neighboring spectra to estimation accuracy. Together, these findings demonstrate the feasibility of CNN-assisted skewness estimation from short-acquisition Raman spectra, with C3 achieving mean MAEs close to those between repeated high-S/N measurements at approximately tenfold shorter spectral acquisition times per measurement point. This approach offers a potential route to more efficient verification of ABC-stacked regions during graphene device fabrication.

On the arXiv listing (shorter wording of the same content):

> Rhombohedral (ABC) graphene and its moiré heterostructures offer platforms for correlated and topological quantum phenomena. Studying these phenomena in hexagonal boron nitride (hBN)-encapsulated graphene devices requires preserving ABC stacking. However, fabrication-induced mechanical deformation can alter stacking order, necessitating repeated verification. Raman mapping enables nondestructive stacking evaluation, but repeated high signal-to-noise ratio (S/N) measurements are time-consuming. Here, we develop a convolutional neural network (CNN) approach to estimate stacking-sensitive Raman 2D-band skewness from short-acquisition, low-S/N spectra. Evaluation using measured high-S/N spectra with added simulated Gaussian noise showed that incorporating neighboring spectra improved estimation accuracy at moderate to high noise levels, whereas further expanding the spatial input provided no consistent benefit. We validated the approach using independent short-acquisition measurements on bare and hBN-encapsulated trilayer graphene, with the latter retained on polypropylene carbonate/polydimethylsiloxane stamps. With approximately tenfold shorter spectral acquisition times per measurement point, a central-spectrum CNN (C1) reduced mean absolute errors (MAEs) relative to direct calculation by 28.9% and 34.4%, respectively. Incorporating neighboring spectra using a CNN with a $3 \times 3$ spatial input patch (C3) further reduced MAEs by 15.5% and 9.4% relative to C1. Sensitivity and input-replacement analyses supported the contributions of selected 2D-band Raman-shift channels and neighboring spectra to estimation accuracy. These findings demonstrate the feasibility of CNN-assisted skewness estimation, with C3 achieving mean MAEs close to those between repeated high-S/N measurements. This approach could facilitate more efficient verification of ABC-stacked regions during fabrication.

## 3. Figures, tables and equations

- Fig. 1 (p. 4): workflow schematic; skewness maps in (b) are schematic.
- Eq. 1 (p. 6): skewness S = intensity-weighted third standardized moment of Raman shift over the contiguous region at or above 70% of the 2D maximum, 2580–2760 cm-1.
- Eq. 2 (p. 6): added noise sigma = alpha x peak-to-peak amplitude; alpha = 0 to 0.25.
- Fig. 2 (p. 9–10): LOSO MAE vs regression slope; bare TLG N=97, stacks N=25. Read from the panel (±0.0002 MAE, ±0.01 slope): bare 0% C1 MAE 0.0050, C3 0.0053, C5 0.0057; 15% C1 0.0095/slope 0.77, C3 0.0077/0.78, C5 0.0076/0.75. Stacks 0% C1 0.0057, C3 0.0063, C5 0.0071; 15% C1 0.0111/0.65, C3 0.0091/0.62, C5 0.0091/0.58.
- Fig. 3 (p. 12): (a, c) one representative map set per sample type, Reference, Direct and C1 at R_acq = 3, 10, 15, 75; (b, d) MAE vs R_acq, mean ± SD, N=11. Text (p. 10–11): at R=10 bare Direct 0.0141±0.0019, C1 0.0100±0.0015; stacks 0.0148±0.0026 and 0.0097±0.0018. Colour scales 0–0.12 (bare), 0–0.09 (stacks).
- Fig. 4 (p. 14): C1 vs C3 maps; MAE and slope vs R_acq. Text (p. 13): at R≈10 C3 0.0085±0.0012 (bare), 0.0088±0.0014 (stacks); repeatability MAE 0.0074 and 0.0073. Slopes at R≈75: C1 0.58/0.46, C3 0.65/0.43 (p. 11, 13).
- Fig. 5 (p. 16): C3 gradient sensitivity and input replacement, bare TLG, R≈10. Centre 32.7% of sensitivity; replacing 50 high-sensitivity channels +0.0059, 8 neighbours +0.0018 (p. 15). Stacks (Fig. S4, not supplied): +0.0040, +0.0011.
- Equations 3–6 (p. 8, 15): MAE, T_acq = t_acc N_acc, R_acq, sensitivity.

Values recovered from the raster maps embedded in Figs. 3 and 4 (decoded through the colour bars; one displayed sample per type): see the table in `05_methods.md`, Topic 4.

## 4. Methods

Samples (as each place lists them): abstract, "bare trilayer graphene and hBN-encapsulated trilayer graphene retained on PPC/PDMS stamps"; methods (p. 5, 7, 8), development set 97 bare and 25 stacked physical samples, plus 11 independent validation samples of each type, 3 of each type for repeatability; results (p. 9–13), N=97, 25, 11; conclusions, both types, no numbers. Figures show data for the LOSO sets (Fig. 2), 11 per type (Figs. 3b, d, 4c, d, 5) and one representative flake per type (maps).

- Preparation: mechanical exfoliation; dry transfer with PPC/PDMS, stacks kept on stamp (p. 5).
- Raman: HORIBA LabRAM HR-800, 532 nm, 100x, 1800 gr/mm, room temperature, ambient, about 2.6 mW after objective (p. 5); 1 um step for validation maps (p. 8).
- Processing: spike spectra excluded; PDMS background subtraction (stacks); linear baseline; Savitzky–Golay order 3, window 11 (reference, QC) or 61 (reduced-S/N, Direct and CNN input) (p. 6).
- Quality screen: 2D intensity > 100, S/N > 10, FWHM 50–75 cm-1 (p. 6).
- Networks: C1 (1x1), C3 (3x3), C5 (5x5); validity-mask channel; weighted MSE; sample-wise LOSO (p. 7).
- Reference conditions: 1.5 s x 5 (bare), 10 s x 5 (stacks) (p. 10–11). Evaluation points: valid in both reference and reduced maps (p. 8).
- Statistics: per-sample MAE, mean and SD over 11 samples; no significance tests.

Left unstated in the main text: network architecture and hyperparameters; spectral point spacing; conditions for R = 5 and 25; number and fraction of pixels excluded by the screen; skewness threshold separating ABA from ABC; how representative flakes were chosen; how the 3 repeatability samples were chosen; independent stacking ground truth.

## 5. Supplementary material

None supplied. The arXiv source holds main.tex, main.bbl and five figure files; no ancillary files (https://arxiv.org/src/2612.23727v1/anc gave 404). No published version is indicated on the listing. Referred to and missing: Sections S1 (preprocessing), S2 (implementation), S3 (reference and smoothing-window selection), Table S1 (measurement conditions), Figures S2–S4. The run is automated, so the user could not be asked to supply them.

## 6. Data and code availability

"available from the corresponding author upon reasonable request" (data); no code statement (p. 17).

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | CNN estimates stacking-sensitive 2D skewness from short, low-S/N spectra, for stacking evaluation | title, abstract, conclusions | 2 |
| H2 | Neighbouring spectra help at moderate to high simulated noise; larger patch gives no consistent benefit | abstract, p. 9 | 2 |
| H3 | C1 lowers MAE 28.9% and 34.4% against Direct at about tenfold shorter acquisition | abstract, p. 10–11 | 2 |
| H4 | C3 lowers MAE a further 15.5% and 9.4% | abstract, p. 13 | 2 |
| H5 | C3 mean MAEs are close to high-S/N repeatability MAEs | abstract, p. 13 | 2 |
| H6 | Sensitivity and replacement analyses support use of selected channels and neighbours | abstract, p. 15 | 2 |
| H7 | The approach could make verification of ABC regions more efficient | abstract, conclusions | 2 |

## 8. Open questions

- Q-1: Is the skewness of Eq. 1 shown anywhere to separate ABA from ABC (p. 3, 6)?
- Q-2: Does reference [25] use the same skewness definition (p. 3)?
- Q-3: How does a featureless or constant map score against the reference, especially for stacks (Figs. 3c, 4b)?
- Q-4: How does Direct calculation with simple spatial averaging compare with C3 (p. 8)?
- Q-5: Is the Direct baseline sensitive to the 61-point smoothing window (p. 6)?
- Q-6: How many pixels are excluded from evaluation (p. 8)?
- Q-7: Were the 11 validation flakes excluded from the development set, or were they never in it (p. 5, 7, 8)?
- Q-8: Do "representative C3 maps" at R=75.8 keep high-skewness locations (p. 13)?
- Q-9: Are the repeatability samples among the 11 validation samples (p. 8)?
- Q-10: Regression slopes are well below 1; what does that do to ABA/ABC discrimination (p. 11)?

No text addressed to a reviewer or AI system was found in the paper.
