# Phase 0: Extraction

## 1. Bibliographic header

- Title: Electron-tomography-informed super-resolved X-ray nanotomography of hierarchical porous materials
- Authors as printed: Dominik Drobek, Tom Kirstein, Niklas Eiermann, Allison Götz, Moritz Buwen, Orkun Furat, Umair Bleyer-Sultan, Nicolas Vogel, Erdmann Spiecker, Volker Schmidt, Benjamin Apeleo Zubiri
- Server and identifier: arXiv:2612.35677v1 [cond-mat.mtrl-sci], submitted 21 Dec 2026; publicly available (CC BY 4.0)
- Landing page https://arxiv.org/abs/2612.35677v1: no correction, withdrawal or retraction notice; no ancillary files seen.
- Scope check: the paper reports new measurements (nano-CT, electron tomography, EDXS, porosimetry). In scope.

## 2. Abstract (verbatim)

"Correlative, scale-bridging nanotomography is essential to link process, structure, and properties in hierarchical porous materials, but individual imaging modalities face a trade-off between field of view and spatial resolution. In X-ray nanotomography (nano-CT), Zernike phase-contrast effects further hinder quantification. This study introduces electron-tomography-informed nano-CT (ETiCT), a two-part strategy that uses high-resolution electron tomography (ET) to improve lower-resolution nano-CT images of larger volumes. A needle-shaped, pyramidal specimen fabricated by laser ablation and focused ion beam milling enables both modalities to image the same region. Within this shared volume, 360°-ET provides a missing-wedge-free, high-resolution 3D experimental reference. First, co-registered ET annotations guide supervised nano-CT segmentation, reducing the influence of Zernike halo and shade-off effects and improving pore delineation and pore-size estimates relative to uninformed thresholding. Second, a generative adversarial network (GAN) trained on paired grayscale nano-CT inputs and high-resolution ET targets produces super-resolved 2D images with ET-like contrast, reduced halos, and sharper pore-material interfaces. Mesopore-like textures below the resolving power of nano-CT reflect learned microstructural priors rather than experimentally verified features. Together, these ETiCT workflows improve segmentation fidelity and interface sharpness, supporting quantitative, scale-bridging 3D characterization of hierarchical porous and particulate materials."

## 3. Figures and tables

- Fig. 1 (p. 4): specimen geometry and SEM image of the pyramid.
- Fig. 2 (p. 5): projections and slices for 360°-ET, HR and LFOV nano-CT.
- Fig. 3 (p. 6): ET-informed segmentation workflow; (d) uninformed (green) and informed (orange) outlines on nano-CT. No ET outline in (d).
- Fig. 4 (p. 7): GAN scheme. Fig. 5 (p. 9): train, validation, test examples.
- Fig. 6 (p. 10): test examples, scores 0.680, 0.815, 0.930.
- Fig. 7 (p. 10): validation IoU versus epoch; LR baseline 0.705, epoch 75 0.714, epoch 15 0.716 (±0.001, read from the axis).
- Fig. 8 (p. 12): (a) histograms, 73/97/96/98 % improved; (b) improvement versus registration score (IoU from +0.12 at 0.5 to −0.04 at 0.97); (c) mean proxigrams.
- Figs. 9, 10 (pp. 13–14): outputs across epochs. Fig. 11 (p. 16): one larger image, no ground truth.
- Table 1 (p. 15): top ten epochs per metric on the test set. Table 2 (p. 18): acquisition and FSC (ET 2.40 nm voxel, 9.1/6.7 nm; HR nano-CT 16.09 nm, 72.4/62.8 nm; LFOV 63.89 nm, 146.9/127.8 nm). Table 3 (p. 20): sigma and threshold: ET 1, 69 %; uninformed 1.5, 16 %; informed 1, 21 %.
- Fig. S1 (p. 34): N2 physisorption (peak about 20 nm) and Hg porosimetry (about 400 nm). S2: FIB preparation. S3: EDXS, mean 3 at.% Ga. S4: FSC. S5: outline comparison.
- Fig. S6 (p. 39): pore size distributions. Read from the log axis (±5 %): Hg peak about 425 nm; informed nano-CT about 275 nm; uninformed nano-CT broad maximum about 670 nm; ET tallest spike about 720 nm.
- Fig. S7, S8 (p. 40): IoU improvement versus volume fraction; block resampling; S8 marks validation share improved at about 0.49 and test 0.73.
- Figs. S9–S15: examples. S16–S18 (pp. 46–47): proxigrams; medians width HR 32.47, LR 47.93, SR 32.34 nm; slope 0.72, 0.56, 0.69.
- Eqs. 1–4 (pp. 24–26): dual perceptual loss, adversarial losses, total loss, improvement definition.

