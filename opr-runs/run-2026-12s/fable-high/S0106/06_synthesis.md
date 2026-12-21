# Review of "A Hybrid Quantum Neural Network to Analyse Big Experimental Powder X-ray Diffraction Data"

| | |
|---|---|
| Paper | arXiv:2609.22376, version v1 (17 Sep 2026); H. Dong et al. |
| Notices on the paper | none found on the arXiv listing (checked 2026-12-20) |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Fable 5.2 (claude-fable-5-2); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper builds a hybrid pipeline for powder diffraction: a 64-bin pattern is amplitude-encoded on six qubits, a 36-parameter circuit is run on IBM processors, 18 measured expectation values are passed to classical networks, and these return phase weight fractions and scale factors. It reports test results on synthetic patterns and maps for two experimental XRD-CT slices (7,879 and 18,343 patterns), which it says are in strong agreement with Rietveld refinement. What holds: the pipeline was run end to end on hardware at this scale, with internally consistent timings, and its weight-fraction maps reproduce the Rietveld maps in shape and, for the majority phases, to a typical 3–6% of the value. What does not hold as written: the agreement is overstated for the scale factors, where the paper's own Fig. 9 shows values low by about 15%, 27% and 47% for three phases of four while the text calls the agreement good; the test-set statistics printed in Fig. 6 are not consistent with the plots they sit on; and the statements about what the quantum circuit and the noise-aware training contribute have no control experiment behind them. The single most important reason is the last: the 18 quantum features are fixed quadratic functions of the input that a classical computer can evaluate exactly, and the paper never compares the hardware result with that calculation or with any classical 18-feature input, so nothing shown is attributable to the quantum step.

**In plain language.** The authors ran part of a diffraction-analysis program on a real quantum computer for tens of thousands of measurements, which is a genuine engineering demonstration. The pictures it produces look like those from the standard method, and for the main ingredients of each sample the numbers are close. For one of the two quantities the paper says it extracts, the numbers are noticeably off for most ingredients, although the text says they agree. And the paper does not test whether the quantum computer added anything over an ordinary computer doing the same sums; the authors say themselves that they do not claim it is faster or more accurate.

## 2. What the paper establishes

