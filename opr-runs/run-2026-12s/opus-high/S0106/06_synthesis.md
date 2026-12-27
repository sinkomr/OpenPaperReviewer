# Review of "A Hybrid Quantum Neural Network to Analyse Big Experimental Powder X-ray Diffraction Data"

| | |
|---|---|
| Paper | arXiv:2609.22376, v1 (17 Sep 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-21) |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: high (phases 0–6). Phase 7: claude-opus-5-5, reasoning effort shown by the tool as 15 |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper trains a 6-qubit variational circuit with classical neural-network heads to predict phase weight fractions and scale factors from 64-bin powder diffraction patterns, runs the circuit on IBM hardware for one XRD-CT slice of a solid oxide fuel cell (7,879 patterns) and of a Li-ion battery (18,343 patterns), and compares the resulting maps with per-pixel Rietveld refinement. The deployment is real and well described, the data handling avoids leakage, and the maps reproduce the geometry of both devices and the weight fractions of their majority phases (median relative errors ≈ 3–6 %). The agreement is weaker than the text says for the minority metallic phases and for scale factors: battery Al is recovered no better than a constant (weight fraction) or much worse (scale factor, median relative error ≈ 0.67), and the scale-factor test metrics in Fig. 6 do not match the plotted data. The most important gap is that nothing in the paper measures what the quantum stage contributes or how stable it is: there is no classical-feature baseline, no simulated-versus-hardware comparison, and no repeat run, while the noiseless circuit features are 18 quadratic forms of the input that a classical computer evaluates trivially.

**In plain language.** The authors ran part of a small machine-learning model on a real quantum computer to read the make-up of materials from X-ray patterns, and checked the answers against the standard analysis. For the main materials in each device, the answers agree well. For thin metal foils in the battery they agree poorly, and some of the accuracy figures printed in the paper do not match its own plots. The paper does not test whether the quantum computer added anything that an ordinary computer doing the same simple calculation would not.

## 2. What the paper establishes

- **A working hybrid pipeline on real hardware.** The architecture (A-01, A-02, A-10), shot pooling (A-03) and hardware deployment on two IBM processors for both datasets (C-01, C-02, C-03) are described concretely and consistently; the framework produces weight fractions and scale factors in a single pass (F-01).
- **Sound data separation.** Single-phase libraries are split before mixing (A-08); experimental patterns enter no fit, including the normalisation statistics (A-09); labels follow the standard Hill–Howard relation (A-07) [C-003].
- **Geometry of both devices.** The SOFC anode, electrolyte and LSM cathode ring (D-01, D-02, D-03, D-04) and the battery jelly roll, layer separation and current-collector positions (E-01, E-02) are reproduced as in the Rietveld maps.
- **Majority-phase weight fractions.** SOFC bulk YSZ and NiO agree with Rietveld to median relative errors ≈ 6 % and ≈ 4–5 % (D-06), and battery LCO and graphite to ≈ 3–4 %, far better than a constant predictor for the battery (E-02, E-04 in its median form).
- **Simulated-test weight fractions.** YSZ and NiO metrics in Fig. 5 are internally consistent, and the three scatters track the diagonal (B-01 in part).
- **Reported acquisition and reduction.** Beamline, detector, scan grid, calibration and reconstruction are described with their parameters (Topic 7). The mean-pattern Rietveld fits are shown with their Rwp (A-14). Code and data locations are given (Topic 8).

## 3. Main problems

### 3.1 Critical

None. Every headline claim stands in at least a narrower form.

### 3.2 Major

#### I-1: Agreement with Rietveld is overstated for minority phases and scale factors (F-03, E-05, E-06, E-07, E-09)

The abstract's "strong agreement with classical Rietveld refinement" (F-03) holds for geometry and for majority-phase weight fractions, but the paper reports no aggregate metric for any experimental map, and the error maps read quantitatively (colour-bar inversion of Figs 7–9, `00_extraction.md`; reading uncertainty ≈ ±0.02 on medians) show:

- battery Al weight fraction: median relative error ≈ 0.28, no better than assigning every Al pixel the median Rietveld value (0.28); Cu ≈ 0.17 (E-05, E-06);
- battery scale factors: Al ≈ 0.67 along the whole length of every foil (constant predictor 0.23), graphite ≈ 0.19 (constant 0.23), LCO ≈ 0.15 (E-07). The text calls these "slight edge deviations" and says they "mirror the weight fraction trends" (E-09, Contradicted by Fig. 9 bottom row; the scale-factor errors for LCO and graphite are about five times the weight-fraction errors);
- in the SOFC anode bulk, where composition is nearly uniform (YSZ interquartile range 42–46 wt.%), a constant predictor matches the HQNN, so the low bulk errors (D-06) show the level is right, not that variation is resolved.

