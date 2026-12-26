# Review of "A Hybrid Quantum Neural Network to Analyse Big Experimental Powder X-ray Diffraction Data"

| | |
|---|---|
| Paper | arXiv:2609.22376, version v1 (17 Sep 2026) |
| Notices on the paper | none found (arXiv abstract page checked: one version, no comments, journal reference or notices, no ancillary files) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial. Sixteen outside sources are recorded in `citations.json`; fifteen were opened in this run and are confirmed or corrected (full text for eleven, the abstract for four), and one, the book [16] (C-015, the paper's source for Eqs. (1) and (2)), was not opened beyond its record and stays unverified; no verdict rests on it. Six sources were read in full as arXiv preprints while the paper cites the journal version (C-001 to C-005 and C-010); the journal full texts were not read, apart from the abstract pages of C-001, C-003 and C-012, and this is noted in each entry. The paper's own code and data links (GitHub, Zenodo) could not be opened from this environment.

## 1. Summary

The paper trains a 6-qubit circuit with 36 parameters, plus classical readout networks, on simulated powder diffraction patterns, runs the circuit on IBM quantum processors for the experimental XRD-CT patterns of one solid oxide fuel cell (SOFC) slice and one lithium-ion battery slice, and compares the resulting phase maps with Rietveld refinement. What holds: the hardware run happened as described, the circuit processed 7,879 and 18,343 experimental patterns, and for the dominant phases (SOFC YSZ and NiO, battery LCO) the weight-fraction maps agree with the Rietveld maps to a median of about 4–6 % (read from the figures). What does not hold as written: the agreement is called "strong" and "quantitative" for all phases, but the figures show median differences of 16–67 % for the battery's Al and Cu and for several scale factors, the text understates them, and the paper reports no agreement statistic. The attribution of the results to the quantum circuit ("effectively encodes", "robust feature extractors", "ensuring stability against hardware decoherence") is not tested: there is no classical baseline, no noiseless simulation and no repeat. The single most important reason is that the paper does not separate what the quantum circuit contributes from what the roughly 4 × 10⁴ classical weights do, and does not quantify its agreement with an undocumented Rietveld reference.

**In plain language.** The authors ran a small quantum circuit on real quantum computers to help turn X-ray diffraction patterns into maps of which materials are where inside a fuel cell and a battery. The maps look like the standard ones for the main materials and are noticeably worse for some others, such as the aluminium foil in the battery. The paper does not show that the quantum part does anything a normal computer step could not do, and it says itself that it is a first demonstration, not an improvement in speed or accuracy.

## 2. What the paper establishes

- The 6-qubit, 36-parameter circuit with 18 Pauli features and dual classical heads is fully specified at the level of layout (B-01, B-02, B-04), and the hybrid split is stated plainly: the circuit runs on the QPU, the heads (about 3.7–4.7 × 10⁴ weights) run classically (B-08).
- The circuit was run on two IBM devices on 20,000 simulated and 18,343 experimental battery patterns in 64 min of QPU time, and on the SOFC data in 47 min (E-01); the rates agree, about 10 patterns per second, and the exclusions from the timing (queueing, compilation) are stated in the table caption.
- Experimental patterns were not used to fit the heads, and normalisation statistics come from the training split only (A-01); the simulator windows are tuned to the same two samples and the paper says so (A-02).
- For the SOFC, the HQNN maps reproduce the Rietveld maps' regions (anode, electrolyte, LSM ring; D-01, D-03), with median relative differences of about 6 % (YSZ) and 5 % (NiO), 75–87 % of pixels below 10 % (D-02; values read from Fig. 7). For the battery, the spiral layer structure is reproduced (D-10) and the LCO weight fraction agrees to a median of 3.6 % (D-05, D-06).
- The paper's scope statement, that it makes no claim of being faster or more accurate than PQ-Net or Rietveld, is borne out by its own data (F-09), and its pipeline is described with unusual candour about what "effective shots" are (B-05) and what the timing table excludes.
- The error maps are shown at pixel resolution, so the agreement can be quantified from the figures, as was done for this review.
- The 18 measured features carry enough information for the weight-fraction heads (which receive no classical input) to reach about 6–10 wt.% RMSE on held-out synthetic SOFC patterns and the median agreements above on experimental maps (Fig. 5, Figs. 7–8; C-04, C-05, F-06 hold in this narrower form).

Methods done well (as practice shown by the paper): separate simulated and experimental data; hold-out library split before mixing; fixed normalisation statistics; clear disclosure of the hybrid decomposition; an explicit limitations paragraph on quantum machine learning theory.

## 3. Main problems

No finding reaches Critical: the headline results stand in a narrower form. Five issues are Major.

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The quantum circuit's contribution is not isolated (C-04, C-05, D-11, F-06, F-07)

The paper attributes its results to the circuit: the 18-dimensional feature vector "reliably preserves subtle compositional diffraction signatures despite physical backend decoherence" (C-04), the circuit "successfully encodes essential structural spectral features" (C-05), the 18-dimensional space "captures multi-phase structural interference" (D-11), the circuits "can serve as robust feature extractors" (F-06) and "effectively encodes non-linear structural relationships" (F-07). The authors' best reply from the paper is that the weight-fraction tower receives only the 18 features and the circuit is frozen before the heads are fitted (Sec. 2.1, p. 2; Sec. 2.5, p. 6), so Fig. 5 and the weight-fraction maps show that the measured features carry composition information. That is accepted, and it is the narrower statement that holds for C-04, C-05 and F-06 (all Partially Supported). It does not show that the features are essential, that decoherence leaves them intact, or that they beat any other 18-number summary, and it does not touch the scale-factor tower, which also takes the pattern maximum. The evidence is the accuracy of the full pipeline (Figs. 5–9). There is no classical baseline, no equal-size classical compression of the 64 bins, no noiseless simulation of the same circuit, no ablation of the classical intensity input to the scale-factor tower (B-02), and no feature analysis. The heads have about 3.7–4.7 × 10⁴ weights against 36 circuit parameters, and they are refitted on the hardware's own features, so they can absorb hardware distortion. The one broad benchmarking study I opened finds that out-of-the-box classical models outperform small quantum classifiers and that removing entanglement often does as well (C-009). Each of these claims is therefore at best a statement about the information content of the features and the whole pipeline, not about what the quantum circuit contributes. What would resolve it: refit the heads on an 18-dimensional classical projection of the same patterns, an MLP on the 64 bins and a noiseless statevector run, on the same split and the same experimental maps.

#### I-2: Agreement with Rietveld is overstated and not quantified (D-05, D-07, D-08, D-09)

The abstract's "quantitative spatial phase maps in strong agreement with classical Rietveld refinement" rests on map figures and adjectives; no parity plot, mean absolute difference or correlation is reported. Reading Figs. 7–9 (method in `00_extraction.md`; the paper's own error row is reproduced to within 0.01) gives median relative differences of 4–6 % for SOFC YSZ and NiO and battery LCO and graphite weight fractions, but 12 % for SOFC LSM, 16 % and 29 % for battery Cu and Al weight fractions, and 67 % for the Al scale factor, where the HQNN values are about half of Rietveld (0.26 below a mean of 0.56). About a fifth of graphite weight-fraction pixels and 38 % of graphite scale-factor pixels differ by more than 30 %. The text says errors are "well below 5%" in LCO and graphite (D-06), that scale factors "closely track" (D-07), and that deviations are "slight" at the foils with "good agreement in the bulk" (D-08; contradicted for Al and graphite by Fig. 9, bottom row). The colour scale of the error maps (0–1) cannot show 5 %. A defence is that the foils are a few pixels wide and partial-volume effects are expected; the paper says so for "minor" increases, but the Al deviations are not minor. What would resolve it: per-phase parity plots and statistics with the reference's uncertainty, and the same for a classical baseline.

