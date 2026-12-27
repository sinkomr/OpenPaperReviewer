# Review of "Making Plasticity Visible: A Case Study for High-Temperature Exposed Aluminum Alloy"

| | |
|---|---|
| Paper | arXiv:2611.18120, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper tensile-tests four AA6063-T5 specimens (as received, and after 30 min at 100, 200 or 300 °C), maps strain by DIC, and applies PCA. It reports that the second-component projection peaks near yielding and that first-component maps from 2 s of data before the peak mark the later failure site. The observations are visibly there: each curve has a PCA2 peak at the knee, and each displayed PC1 map has its maximum within about 1.5 mm of the final localization. What they mean is much less secure. The failure location depends on taking the maximum of a component whose sign is arbitrary; the 2 s window contains almost no strain change; and the strain axis used for the yield comparison disagrees with the paper's own DIC strains by up to about a factor of two. The written PCA recipe also omits at least the rescaling that the figures show. No headline claim is refuted outright.

**In plain language.** The authors stretched four aluminium strips while filming them, and used a standard pattern-finding tool on the measured deformation. The tool's output did point near where each strip later broke. But the written recipe leaves out steps needed to reproduce the pictures, one arbitrary choice affects the result, and four strips are too few to say it will work again.

## 2. What the paper establishes

- A PCA2 maximum appears in all four records where the load curve bends (C-03).
- The PC1 maps as displayed have their maximum close to the failure site in all four specimens, and PC2 maps do so less well (D-01 in its narrow form, D-03).
- DIC fields are near-uniform early and develop one narrow Eyy band by the last frame (B-01, B-02, B-04); the 300 °C specimen localizes earlier.
- Correlating 2 s steps first and only 120 frames at full rate is an economical scheme (E-02).
- Sound practice: matte-plus-speckle preparation, identical DIC settings in both passes, and an open statement that one specimen per condition cannot give variability.
- The cited PCA-yield precedent says what it is cited for (E-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Failure location depends on an unstated sign choice (D-01, D-02)

A singular vector's sign is arbitrary [C-003]. From the embedded Fig. 6, in mm along the gauge (about ±1 mm):

| Specimen | failure | PC1 max (boxed) | PC1 min (flipped sign) | raw Eyy max at peak |
|---|---|---|---|---|
| Reference | 10.5 | 11.9 | 14.7 | 10.7 (66 nearly equal) |
| 100 °C | 17.6 | 19.0 | 21.2 | 0.6 |
| 200 °C | 20.2 | 19.7 | 6.5 | 13.2 |
| 300 °C | 69.3 | 69.8 | 53.4 | 66.5 (61 nearly equal) |

With the displayed sign, four of four fall within ±5 mm; with the other, two of four. With the displayed sign the PC1 maximum also stands out more than the raw-map maximum in three of four specimens, so the paper's comparison (D-02) is visible there but inherits the sign choice; no measure of "more clearly distinguishable" is given. A sign and selection rule fixed in advance and tested on new specimens would settle it.

#### I-2: The strain axis is not the specimen strain (A-02, C-04)

At the stages labelled 2 % and 3 %, mean DIC Eyy corresponds to engineering strains of about 3.4-3.9 % and 5.7-6.3 %; at yield it is below the axis value. The initial slope of Fig. 3 is about 39 GPa, far under the roughly 69 GPa expected for aluminium (recollection, not verified). The sampling in Fig. 5d implies a reference length of about 150 mm against a 63 mm parallel section (inference). The 0.2 % offset strains therefore include machine compliance. Separately, the four offset strains span only 0.626-0.656 %, so agreement cannot show that the PCA value tracks yield: a constant 0.644 % is within 0.018 % of all four, while the 300 °C PCA value is 0.094 % low (15 %). Replot with DIC extensometer strain and test materials with well separated yield strains.

#### I-3: Signatures "despite thermally induced variations" (C-05)

The four curves are nearly alike (yield strain within 0.03 %, UTS within about 4 %, reference and 100 °C overlapping) and there is one specimen each, so survival across a changed mechanical response has barely been tested. Localization does differ at 300 °C, but after yield.

#### I-4: Physical meaning of the components (C-07, E-01)

The standardized maps change character at the knee, but each map is divided by its own standard deviation, so a fixed pattern (real or DIC bias) rising above the noise could give the PC1 rise and PC2 peak without the material reorganizing (hypothesis). The 120 maps used for localization span about 0.044 % strain (under 4 microstrain per frame) with within-map scatter of 900-2500 microstrain, so their variance is likely noise (D-04, Minor). The hypothesis is falsified if static images and synthetic images with uniform strain, matched in noise and processed identically, show no PC1 step or PC2 peak. A time-averaged map is the baseline PC1 should beat.

## 4. Minor and cosmetic points

- "Five conditions" but four listed (A-01).
- The PCA description omits at least the rescaling to [-1, 1] (C-01). Eq. 2 and an uncentred SVD give a one-signed first component, so the signed plots need that step or a different computation. State centring, rescaling and sign, or release the code.
- One specimen per condition cannot attribute differences to exposure or to precipitates (A-03, A-05).
- "Substantially earlier ... failure" at 300 °C is 3.6 % against 3.87 % (A-04).
- Exy stripes present from 1 %, growing clearly only at 200 °C, are called shear bands; likely an artefact, to be tested (B-03).
- The 2 s maps' "dominant variance" is not shown to be deformation (D-04).
- About 80 % variance is 73-80 %, and is not by itself evidence of deformation modes (C-02).
- The first-stage window ends at UTS from the load cell, so the workflow is not strain-only (C-06).
- "Coarser than the overage condition" is garbled and the source was not reachable (A-06); the AA6063 DIC comparisons could not be checked (E-04).
- Reference [7] is printed without authors.
- DIC subset, step, strain window, pixel size and noise floor are not given; no data or code statement.

## 6. References

[13] (arXiv copy) supports the PCA2-peak precedent, though with signed, non-absolute inputs and a different yield definition. [14] uses the same preprocessing and reads both maximum and minimum hotspots, on paper creep; it supports the idea, not a sign rule or transfer to metals. [17], [18] and [27] could not be opened. Record lookups on the DOIs showed no retraction or correction.

## 7. Methods

Strain measure and synchronization need a gauge-section strain (Topic 1); DIC settings and noise are missing though surface preparation is good (Topic 2); the sign rule is the main PCA gap, with centring and rescaling unstated (Topic 3); no null or averaged-map baseline (Topic 4); one specimen per condition, stated by the paper (Topic 5); no data or code (Topic 6).

## 8. What would settle the open questions

Most decisive first; 1-4 form the smallest set for the Major findings.

1. Release code and strain fields, with centring, scaling and sign rule.
2. Run the same pipeline on static and uniform-strain series, and compare PC1 with the time-mean map.
3. Apply a predeclared failure-location rule blind to new replicate specimens.
4. Use DIC virtual-extensometer strain and specimens with distinct yield strains.
5. Report DIC settings and noise floor.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-03: PCA2 peak near yielding | established |
| C-04: agreement with 0.2 % offset | established in part |
| C-05: signatures survive thermal variation | established in part |
| D-01: component maps mark failure region | established in part |
| D-02: clearer than instantaneous maps | established in part |
| E-01: potential for interpretable information | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Five test conditions | 1 | Contradicted | Cosmetic | High |
| A-02 | Crosshead stress-strain response | 1 | Partially Supported | Major | High |
| A-03 | Exposure modified response | 2 | Unsupported | Minor | Medium |
| A-04 | 300 °C localizes and fails earlier | 1 | Partially Supported | Minor | High |
| A-05 | Precipitation explanation | 2 | Unsupported | Minor | Medium |
| A-06 | What Sekhar showed | 1 | Cannot Evaluate | Minor | Low |
| B-01 | Uniform at 1-2 % | 1 | Supported |  | High |
| B-02 | Eyy concentration at fracture | 1 | Supported |  | Medium |
| B-03 | Shear bands | 2 | Unsupported | Minor | Medium |
| B-04 | Eyy largest | 1 | Supported |  | High |
| C-01 | PCA pipeline as written | 1 | Partially Supported | Minor | Medium |
| C-02 | Two components ~80 % | 2 | Partially Supported | Minor | Medium |
| C-03 | PCA2 peak near yield | 2 | Supported |  | Medium |
| C-04 | Agreement with 0.2 % offset | 2 | Partially Supported | Major | High |
| C-05 | Signatures survive thermal variation | 2 | Partially Supported | Major | High |
| C-06 | Solely from DIC | 2 | Partially Supported | Minor | High |
| C-07 | Yield reorganizes strain | 2 | Partially Supported | Major | Medium |
| D-01 | PC maps mark failure region | 2 | Partially Supported | Major | High |
| D-02 | Clearer than instantaneous maps | 2 | Partially Supported | Major | Medium |
| D-03 | PC2 less consistent | 1 | Supported |  | High |
| D-04 | Variance of evolving sequence | 2 | Unsupported | Minor | Medium |
| E-01 | Physically interpretable potential | 2 | Partially Supported | Major | Medium |
| E-02 | Computational saving | 1 | Supported |  | Medium |
| E-03 | Mäkinen precedent | 1 | Supported |  | High |
| E-04 | Earlier AA6063 DIC | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Mäkinen et al., arXiv:2211.04794 | full_text | confirmed |
| C-002 | Mammadli et al. 2025 | full_text | confirmed |
| C-003 | Bro, Acar, Kolda, SAND2007-6422 | abstract | confirmed |
| C-004 | Sekhar et al. 2019 | metadata | unverified |
| C-005 | Khadyko et al. 2019 | metadata | unverified |
| C-006 | Muñoz et al. 2020 | metadata | unverified |

## Appendix C: Limits of this review

- Values from Figs. 4 and 6 were recovered from the colours of the embedded images; they carry colour-quantization and position uncertainty (about ±0.003 in mean Fig. 4 strain, ±1 mm in Fig. 6).
- [17], [18], [27] not read; most hosts were blocked. Checklist-card benchmarks were not re-opened. ASTM E8 and DIC good-practice guidance were not opened, so items resting on them are judgement.
- The modulus of aluminium and the orientation of necking bands are from recollection.
- Which PCA computation was run cannot be told from the paper; the noise simulation used to test this was a simple stand-in, not the authors' data.
- No raw data or code were available; the explanations offered for the inconsistencies are hypotheses.
