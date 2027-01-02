# Review of "Post-fabrication trimming of a 1024-pixel, single-photon counting, Microwave Kinetic Inductance Detector array with a pixel pitch of 150 micron"

| | |
|---|---|
| Paper | arXiv:2609.10146v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper re-patterns the capacitors of a 1024-pixel kinetic-inductance detector array by electron-beam lithography to space its resonances. The main result holds: the deposited data reproduce a fall in frequency scatter from 1.1e-2 to 3.5e-4 and a rise in collision-free pixels from 76 % to 94 %. The supporting analysis is weaker in four places: the yield formula has a factor √2 error for the σ the paper defines, the quoted floor of 4.9e-5 is a peak width rather than the stated standard deviation, the projection to about 4000 pixels per octave rests on both, and the noise comparison was recorded on a different chip from the trimmed array.

**In plain language.** Each pixel of this light detector is read out at its own radio frequency, and manufacturing errors make some frequencies overlap. The authors corrected them with a second patterning step, and this clearly worked on their array. Their forecast of how far the approach can be pushed is too optimistic as calculated. The check that the step adds no noise was made on another chip and is not shown.

## 2. What the paper establishes

- Order-preserving trimming by electron-beam lithography works on a 1024-pixel array at 150 µm pitch without a dedicated trimming finger (B-01, B-02).
- Mapping, yield and scatter are reproduced from the deposited mapping file (C-01, C-02, C-04, C-05); the spatial patterns are removed (C-06) and the remaining striping follows the finger-pair steps (C-07).
- Mean loaded Q and its spread are unchanged on the fitted subset (C-10).
- A dense array shows about four times the scatter of a sparse copy, not explained by the smaller sample of the sparse one (D-02, E-01), with two spatial patterns (D-06) that did not survive trimming on device A (E-02).
- Raw data and code are deposited (E-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Yield formula and the limits drawn from it (A-01, A-02)

σ is defined as the scatter of each resonator about its design frequency, so a neighbour spacing scatters by √2·σ and the error-function arguments need 2σ. Eq. (1) has √2σ. The curves of Fig. 1 follow Eq. (1) as printed; a Monte Carlo at the quoted limits gives 90, 86 and 83 % instead of 95 %. Corrected limits for N = 1000, 2000, 4000 are 2.4e-4, 9.7e-5 and 3.4e-5. The cited work fits σ to the spacing distribution [C-001]. The measured yields of 76 % and 94 % do not use Eq. (1).

#### I-2: The trimming floor and the projection to 4000 pixels per octave (C-08, C-09)

The text states σlim ≈ std(λtrim)/√2 = 4.9e-5. The deposited script uses the FWHM of a kernel density estimate divided by 2.355 and √2 [C-007]. The standard deviation of the lower-band spacings gives 1.8e-4; a robust interquartile width gives 8e-5 (lower band) and 1.05e-4 (upper). For 95 % yield per octave the reviewer finds about 3200 pixels at 4.9e-5 with the corrected formula, 2300 at 8e-5 and 1300 at 1.8e-4, assuming independent Gaussian errors, which the tails do not follow exactly. Reporting the full width, and repeating the trimming, would settle the floor.

#### I-3: Noise comparison made on another chip (C-11)

The paper reports no significant noise difference in a single sentence. The files read by the deposited noise script are labelled "device D", and their headers name chip LT402chip1, whereas device A is LT402chip6 [C-007]. The deposit's README lists these as noise data before and after trimming, but holds no file showing how chip1 was trimmed, and no noise data for device A. The reviewer's recomputation agrees that there is no significant change on that chip, with 10 spectra before and 14 after: −1.0 to −1.5 dB (standard error 1.6–1.8 dB) in the 50 kHz streams, and −1.4 to +0.2 dB (standard error 1.3–1.8 dB) from 100 Hz to 400 kHz in the 1 MHz streams. So the statement that trimming has no effect on noise is supported only at the few-dB level, and for a chip the paper does not mention.

## 4. Minor and cosmetic points

- Body text gives 95 % where Fig. 4e, Table I and abstract give 94 % (C-03).
- "Spatial neighbors" and "frequency neighbors" are swapped (B-03).
- Devices B and C cannot have the same frequency spacing: about 6e-4 and 2.3e-3 in the design files (D-01). Resonator number and metal layout also differ, so "only" the pitch is not shown (D-03); one sparse chip does not set a lowest obtainable scatter (D-04).
- The frequency-trend slopes of B and C differ by nearly two (D-10), and coupler length and taper also vary with frequency (D-11).
- Literature: values quoted as scatter include a spacing width and within-group widths (A-05); 1e-3 is 1.6e-3 in [15], and [21] reports a spread of about 20 %, not 1e-2 (A-03); priority of 4.7e-4 not shown (A-04); no laser-trimming method in [24] and no resolution budget (A-06); the factor 4000 was not found in [18] (A-07).
- Mechanisms for the spatial patterns are not tested (D-07, D-08, D-09), lithography is not isolated as the limit (D-05), and scalability is not examined (E-03).
- "σ×Ql" and "λ×Ql" are numbers of linewidths, not MHz.
- The after-trimming trace in Fig. 4a,b is offset by −35 dB in the deposited plotting script; the caption does not say so.
- The after-trimming deviations have a mean of −8.4e-4 that the text does not mention (C-04).
- Q averages cover 601 (before) and 823 (after) resonators; say so (C-10).

## 6. References

[22], [23], [19], [17], [15], [18], [21], [24] were read as preprints. [23] supports its value; [22], [19], [15], [17] and [21] support in part; [18] does not support the factor 4000 and [24] does not describe laser-scanning trimming. [20] was not opened: the publisher record was the only location found in OpenAlex, and an arXiv title search found nothing.

## 7. Methods

Mapping, trimming and the scatter and yield analysis are sound and reproducible from the deposit. The gaps are the σ in the collision model, the estimator behind the floor, the undisclosed source of the noise data, a one-pair pitch control with several variables, and axis units.

## 8. What would settle the open questions

1. Noise spectra before and after on device A, or a statement and figure for chip LT402chip1 (smallest set, with item 2, for the Major points).
2. Correct Eq. (1) and Fig. 1, and redo the projection with std(λ) and the peak width both given.
3. A second trimmed array or a second trim iteration to measure the floor.
4. Further dense/sparse chip pairs at matched resonator number.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: trimming method suits 150 µm pitch arrays | established |
| C-02: yield 76 % to 94 % | established |
| C-04: scatter 1.1e-2 to 3.5e-4 | established |
| C-11: no significant change in noise | established in part |
| E-01: tight packing can add scatter | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Collision-yield formula | 1 | Contradicted | Major | High |
| A-02 | Required scatter for 95 % yield | 2 | Contradicted | Major | High |
| A-03 | Literature range of scatter | 1 | Partially Supported | Minor | Medium |
| A-04 | Lowest scatter without trimming | 2 | Partially Supported | Minor | Medium |
| A-05 | Literature values after trimming | 1 | Partially Supported | Minor | High |
| A-06 | Why laser or contact trimming cannot be used | 2 | Unsupported | Minor | Medium |
| A-07 | Multiplexing factor of 4000 in development | 1 | Unsupported | Minor | Medium |
| B-01 | Trimming works on a tightly packed array | 2 | Supported | none | High |
| B-02 | No extra finger or new simulation | 1 | Supported | none | High |
| B-03 | Spatial and frequency separations of the layout | 1 | Contradicted | Cosmetic | High |
| C-01 | Mapped resonators | 1 | Supported | none | Medium |
| C-02 | Yield before and after trimming | 2 | Supported | none | High |
| C-03 | Body text says 95 % | 1 | Contradicted | Minor | High |
| C-04 | Scatter reduction by more than 30 | 2 | Supported | none | High |
| C-05 | Yield gain caused by lower scatter | 1 | Supported | none | High |
| C-06 | Spatial patterns corrected | 1 | Supported | none | High |
| C-07 | Striping from finger-pair transitions | 2 | Supported | none | Medium |
| C-08 | Lower limit of the trimming scatter | 2 | Partially Supported | Major | High |
| C-09 | Nearly 4000 pixels per octave | 2 | Unsupported | Major | High |
| C-10 | Loaded Q unchanged | 1 | Supported | none | Medium |
| C-11 | Noise unchanged by trimming | 2 | Partially Supported | Major | High |
| D-01 | Test devices differ only in pitch | 1 | Contradicted | Minor | High |
| D-02 | Scatter of B and C | 2 | Supported | none | High |
| D-03 | Only the pitch can cause the difference | 2 | Partially Supported | Minor | Medium |
| D-04 | 1.1e-3 as the floor of design and process | 2 | Unsupported | Minor | Medium |
| D-05 | Electron-beam lithography limits yield | 2 | Partially Supported | Minor | Medium |
| D-06 | Two distinct spatial patterns | 1 | Supported | none | Medium |
| D-07 | Origin of the radial pattern | 2 | Unsupported | Minor | Medium |
| D-08 | Magnetic origin of edge offsets | 2 | Unsupported | Minor | Medium |
| D-09 | Flux trapping in the outer ground plane unlikely | 2 | Unsupported | Minor | Medium |
| D-10 | Frequency trend independent of pitch | 1 | Contradicted | Minor | High |
| D-11 | Only the capacitor changes with frequency | 2 | Contradicted | Minor | High |
| E-01 | Tight packing can add scatter | 2 | Supported | none | Medium |
| E-02 | Pitch effect is static and correctable | 2 | Supported | none | Medium |
| E-03 | Easily scalable | 2 | Unsupported | Minor | Medium |
| E-04 | Data and code on Zenodo | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Liu et al. 2017, APL | full_text (preprint) | corrected |
| C-002 | Shu et al. 2018 | full_text (preprint) | confirmed |
| C-003 | Shu et al. 2021 | full_text (preprint) | confirmed |
| C-004 | Karatsu et al. 2026 | full_text | confirmed |
| C-005 | Reyes et al. 2025 | full_text | confirmed |
| C-006 | Huber et al. 2026 | full_text | confirmed |
| C-007 | Zenodo reproduction package | full_text (selected files) | confirmed |
| C-008 | Liu et al. 2017, JAP | full_text (preprint) | confirmed |
| C-009 | Middleton et al. 2024 | full_text | corrected |
| C-010 | Kouwenhoven et al. 2023 | full_text (preprint, searched) | confirmed |
| C-011 | Albert et al. 2024, SPIE ([20]) | none | unverified |

## Appendix C: Limits of this review

- [20] was not opened, and background references were not checked for content. Because of [20], citation verification is recorded as partial.
- Published versions of [19], [22]–[25] were not opened.
- The Zenodo data were opened selectively; raw mapping sweeps were not reprocessed. Deposited scripts were read, not run; recomputations used the reviewer's own code.
- Noise was recomputed from the 50 kHz and 1 MHz streams with the reviewer's own spectral window and averaging, not the authors' script.
- The deposit may not include every file the authors used; the chip identification rests on folder and file headers.