#### I-3: The Rietveld reference is not documented (A-07)

All agreement statements are measured against per-pixel Rietveld maps whose refinement protocol, parameters, mask, scale-factor-to-weight-fraction conversion and uncertainty are not described; only mean-pattern fits are shown, with R_wp of 28.1 % for the battery. The simulator's parameter windows are set from the same mean-pattern refinements (A-02), so the comparison is not independent of shared structural assumptions. The round robin on quantitative phase analysis found a great deal of variation between the participating laboratories' results (several methods, Rietveld among them) and little documentation of how their errors were derived (C-008, abstract only), which is why a reference method needs its protocol and uncertainty stated. Resolution: the refinement protocol, a parameter table and per-pixel estimated standard deviations, and the code.

#### I-4: "Stability against hardware decoherence" is not tested (F-01, F-02)

The abstract says noise-aware pre-training and fine-tuning ensure stability against hardware decoherence, and the conclusions say the approach avoids "real-time backend error mapping" while maintaining stability. The paper has one hardware run per system, no repeats on other days or devices, no noise-strength sweep, no run without noise-aware pre-training, and no result from the "cross-backend calibration subset" it mentions. The heads are refitted on hardware features, which alone could produce the observed behaviour. The noise model is generic and no per-run error-mapping step is run (Sec. 2.3), which is the part of F-02 that holds (Partially Supported); but the hardware qubit selection used calibrated error rates (Sec. 2.4), the cost saved is not measured, and the loader's noise is not described (B-03). The two works cited as showing the idea ([10], [11]) are on other subjects (F-11; C-001, C-002). Resolution: repeat runs across days and devices, a noise sweep, and the with and without noise-aware pre-training comparison.