The per-pixel Rietveld reference has no reported quality or uncertainty (Topic 5; mean-pattern Rwp 28.1 % for the battery), so where the errors are large it is not known how much belongs to the reference. A possible ordinary cause of the uniform Al scale-factor error is a different normalisation of the two maps; the normalisation is not defined (E-07).

What would resolve it: per-phase aggregate errors (median and percentiles) for every map, with a trivial-predictor row; the scale-factor normalisation used for both methods; per-pixel Rietveld e.s.d.'s or Rwp.

#### I-2: Scale-factor test metrics do not match Fig. 6 (B-02, B-04)

All four panels of Fig. 6 are labelled "R2=0.943, RMSE=0.1%", and the text calls this a "uniform" result (B-02). The scatters differ visibly; counting plotted points more than 0.2 from the diagonal gives lower bounds on the RMSE of ≈ 0.03 (LCO), 0.07 (graphite), 0.04 (Al) and 0.015 (Cu) for the stated 2,000 test patterns, 15–70 times the stated 0.001 (Fig. 6, p. 8). Al predictions saturate along a band near 0.82, and graphite scatters widely, so "exceptional linear fidelity" (B-04) holds for LCO and Cu only. A separate, smaller inconsistency: the LSM pair R² = 0.963 with RMSE = 9.9 % in Fig. 5 is impossible for a [0, 1] target under R² = 1 − MSE/Var (B-01, Minor).

What would resolve it: per-phase metrics recomputed from the test predictions, with their definitions, and an explanation of the Al ceiling.

#### I-3: The stability the training scheme is said to ensure is never measured (F-02, F-09)

The abstract says noise-aware pre-training plus fine-tuning on QPU features ensures "stability against hardware decoherence" (F-02); the conclusions repeat it (F-09). No result compares simulated with hardware features, the model before and after head retraining, repeat runs, drift or a second backend. The SOFC maps were inferred on ibm_kingston while the main SOFC calibration corpus ran on ibm_boston (Sec. 2.7, p. 7), but a cross-backend calibration subset was also run on ibm_kingston and the paper does not say which features the heads were fitted on, so this is not a transfer test (C-06). The two references cited for the premise concern Hamiltonian learning and readout-error mitigation and do not describe such a scheme (A-12; [C-004], [C-005]). As described, the injected noise covers the variational layers (≈ 0.08 expected error events per circuit), while encoding a general 64-amplitude state needs of order 60 CNOTs before routing [C-008]; for 60–150 two-qubit gates at error rates of 10⁻³–10⁻², the probability of an error-free execution falls from ≈ 0.94 to ≈ 0.22 (Topic 1; speculation in its inputs, since the paper does not report the transpiled circuit). What stability the results show comes from retraining the heads on hardware features of that run, which is calibration.

What would resolve it: test metrics for heads trained with and without noise injection, before and after retraining on hardware features, on a repeat run and on the second backend; and the transpiled circuit's two-qubit gate count.

#### I-4: What the quantum stage contributes is not tested (F-06, F-08)

The conclusions say the circuit "effectively encodes non-linear structural relationships" for a "lightweight" MLP (F-08), and the introduction that "contemporary quantum hardware is already capable of executing quantitative parameter extraction on real experimental imaging streams" (F-06). The noiseless features are 18 fixed quadratic forms of the normalised 64-bin pattern, computable classically in ≈ 7 × 10⁴ multiply-adds per pattern (A-11); the classical heads have ≈ 37,000–47,000 parameters against the circuit's 36. No classical-feature, random-projection, raw-input or entanglement-free baseline is reported, the control a benchmark study of QML would lead a reader to expect [C-001]. "Streams" is not shown: ≈ 6 h of compilation and 64 min of QPU time for 38,343 patterns is ≈ 0.7 s per pattern end-to-end (C-04). The paper's disclaimer that it does not claim speed or accuracy superiority (p. 2) bounds those comparisons but not these statements about what the circuit does.

What would resolve it (most decisive single analysis of the review): the same heads trained and run on classically computed noiseless and simulated-noise features of the same circuit, compared with the hardware-feature results.

