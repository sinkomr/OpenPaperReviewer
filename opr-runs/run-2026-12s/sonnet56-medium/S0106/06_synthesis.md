# Review of "A Hybrid Quantum Neural Network to Analyse Big Experimental Powder X-ray Diffraction Data"

| | |
|---|---|
| Paper | arXiv:2609.22376v1 |
| Notices on the paper | none found (arXiv abstract page, checked in this run) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper runs a 6-qubit, 36-parameter circuit on IBM processors to turn powder diffraction patterns into 18 features, from which classical networks predict phase weight fractions and scale factors in two XRD computed-tomography slices. The hardware runs are documented, and the maps of the major phases resemble Rietveld refinement, with median errors of a few percent for YSZ, NiO, LCO and graphite. Several quantitative statements do not match the paper's own figures: Al scale factors are underestimated roughly threefold while the text reports good agreement, and two sets of simulated-test metrics cannot be correct as printed. The single most important point is that nothing tests what the quantum processor contributes, so no utility of quantum hardware is shown.

**In plain language.** The authors showed that a small quantum computer can be put into a data-analysis chain for X-ray images and that the chain often gives sensible answers. They did not show that the quantum computer helps. Some stated accuracies are better than what their own pictures show.

## 2. What the paper establishes

- A feed-forward hybrid design is built and released (A-01, A-02, F-07), and was deployed on IBM processors over both datasets (F-01, E-02).
- Labels come from simulation; experimental patterns are not used as labels (A-03). The weight-fraction labels follow the standard Rietveld relation.
- The HQNN maps reproduce the SOFC regions, the thin LSM layer and the battery winding (C-01, C-04, D-01).
- YSZ and NiO relative errors in the SOFC matrix are typically below 5-10 % against Rietveld (C-02).
- The Rietveld reference fits are shown (A-05), and no larger earlier application of quantum hardware to experimental materials data was found in a limited search (F-08, low confidence).
- The circuit can be executed on physical hardware for 38,343 battery-job patterns, and its observables carry phase information (feasibility; F-04, B-04 in narrowed form).
- Replica pooling and its meaning are explained clearly.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: No evidence that the quantum processor is useful; only feasibility is shown (F-04)

The conclusions say the study gives evidence towards the utility of physical quantum processors for large imaging datasets. What is shown is that a small circuit can be executed at that scale. No classical network on the same inputs, no noiseless simulation of the same circuit, and no replacement of the circuit is compared. The circuit acts on 64 amplitudes: exact noiseless simulation for 38,343 random inputs took under 10 s in this review, against 64 min of QPU time (and about 6 h of compilation). Preparing an amplitude-encoded state also needs a circuit whose two-qubit gate count grows as 2^n [C-010], which the paper names only as a general limit of QML. The paper states that it claims no superiority in speed or accuracy and cites limits on quantum machine learning; those statements leave feasibility standing, which is why this is Major and not Critical, but they do not supply evidence for utility. **Would resolve:** a comparison in which hardware features beat simulated or classical features in accuracy or cost, or wording that claims feasibility only.

#### I-2: The circuit's contribution and the value of the approach are not isolated (B-04, F-09, F-02)

The text says the results confirm that the circuit encodes essential or non-linear structure. The observables do carry phase information, since the weight-fraction head sees nothing else (B-04, F-09 hold that far). The heads, the softmax and, for scale factors, the pattern maximum could carry the performance; no ablation is run. Benchmarks on small tasks often favour classical models [C-009]. Practical utility is therefore shown only as "it runs and gives usable maps for most phases". **Would resolve:** retrain the heads on 18 classical features.

#### I-3: Agreement with Rietveld is phase-dependent and overstated (F-03, D-02, D-03, D-04, D-05)