#### I-5: Throughput and utility are asserted, not shown (E-03, F-03)

The "practical throughput" rests on milliseconds for head inference (Table 2), which excludes the QPU stage (about 0.1 s per pattern, 64 min for 38,343 patterns), about 6 h of compilation for the battery jobs, queueing and pre-training. The abstract's "practical utility" has no comparison and no uncertainty, and the paper itself says it is not superior in speed or accuracy (F-09). What stands is a feasibility demonstration, which the conclusions also call "a foundational proof-of-concept". Resolution: an end-to-end time line against the classical network and Rietveld on comparable hardware, and agreement statistics with baselines.

## 4. Minor and cosmetic points

- A-04: the abstract's "ca. 10,000" SOFC patterns is 7,879 in the mask; "ca. 20,000" battery is 18,343.
- A-06: not stated that the 16,000/2,000/2,000 hardware split respects the 80:20 library split; synthetic test scores could be optimistic.
- B-03: no description of how the 64-amplitude state is loaded, its gate count (about 61 CX for a general 6-qubit state at leading order, C-010, against 12 in the ring) or its noise.
- B-05: Fig. 2 says 2,048 effective shots, Sec. 2.3 says 2000, Sec. 2.4 says 2016; shots per measurement basis not stated.
- B-06: the claimed ease of transfer to another device has no result.
- C-01: R² = 0.963 with RMSE = 9.9 wt.% for LSM implies a target standard deviation above 50 wt.%, impossible for a 0–100 wt.% variable; the first panel of Fig. 5 is titled LCO.
- C-02, C-03: identical R² = 0.943 and an RMSE of 0.1 % on four panels with visibly different and much larger scatter; "exceptional" is too strong for graphite and Al.
- D-04, D-06: the LSM ring is placed correctly (median difference 12 %); the "well below 5%" statement holds only as a median of about 4 % with half the pixels above 5 %.
- E-04, E-05, F-10: "reasonable" timeframes are undefined; pre-training time of "approximately 2 hours" against 9 h 09 min for the SOFC in Table 2; 38,343 patterns include 20,000 simulated ones.
- F-04: the introduction's "essential baseline demonstrating that contemporary quantum hardware is already capable of executing quantitative parameter extraction on real experimental imaging streams" needs the same narrowing as D-05 and F-03 ("quantitative" for the dominant phases; the runs are offline batches, not a stream). The paper itself defines the baseline as a first empirical result ("a foundational demonstrator", Sec. 1, p. 2; "a practical baseline for how variational quantum circuits handle real-world experimental data", Sec. 4, p. 12), so it is Minor (lowered from Major in Phase 7).
- F-05: the priority claim cannot be checked; F-08: "paving the way" is untestable as written.
- F-11, F-12: [10] and [11] do not report the cited result; [9] does not report feature-extractor pipelines and its DOI and venue are wrong; F-13: [12] concerns compression of quantum states. [14] is a quantum-volume paper attached to a statement of the paper's contribution.
- Citation form (the first-author, year and title check of `verify_citations.py` does not see all of these; in Phase 7 the first two printed authors were also compared with the records of all 30 references): [11] title differs from its record; [26] and [27] have a DOI tail or a wrong volume in place of the page or article number (C-013, C-014); [27] gives the first author as Lorenzo Agliardi and the second as Antonio Mastroianni, where the record has Gabriele Agliardi and Giorgio Cortiana; [29] gives Elies Gil-Fuster as second author, where the record has Yong Siah Teo (Gil-Fuster is an author of [30]; C-016). None affects a claim (Cosmetic).

## 5. Concerns raised at intake

Not applicable: this was a standard review (the run was automated and no concerns were given).

## 6. References

