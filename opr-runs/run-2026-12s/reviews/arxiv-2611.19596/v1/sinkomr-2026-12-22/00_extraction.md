# Phase 0: Extraction

## Bibliographic header

- Title: Scaling laws in machine learning on non-ideal experimental data enable inverse design of radiative-cooling coatings
- Authors (as printed): Kunihiko Shizume, Jiawen Li, Yaerim Lee, Yuki Asano, Tuwei Liao, Koji Tsuda, Junichiro Shiomi
- Venue: arXiv preprint (cond-mat.mtrl-sci); identifier arXiv:2611.19596v1, submitted 14 Nov 2026; 25 pages, 6 figures; publicly available.
- Landing page https://arxiv.org/abs/2611.19596v1, opened 2026-12-22: no correction, withdrawal or retraction notice; no ancillary files.

## Abstract (verbatim)

Materials informatics increasingly targets multicomponent materials, yet experimental datasets inevitably contain non-ideal variations arising from imperfect uniformity and reproducibility in composition, coating formation, and measurement. Whether machine-learning prediction accuracy scales with amount of data under these conditions remains unclear. Here, we develop an automated platform that produced and optically characterized 11,520 radiative-cooling coatings spanning nine material and processing parameters. Forward and inverse neural networks, and a spectrum-conditioned diffusion model were trained on subsets of 10 to 10,000 samples. All models exhibited power-law scaling, with prediction errors decreasing with dataset size. Experimental inverse-design validation showed that larger datasets produced spectra closer to a broadband-emitter target. The diffusion model generated multiple candidate parameter sets, allowing selection among alternative solutions based on ease of fabrication, cost, and scalability. These results demonstrate predictable learning-curve scaling in non-ideal experimental data and provide a quantitative basis for estimating the benefit of additional experimental data, and thus the cost-effectiveness of materials-informatics.

The listing abstract matches the paper's (hyphenation aside).

## Figures, tables and equations

- Fig. 1 (p. 5): automated system photographs, schematic, workflow. 96 mixtures x 4 process settings = 384 spots per substrate; VIS probe at 15 deg, FTIR at 8 deg in panel (e-iii) (Methods say "average incidence angle of 10 deg").
- Fig. 2 (p. 7): (a) 30 substrates, 11,520 spots, inset of non-uniform spots; (b) mean absorptivity and 5-95 percentile band, 27 failed cases excluded. VIS mean about 0.22; lower percentile about -0.09 (read from Fig. 2b, +-0.02); IR band has negative values. Open circles "DMAc peak" at about 3.4, 3.5, 6.8, 7.2, 8.0, 8.6, 9.4, 9.8, 10.7 um (+-0.1); "background peak" 5.75 um; no marked feature near 6.1 um.
- Fig. 3 (p. 9): model schematic and parameter-suggestion workflow.
- Fig. 4 (p. 10): (a,b) parity plots, Inverse NN and DM, D = 10..10,000; DS predicted near 0.5 (normalized) for Inverse NN at D = 1,000 and 10,000. (c) bars "Absorptivity MAE": Forward 0.19/0.12/0.07/0.05; Inverse 0.31/0.18/0.12/0.08; DM 0.38/0.21/(label 0.18, bar height 0.13)/0.10. (d) log-log fits MAE = 0.550 D^-0.195 (DM), 0.467 D^-0.194 (Inverse), 0.300 D^-0.206 (Forward).
- Eq. (1) (p. 11): spectral difference = range-normalized sum of |A_sample - A_target| dlambda, VIS (0.5-0.9 um) plus IR (2.5-20 um).
- Fig. 5 (p. 13): (a) target (A = 0 below 6 um, 1 above) and best of 11,520 (VIS absorptivity near 0.0 +- 0.05). (b) Inverse NN spectra. (d) ten DM spectra per D. (c) Inverse NN totals 0.63, 0.33, 0.37, 0.30; IR 0.43, 0.16, 0.19, 0.08; VIS 0.20, 0.17, 0.17, 0.22. (e) DM totals 0.51, 0.42, 0.28, 0.32; IR 0.31, 0.25, 0.11, 0.08; VIS 0.21, 0.17, 0.17, 0.22; SD bands, total about +-0.09, 0.09, 0.02, 0.03. Best of 11,520: 0.15. All read +-0.005 to 0.01.
- Fig. 6 (p. 15): (a) violins of DM-suggested values (no units), Pv about 130, Dm flat at about 5, BS about 5 (one point 13), DS about 8, DV about 75; (b) stacked volumes (uL): Inverse NN Pv about 104, Dm about 13, BS about 13; DM1-DM10 Pv about 126-137, no visible Dm or BS segment; totals 270.
- No tables.

