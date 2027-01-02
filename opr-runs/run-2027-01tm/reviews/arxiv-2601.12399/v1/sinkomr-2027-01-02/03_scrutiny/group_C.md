# Group C: domain morphology and its analysis

### C-01: Two spatial scales

**Claim (verbatim).** "We revealed the formation of a hierarchical domain structure characterized by two distinct spatial scales." (Abstract)

**Internal evidence.** Figs. 2b-f and 3a show it directly, without processing: decorated clusters and chains spaced about 10-15 µm, each filled with stripes and dots of period about 2-3 µm. The body limits this to areas covering less than 10 % of the surface (p. 2); the abstract does not.

**Literature.** Coarse bulk domains with fine surface domains are a known morphology of thick uniaxial ferromagnets [C-001, C-002].

**Alternatives.** Uneven particle supply could mimic clustering; the regular chain spacing in Fig. 2c over about 150 µm argues against that.

**Standard practice.** Number of regions and runs not given (P-17, P-18).

**Strongest reading.** In some areas of one crystal the decoration shows two well-separated length scales.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2b-f, 3a; C-001; C-002
- **Summary:** Two scales are visible in the unprocessed images; the body restricts them to under 10 % of the surface.

### C-02: Majority of surface shows ordinary stripes and bubbles

**Claim (verbatim).** "In certain surface regions (areas 1–4), a two-scale domain structure is observed, while the majority of the surface exhibits a typical stripe domain pattern with isolated bubble inclusions, characteristic of ferromagnets with strong uniaxial anisotropy [26]." (p. 2)

**Internal evidence.** Areas 1-4 are shown. No image of the majority pattern is shown, and no area fraction analysis.

**Literature.** [26] (monograph, not opened).

**Alternatives.** Not testable. If most of a uniform crystal shows single-scale stripes, the explanation of the two-scale areas must say what differs there (local thickness, steps, tilt, dose, composition).

**Standard practice.** Show the typical region (P-18).

**Strongest reading.** The authors report a different majority pattern.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III, majority pattern not shown
- **Would settle it:** A low-magnification map of the whole decorated face with the two kinds of region marked.
- **Summary:** The majority behaviour, which the two-scale regions should be compared with, is not shown.

### C-03: Self-similarity

**Claim (verbatim).** "The observed features of the domain structure exhibit signatures of self-similarity: large-scale domains with a characteristic period on the order of tens of micrometers contain embedded sub-domain patterns." (p. 3)

**Internal evidence.** Embedding is visible. The large-scale features (clusters, chains, blobs in Fig. 3e) and the fine stripes and dots are not shown to have the same form or statistics, and only two scales exist, so self-similarity is not tested. Measured large period is 10-15 µm, at the low end of "tens".

**Literature.** Branched domain patterns are described as fractal or self-similar [C-001, C-002].

**Alternatives.** Any two-scale hierarchy.

**Standard practice.** A scaling analysis over three or more levels, or a shape comparison (P-21).

**Strongest reading.** Fine sub-domains sit inside coarse domains.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3
- **Would settle it:** A multiscale analysis of several areas.
- **Summary:** Embedding is shown; self-similarity is not.

### C-04: λ1 = 14.2 µm and λ2 = 1.82 µm

**Claim (verbatim).** "the average periods of the domain structure were determined to be λ1 = 14.2 µm with ∆λ1 = 1.1 µm for the large-scale component and λ2 = 1.82 µm with ∆λ2 = 0.24 µm for the small-scale modulation." (p. 3)

**Internal evidence.** No spectrum, filter cut-off, threshold or definition of ∆λ is given. Recomputed on the images embedded in the PDF (scale 14.8 px/µm from the 5 µm bar): mean line-crossing period of Fig. 3e = 14.7 µm (agrees with λ1); radial power spectrum of Fig. 3c or 3a peaks at 9-12 µm; spectrum of Fig. 3d and 3f peaks at 1.8 µm (agrees with λ2), but the mean line-crossing period of Fig. 3f is 2.65 µm, and the spectrum of the raw Fig. 3a has only a broad shoulder from about 1.8 to 2.6 µm. In Fig. 3d the stripes of Fig. 3a appear as doubled edges, as a band pass above the stripe frequency would give. The ratio is therefore between about 4 and 8 depending on the method, not fixed at 7.8.

**Literature.** MFM stripe widths of 1.7 and 2.7 µm are reported for bulk MnSb2Te4 crystals [C-003]; these are widths, so they are only a guide.

**Alternatives.** The value of λ2 depends on the pass band chosen.

**Standard practice.** Show spectra, cut-offs and the spread over several areas (P-7, P-21).

**Strongest reading.** Coarse period of order 10-15 µm and fine period of order 2-3 µm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a, 3c-3f
- **Would settle it:** Release the image stack and analysis script; quote periods from several areas with the spread.
- **Summary:** The orders of magnitude hold; the quoted precision depends on an unstated filter.

### C-05: Fig. 3(f) as the small-scale domain texture

**Claim (verbatim).** "(e,f) Binarized images corresponding to the large-scale (e) and small-scale (f) domain textures." (Fig. 3 caption)

**Internal evidence.** Fig. 3f is a space-filling labyrinth over the whole 52 µm field, including the large areas where Fig. 3a shows no decoration and Fig. 3d is nearly flat. Measured on the embedded images in 48 px tiles: contrast (standard deviation) of Fig. 3a is 3.4 grey levels in the blankest 20 % of tiles and 26.9 in the busiest 20 %; the density of red-blue boundaries in Fig. 3f is 0.094 and 0.106 per pixel in those same tiles, essentially the same. Band-pass filtering white noise around 1.6-2.2 µm and thresholding at zero gives a labyrinth with boundary density 0.103, against 0.102 for all of Fig. 3f. So over much of the frame the stripes of Fig. 3f are what thresholding produces from background, not measured domains (P-8, P-9). See figures/fig3_filter_control.png.

**Literature.** None needed.

**Alternatives.** Weak real stripes below visual contrast in the blank areas: a few faint ones are visible in Fig. 3a, but Fig. 3f gives no way to tell them from noise, since it assigns every pixel to one of two states whatever the amplitude. Domains may also exist under bare areas without collecting particles (B-04), but then Fig. 3a does not record them and Fig. 3f cannot be an image of them. The SEM image of the same field (Fig. 3b) shows no particles there either. The paper's own reading of decoration, that particle density follows flux density (p. 3), makes a bare area one without this modulation.

**Standard practice.** Mask by local band-passed amplitude before binarizing.

**Strongest reading.** Fig. 3f represents fine stripes only inside the decorated clusters.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a, 3d, 3f
- **Would settle it:** The same binarization with an amplitude mask, or applied to a blank reference image.
- **Summary:** Most of the labyrinth in Fig. 3f lies where the raw image has no stripes; noise gives the same pattern.

### C-06: Optical and SEM agree

**Check.** Figs. 3a and 3b show the same field with the same particle clusters; SEM shows less of the faint material. The attribution of width differences to diffraction is reasonable for ~1 µm features but not tested.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Same features are recognizable in both images.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-05
- Registry changes made in this phase: none