Opened and compared with their use (`04_references/`): [10] and [11] do not support the sentence they are cited for (F-11); [9] does not support the feature-extractor statement and has a wrong DOI and venue (F-12); [12] supports compression of quantum data only (F-13); [14] and [7] are general papers that do not support the statements they are attached to (F-05, E-04); [15] (PQ-Net) supports its use as the classical comparison. [6] (C-012) was opened in Phase 7 and is a general overview of variational algorithms with no timing of hardware runs. Not read: the other background references, [16] (book, C-015, unverified), [17] and [23] (datasets), [24] and the theory references [25]–[31] in the closing paragraph, apart from the points about [26], [27] and [29] in section 4. All but [3] (a book without identifier) have a record with a matching first author, year and title, apart from [9] (DOI not found) and the cosmetic errors listed in section 4. The paper's code and data links could not be opened.

## 7. Methods

Sound: separation of simulated and experimental data, training-only normalisation, explicit effective-shot caveat, stated exclusions in the timing table, and a full account of the acquisition chain. Gaps: the per-pixel Rietveld reference, the loader circuit and its noise, shots per basis, the definition of the normalised scale factor, the experimental background, absence of classical and noiseless baselines and of repeats, and a metrics table that does not recompute (Topic 5 in `05_methods.md`).

## 8. What would settle the open questions

1. Classical baselines and a noiseless simulation of the same circuit on the same split and maps (smallest set resolving I-1 and part of I-4).
2. Per-phase parity plots and statistics for all maps, with the Rietveld protocol and uncertainties (resolves I-2 and I-3).
3. Repeated hardware runs on other days and a second device, a noise sweep and a without-noise-aware-pre-training run (resolves I-4).
4. End-to-end timing against the classical network and Rietveld on comparable hardware (resolves I-5).
5. The loader circuit and its gate count, shots per basis, corrected metrics tables (C-01, C-02), and a test on a sample with different lattice parameters.