## Methods

- Robot: PIPETTE MASTER (Musashi); FTIR IRTracer-100 with SRM-8000 accessory, DLATGS detector, 5 scans, 500-4000 cm-1 analysed, Al mirror reference; VIS StellarNet probe at 15 deg, BaSO4 powder reference; spot 5 mm (p. 17-19).
- Materials: PVDF (Kynar Flex 2801-00) 31.0 g in 400 mL DMAc; 1 vol% dispersions of SiO2 (0.5 um), CaCO3 (0.7), BaSO4 (0.6), Si3N4 (0.8), TiO2 (0.5) (p. 17).
- Mixtures: 270 uL total; minimum nonzero volume 6.5 uL; unused pigment 0; dispensing precision 0.1 uL; dried 60 C for 1 h (p. 19).
- Samples: 11,520 spots on 30 substrates (Al-coated Tempax glass with punched EPT rubber sheet, 8.6 mm holes). Sample lists: abstract "11,520 radiative-cooling coatings"; methods "11,520 experimental parameter sets were randomly generated"; results "11,520 experimental conditions"; conclusion "11,520 coating samples". 96 mixtures per substrate x 30 = 2,880 mixtures (derived).
- Processing: absorbance conversion, AsLS baseline 2.5-6.5 um, constant value at 6.5 um subtracted above; VIS uncorrected (p. 20).
- Models: Inverse NN (3 conv + FC, dropout 0.3, MSE + constraint penalty 1e-4); Forward NN (5 FC layers, batch norm, MSE + cosine + TV); DM (VAE + latent diffusion, TABSYN-like) (p. 20-21). Training sizes 10, 100, 1,000, 10,000.
- Unstated: test set (size, selection, whether it is disjoint and shared across D); validation/early stopping; optimizer, epochs, seeds, repeats; parameter ranges and units (DV, DS); AsLS lambda and asymmetry; loss weights; number of DM candidates generated, filtered and selected; replicate coatings for validation; repeatability of a nominally identical coating; whether the 27 failed cases were in the training data; SHAP results.

## Supplementary material

None supplied; none referred to; no ancillary files on arXiv.

## Data and code availability

No data or code availability statement.

## Headline claims

1. Platform produced and characterized 11,520 coatings over nine parameters (abstract, p. 1). Tier 2.
2. All models exhibit power-law scaling of prediction error with D (abstract; Fig. 4d). Tier 2.
3. Exponents nearly identical across architectures and directions (p. 2, p. 16). Tier 2.
4. Performance governed by data quantity/quality, not architecture (p. 2, p. 8, p. 16). Tier 2.
5. Scaling established for computational data persists in non-ideal experimental data (p. 2, p. 16). Tier 2.
6. Larger datasets give measured spectra closer to the target (abstract; Fig. 5). Tier 2.
7. Scaling laws enable inverse design of radiative-cooling coatings (title). Tier 2.
8. DM candidates allow selection by ease of fabrication, cost and scalability (abstract). Tier 2.
9. Results give a quantitative basis for estimating the benefit and cost-effectiveness of more data (abstract; p. 2). Tier 2.

## Open questions

- Q-1: What is the test set behind every MAE in Fig. 4, and can spots from the same mixture be on both sides of the split? (p. 10, 20)
- Q-2: Why is the MAE of parameter predictions labelled "Absorptivity MAE"? (Fig. 4c,d)
- Q-3: Is the DM bar at D = 1,000 0.13 or 0.18? (Fig. 4c)
- Q-4: What uncertainty do the exponents carry, with one training draw per D? (p. 10)
- Q-5: What MAE would a predictor that ignores the spectrum achieve? (p. 8)
- Q-6: Why does the DM total at D = 10,000 (0.32) differ from IR + VIS (0.30)? (Fig. 5e)
- Q-7: How are Dm and BS near 5 uL possible with a 6.5 uL minimum, and why do they vanish in Fig. 6b? (p. 15, 19)
- Q-8: Where is the SHAP analysis? (p. 8, 19)
- Q-9: Are the "DMAc peaks" at 7-11 um DMAc or PVDF, and where is the DMAc carbonyl band? (Fig. 2b)
- Q-10: Why does the VIS 5th percentile go below zero? (Fig. 2b)
- Q-11: What is the radiative-cooling performance (solar reflectance over 0.3-2.5 um, window emissivity, temperature drop)? (title)
- Q-12: Is the incidence angle of the FTIR 8 deg (Fig. 1e) or 10 deg (p. 18)?
- Q-13: Is "linear relationship with dataset size" meant as linear on log-log axes? (p. 8)
