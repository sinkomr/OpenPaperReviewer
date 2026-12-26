# Review of "Electron-tomography-informed super-resolved X-ray nanotomography of hierarchical porous materials"

| | |
|---|---|
| Paper | arXiv:2612.35677v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses 360° electron tomography (ET) of one porous silica specimen to guide (i) segmentation of Zernike phase-contrast nano-CT and (ii) a super-resolution GAN. The specimen preparation, the tomography and the data deposit are solid, and the reported metric percentages were reproduced from the deposit. The quantitative case for the super-resolution is much weaker than the percentages suggest: most of the grayscale-metric gain is also obtained with no network, by setting the background of the input to zero; the mean IoU gain is +0.027 on the test region and +0.010 on the validation region; held-out patches overlap training patches; and about 15 % of the pairs break the stated registration filter (a correction to the methods, not to the results). For segmentation, no number compares the ET-informed result with the uninformed one against ET.

**In plain language.** The authors train a computer to make blurry X-ray images of a porous glass look like sharp electron-microscope images. The pictures do look cleaner. Much of the measured improvement comes from turning the empty space black, which a simple step can also do. The test images also partly repeat images the computer learned from.

## 2. What the paper establishes

- One specimen geometry lets ET and nano-CT image the same region (A-01), with complete angular coverage in ET (A-02) and adequate sampling (A-03).
- The GAN outputs have dark pores, little halo and interface widths near those of ET (D-01, D-06).
- The stated percentages for SRC, SSIM and ESSIM, and the 73 % for IoU, are reproduced from the deposit (D-03, D-04).
- The pore size curves have the widths stated, and ET and N2 physisorption peak at the same mesopore size (B-03, B-04).
- The paper rightly warns that the mesopore textures in the outputs are learned priors (D-07).
- No earlier ET-target super-resolution of nano-CT was found in a limited search (E-02).
- Raw data, patches, outputs and metrics are public, which made this re-analysis possible.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Grayscale gains are mostly background suppression (D-05)

The only comparator is the upsampled input, whose background is mid-grey while ET's is near zero. Multiplying the input by its own segmentation mask from the paper's ET-informed classifier (dilated one pixel) gives, on the test set, SSIM 0.496, ESSIM 0.345 and SRC 0.688, against 0.176, 0.088 and 0.510 for the input and 0.540, 0.375 and 0.740 for SuperRes: 88 %, 90 % and 78 % of the reported gains. A single grey threshold still gives 83 %, 87 % and 62 %. On validation the masked input comes within 0.01 of SuperRes in SSIM and slightly exceeds it in ESSIM and SRC. Inside silica, correlation with ET on test patches is 0.19 for SuperRes and 0.20 for the input (0.15 and 0.04 on validation); fine-texture correlation is about the same for both (0.15 and 0.15 on test, 0.13 and 0.12 on validation). The network still adds something over masking on the test region, but far less than the percentages imply. A dark background is part of the ET-like contrast the paper claims, but it does not need super-resolution. Evidence: re-analysis of the deposit [C-009], `05_methods.md` Topic 3. Needed: baselines and material-only metrics.

#### I-2: The IoU gain is small and region-dependent (D-02)

Mean IoU goes from 0.756 to 0.783 on test (72.8 % of pairs improved) and from 0.705 to 0.714 on validation (49.6 % improved, median change −0.001) [C-009]. The paper says the gain varies strongly with region (Sec. 2.3.2, Fig. S8), but still calls the improvement "substantial" on the test figure. A one-pixel mask dilation alone reaches 0.764 on test, though only 0.706 on validation.

#### I-3: Held-out patches overlap training patches (C-02)

Patches are split by centre position with no stated buffer. For 29 % of validation and 23 % of test patches tested, the central quarter has a match above 0.99 correlation inside some training patch; mirrored controls give none even above 0.975 [C-009]. This is non-independence of train and test data [C-003]. Grouping patches by match strength shows no consistent change in the gains, so the effect can only be settled by retraining.