The smallest set that would change the assessment of the headline claims is 1, 2 and 3.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-07: extract quantitative parameters from 1D patterns without iterative refinement | established |
| B-08: deploying the trained network onto an IBM quantum computer to analyse experimental XRD-CT data | established |
| D-05: quantitative spatial phase maps in strong agreement with Rietveld | established in part (dominant phases only) |
| F-01: noise-aware pre-training and fine-tuning ensure stability against decoherence | established in part (one run; stability not tested) |
| F-03: practical utility demonstrated by deployment | established in part (feasibility only) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The experimental XRD-CT patterns were subsequently used only for inference and were … | 1 | Supported | — | Medium |
| A-02 | Using the structural parameters derived from these initial refinements as baseline targets, … | 1 | Supported | — | High |
| A-03 | Weight-fraction labels were calculated from the effective scale factor rather than directly … | 1 | Supported | — | Medium |
| A-04 | a three-phase solid oxide fuel cell containing ca. 10,000 patterns and a … | 1 | Partially Supported | Minor | High |
| A-05 | Initially, the mean diffraction pattern was extracted from each XRD-CT dataset and … | 1 | Supported | — | High |
| A-06 | The pure-phase libraries were randomly divided 80:20 before mixture construction so that … | 1 | Partially Supported | Minor | Medium |
| A-07 | The top row presents baseline weight fraction distributions derived from conventional non-linear … | 2 | Cannot Evaluate | Major | Medium |
| B-01 | This configuration yields a total of 36 trainable quantum parameters (6 qubits … | 1 | Supported | — | High |
| B-02 | The intensity maximum is therefore used only by the scale-factor tower and … | 1 | Supported | — | High |
| B-03 | the resulting unit-norm vector was amplitude-encoded into the six-qubit circuit. | 2 | Cannot Evaluate | Minor | Medium |
| B-04 | quantum gate noise is synthetically introduced during classical pre-training via stochastic Pauli … | 1 | Supported | — | High |
| B-05 | Pooling the 18 replicas therefore provides 504 effective shots per part and … | 1 | Partially Supported | Minor | High |
| B-06 | The saved statistics allow the model to adapt quickly after transfer to … | 2 | Unsupported | Minor | Medium |
| B-07 | extract quantitative parameters, such as phase weight fractions and scale factors, directly … | 2 | Supported | — | Medium |
| B-08 | deploying the trained network onto an IBM quantum computer to analyse experimental … | 1 | Supported | — | High |
| C-01 | The model recorded coefficients of determination (R2 ) of 0.963 for LSM, … | 1 | Partially Supported | Minor | Medium |
| C-02 | Across all four distinct constituent phases (LCO, graphite, Al, and Cu), the … | 1 | Contradicted | Minor | High |
| C-03 | Scale factor predictions, which rely on concatenating the global pattern maximum with … | 1 | Partially Supported | Minor | Medium |
| C-04 | These results confirm that the 18-dimensional QNN feature vector reliably preserves subtle … | 2 | Partially Supported | Major | Medium |
| C-05 | This confirms that the parameterised quantum circuit successfully encodes essential structural spectral … | 2 | Partially Supported | Major | Medium |
| D-01 | The predicted weight fraction maps successfully resolved the distinct spatial domains of … | 1 | Supported | — | High |
| D-02 | Across the vast majority of the bulk active ceramic matrix, relative errors … | 2 | Supported | — | Medium |
| D-03 | In the NiO and YSZ channels, the model accurately reproduces the porous … | 1 | Supported | — | Medium |
| D-04 | Crucially, the fine, high-concentration LSM cathode layer deposited along the outer perimeter … | 2 | Partially Supported | Minor | Medium |
| D-05 | The network successfully reconstructs quantitative spatial phase maps in strong agreement with … | 2 | Partially Supported | Major | Medium |
| D-06 | For the primary active phases (LCO and graphite), relative errors remain well … | 2 | Partially Supported | Minor | Medium |
| D-07 | the normalised scale factor maps predicted by the HQNN closely track the … | 2 | Partially Supported | Major | Medium |
| D-08 | The relative error distributions for the scale factors (Figure 9, bottom row) … | 2 | Contradicted | Major | Medium |
| D-09 | The corresponding relative error maps (Figure 8, bottom row) demonstrate close quantitative … | 2 | Partially Supported | Major | Medium |
| D-10 | The spiral jelly-roll architecture is clearly reconstructed by the HQNN, accurately resolving … | 1 | Supported | — | High |
| D-11 | Nevertheless, the network maintains robust performance across all four phases simultaneously, confirming … | 2 | Unsupported | Major | Medium |
| E-01 | feature acquisition on physical IBM quantum hardware required only 47 minutes for … | 1 | Supported | — | Medium |
| E-02 | Downstream inference across complete tomographic image masks was executed virtually instantaneously (1.3 … | 1 | Supported | — | Medium |
| E-03 | underscoring the practical throughput of the hybrid approach for large-scale XRD-CT data … | 2 | Partially Supported | Major | High |
| E-04 | we demonstrate that physical quantum processors can handle complex chemical imaging datasets … | 2 | Partially Supported | Minor | Medium |
| E-05 | Executing 10 training epochs using this simulated noise environment requires approximately 2 … | 1 | Partially Supported | Minor | High |
| F-01 | The model combines noise-aware classical simulator pre-training with fast downstream fine-tuning on … | 2 | Partially Supported | Major | Medium |
| F-02 | combining classical simulator pre-training under stochastic Pauli noise injection with fast classical … | 2 | Partially Supported | Major | Medium |
| F-03 | We demonstrate the practical utility of this approach by deploying the trained … | 2 | Partially Supported | Major | Medium |
| F-04 | this study provides an essential baseline demonstrating that contemporary quantum hardware is … | 2 | Partially Supported | Minor | Medium |
| F-05 | To the best of our knowledge, it represents the first direct application … | 2 | Cannot Evaluate | Minor | Low |
| F-06 | Overall, these spatial reconstructions confirm that parametrised quantum circuits deployed on noisy … | 2 | Partially Supported | Major | Medium |
| F-07 | The parametrised quantum circuit effectively encodes non-linear structural relationships, allowing a lightweight … | 2 | Unsupported | Major | Medium |
| F-08 | paving the way for using quantum computing hardware to analyse real-world materials … | 1 | Unsupported | Minor | Medium |
| F-09 | this study does not aim to present hybrid quantum architectures as superior … | 1 | Supported | — | High |
| F-10 | By scaling this hybrid execution to process over 38,000 combined simulated calibration … | 2 | Partially Supported | Minor | Medium |
| F-11 | recent studies show that classical pre-training with simulated noise models combined with … | 2 | Unsupported | Minor | Medium |
| F-12 | Recent progress in QML has demonstrated that parametrised quantum circuits can serve … | 1 | Unsupported | Minor | Medium |
| F-13 | Exploring how such hybrid QNN architectures can manage high-throughput data streams and … | 1 | Partially Supported | Cosmetic | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Gentile et al., Learning models of quantum systems from experiments, Nat. Phys. 17, 837 (2021); arXiv:2002.06169 [paper ref. 10] | full text (arXiv version) | confirmed |
| C-002 | Maciejewski et al., Mitigation of readout noise … by classical post-processing based on detector tomography, Quantum 4, 257 (2020); arXiv:1907.08518 [ref. 11] | full text (arXiv version) | confirmed |
| C-003 | Abbas et al., The power of quantum neural networks, Nat. Comput. Sci. 1, 403 (2021); arXiv:2011.00027 [ref. 9] | full text (arXiv version) | confirmed |
| C-004 | Romero et al., Quantum autoencoders for efficient compression of quantum data, Quantum Sci. Technol. 2, 045001 (2017); arXiv:1612.02806 [ref. 12] | full text (arXiv version) | confirmed |
| C-005 | Cross et al., Validating quantum computers using randomized model circuits, Phys. Rev. A 100, 032328 (2019); arXiv:1811.12926 [ref. 14] | full text (arXiv version) | confirmed |
| C-006 | Dong et al., A deep convolutional neural network for real-time full profile analysis of big powder diffraction data, npj Comput. Mater. 7, 74 (2021) [ref. 15] | full text | confirmed |
| C-007 | Farhi and Neven, Classification with quantum neural networks on near term processors, arXiv:1802.06002 [ref. 7] | full text | confirmed |
| C-008 | Madsen et al., IUCr round robin on quantitative phase analysis, J. Appl. Cryst. 34, 409 (2001) | abstract | corrected (the review's description of it was narrowed in Phase 7) |
| C-009 | Bowles, Ahmed, Schuld, Better than classical? arXiv:2403.07059 (2024) | full text | confirmed |
| C-010 | Plesch and Brukner, Quantum-state preparation with universal gate decompositions, Phys. Rev. A 83, 032302 (2011) | full text (arXiv version) | confirmed |
| C-011 | Hill and Howard, Quantitative phase analysis from neutron powder diffraction data using the Rietveld method, J. Appl. Cryst. 20, 467 (1987) | abstract | confirmed |
| C-012 | Cerezo et al., Variational quantum algorithms, Nat. Rev. Phys. 3, 625 (2021) [ref. 6] | abstract (journal page; arXiv:2012.09265 text also searched) | confirmed |
| C-013 | Thanasilp et al., Exponential concentration in quantum kernel methods, Nat. Commun. 15, 5200 (2024) [ref. 26] | full text | confirmed |
| C-014 | Agliardi et al., Mitigating exponential concentration in covariant quantum kernels, npj Quantum Inf. 12, 12 (2025) [ref. 27] | full text | confirmed |
| C-015 | Dinnebier and Billinge (eds.), Powder Diffraction: Theory and Practice, RSC (2008) [ref. 16] | metadata | unverified |
| C-016 | Shin, Teo, Jeong, Dequantizing quantum machine learning models using tensor networks, Phys. Rev. Res. 6, 023218 (2024); arXiv:2307.06937 [ref. 29] | abstract | confirmed |

## Appendix C: Limits of this review

- Nothing supplementary was supplied; none is referred to. The paper's code repository (GitHub) and data (Zenodo) were not reachable from this environment, so claims that depend on code (loader circuit, split by library row, per-pixel Rietveld protocol) are Cannot Evaluate or carry the stated uncertainty.
- Values read from Figs. 7–9 are pixel-level readings of colourbars (reading uncertainty ±0.5 % of full scale; checked against the paper's own error maps to within 0.01, and reproduced in Phase 7 by a separate re-implementation to within about 0.005 at the median) and compare two analyses, not an analysis with a known truth.
- The cited works [7], [9]–[12] and [14] were read in full as arXiv preprints; only the abstract pages of the journal versions of [9], [10] and [6] were opened. The book [16] was not opened; the Hill and Howard paper and the round robin were read at the abstract level only; the other theory references [25]–[31] were not read beyond the record checks described in section 4.
- The priority claim (F-05) rests on a limited number of arXiv keyword searches.
- The timing implied by Table 2 for the heads (E-02) was not independently checked; the implied rate (about 2 × 10¹¹ multiply-adds per second on a CPU for the SOFC heads) is high but not impossible.
- This is an AI-assisted draft for a qualified person to check.