Values here were recovered by inverting the colour scales of the embedded Figs. 8 and 9 (about ±1 colour step; own pixel selection, since the paper's mask is not stated).
- Scale factors (Fig. 9): median Al value 0.18 (HQNN) against 0.57 (Rietveld); median relative error Al 0.67, graphite 0.19, LCO 0.15, Cu 0.07. The text reports good agreement in bulk and slight edge deviations.
- Weight fractions (Fig. 8): LCO and graphite medians are 0.03-0.04, but about 45 % of pixels exceed 0.05, including away from edges; the text says errors remain well below 5 %. Al (0.28) and Cu (0.16) errors are not minor.
- The abstract's "strong agreement" holds for the major weight fractions, not for Al or all scale factors.

**Would resolve:** a per-phase table of bias, RMSE and median relative error with the mask and normalisation stated; check the intensity scaling for Al.

#### I-4: Simulated-test metrics are wrong as printed (B-03; B-01, Minor)

Fig. 5: with R2 = 1 - MSE/Var, LSM's R2 = 0.963 and RMSE = 9.9 % imply a standard deviation of 51.5 wt%, above the largest possible (50) for a quantity between 0 and 100. NiO's pair implies 22.8 wt% and YSZ's 34.7, although the sampling treats the phases alike (simulated: 34.9). Fig. 6: four visibly different point clouds carry the same R2 = 0.943 and RMSE = 0.1 %; on a 0-1 axis 0.1 % would be 0.001. The released pre-training script pools RMSE over phases and averages R2 [C-004], which suggests one aggregate pair was printed four times; no code computing the test metrics is released. The correlations visible in Fig. 5 remain (so B-01 is Minor); the uniform accuracy across phases claimed for Fig. 6 does not, since graphite and Al scatter far more than Cu. **Would resolve:** release test predictions and recompute per phase.

#### I-5: Noise robustness is asserted, not tested (E-01, B-02)

Noise injection and head retraining were used, and predictions on hardware are informative. Neither is removed to see what changes, no repeat or cross-backend result is given, and trace phases are poorly resolved in Fig. 5. **Would resolve:** ablations and a rerun on another backend or day with saved heads.

## 4. Minor and cosmetic points

- A-04 (Minor): the text says single-phase libraries were split before mixing; the released code splits finished mixtures, and takes the hardware calibration and test rows from the pre-training split [C-004].
- B-01 (Minor): see I-4.
- C-03: sum-to-one is imposed by the softmax, so errors cannot confirm it.
- E-03: the millisecond times cover the classical heads only.
- E-04: no transfer to another device is tested.
- E-05: shots are 2000, 2016 or 2048 in different places; the released configuration also names another backend (ibm_pittsburgh).
- F-05: refs. [10, 11] concern Hamiltonian learning and readout mitigation, not the strategy they are cited for [C-002, C-003].
- F-06: ref. [9] has a wrong journal, volume, pages and DOI; it is Nat. Comput. Sci. 1, 403 [C-001].
- Ref. [14] (quantum volume) does not concern XRD analysis [C-011].
- Fig. 5's SOFC panel is labelled "LCO" instead of LSM.
- "ca. 10,000 patterns" (SOFC) against 7,879 in the mask; pre-training "approximately 2 hours" (Sec. 2.3) against 9 h 09 min for SOFC (Table 2); stray parenthesis in the abstract.
- One earlier quantum-hardware analysis of experimental XRD patterns (20 patterns, IonQ) should be cited [C-006].
- YSZ is about 2 wt% above and NiO about 2.5 wt% below Rietveld in the SOFC maps.

## 6. References

[15] supports its use. [10] and [11] do not support the sentence they are cited for; [14] does not support its placement; [9] is mis-recorded and its abstract does not show the statement. Records for the other references with identifiers matched.

## 7. Methods

Sound: simulation-only labels, standard weight-fraction relation, described pattern processing, open code, clear shot accounting. Gaps: no classical baseline or ablation; metrics and error statements inconsistent with figures; scale normalisation between simulation and experiment unstated; test-set split differs in released code; reference-method uncertainty not given; one slice of one device per system.

## 8. What would settle the open questions

1. (Smallest set for I-1) Same heads on noiseless-simulator and classical 18-dimensional features, with accuracy and time.
2. Per-phase metrics recomputed from released predictions.
3. Stated intensity and scale-factor normalisation; map-comparison code.
4. Noise-injection and retraining ablations; a cross-backend rerun.
5. Split indices showing source-pattern separation.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: non-iterative parameter extraction framework | established |
| E-01: stability against hardware decoherence | established in part |
| F-01: deployed on both datasets | established |
| F-02: practical utility of the approach | established in part |
| F-03: strong agreement with Rietveld | established in part |
| C-01: SOFC domains resolved | established |
| D-04: scale-factor maps track Rietveld | established in part |
| F-04: evidence towards QPU utility | established in part |
| F-08: first large-scale application | established |
| F-09: circuit encodes structure, MLP recovers quantities | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Direct, non-iterative parameter extraction | 2 | Supported | none | High |
| A-02 | 36 trainable quantum parameters | 1 | Supported | none | High |
| A-03 | Experimental patterns not used as labels | 1 | Supported | none | Medium |
| A-04 | Pure-phase libraries split before mixing | 1 | Contradicted | Minor | Medium |
| A-05 | Rietveld reference fits | 1 | Supported | none | Medium |
| B-01 | SOFC simulated-test accuracy figures | 2 | Contradicted | Minor | High |
| B-02 | Features preserve subtle signatures despite noise | 2 | Partially Supported | Major | Medium |
| B-03 | Identical battery scale-factor metrics | 2 | Contradicted | Major | High |
| B-04 | Circuit encodes spectral features, per scale factors | 2 | Partially Supported | Major | Medium |
| C-01 | SOFC spatial domains resolved | 1 | Supported | none | High |
| C-02 | Bulk relative errors below 5-10 % | 2 | Supported | none | Medium |
| C-03 | Low error said to confirm sum-to-one | 1 | Unsupported | Minor | High |
| C-04 | LSM layer captured | 1 | Supported | none | High |
| D-01 | Jelly roll reconstructed | 1 | Supported | none | High |
| D-02 | LCO and graphite errors well below 5 % | 2 | Contradicted | Major | Medium |
| D-03 | Errors minor and restricted to foils and interfaces | 2 | Contradicted | Major | Medium |
| D-04 | Scale-factor maps track Rietveld | 2 | Partially Supported | Major | High |
| D-05 | Scale-factor errors mirror weight-fraction trends | 2 | Contradicted | Major | High |
| E-01 | Stability against decoherence | 2 | Partially Supported | Major | High |
| E-02 | QPU times | 1 | Supported | none | Medium |
| E-03 | Practical throughput | 2 | Partially Supported | Minor | High |
| E-04 | Stored statistics allow transfer | 2 | Unsupported | Minor | High |
| E-05 | Shot budget | 1 | Partially Supported | Minor | Medium |
| F-01 | Deployment on both datasets | 2 | Supported | none | Medium |
| F-02 | Practical utility | 2 | Partially Supported | Major | Medium |
| F-03 | Strong agreement with Rietveld | 2 | Partially Supported | Major | High |
| F-04 | Evidence towards QPU utility | 3 | Partially Supported | Major | Medium |
| F-05 | Noise strategy attributed to refs 10, 11 | 1 | Unsupported | Minor | Medium |
| F-06 | Hybrid QNN feature extractors, ref 9 | 1 | Unsupported | Minor | Medium |
| F-07 | Code availability | 1 | Supported | none | Medium |
| F-08 | First large-scale application | 2 | Supported | none | Low |
| F-09 | Circuit encodes structure, MLP recovers quantities | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Abbas, Sutter, Zoufal, Lucchi et al., The power of quantum neural networks, Nature Computa | abstract | confirmed |
| C-002 | Gentile et al., Learning models of quantum systems from experiments, Nature Physics 17, 83 | abstract | confirmed |
| C-003 | Maciejewski, Zimboras, Oszmaniec, Mitigation of readout noise in near-term quantum devices | abstract | confirmed |
| C-004 | FindenLtd, hqnn-xrdct: code repository of the reviewed paper (main branch, read 2026-12) | full_text | confirmed |
| C-005 | Dong et al., A deep convolutional neural network for real-time full profile analysis of bi | full_text | confirmed |
| C-006 | Adams, Zhu, Steuerman, Kusne, Takeuchi, Quantum Kernel Machine Learning for Autonomous Mat | full_text | confirmed |
| C-007 | Toby, R factors in Rietveld analysis: How good is good enough?, Powder Diffraction 21, 67- | abstract | confirmed |
| C-008 | Hill and Howard, Quantitative phase analysis from neutron powder diffraction data using th | abstract | confirmed |
| C-009 | Bowles, Ahmed, Schuld, Better than classical? The subtle art of benchmarking quantum machi | abstract | confirmed |
| C-010 | Mottonen, Vartiainen, Bergholm, Salomaa, Transformation of quantum states using uniformly  | abstract | confirmed |
| C-011 | Cross, Bishop, Sheldon, Nation, Gambetta, Validating quantum computers using randomized mo | abstract | confirmed |
| C-012 | Cerezo et al., Does provable absence of barren plateaus imply classical simulability?, arX | abstract | corrected |

## Appendix C: Limits of this review

- Zenodo records were not reachable, so the data were not inspected.
- Map and scatter values were read from rendered figure images, not from data; the pixel mask is the review's own.
- The released code was read through a fetch tool returning short quotations, on the main branch; it may differ from the version used for the paper. Plotting code was not found; tests/ and DATASETS.md were not read.
- Sources other than [15], the code and the XRD kernel study (relevant passages) were read at abstract level.
- The released HDF5 data files and their split assignments were not inspected.
- The priority search was a single web search.
- The simulation timing used random gate angles and random inputs; it shows cost, not accuracy.
