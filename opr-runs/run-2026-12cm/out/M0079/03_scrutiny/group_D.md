# Group D: Super-resolution results

### D-01: ET-like contrast, fewer halos, sharper interfaces

**Check.** Figs. 6, 8c and S16–S18 show dark pores, no bright rim and interface widths near those of ET; the deposited outputs show the same [C-009]. The statement is about appearance and holds as written; how much of it the network adds beyond masking is judged in D-05.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in the figures and deposited outputs.

### D-02: substantial morphological improvement

**Claim (verbatim).** "…the IoU(SuperRes, HighRes) is in 73% of the tested image pairs higher than IoU(LowRes, HighRes), indicating substantial improvements in morphological agreement." (Sec. 2.3.2)

**Internal evidence.** Recomputed from the deposited metrics: 72.8 % of test pairs, mean IoU 0.756 to 0.783 (+0.027, median +0.021). On validation the same model gives 0.705 to 0.714 (+0.010, median −0.001) and improves 49.6 % of pairs [C-009]. Fig. S8 marks these two values and the text says the gain "strongly varies" with region (Sec. 2.3.2), but its summary of substantial improvement quotes only the test figure. The conclusion (Sec. 3) claims only preserved morphology. S8's resampled blocks are drawn from training patches, which the model was fitted to. Gains fall with registration score and turn negative above about 0.93 (Fig. 8b).

**Literature.** Not needed.

**Alternatives.** (i) The low-resolution mask undersizes some silica; dilating it by one high-resolution pixel, with no network, raises test IoU to 0.764 (67 % of pairs improved), about 31 % of the SuperRes gain. It gives little on validation (+0.001). (ii) Overlap with training patches (C-02). (iii) Low-score pairs excluded by the stated rule (C-01).

**Standard practice.** Effect size with spread across independent regions and a simple baseline (P-5, P-16, P-19).

**Strongest reading.** On the test region, SuperRes raises mean IoU by about 0.03; on the validation region by about 0.01, with half the patches worse.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 7, 8, S8; C-009
- **Would settle it:** IoU gain on several spatially independent regions or a second specimen.
- **Summary:** A small mean gain on one region and about none in the share improved on the other.

### D-03: SRC improves in 97 % of test pairs

**Check.** Recomputed from the deposited per-image values: 97.0 % [C-009]. What the number means is judged in D-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced from the deposited metrics.

### D-04: SSIM and ESSIM improve

**Check.** Recomputed: 96.0 % and 97.6 % [C-009].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced from the deposited metrics.

### D-05: substantial gains in grayscale fidelity

**Claim (verbatim).** "…the proposed super-resolution method consistently delivers substantial gains in grayscale fidelity and interfacial sharpness." (Sec. 2.3.2)

**Internal evidence.** The only comparator is the bilinearly upsampled input, whose pores and background are mid-grey while the target's are near zero. A baseline with no network was built here: the upsampled nano-CT patch multiplied by its own mask from the paper's ET-informed random forest, dilated by one pixel (radius chosen on validation IoU) [C-009].

| Mean on test (799) | input | masked input | SuperRes |
|---|---|---|---|
| SSIM | 0.176 | 0.496 | 0.540 |
| ESSIM | 0.088 | 0.345 | 0.375 |
| SRC | 0.510 | 0.688 | 0.740 |

The baseline thus gives 88 %, 90 % and 78 % of the SuperRes gains. On validation (SuperRes 0.425, 0.283, 0.647; baseline 0.415, 0.289, 0.655) it comes within 0.01 in SSIM and slightly exceeds ESSIM and SRC. A single grey threshold in place of the forest (80, chosen on validation IoU) still gives 83 %, 87 % and 62 % of the test gains. Inside silica common to all images (eroded by 4 pixels, 612 test patches), the Pearson correlation with ET is 0.19 for SuperRes and 0.20 for the input; on validation 0.15 and 0.04.

**Literature.** Not needed.

**Alternatives.** The authors can reply that a dark background is part of the ET-like contrast they claim. It is, but it needs no super-resolution, and nothing in the paper separates it from gains within the material.

**Standard practice.** Non-learned baselines and metrics restricted to the material (P-5, P-7, P-19).

**Strongest reading.** SuperRes is somewhat better than a masked input on the test region (all three metrics, 71–81 % of patches), and gives clean, sharp-edged images. It adds no clear fine-texture correlation: within silica, high-pass Pearson with ET is 0.15 for SuperRes and 0.15 for the input on test (0.13 and 0.12 on validation).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 4.8; Fig. 8; C-009
- **Would settle it:** The same metrics for masked-input, histogram-matched and plain pixel-loss baselines, inside material and overall.
- **Summary:** Most of the metric gain is reproduced by zeroing the background without a network.

### D-06: interface widths

**Check.** The medians match Fig. S18. They have no uncertainty, the reference extrema are user-selected (P-6), and each image's own segmentation defines its interface; a masked image would also give a sharp edge. The stated direction and values hold.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Values match the plotted medians.

### D-07: mesopore textures are priors

**Check.** Figs. 9, 10 and S11 show texture changing with training length, and the within-silica correlation with ET is low (see D-05). The caution is warranted.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Textures vary between checkpoints and correlate weakly with ET.

### D-08: quoted SRC range

**Claim (verbatim).** "Given the limited dynamic range – SRC 74.09-98.12% (only 4/120 below 90%) and SSIM 93.24-98.12%…" (Sec. 2.3.3)

**Internal evidence.** Table 1 lists SRC 98.25 % for epochs 5 and 14, above the stated maximum. Recomputed range 74.09–98.25 %; 4 of 120 below 90 % is right [C-009].

**Literature.** Not needed.

**Alternatives.** Typing error.

**Standard practice.** P-13.

**Strongest reading.** The range is 74.09–98.25 %.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Table 1
- **Would settle it:** Correcting the number.
- **Summary:** The stated maximum is below two entries of Table 1.

### D-09: generalization to larger fields

**Claim (verbatim).** "This indicates robust generalization to larger ROIs despite domain shifts…" (Sec. 2.3.4)

**Internal evidence.** One slice (Fig. 11), judged by eye, with no ground truth for about two thirds of it, and the other third from the region used for training and evaluation. Periodic artefacts are visible and reported.

**Literature.** Not needed.

**Alternatives.** Background suppression alone makes the output look clean.

**Standard practice.** A quantitative check against an independent high-resolution region (P-5, P-15).

**Strongest reading.** The network produces plausible-looking output on a larger slice, which is what the conclusion says.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 11
- **Would settle it:** ET of a second, thicker region and the same metrics there.
- **Summary:** One image judged by eye cannot show robustness.

## Group D summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