![Two validation patches and matching training patches](figures/overlap_examples.png)

*Each row: a validation ET patch (left) and a training ET patch (right); the boxed regions match (correlation 0.978 and 0.993). Patches from the data of Drobek et al., doi:10.5281/zenodo.22751124, CC BY 4.0; resized, brightened and boxed for this review.*

#### I-4: The segmentation and pore-size improvement is not quantified against a reference (B-01, B-02)

The evidence for better delineation is an overlay of two nano-CT outlines with no ET outline and no score (B-01); the cited videos were not available. The two pipelines also differ in smoothing and threshold, set by eye. The informed pore sizes are smaller, but in Fig. S6 they move away from the ET curve, which the paper says over-weights large pores, so "improved estimates" is not shown (B-02).

#### I-5: ET-guided nano-CT segmentation has an earlier report that is not credited as such (E-01)

The abstract of reference [2], which shares authors with this paper, says that 360° ET of the same particle was used to improve nano-CT pore segmentation [C-001]. The paper presents this first workflow as introduced here and cites [2] only for general points, including AI segmentation. Only the abstract could be read; the earlier method may differ in how ET entered the segmentation.

#### I-6: The closing claim is broader than what was shown (E-03)

"Quantitative, scale-bridging 3D characterization of hierarchical porous and particulate materials" rests on one silica specimen, 2D slice-wise super-resolution with no descriptor derived from it, no use of the large-field scale (which the paper states) and no particulate sample.

## 4. Minor and cosmetic points

- C-01 (Minor, verdict Contradicted): Sec. 4.6.3 says only pairs scoring at least 0.70 were kept. 2489 training, 102 validation and 56 test pairs score below that, down to 0.50 [C-009], as Sec. 2.3.1 and several figures also show. The reported results include them. These pairs gain the most: at 0.70 and above the mean IoU gain is +0.021 on test and −0.001 on validation.
- B-05 (Minor, verdict Contradicted): the supplement says ET and nano-CT agree with mercury porosimetry. Fig. S6 peaks are near 695 nm (ET), 650 nm (uninformed) and 270 nm (informed) against 415 nm for Hg (read from the plot, about ±5 %). The axes are different measures, and intrusion reports throat sizes [C-004]; no conclusion rests on the sentence.
- C-03 (Minor): epoch 75 is the best only among the allowed candidates; Fig. 7 shows epoch 15 higher, and the floor is given as 40 in Sec. 2.3.2 and 60 in Sec. 4.7.4.
- D-09 (Minor): one larger slice judged by eye does not show robust generalization.
- D-08 (Cosmetic): the SRC range is 74.09–98.25 %, not 98.12 % (Table 1).
- The abstract and Sec. 3 call the baseline "thresholding"; Sec. 2.2 says it was a random forest.
- Reference [55], cited for ptychographic tomography, reports imaging of two-dimensional materials and no tomography [C-005]; [60] carries the sentence [C-010].
- Reference [77] used 3D, not 2D, low-resolution micro-CT input [C-006] (preprint).
- No uncertainty is given on FWHM, interface widths or slopes; slopes compare different intensity scales.
- Sec. 2.3.2 says the registration score runs from 0 to 1; Sec. 4.6.3 gives −1 to 1.

## 6. References

[2] supports in part a reading that limits the novelty claim (abstract only). [73] supports the stated original loss weights (preprint read). [55] does not support the tomography sentence (abstract). [77] supports its use apart from 2D/3D (preprint).

## 7. Methods