## 4. Minor and cosmetic points

- B-01: R² 0.963 with RMSE 9.9 % (LSM) is impossible for a [0, 1] target; Fig. 5's first panel is labelled "LCO" instead of LSM.
- A-04: Fig. 2 boxes say 2,048 effective shots; the text gives 2016 (hardware) and 2000 (pre-training).
- A-05: "approximately 2 hours" of pre-training holds for the battery model; Table 2 gives 9 h 09 min for the SOFC model.
- C-05: "ca. 10,000" SOFC patterns (abstract, Sec. 3.2) against 7,879 in Table 2.
- C-04: the "practical throughput" of milliseconds is the classical heads only.
- C-06: transfer to another backend is asserted; the cross-backend subset's results are not reported.
- A-11: the circuit's state is not compressed; reduction to 18 numbers happens at measurement.
- A-12, A-13: refs [10] and [11] do not support the sentence they are cited for; [9] supports it in part.
- B-03, B-05, D-05, D-09: "subtle" signals and "robust" extraction are not tested; the LSM layer is a high-concentration feature.
- D-07: Σwᵢ = 1 holds by construction (softmax) and is not confirmed by the error maps.
- D-08: the cause of boundary errors (signal-to-noise, partial volume) is asserted.
- E-03: HQNN Al bands are broken, not continuous.
- E-04: LCO and graphite median errors are 3–4 %, but about half the pixels exceed 5 %.
- E-08: per-phase normalisation removes the inter-phase scattering-power differences the claim is about.
- E-10, F-07: "practical utility" is not compared with a classical route (a limitation the paper states on p. 2).
- F-04: "paving the way" is too vague to test.
- F-05: the novelty claim could not be checked without a literature search; the nearby citation [14] is a quantum-volume paper.
- Bibliography: [9] has the wrong venue, volume, pages and DOI (it is Nature Computational Science 1, 403–409 (2021), doi:10.1038/s43588-021-00084-1); [11] has the wrong title; [25] lacks volume and pages; [27] has volume 11 and article number 11542 where the record gives 12 and 12; [26]'s article number "49287" duplicates the DOI suffix (not checked against the record).
- Undefined quantities: "relative error", the scale-factor normalisation, the R² definition; the per-pixel mask rule; the simulation software and noise parameters; the background treatment of experimental patterns.

## 6. References

- [10] Gentile et al. (full text): Does not support; Hamiltonian learning, no QNN pre-training (ref_10).
- [11] Maciejewski et al. (full text): Does not support; readout-error mitigation, no QNN (ref_11). Title misprinted.
- [9] Abbas et al. (full text, arXiv): Supports in part; QNNs with parity post-processing, not circuits feeding MLPs. Venue and DOI misprinted (ref_9).
- [14] Cross et al. (abstract): Does not support the novelty sentence it is attached to (ref_14).
- [16] via Hill and Howard [C-003] (abstract): Supports Eq. 2 (ref_16).
- [15] Dong et al., PQ-Net: Could not access (login redirect; no preprint found); no verdict rests on it (ref_15).
- Sources the review brought in, each read at abstract level: Bowles et al. [C-001], McCusker et al. [C-002], Plesch and Brukner [C-008] (review_sources).

## 7. Methods

- Topic 1, circuit and hardware: gap. Encoding circuit, transpiled depth, two-qubit count, basis-measurement layout and readout mitigation are not reported.
- Topic 2, pre-training and retraining: sound separation of data; gap in validating the noise model and in before/after metrics.
- Topic 3, synthetic data: sound label definition and leakage control; simulation recipe, noise parameters and background treatment unstated.
- Topic 4, controls: gap. No classical baseline or ablation; a constant-predictor null computed here shows where the maps' agreement is and is not informative.
- Topic 5, Rietveld reference: gap. Per-pixel protocol and fit quality unreported.
- Topic 6, metrics: gap. Two metric inconsistencies (B-01, B-02), undefined relative error, no uncertainties, single run.
- Topic 7, acquisition and reduction: sound, with parameters; window and binning untested (acknowledged).
- Topic 8, availability: code and data locations given; not opened in this run.

## 8. What would settle the open questions