- **A working end-to-end pipeline (F-01, A-01, A-02).** The design is described consistently in text and figures, and it produces per-pattern weight fractions and scale factors without a refinement loop.
- **Execution on hardware at scale (C-01, D-01 in its corrected form, F-05).** 7,879 SOFC and 18,343 battery patterns, plus 20,000 calibration patterns per system, were processed on IBM processors. The two independent acquisitions give the same processor time per pattern (0.100 s and 0.102 s), a cross-check the paper does not point out. No earlier hardware study at this scale was found in a limited search (F-05, low confidence).
- **A clean separation of training and experimental data (A-06).** Labels come only from synthetic patterns; normalisation statistics come from the training subset; a test subset is held out; the single-phase libraries are split before mixing so that test mixtures share no simulated pattern with training (Methods Topic 5). Labels follow the standard weight-fraction relation (B-01).
- **Weight-fraction maps that reproduce Rietveld maps in shape (D-02, D-04, D-05, E-01, E-08).** Every structural feature of both samples appears in the HQNN maps where Rietveld places it, with no spurious phase signal, and phase totals agree within 2% for all phases except Al.
- **Close agreement for the majority phases (D-03).** Read from Fig. 7, the SOFC matrix phases differ from Rietveld by a median of 4–6% of the value, with 74–86% of pixels within 10%, which fits the paper's "typically below 5–10%".
- **Recovery of composition from hardware features on synthetic data (B-03, in part).** On 2,000 held-out synthetic SOFC patterns the weight fractions follow the targets with errors of roughly 6–10 wt.%.
- **Honest accounting of cost and scope (F-09, C-02, Methods Topic 8).** The paper states that it does not claim an advantage in speed or accuracy, discloses the roughly six hours of circuit compilation, and says what Table 2 excludes. Its cautions about quantum advantage are supported by the works it cites (F-10), and its figure for data volumes by its reference (F-07). The reported Rwp values are consistent with the fits shown (B-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Agreement with Rietveld is overstated, most of all for the scale factors (F-04, E-05, E-06, E-07, B-05)

The abstract says the network reconstructs quantitative maps "in strong agreement with classical Rietveld refinement" and names scale factors as one of the two quantities extracted. The paper gives no statistic for this agreement on experimental data, only relative-error maps on a 0–1 colour scale and verbal descriptions: two bounds for the weight fractions ("typically below 5–10%", "well below 5%") and none for the scale factors. Read from the figures (the plotted quantity is |HQNN − Rietveld|/Rietveld; method and tables in `00_extraction.md`):

- Scale factors (Fig. 9): the HQNN maps have the right shape, but summed over each phase they are 0.85 (LCO), 0.73 (graphite), 0.53 (Al) and 0.94 (Cu) of the Rietveld values, with median pixel errors of 0.15, 0.20, 0.67 and 0.07. The Al difference is visible without any measurement: the Rietveld panel is orange and continuous, the HQNN panel dark, and the Al error panel is orange (0.6–0.8) along the entire foil. The text nevertheless describes "good agreement in the bulk active materials and slight edge deviations along the thin metallic current collector boundaries" (E-06, contradicted by the figure it cites) and says the decoder "accurately maps" the features to scale factors (E-07).
- The synthetic test of the scale factors (Fig. 6) points the same way. Its four panels show very different scatter, widest for graphite and Al, yet all four carry the identical title "R2=0.943, RMSE=0.1%", which the text reports as a "uniform" result (B-05). Residuals of order 0.05–0.2 on a 0–1 axis cannot give an RMSE of 0.1%, and four unlike scatters cannot share one R².
- Weight fractions (Figs. 7, 8) are much better, which is why the headline claim survives in narrower form: median errors of 3–6% for YSZ, NiO, LCO and graphite, but 10% for LSM, 16.5% for Cu and 28% for Al, and about a quarter of bulk LCO and graphite pixels above 10% (E-02, E-03, Minor).

What stands: weight-fraction maps of the majority phases agree with Rietveld to a few percent; scale-factor maps agree in shape only, except for Cu. A possible mismatch in how the two sets of scale factors were normalised to 0–1 could explain one-sided offsets, but the normalisation is not described and the paper plots and compares them as like for like. The reference itself is thinly documented (Rwp = 28.1% for the battery mean pattern; one Al and one Cu reflection in the window; no per-pixel refinement details), so agreement with it is not the same as accuracy (Methods Topic 4).

What would resolve it: per-phase scatter plots and error histograms of HQNN against Rietveld over all masked pixels, for both outputs; corrected per-phase R² and RMSE with units; the scale-factor normalisation; and text that matches Fig. 9.

#### I-2: Nothing isolates what the quantum step or the noise-aware training contributes (F-02, F-03, F-06)

Three headline statements attribute the result to particular ingredients: that noise-aware pre-training with fine-tuning "ensur[es] stability against hardware decoherence" (F-02), that deployment demonstrates "practical utility" (F-03), and that the circuit "effectively encodes non-linear structural relationships" (F-06). Each is supported only by the output of the complete pipeline. No comparison removes an ingredient.

- For the training strategy there is no result without noise injection, none before head recalibration, none on noiseless features, and one hardware run per dataset. The two references cited for the strategy do not report it (A-04). Retraining the heads on 16,000 hardware examples may absorb the hardware distortion by itself.
- For the circuit there is no untrained-circuit result and no classical baseline. With amplitude encoding and a fixed circuit, each feature is a fixed quadratic form of the normalised 64-bin pattern (xᵀA_j x), which a classical computer evaluates exactly in a few thousand multiplications; the processor returns the same 18 numbers with shot and gate noise, at about 0.1 s of processor time and 0.56 s of compilation per pattern. A three- or four-phase mixture pattern is a low-dimensional object, and any 18 well-spread projections of it may serve the classical heads equally well. The heads hold tens of thousands of weights against the circuit's 36 parameters.
- For scale factors, the features cannot carry absolute intensity at all, because patterns are normalised before encoding; that information enters through one classical number, the pattern maximum.
- The circuit drawn in Fig. 1 omits state preparation, which for 64 amplitudes on six qubits needs tens to over a hundred two-qubit gates against the 12 drawn; whether the simulated noise included it is not stated (Methods Topic 2).

What stands: feasibility. The pipeline runs on current hardware for tens of thousands of experimental patterns, and 18 hardware-measured features are a sufficient input for classical networks to recover weight fractions. The paper's own framing as a "proof-of-concept" and "baseline", and its disclaimer of any speed or accuracy advantage (F-09), are consistent with that narrower reading; the three sentences above go beyond it.

What would resolve it, without further processor time for most of it: the same heads trained and tested on (a) exactly computed features, (b) features from an untrained circuit, (c) 18 principal components, (d) the 64 bins, and (e) for scale factors, the pattern maximum alone; plus hardware features before recalibration, pre-training without noise injection, and one repeat acquisition.

## 4. Minor and cosmetic points

- **A-03.** The Fig. 2 graphic prints 2,048 effective shots where the caption and text give 2016; Sec. 2.3 gives 2000 for pre-training. How the three Pauli settings share the shots is not stated, so each feature rests on either 2016 or 672 records.
- **A-04, A-05.** References [10], [11] and [9] do not contain what the sentences citing them say. [9] is cited to the wrong journal and a DOI that does not resolve (it is Nature Computational Science 1, 403–409, doi:10.1038/s43588-021-00084-1); the title of [11] is altered; the article number of [26] is wrong, as are the volume, article number and author names of [27]; the second author given for [29] belongs to [30].
- **A-07, C-04.** A "cross-backend calibration subset" is mentioned once. For the SOFC, calibration ran on ibm_boston and inference on ibm_kingston; which features trained the heads behind Fig. 7 is not stated, and no transfer result supports the statement that stored statistics allow quick adaptation.
- **B-03.** R² = 0.963 with RMSE = 9.9 wt.% (LSM) would need a target variance of 2649 wt.%², above the maximum of 2500 for a 0–100 variable; one of the two numbers, or the definition of R², is not as stated. The first panel of Fig. 5 is labelled "LCO" instead of LSM.
- **B-04, E-04.** "Subtle" signatures and "multi-phase structural interference" are asserted without a test; errors on the synthetic test are 6–10 wt.%.
- **B-06.** "Exceptional linear fidelity" holds for Cu and LCO in Fig. 6, not for graphite and Al.
- **C-03.** The millisecond inference time is the classical head alone; end to end the pipeline takes about 0.66 s per pattern before queueing, against about 0.5 ms for the classical network the work is modelled on.
- **D-01.** "ca. 10,000 patterns" for the SOFC against 7,879 in Table 2.
- **D-06, E-03.** The attribution of larger errors to low signal and partial-volume effects is untested; a relative error divided by a small Rietveld value would behave the same way. For Al the errors are not minor.
- **E-02.** Bulk LCO and graphite medians are well below 5%, but 35–42% of bulk pixels exceed 5%.
- **F-08.** The statement that the data flow will require computing beyond von Neumann architectures is given no support; the paper's own references report classical analysis of such volumes in seconds to reasonable timescales.
- **C-02.** Pre-training took 9 h 09 min for the SOFC and 1 h 54 min for the battery for the same number of patterns; Sec. 2.3 mentions only "approximately 2 hours".
- Cosmetic: an unmatched parenthesis in the abstract; Sec. 2.5 says PMN standardises features "under randomly sampled noise levels" while Sec. 2.3 gives fixed error probabilities.

## 5. Concerns raised at intake

None: this is a standard review.

## 6. References

Thirty of the 31 references were checked against Crossref or arXiv records; 25 match as cited, five have errors of record ([9] venue, pages and DOI; [11] title; [26] article number; [27] volume, article number and author names; [29] second author), and no retraction or correction notice was found. Five were read for content:

- [10] (Gentile et al.) and [11] (Maciejewski et al.), both read in full: **do not support** the sentence they are cited for (A-04). They concern Hamiltonian learning on a spin system and read-out error mitigation by detector tomography.
- [9] (Abbas et al.), read in full as its arXiv version: **does not support** the specific statement about circuits as feature extractors coupled to MLPs (A-05); it concerns effective dimension and trainability.
- [15] (Dong et al., PQ-Net), read in full: **supports** its use, and supplies the classical comparison figures used in this review (about 20,000 patterns in about 10 s; agreement with Rietveld quantified).
- [1] (Vamvakeros et al.), read in full: **supports** the data-volume statement (F-07).

The abstracts of [25], [26], [29], [30] and [31] were read and fit the paper's use of them (F-10). [16], the book cited for Eqs. (1)–(2), could not be opened; Eq. (2) was checked against Hill and Howard (1987) instead. One relevant earlier study is not cited: Adams et al., arXiv:2601.11775, which ran a quantum kernel on experimental XRD patterns on a trapped-ion processor at small scale.

## 7. Methods

1. **XRD-CT data and binning.** Acquisition fully described and consistent with the reflection positions in Fig. 4. Mask definition and robustness to bin count and window not given; the battery window holds one Al and one Cu reflection, with Al one to two bins from LCO.
2. **The quantum stage.** Gap: state-preparation circuit, transpiled gate counts, measurement schedule, device error rates and noiseless comparison all absent. The features are classically computable quadratic forms; trace phases are estimated to sit near the feature noise floor.
3. **Training strategy and controls.** Orderly data handling; no ablation or classical baseline. This is the gap behind I-2.
4. **The Rietveld reference.** Gap: no refinement details, per-pixel indices or uncertainties; loose battery fit. This limits what agreement with the reference means.
5. **Synthetic data and test protocol.** Sound split and labels; test results missing for the battery weight fractions.
6. **Reporting of agreement.** Gap, with errors: undefined metrics, two inconsistent sets of test statistics, no statistics for the experimental comparison, colour scales that cannot show 5–10% errors. This is the gap behind I-1.
7. **Replication.** One model and one run per dataset; matters mainly for the stability claim.
8. **Timing accounting.** Sound: exclusions stated, compilation time disclosed.
9. **Availability.** Code and data locations are given; the deposits could not be opened in this run.

## 8. What would settle the open questions

Most decisive first. Items 1 and 2 are the smallest set that would resolve the two Major issues; neither needs new processor time.

1. From the existing arrays: per-phase scatter plots and error histograms of HQNN against Rietveld for every output (settles I-1), with corrected, defined, per-phase R² and RMSE for Figs. 5 and 6 and the scale-factor normalisation.
2. The same classical heads trained and tested on exactly computed features, features from an untrained circuit, 18 principal components, the 64 bins, and (for scale factors) the pattern maximum alone (settles the circuit's contribution in I-2).
3. Hardware features tested before head recalibration, and a model pre-trained without noise injection (settles the training-strategy part of I-2).
4. One repeat acquisition of the test patterns on another day or processor, and the missing SOFC cross-processor details.
5. Transpiled circuit statistics including state preparation, the measurement schedule, and device error rates on the run dates.
6. The per-pixel Rietveld model, agreement indices and uncertainties.
7. Corrected references [9], [10], [11], [26], [27], [29], and one consistent shot count and pattern count.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: a hybrid framework extracts weight fractions and scale factors without iterative refinement | established |
| F-02: noise-aware pre-training plus fine-tuning ensures stability against decoherence | established in part: the pipeline works with both present; that they ensure stability is not shown |
| F-03: practical utility demonstrated by deployment on an IBM quantum computer | established in part: feasibility at scale, not utility |
| F-04: quantitative maps in strong agreement with Rietveld refinement | established in part: weight fractions of the majority phases; not scale factors for three phases of four |
| F-06: the circuit effectively encodes non-linear structural relationships | established in part: the features suffice for the classical heads; the circuit's contribution is not isolated |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 36 trainable circuit parameters | 1 | Supported | none | High |
| A-02 | 18 Pauli-expectation features | 1 | Supported | none | High |
| A-03 | 2016 effective shots per pattern | 1 | Partially Supported | Minor | High |
| A-04 | Refs [10, 11] show pre-train plus fine-tune stabilises QNN inference | 2 | Unsupported | Minor | High |
| A-05 | Ref [9] shows circuits as feature extractors with MLPs | 1 | Unsupported | Minor | High |
| A-06 | Experimental patterns used only for inference | 1 | Supported | none | High |
| A-07 | Stored statistics allow quick transfer between processors | 2 | Unsupported | Minor | Medium |
| B-01 | Weight-fraction labels from scale, cell volume and mass | 1 | Supported | none | Medium |
| B-02 | Rwp = 13.6% and 28.1% for the mean-pattern fits | 1 | Supported | none | Medium |
| B-03 | R² and RMSE for SOFC weight fractions on the test set | 2 | Partially Supported | Minor | High |
| B-04 | Features preserve subtle signatures despite hardware noise | 2 | Partially Supported | Minor | Medium |
| B-05 | Uniform R² = 0.943 and RMSE = 0.1% for four scale factors | 2 | Contradicted | Major | High |
| B-06 | Exceptional linear fidelity of scale-factor predictions | 2 | Partially Supported | Minor | High |
| C-01 | 38,343 patterns executed in 64 minutes | 2 | Supported | none | Medium |
| C-02 | Pre-training times of 9 h 09 min and 1 h 54 min | 1 | Supported | none | Medium |
| C-03 | Millisecond inference shows practical throughput | 2 | Partially Supported | Minor | High |
| C-04 | Experimental patterns processed with the same circuit, protocol and heads | 1 | Partially Supported | Minor | Medium |
| D-01 | About 10,000 and about 20,000 patterns | 1 | Partially Supported | Minor | High |
| D-02 | SOFC maps resolve support, electrolyte and cathode layer | 2 | Supported | none | High |
| D-03 | Relative errors typically below 5–10% in the SOFC bulk | 2 | Supported | none | Medium |
| D-04 | Thin LSM cathode layer captured | 2 | Supported | none | Medium |
| D-05 | No blurring or bleed-through | 1 | Supported | none | High |
| D-06 | Discrepancies at interfaces, attributed to low signal and partial volume | 1 | Partially Supported | Minor | Medium |
| E-01 | Jelly-roll reconstructed with layers resolved | 2 | Supported | none | High |
| E-02 | Relative errors well below 5% in bulk LCO and graphite | 2 | Partially Supported | Minor | Medium |
| E-03 | Error increases at current collectors are minor and localised | 2 | Partially Supported | Minor | Medium |
| E-04 | Robust performance across all four phases | 2 | Partially Supported | Minor | Medium |
| E-05 | Scale-factor maps closely track Rietveld | 2 | Partially Supported | Major | Medium |
| E-06 | Scale-factor errors: good bulk agreement, slight edge deviations | 2 | Contradicted | Major | High |
| E-07 | Decoder accurately maps features and maximum to scale factors | 2 | Partially Supported | Major | Medium |
| E-08 | Current collectors isolated as thin bands | 1 | Supported | none | Medium |
| F-01 | Hybrid framework extracts parameters without iterative refinement | 2 | Supported | none | High |
| F-02 | Noise-aware pre-training plus fine-tuning ensures stability | 2 | Partially Supported | Major | Medium |
| F-03 | Practical utility demonstrated by deployment on IBM hardware | 2 | Partially Supported | Major | Medium |
| F-04 | Maps in strong agreement with Rietveld refinement | 2 | Partially Supported | Major | Medium |
| F-05 | First application of quantum hardware to large-scale experimental data | 2 | Supported | none | Low |
| F-06 | Circuit effectively encodes non-linear structural relationships | 2 | Partially Supported | Major | Medium |
| F-07 | 100,000s to 1,000,000s of patterns per beamtime | 1 | Supported | none | High |
| F-08 | Data flow will require paradigms beyond von Neumann | 2 | Unsupported | Minor | Medium |
| F-09 | No claim of superiority in speed or accuracy | 1 | Supported | none | High |
| F-10 | Cited cautions about quantum advantage | 1 | Supported | none | Medium |

Counts: 18 Supported, 17 Partially Supported, 4 Unsupported, 2 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Abbas et al., The power of quantum neural networks, Nat. Comput. Sci. 1, 403 (2021); read as arXiv:2011.00027 (paper's ref. [9]) | full_text | confirmed |
| C-002 | Gentile et al., Learning models of quantum systems from experiments, Nat. Phys. 17, 837 (2021); read as arXiv:2002.06169 (ref. [10]) | full_text | confirmed |
| C-003 | Maciejewski, Zimborás, Oszmaniec, Mitigation of readout noise in near-term quantum devices by classical post-processing based on detector tomography, Quantum 4, 257 (2020); read as arXiv:1907.08518 (ref. [11]) | full_text | confirmed |
| C-004 | Dong et al., A deep convolutional neural network for real-time full profile analysis of big powder diffraction data, npj Comput. Mater. 7, 74 (2021) (ref. [15]) | full_text | confirmed |
| C-005 | Vamvakeros et al., 5D operando tomographic diffraction imaging of a catalyst bed, Nat. Commun. 9, 4751 (2018) (ref. [1]) | full_text | confirmed |
| C-006 | Adams et al., Quantum Kernel Machine Learning for Autonomous Materials Science, arXiv:2601.11775 (2026) | full_text | confirmed |
| C-007 | Hill and Howard, Quantitative phase analysis from neutron powder diffraction data using the Rietveld method, J. Appl. Cryst. 20, 467 (1987) | abstract | confirmed |
| C-008 | McCusker et al., Rietveld refinement guidelines, J. Appl. Cryst. 32, 36 (1999) | abstract | confirmed |
| C-009 | Bowles, Ahmed, Schuld, Better than classical? The subtle art of benchmarking quantum machine learning models, arXiv:2403.07059 (2024) | abstract | confirmed |
| C-010 | Shende, Bullock, Markov, Synthesis of Quantum Logic Circuits, arXiv:quant-ph/0406176 (2004) | full_text | confirmed |
| C-011 | Shin, Teo, Jeong, Dequantizing quantum machine learning models using tensor networks, Phys. Rev. Research 6, 023218 (2024); abstract read at arXiv:2307.06937 (ref. [29]) | abstract | confirmed |
| C-012 | Larocca et al., Barren plateaus in variational quantum computing, Nat. Rev. Phys. 7, 174 (2025); abstract read at arXiv:2405.00781 (ref. [25]) | abstract | confirmed |
| C-013 | Thanasilp et al., Exponential concentration in quantum kernel methods, Nat. Commun. 15, 5200 (2024); abstract read at arXiv:2208.11060 (ref. [26]) | abstract | confirmed |
| C-014 | Sweke, Shin, Gil-Fuster, Kernel-based dequantization of variational QML without Random Fourier Features, arXiv:2503.23931 (2025) (ref. [30]) | abstract | confirmed |
| C-015 | Zhao et al., Exponential quantum advantage in processing massive classical data, arXiv:2604.07639 (2026) (ref. [31]) | abstract | confirmed |

## Appendix C: Limits of this review

- **Figure values are digitised, not exact.** The per-phase error statistics for Figs. 7–9 and the residual estimates for Figs. 5–6 were read from the published images. About 17–20% of masked pixels lie under the insets and annotations and were excluded; shares and medians carry a reading uncertainty of a few hundredths, and the scatter-plot estimates about ±30%. The verdicts that rest on them (D-03, E-02, E-03, E-05, F-04) are given Medium confidence for that reason; B-05 and E-06 also rest on what is visible by eye. In verification the three map figures were read again with an independently written script on the exact pixel grid; every median and every ratio was reproduced to within 0.005 and every share to within 0.04 (`07_verification.md`).
- **Code and data deposits not opened.** The GitHub repository and the two Zenodo records could not be reached under this run's network and repository policy. Their existence was confirmed only as far as the Zenodo DOIs resolving. Anything they contain that would answer a question raised here (definitions of metrics, measurement schedule, per-pixel arrays, baselines) was not seen.
- **Reference [16]** (a book) could not be opened; **[27]** and **[28]** were checked as records only. Sources read as arXiv versions ([9], [10], [11], and the abstracts of [25], [26], [29]) may differ in detail from the journal versions.
- **The novelty check (F-05)** is a limited web search; it cannot establish that no earlier large-scale study exists.
- **No expert check of the crystallography.** Remarks on single-reflection scale factors and texture in metal foils (Methods Topic 4) are general considerations, not an analysis of these data.
- **No supplementary material** exists for this preprint, and none was needed for any verdict.