Specimen preparation and ET coverage are sound, and Ga contamination is measured and disclosed. The data deposit is unusually complete and the headline percentages reproduce. Gaps: no baseline, overlapping evaluation data, a filter description that does not match the data, unscored segmentation, one specimen and one training run, no code.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Report masked-input and other non-learned baselines, and metrics inside silica.
2. Retrain with a buffer around the held-out block and the actual score rule stated; report validation and test.
3. Score informed and uninformed segmentations against ET on unlabelled regions, tuned by one rule.
4. Compare pore sizes on one identical registered volume, on one distribution measure.
5. State what differs from the segmentation workflow of reference [2].
6. Add a second, independent region or specimen.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: one specimen for both modalities | established |
| A-02: missing-wedge-free ET reference | established |
| B-01: better pore delineation | established in part |
| B-02: better pore-size estimates | established in part |
| D-01: ET-like contrast, fewer halos, sharper interfaces | established |
| D-02: substantial morphological improvement | established in part |
| D-05: substantial grayscale and sharpness gains | established in part |
| D-07: textures are priors | established |
| E-01: ETiCT introduced | established in part |
| E-03: supports quantitative scale-bridging 3D characterization | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | shared region | 1 | Supported |  | High |
| A-02 | wedge-free ET | 1 | Supported |  | High |
| A-03 | Nyquist sampling | 1 | Supported |  | Medium |
| B-01 | delineation | 2 | Partially Supported | Major | Medium |
| B-02 | pore-size estimates | 2 | Partially Supported | Major | Medium |
| B-03 | FWHM | 1 | Supported |  | Medium |
| B-04 | mesopores vs N2 | 1 | Supported |  | Medium |
| B-05 | macropores vs Hg | 2 | Contradicted | Minor | Medium |
| C-01 | score filter | 1 | Contradicted | Minor | High |
| C-02 | spatial split | 2 | Partially Supported | Major | High |
| C-03 | checkpoint choice | 1 | Partially Supported | Minor | High |
| D-01 | contrast, halos | 2 | Supported |  | High |
| D-02 | IoU improvement | 2 | Partially Supported | Major | High |
| D-03 | SRC 97 % | 1 | Supported |  | High |
| D-04 | SSIM, ESSIM | 1 | Supported |  | High |
| D-05 | grayscale fidelity | 2 | Partially Supported | Major | High |
| D-06 | interface width | 1 | Supported |  | Medium |
| D-07 | textures are priors | 1 | Supported |  | High |
| D-08 | SRC range | 1 | Contradicted | Cosmetic | High |
| D-09 | generalization | 2 | Unsupported | Minor | High |
| E-01 | ETiCT introduced | 2 | Partially Supported | Major | Medium |
| E-02 | gap in literature | 2 | Supported |  | Low |
| E-03 | scale-bridging 3D | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Apeleo Zubiri et al. 2021 | abstract | confirmed |
| C-002 | Song et al., ESRGAN-DP (preprint) | full_text | confirmed |
| C-003 | Kapoor and Narayanan, leakage (preprint) | full_text | confirmed |
| C-004 | Zhang et al. 2019, mercury intrusion | full_text | confirmed |
| C-005 | Nguyen et al. 2024 | abstract | confirmed |
| C-006 | Ugolkov et al. (preprint) | full_text | confirmed |
| C-009 | Zenodo deposit of the paper | full_text | confirmed |
| C-010 | Romanov et al. 2024 | abstract | confirmed |
| C-011 | Cawley and Talbot 2010 | abstract | confirmed |

## Appendix C: Limits of this review

- Reference [2] was read as an abstract only: its open repository copy and the publisher page were not reachable.
- Supplementary Videos 1–12 were not found.
- No segmentation volumes are deposited, so pore size distributions and the uninformed segmentation could not be recomputed; values from Fig. S6 are read from the plot.
- The network was not retrained; the effect of patch overlap on the metrics is unknown.
- The overlap search covered ET patches with 20–80 % foreground only.
- The deposited tilt series images and reconstructions were not reprocessed.
- Most bibliography entries print no identifier and were not checked.
- Core checklist card benchmarks were used as checklist sources only and were not opened.