1. **(Smallest set for the Major findings, with 2 and 3.)** The same classical heads trained and evaluated on classically computed features of the same circuit (noiseless and with the simulated noise), side by side with the hardware-feature results, on the simulated test sets and the experimental maps (I-3, I-4).
2. **(Smallest set.)** Per-phase aggregate errors (median, 90th percentile) for every experimental map, with a trivial-predictor row and the scale-factor normalisation stated (I-1).
3. **(Smallest set.)** Per-phase R² and RMSE recomputed from the test predictions, with definitions (I-2, B-01).
4. A repeat hardware run and the cross-backend transfer result, with the per-pixel spread of predictions (I-3, C-06, D-09).
5. The transpiled circuit (two-qubit count, depth), the basis-measurement layout and readout mitigation (I-3, Topic 1).
6. Per-pixel Rietveld uncertainties or Rwp maps, so that error maps can be normalised by the reference's uncertainty (I-1, D-08).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: a framework that extracts weight fractions and scale factors directly, without iterative refinement | established |
| F-02: noise-aware pre-training plus QPU fine-tuning ensures stability against hardware decoherence | established in part |
| C-01: deployed on an IBM quantum computer for SOFC (ca. 10,000) and battery (ca. 20,000) XRD-CT data | established |
| F-03: quantitative phase maps in strong agreement with Rietveld | established in part |
| F-06: contemporary hardware already capable of quantitative parameter extraction on real imaging streams | established in part |

