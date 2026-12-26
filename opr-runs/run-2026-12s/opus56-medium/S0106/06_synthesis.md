# Review of "A Hybrid Quantum Neural Network to Analyse Big Experimental Powder X-ray Diffraction Data"

| | |
|---|---|
| Paper | arXiv:2609.22376, v1 (17 September 2026) |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.6 (claude-opus-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification: | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper trains a small quantum circuit with classical neural-network heads on synthetic diffraction patterns, runs the circuit on IBM processors, and applies the result to X-ray diffraction tomography scans of a fuel cell and a battery. The hardware demonstration holds up: about 26,000 measured patterns were processed, and the reported shots and times are consistent. The claims about how good the maps are do not hold as written. The most important reason is that the network maps are zero in exactly the same pixels as the Rietveld maps, for every phase. The network's output layers would not give such zeros by themselves, so an undescribed step fixed where each phase appears, and part of the "strong agreement" follows from that step. Within the shared outlines, agreement is good for some phases and poor for others, notably aluminium. No control shows what the quantum circuit contributes.

**In plain language.** The authors used a real quantum computer as one step in reading X-ray images of a fuel cell and a battery, and that step worked. They compare the resulting maps with a standard method and report a close match. But both sets of maps have identical outlines, down to the pixel, which suggests the outlines were not worked out by the new method. Where the two can be compared fairly, some materials match well and others are off by half, and the paper does not test whether an ordinary computer step would have done as well.

## 2. What the paper establishes

- **The circuit ran on quantum hardware at this scale (B-01, B-02).** Shots, pattern counts and times for both datasets give about 300 microseconds per execution. The paper explains plainly what its "effective shots" are.
- **The model is a single-pass regression (A-05, A-06, F-02).** It needs no refinement per pattern and follows the group's earlier classical network.
- **Experimental patterns were kept out of training (A-03).** Normalisation constants come only from the synthetic training subset.
- **Bulk errors in the fuel cell are as stated (D-02).** Median relative errors are 4-6% for YSZ and NiO.
- **Some trends are recovered, given the outlines (D-01, D-04, D-08).** LSM content around the cathode layer (r = 0.95), and LCO and Cu scale factors in the battery (r = 0.98 and 0.99).
- **The scope is stated fairly in places.** The introduction and conclusions claim no advantage in speed, accuracy or quantum performance, and list known limits of such models.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The HQNN and Rietveld maps share identical outlines (D-01, D-05)

Figs. 7-9 were read pixel by pixel from the embedded images. For all seven phases, the HQNN map is non-zero in exactly the pixels where the Rietveld map is non-zero: 36,201 phase pixels in Figs. 7 and 8, no exception. The weight fractions come from a softmax (p. 3), which gives small values but no exact zeros. Rounding small values to black does not explain the match either: the network errs by 6-10 wt% on synthetic data, so two independent analyses would disagree in some pixels. The scale factors in Fig. 9, which come from linear outputs, have the same zeros. The paper mentions only a mask of the sample (p. 6).

This matters because the outlines carry much of the visual agreement. In 51% of the battery pixels only one phase is left, and both maps read 100 wt% there whatever the network predicted. Statements about sharp boundaries and separated layers therefore say nothing about the network. The claim that LCO and graphite do not overlap is also contradicted by Fig. 8, where both are present in about 10% of the pixels in both maps.

What would resolve it: the unmasked network output for every sample pixel, the origin of the mask, and R2 and RMSE for each phase.

#### I-2: Battery errors are much larger than the text says (D-06, D-07, D-08)

| Quantity (Figs. 8, 9) | Text | Read from the figures |
|---|---|---|
| LCO, graphite weight fraction | "well below 5%" in the bulk | median 9% and 21% in pixels with more than one phase; zero elsewhere because of I-1 |
| Al scale factor | "slight edge deviations" | median 67% along the foil; mean 0.30 against 0.57 |
| Graphite scale factor beside Cu | "slight edge deviations" | median 51% |
| LCO, graphite scale factor in pure pixels | "good agreement" | about 15% low |
| Cu scale factor | "slight edge deviations" | median 7%; the statement fits |

The Al reflection lies one or two bins from two LCO reflections after compression to 64 bins, which may explain the Al result. The released configuration also selects Al for training mixtures less often than the other phases (0.12 against 0.29), while p. 4 says equally often [C-001].

What would resolve it: bias and RMSE per phase, split by the number of phases in the pixel.

#### I-3: The electrolyte ring is largely lost (D-03)

The text says the maps clearly differentiate the dense YSZ electrolyte. The Rietveld map shows a ring of higher YSZ just inside the edge, 52.0 wt% against 42.7 in the bulk. At the same depth the HQNN map gives 44.3 against 44.8. In ring pixels without LSM the rise is 8.4 wt% for Rietveld and 3.1 for the HQNN. The anode support and the cathode layer are visible in both.

What would resolve it: radial YSZ profiles from both methods, before masking.

#### I-4: The battery test scores cannot be right (C-02)

All four panels of Fig. 6 carry "R2=0.943, RMSE=0.1%", although graphite and Al scatter two to three times more than Cu. An RMSE of 0.1% does not fit any panel; the points scatter by roughly 7-20% of full scale. The released training script averages its scores over phases [C-001], which would explain one number on every panel, with 0.1 printed as 0.1%. This is the only synthetic test reported for the battery, and it already shows the weakness in graphite and Al seen in I-2.

What would resolve it: scores for each phase, computed from the plotted points.

#### I-5: Nothing shows what the quantum circuit contributes (E-01, E-02, E-03, E-05)

The paper credits the circuit with encoding the structure of the patterns and concludes that such circuits are robust and practically useful. Each of the 18 features is a fixed quadratic form of the 64 inputs, which the released code computes exactly on a CPU [C-001]. Classical networks with about 94,000 weights then do the regression. No test replaces the circuit with an untrained one, or with 18 principal components. Published benchmarks show why this matters [C-003]. Robustness is not tested by any repeat. The abstract's "practical utility" goes beyond the feasibility that the introduction and conclusions claim, and that the results do show.

What would resolve it: the same heads on classical and untrained-circuit features of the same size.

#### I-6: Stability against decoherence is stated, not tested (B-04)

The abstract says the training scheme ensures stability. There is no result without noise injection or without head retraining, no comparison of simulated and measured features, and no repeat run. An SOFC subset run on a second backend is mentioned without results. The simulated noise covers the 12 CNOTs of the ansatz but, as described, not the larger state-preparation step. The two references given for the idea do not concern it (F-01).

What would resolve it: test scores with each step removed, repeated on a second day or device.

## 4. Minor and cosmetic points

- **C-01:** the LSM pair, R2 = 0.963 with RMSE = 9.9%, needs a spread of 51.5 wt%, which is impossible on a 0-100 scale. The first panel of Fig. 5 is titled "LCO" instead of LSM.
- **A-01:** the text says libraries were split before mixing. The released code splits after mixing and takes the calibration patterns from the pre-training split. The published run may have used other code.
- **A-04:** the graphite cell mass in the released configuration (96.086 u) implies 4.55 g/cm3, twice the real density. Worth checking, because it would shift every graphite weight fraction in a mixture.
- **B-03:** Table 2 gives 7,879 SOFC patterns, against "ca. 10,000" in the abstract.
- **B-05:** quick transfer to another machine is stated without a result.
- **B-06:** the millisecond inference times leave out compilation and hardware time, about 0.66 s per pattern in total.
- **C-03:** errors of 6-10 wt% do not show that "subtle" signatures survive.
- **D-04:** LSM content is recovered well, but the layer outline is not independent evidence.
- **E-04:** the priority claim holds only through "large-scale". An uncited January 2026 preprint ran 20 measured diffraction patterns on a trapped-ion processor [C-002].
- **E-06:** "paving the way" is too general to test.
- **F-01, F-03:** references [10], [11] and [9] do not show what they are cited for. The title of [11] and the journal and DOI of [9] are wrong.
- Not tied to a claim: the released configuration names another backend and shot count than the paper, and Fig. 1 leaves out state preparation.

## 6. References

Four of the paper's references were read closely, and two sources were added by this review. [15] (PQ-Net) supports its use. [10], [11] and [9] do not support the statements attached to them. Of the 31 references, 29 have records that match or nearly match, [9] has a wrong journal and DOI, and [3] is a book that was not checked. No retraction or correction notice was found.

## 7. Methods

- **Sound:** hardware execution and its description, detector calibration, fixed normalisation, separation of experimental data from training, public code and data.
- **Gaps:** the undescribed masking of the maps; test design and scores; the lack of controls for the circuit and the noise scheme; no uncertainties or repeats; and a battery reference with Rwp = 28.1% that rests on one reflection each for Al and Cu, with per-pixel refinement settings not given.

## 8. What would settle the open questions

No finding is Critical. In order of value:

1. Unmasked HQNN output for every pixel, the source of the zeros, and scores per phase against Rietveld (I-1, I-2, I-3). The output should already exist.
2. The same heads trained on 18 principal components and on an untrained circuit (I-5). This needs no new quantum hardware time if the untrained circuit is simulated.
3. Corrected scores for Figs. 5 and 6, for each phase (I-4).
4. Test errors with noiseless, noisy-simulated and measured features, with and without noise injection (I-6).
5. Maps from each of the four measurement parts, as an estimate of repeatability.
6. The row indices used for training, calibration and test, and the graphite structure file.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: parameters obtained without iterative refinement | established |
| B-01: the network was deployed on an IBM quantum computer for experimental data | established |
| B-04: the training scheme ensures stability against decoherence | established in part: the scheme was used; stability was not tested |
| D-01: maps in strong agreement with Rietveld | established in part: some phases, within shared outlines |
| E-03: practical utility demonstrated | established in part: feasibility only |
| E-05: quantum devices can execute quantitative parameter extraction | established in part: the feature step only |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | library split before mixing | 2 | Unsupported | Minor | Medium |
| A-02 | quality of the baseline fits | 1 | Supported | none | Medium |
| A-03 | experimental data kept out of training | 1 | Supported | none | Medium |
| A-04 | weight-fraction labels | 1 | Partially Supported | Minor | Medium |
| A-05 | no iterative refinement | 1 | Supported | none | High |
| A-06 | number of trainable circuit parameters | 1 | Supported | none | High |
| B-01 | the network ran on IBM hardware | 2 | Supported | none | Medium |
| B-02 | shots and time for the battery run | 1 | Supported | none | High |
| B-03 | number of experimental patterns | 1 | Partially Supported | Minor | High |
| B-04 | stability against decoherence | 2 | Partially Supported | Major | High |
| B-05 | fast transfer to another machine | 2 | Unsupported | Minor | High |
| B-06 | practical throughput | 2 | Partially Supported | Minor | High |
| C-01 | SOFC weight-fraction scores | 2 | Contradicted | Minor | High |
| C-02 | battery scale-factor scores | 2 | Contradicted | Major | High |
| C-03 | the features keep compositional information | 2 | Partially Supported | Minor | High |
| D-01 | strong agreement with Rietveld | 2 | Partially Supported | Major | High |
| D-02 | SOFC bulk errors | 2 | Supported | none | High |
| D-03 | the three SOFC regions are resolved | 2 | Partially Supported | Major | High |
| D-04 | the LSM cathode layer is captured | 2 | Partially Supported | Minor | High |
| D-05 | electrodes separated without overlap | 2 | Contradicted | Major | High |
| D-06 | battery active-phase errors | 2 | Partially Supported | Major | High |
| D-07 | battery scale-factor errors | 2 | Contradicted | Major | High |
| D-08 | battery scale-factor maps | 2 | Partially Supported | Major | High |
| E-01 | what the circuit encodes | 2 | Partially Supported | Major | High |
| E-02 | robust feature extractors | 2 | Partially Supported | Major | High |
| E-03 | practical utility | 2 | Partially Supported | Major | High |
| E-04 | first application | 2 | Partially Supported | Minor | Medium |
| E-05 | quantum devices execute the extraction | 2 | Partially Supported | Major | High |
| E-06 | outlook | 1 | Unsupported | Minor | High |
| F-01 | references for noise-aware training | 2 | Unsupported | Minor | High |
| F-02 | PQ-Net as the starting point | 1 | Supported | none | High |
| F-03 | reference for hybrid feature extraction | 2 | Unsupported | Minor | Medium |
| F-04 | the problem addressed | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | H. Dong et al., code repository FindenLtd/hqnn-xrdct, commit f2f183b (21 October 2026) | full_text | confirmed |
| C-002 | F. Adams, D. Zhu, D. W. Steuerman, A. G. Kusne, I. Takeuchi, Quantum Kernel Machine Learning for Autonomous Materials Science, arXiv:2601.11775 (2026) | full_text | confirmed |
| C-003 | J. Bowles, S. Ahmed, M. Schuld, Better than classical? The subtle art of benchmarking quantum machine learning models, arXiv:2403.07059 (2024) | full_text | confirmed |
| C-004 | A. A. Gentile et al., Learning models of quantum systems from experiments, Nature Physics 17, 837 (2021) | full_text | confirmed |
| C-005 | F. B. Maciejewski, Z. Zimborás, M. Oszmaniec, Mitigation of readout noise in near-term quantum devices by classical post-processing based on detector tomography, Quantum 4, 257 (2020) | full_text | confirmed |
| C-006 | H. Dong et al., A deep convolutional neural network for real-time full profile analysis of big powder diffraction data, npj Computational Materials 7, 74 (2021) | full_text | confirmed |
| C-007 | A. Abbas et al., The power of quantum neural networks, Nature Computational Science 1, 403 (2021) | full_text | confirmed |
| C-008 | T. Li et al., Design of next-generation ceramic fuel cells and real-time characterization with synchrotron X-ray diffraction computed tomography, Nature Communications 10, 1497 (2019) | full_text | confirmed |

## Appendix C: Limits of this review

- Zenodo could not be reached and the repository's dataset files could not be downloaded, so nothing was recomputed from raw data.
- Pixel values were read from the published images through their colour scale (about 0.4% of full scale). Pixels under the insets and red marks, 16-18% of each sample, were not read.
- The scatter read from Figs. 5 and 6 is approximate, because points overlap.
- The code was committed after v1, so differences from the paper may not describe the published run.
- References [9], [10] and [11] were read as arXiv versions.
- The search for earlier work on quantum hardware and materials data was short.