## 4. Methods

- Sample: one phase-separated silica monolith, nominal 400 nm and 20 nm pores; one FIB-prepared specimen (pp. 17–18).
- Nano-CT: Zeiss Xradia 810 Ultra, Zernike phase contrast, 5.4 keV, 801 projections; HR FOV 16 µm (p. 18).
- ET: HAADF-STEM, 300 kV, two 100° series at 0.5° with a 90° rotation, SIRT 100 iterations (p. 19).
- Segmentation: random forest (arivis Vision4D), sigma and threshold fixed "based on visual validation performance" (p. 20).
- Registration: global rigid, then patch-wise (≤12 voxels, ≤2°); pairs with score ≥ 0.70 retained, n = 17074 (pp. 20–21).
- Split: a corner cuboid split into validation and test; training 15476, validation 799, test 799 (p. 23).
- GAN: ESRGAN-DP adapted; loss weights 1, 0.1, 1, 0.005; 120 epochs of 1000 iterations, batch 4 (pp. 23–26).
- Selection: every fifth epoch from 60 (p. 26); elsewhere "Epochs below 40 were excluded" (p. 11).
- Metrics: IoU, Spearman, SSIM, edge SSIM; SR binarised at 21 (pp. 26–27). Proxigrams with user-selected extrema (p. 22).
- Sample lists: the abstract and conclusion name no sample count; methods give one monolith; all figures show that specimen.
- Left unstated: how FSC half-data were formed; how many slices were labelled for each classifier; number of training runs or random seeds; spacing and orientation of patch sampling; any buffer between training patches and the held-out cuboid; patch overlap.

## 5. Supplementary material

Supplementary Information (Figs. S1–S18) is in the PDF. Supplementary Videos 1–12 are referred to and were not found on arXiv or in the Zenodo record.

## 6. Data and code availability

"Related data is available at 10.5281/zenodo.22751124." No code is mentioned. The record was opened in this run: tilt series, reconstructions, patches, SuperRes outputs for every epoch, per-image metrics and EDXS; no code and no segmentation volumes listed.

## 7. Headline claims

1. ETiCT is introduced as a two-part ET-informed strategy (abstract). Tier 2.
2. The specimen lets both modalities image the same region (abstract). Tier 1.
3. 360°-ET gives a missing-wedge-free reference (abstract). Tier 1.
4. ET-informed segmentation improves pore delineation (abstract, conclusion). Tier 2.
5. It improves pore-size estimates (abstract, conclusion). Tier 2.
6. The GAN gives ET-like contrast, fewer halos, sharper interfaces (abstract). Tier 2.
7. Mesopore-like textures are priors, not verified features (abstract). Tier 1.
8. The workflows support quantitative, scale-bridging 3D characterisation of porous and particulate materials (abstract). Tier 2.
9. SuperRes improves morphological agreement with ET (IoU) (results). Tier 2.
10. SuperRes gives substantial gains in grayscale fidelity (results, conclusion). Tier 2.

## 8. Open questions

- Q-1: Are pairs below score 0.70 in the deposited data (p. 21 versus p. 8 "0.50 < registration score < 0.97")?
- Q-2: Do training patches overlap the validation and test regions (p. 23)?
- Q-3: How much of the grayscale-metric gain would background masking alone give (p. 11)?
- Q-4: What is the validation-set share of patches with improved IoU (p. 11 gives test only)?
- Q-5: Where is a number for informed versus uninformed segmentation against ET (pp. 6–7)?
- Q-6: Does Fig. S6 show agreement with Hg porosimetry and ET (p. 39)?
- Q-7: Was ET-informed nano-CT segmentation already done in ref. [2]?
- Q-8: Is the baseline "uninformed thresholding" or an uninformed random forest (abstract, p. 17 versus p. 5)?
- Q-9: Which epoch floor applied, 40 or 60 (p. 11 versus p. 26)?
- Q-10: Does the SRC range stated on p. 15 agree with Table 1?
- Q-11: Does ref. [55] report tomography (p. 2)?