Verdict counts over 53 claims: 20 Supported, 25 Partially Supported, 4 Unsupported, 3 Contradicted, 1 Cannot Evaluate. Severities: 0 Critical, 11 Major, 20 Minor, 2 Cosmetic.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 36 trainable quantum parameters | 1 | Supported | — | High |
| A-02 | 18-dimensional feature vector | 1 | Supported | — | High |
| A-03 | 2016 effective shots per pattern | 1 | Supported | — | High |
| A-04 | "2,048 effective shots" in Fig. 2 | 1 | Contradicted | Cosmetic | High |
| A-05 | pre-training takes about 2 hours | 1 | Partially Supported | Minor | High |
| A-06 | Pauli noise injection rates | 1 | Supported | — | Medium |
| A-07 | weight fractions from effective scale factors | 1 | Supported | — | High |
| A-08 | 80:20 library split before mixing | 1 | Supported | — | High |
| A-09 | experimental patterns used only for inference | 1 | Supported | — | High |
| A-10 | pattern maximum only in the scale-factor tower | 1 | Supported | — | High |
| A-11 | circuits as compact non-linear feature extractors | 2 | Partially Supported | Minor | Medium |
| A-12 | cited support for noise-aware pre-training plus QPU fine-tuning | 2 | Unsupported | Minor | High |
| A-13 | cited support for circuits as feature extractors with MLPs | 2 | Partially Supported | Minor | Medium |
| A-14 | mean-pattern Rietveld fits, Rwp 13.6 % and 28.1 % | 1 | Supported | — | High |
| B-01 | SOFC weight-fraction test metrics | 2 | Partially Supported | Minor | High |
| B-02 | uniform R² 0.943 and RMSE 0.1 % for battery scale factors | 2 | Contradicted | Major | High |
| B-03 | features preserve subtle signatures despite hardware noise | 2 | Partially Supported | Minor | Medium |
| B-04 | scale factors maintain exceptional linear fidelity | 2 | Partially Supported | Major | High |
| B-05 | the circuit encodes essential structural features | 2 | Partially Supported | Minor | Medium |
| C-01 | deployment on an IBM quantum computer for both datasets | 2 | Supported | — | Medium |
| C-02 | 38,343 patterns in 64 minutes | 1 | Supported | — | Medium |
| C-03 | QPU feature acquisition took 47 and 64 minutes | 1 | Supported | — | High |
| C-04 | inference in milliseconds shows the throughput of the hybrid approach | 1 | Partially Supported | Minor | High |
| C-05 | "ca. 10,000" SOFC patterns | 1 | Partially Supported | Cosmetic | High |
| C-06 | saved statistics allow quick transfer to another backend | 2 | Unsupported | Minor | High |
| D-01 | maps resolve the SOFC regions | 1 | Supported | — | High |
| D-02 | strong structural alignment across the slice | 2 | Supported | — | Medium |
| D-03 | anode backbone reproduced without blurring or bleed-through | 1 | Supported | — | Medium |
| D-04 | LSM cathode layer captured | 1 | Supported | — | High |
| D-05 | subtle, localised signals preserved | 2 | Partially Supported | Minor | Medium |
| D-06 | relative errors typically below 5–10 % in the bulk | 2 | Supported | — | Medium |
| D-07 | compositionally sound weight fractions confirmed | 1 | Partially Supported | Minor | High |
| D-08 | discrepancies confined to interfaces, caused by low SNR and partial volume | 2 | Partially Supported | Minor | Medium |
| D-09 | circuits on noisy hardware serve as robust feature extractors | 2 | Partially Supported | Minor | Medium |
| E-01 | jelly-roll reconstructed | 1 | Supported | — | High |
| E-02 | LCO and graphite layers separated without overlap | 1 | Supported | — | Medium |
| E-03 | Al and Cu isolated as thin, continuous concentrated bands | 1 | Partially Supported | Minor | Medium |
| E-04 | LCO and graphite errors well below 5 % in the bulk | 2 | Partially Supported | Minor | Medium |
| E-05 | only minor, localised errors on the foils and interfaces | 2 | Partially Supported | Major | Medium |
| E-06 | robust performance across all four phases | 2 | Partially Supported | Major | Medium |
| E-07 | scale-factor maps closely track Rietveld | 2 | Partially Supported | Major | Medium |
| E-08 | scale factors account for differences in scattering power | 2 | Unsupported | Minor | Medium |
| E-09 | scale-factor errors mirror weight-fraction errors, with slight edge deviations | 2 | Contradicted | Major | High |
| E-10 | demonstrates practical utility of PQCs for chemical imaging | 2 | Partially Supported | Minor | Medium |
| F-01 | a framework that extracts parameters directly, without iterative refinement | 2 | Supported | — | High |
| F-02 | noise-aware pre-training plus QPU fine-tuning ensures stability against decoherence | 2 | Partially Supported | Major | Medium |
| F-03 | quantitative phase maps in strong agreement with Rietveld | 2 | Partially Supported | Major | Medium |
| F-04 | paving the way | 2 | Unsupported | Minor | Medium |
| F-05 | first direct application of quantum hardware to large-scale experimental characterisation data | 2 | Cannot Evaluate | Minor | Low |
| F-06 | contemporary hardware already capable of quantitative extraction on imaging streams | 2 | Partially Supported | Major | Medium |
| F-07 | utility for large imaging datasets within practical timeframes | 2 | Partially Supported | Minor | High |
| F-08 | the circuit effectively encodes non-linear relationships for a lightweight MLP | 2 | Partially Supported | Major | Medium |
| F-09 | avoids real-time error mapping while maintaining stability | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Bowles, Ahmed, Schuld, arXiv:2403.07059 (2024) | abstract | confirmed |
| C-002 | McCusker et al., J. Appl. Cryst. 32, 36 (1999) | abstract | confirmed |
| C-003 | Hill and Howard, J. Appl. Cryst. 20, 467 (1987) | abstract | confirmed |
| C-004 | Gentile et al., Nat. Phys. 17, 837 (2021) [paper ref 10] | full text | confirmed |
| C-005 | Maciejewski et al., Quantum 4, 257 (2020) [paper ref 11] | full text | confirmed |
| C-006 | Abbas et al., Nat. Comput. Sci. 1, 403 (2021) [paper ref 9] | full text | confirmed |
| C-007 | Cross et al., PRA 100, 032328 (2019) [paper ref 14] | abstract | confirmed |
| C-008 | Plesch and Brukner, PRA 83, 032302 (2011) | abstract | confirmed |
| C-009 | Dong et al., npj Comput. Mater. 7, 74 (2021) [paper ref 15] | metadata | unverified |

## Appendix C: Limits of this review

- No supplementary material exists; none was needed for any verdict.
- The data (Zenodo) and code (GitHub) deposits were not opened: zenodo.org was not reachable from this session, and the code repository was outside the session's permitted scope. No result was reproduced.
- Values from the experimental maps were read by inverting the published colour maps, not from data; medians carry a reading uncertainty of about ±0.02, and bulk and interface pixels could not be separated reliably at the published resolution. The constant-predictor null uses the Rietveld map's own mask and median, so it is an oracle on phase location.
- Values from Fig. 6 were bounded by counting plotted point blobs; overlapping points make these lower bounds.
- The circuit noise budget (Topic 1) uses assumed gate counts and error rates, because the paper does not report the transpiled circuit.
- [15] (PQ-Net) could not be read. [16] (textbook) was not opened; its relation was checked against the original source. Sources C-001, C-002, C-003, C-007 and C-008 were read at abstract level only.
- No literature search for prior hardware QML work on experimental data was done, so the novelty claim (F-05) was not evaluated.
