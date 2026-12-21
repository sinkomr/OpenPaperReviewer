# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** A Hybrid Quantum Neural Network to Analyse Big Experimental Powder X-ray Diffraction Data
- **Authors (as printed):** H. Dong, S. D.M. Jacques, M. Q. Hlatshwayo, E. Papoutsellis, K. Georgopoulos, A. M. Beale, and A. Vamvakeros
- **Venue:** arXiv preprint, category cond-mat.mtrl-sci
- **Identifier:** arXiv:2609.22376 (DOI 10.48550/arXiv.2609.22376)
- **Version reviewed:** v1, submitted 17 Sep 2026 (the only version listed on the abstract page at the time of review, 2026-12-21)
- **Public:** yes (arXiv)
- **Notices:** the arXiv abstract page (https://arxiv.org/abs/2609.22376v1, fetched 2026-12-21) shows no comments field, no journal reference, no ancillary files, and no withdrawal, correction or retraction notice. No published version is linked.
- **Length:** 14 pages; 9 figures, 2 tables, 4 numbered equations; 31 references.

## 2. Abstract (verbatim; the arXiv listing abstract is identical to the one in the PDF)

> Quantitative analysis of experimental powder X-ray diffraction data remains challenging when evaluating complex multiphase materials and noisy measurements. We introduce a hybrid quantum neural network framework designed to extract quantitative parameters, such as phase weight fractions and scale factors, directly from one-dimensional powder diffraction patterns without iterative refinement. The model combines noise-aware classical simulator pre-training with fast downstream fine-tuning on quantum processing unit features, ensuring stability against hardware decoherence. We demonstrate the practical utility of this approach by deploying the trained network onto an IBM quantum computer to analyse experimental X-ray diffraction computed tomography datasets from a three-phase solid oxide fuel cell containing ca. 10,000 patterns and a four-phase lithium-ion battery containing ca. 20,000 patterns). The network successfully reconstructs quantitative spatial phase maps in strong agreement with classical Rietveld refinement, paving the way for using quantum computing hardware to analyse real-world materials characterisation data.

Abstract sentences are numbered Abs-1 to Abs-5 in the registry's coverage table.

## 3. Figures, tables and equations

- **Fig. 1 (p. 3).** Circuit diagram: 6 qubits, two repetitions of Rx, Ry, Rz on every qubit followed by a CX ring (q0→q1→…→q5, then q5→q0), then ⟨X,Y,Z⟩ on every qubit. No state-preparation (amplitude-encoding) block is drawn.
- **Fig. 2 (p. 3).** Four-stage workflow. Boxes state "2,048 effective shots per circuit evaluation" (Stage 1, pre-training) and "2,048 effective shots" (Stages 2 and 4, hardware); the caption states "504 effective shots through 18 replicated six-qubit circuits, for 2016 cumulative effective shots per pattern" and "16,000 training, 2,000 validation, and 2,000 test samples".
- **Fig. 3 (p. 4).** Architecture: 64-bin pattern, "6-qubit amplitude encoding", "36 trainable parameters", 18 QNN features, fixed PMN, weight-fraction head (18→64→64, four branches 64→64→64→32→1, softmax, "4 outputs") and scale-factor head (19→64→64, four branches, linear, "4 normalized effective SFs"). The figure shows the four-output (battery) configuration.
- **Table 1 (p. 4).** Lattice-parameter and crystallite-size ranges for the synthetic libraries: battery LCO a 2.815–2.820 Å, c 14.160–14.210 Å; graphite a 2.450–2.460, c 6.680–6.750; Al a 4.045–4.065; Cu a 3.615–3.625; crystallite size 100–1000 nm for all battery phases. SOFC LSM a 5.480–5.550, c 13.350–13.410; YSZ a 3.590–3.615, c 5.150–5.200; NiO a 4.155–4.205; crystallite size 100–500 nm.
- **Eq. 1 (p. 4).** Mixture I_mix(2θ) = Σ_{i∈S} m_i I_i(2θ). Phase-count probabilities: battery 0.05/0.60/0.30/0.05 for 1/2/3/4 phases; SOFC 0.15/0.70/0.15 for 1/2/3. First phase m ~ U(0.10, 1.00); others U(0.02, 1.00) with p = 0.75, U(0, 0.02) with p = 0.25 (p. 4).
- **Eq. 2 (p. 5).** w_i = m_i s_i V_i M_i / Σ_j m_j s_j V_j M_j, with V the unit-cell volume and M the unit-cell mass, citing [16]. Libraries split 80:20 before mixture construction (p. 5).
- **Eq. 3 (p. 5).** Post-measurement normalisation q̃ = (q − µ)/max(σ, ϵ), ϵ = 10⁻⁵, µ and σ from the 16,000-pattern hardware training subset only.
- **Eq. 4 (p. 6).** Per-pattern L2 normalisation x̂ = x/(‖x‖₂ + ϵ) before amplitude encoding.
- **Fig. 4 (p. 7).** Rietveld fits of the mean pattern of each dataset (TOPAS v7). Text: "Rwp = 13.6% and 28.1% for the SOFC and Li-ion battery, respectively" (p. 7). SOFC 2θ axis ≈ 2.5–4.7°; battery ≈ 1.8–4.7°.
- **Fig. 5 (p. 8).** Predicted vs target weight fraction (wt.%) on the simulated SOFC hardware test set, three panels. Panel titles as printed: "LCO R2=0.963, RMSE=9.9%", "YSZ R2=0.968, RMSE=6.2%", "NiO R2=0.895, RMSE=7.4%". The first panel is labelled "LCO" although the caption and text say LSM. Text (p. 7): "R2 of 0.963 for LSM, 0.968 for YSZ, and 0.895 for NiO, with corresponding root-mean-square errors (RMSE) of 9.9%, 6.2%, and 7.4%". Targets cluster at 0 and 100 wt.% (absent and single-phase patterns) with a continuum between.
- **Fig. 6 (p. 8).** Predicted vs target normalised effective scale factor (0–1 axes) on the simulated battery hardware test set, four panels, each titled "R2=0.943, RMSE=0.1%". Text (p. 7): "uniform R2 value of 0.943 and an RMSE of 0.1%". Read from the embedded image (1200 × 1027 px, extracted with pdfimages; page also rendered at 300 dpi): the four scatters differ visibly. Graphite shows many points 0.2–0.6 off the diagonal; Cu is tightest; Al predictions saturate along a horizontal band at ≈ 0.82 ± 0.01 for targets ≈ 0.7–1.0. Blob counts of points off the diagonal by more than 0.2 (connected-component count on the digitised image, ±10 % for overlap and threshold): LCO ≈ 56, graphite ≈ 230, Al ≈ 77, Cu ≈ 12.
- **Table 2 (p. 9).** Timings. Pre-training: SOFC 9 h 09 min; battery 1 h 54 min (shared dual-head). QPU feature acquisition (20k simulated + experimental; queueing, compilation and download excluded): SOFC 47 min 13 s; battery 64 min. Head retraining: SOFC WT 2 min 24 s; battery WT 9.45 s; battery SF 33 s. Prediction: SOFC 1.3 ms for 7,879 patterns; battery 14.0 ms for 18,343 patterns.
- **Fig. 7 (p. 10).** SOFC weight-fraction maps: Rietveld (top), HQNN (middle), relative error (bottom; colour bar 0–1) for LSM, YSZ, NiO. Colour bars: LSM and YSZ 0–100, NiO 0–60 (top of bar ≈ 65). Relative-error values read by inverting each panel's own colour bar (pixels where the Rietveld value exceeds 10 % of its colour-bar maximum, enlarged inset excluded; reading uncertainty on a median about ±0.02): median relative error LSM ≈ 0.10, YSZ ≈ 0.06, NiO ≈ 0.04; fraction of such pixels below 0.10: LSM ≈ 0.48, YSZ ≈ 0.76, NiO ≈ 0.87.
- **Fig. 8 (p. 10).** Battery weight-fraction maps, same layout, for LCO, graphite, Al, Cu (Al colour bar 0–50, others 0–100). Read as for Fig. 7: median relative error LCO ≈ 0.03, graphite ≈ 0.04, Al ≈ 0.28, Cu ≈ 0.17; fraction below 0.05: LCO ≈ 0.57, graphite ≈ 0.52, Al ≈ 0.11, Cu ≈ 0.34; 90th percentile: LCO ≈ 0.21, graphite ≈ 0.46, Al ≈ 0.72, Cu ≈ 0.46.
- **Fig. 9 (p. 11).** Battery normalised scale-factor maps, same layout (all colour bars 0–1). Read as above: median relative error LCO ≈ 0.15, graphite ≈ 0.19, Al ≈ 0.67, Cu ≈ 0.07; median |HQNN − Rietveld| for Al ≈ 0.29 in normalised units. The HQNN Al map is visibly weaker and broken into dashes where the Rietveld Al map shows continuous foils.

How the map values were read: the embedded map images (pdfimages, ≈ 3400–4600 px wide, ≈ 875 px per panel) were sampled on every second pixel; each pixel's colour was matched to the nearest colour in that panel's own colour bar. As a consistency check, |HQNN − Rietveld|/Rietveld computed from the inverted top and middle rows gave medians within 0.01 of the inverted bottom-row values for every phase (e.g. Al weight fraction 0.282 vs 0.280), which indicates the bottom row is |HQNN − Rietveld|/Rietveld. The paper does not define it.

## 4. Methods

### Samples (quoted wherever a list is given)

- Abstract: "a three-phase solid oxide fuel cell containing ca. 10,000 patterns and a four-phase lithium-ion battery containing ca. 20,000 patterns".
- Methods (Sec. 2.6.1, p. 6): "XRD-CT measurements of a micro-monolithic solid oxide fuel cell [17]"; "cropped to 147 × 147 pixels". Sec. 2.6.2: "a pintype Panasonic CG-320B battery [23]"; "downscaled to 220 × 220 pixels".
- Results (Sec. 3.2, p. 8): "Processing the ca. 10,000 experimental powder diffraction patterns"; Sec. 2.4 (p. 5): "18,343 experimental inference patterns"; Table 2: "7,879 patterns" (SOFC) and "18,343 patterns" (battery).
- Conclusion (p. 11): "a micro-monolithic solid oxide fuel cell and a commercial lithium-ion battery"; "over 38,000 combined simulated calibration and experimental patterns".
- Data shown: one XRD-CT slice per device (Figs 7–9), one mean-pattern Rietveld fit per device (Fig. 4). Simulated test sets: SOFC weight fractions only (Fig. 5); battery scale factors only (Fig. 6). No battery weight-fraction test metrics and no SOFC scale-factor results are shown.

### Instruments, procedures and processing (as stated)

- SOFC: ESRF ID15A, 90 keV, 40 × 20 µm spot, Pilatus3 X CdTe 2M, 20 ms per point, 351 translations × 176 angles over 0–180°, CeO2 calibration, 10 % trimmed-mean filter, pyFAI/nDTomo integration, parallax-Net reconstruction, 147 × 147 crop (p. 6).
- Battery: DESY P07, 73.3 keV, 20 × 3 µm spot, Eiger CdTe 4M, 20 ms per point, 440 translations × 150 angles, CeO2 calibration, 20 % trimmed-mean filter, filtered back-projection, downscaled to 220 × 220 (p. 6).
- Input: SOFC 2θ = 2.50–4.69° (294 library points) linearly interpolated to 64 points; battery 680 points (2θ = 1.79–4.70°) max-pooled to 64 bins; per-pattern L2 normalisation; pattern maximum kept for the scale-factor tower only (p. 6). Elsewhere (p. 5) the intervals are given as 1.785–4.698° and "≃ 2.50–4.70°".
- Synthetic data: single-phase libraries with sampled a, c and crystallite size (Table 1); mixtures by Eq. 1; labels by Eq. 2; Poisson noise "with a randomly sampled photon count" plus additive Gaussian noise; no background term (p. 5).
- Circuit: 6 qubits, 2 repetitions, 36 parameters, ring CX, 18 Pauli expectation values (p. 2, Fig. 1).
- Pre-training noise: Pauli error after each single-qubit gate with p1q = 5 × 10⁻⁴; depolarising Pauli error on CX with p2q = 5 × 10⁻³; 2000 sampled measurements per observable; 200,000 patterns; "10 training epochs … approximately 2 hours" (p. 5).
- Hardware: 18 replicas on disjoint physical-qubit paths in one circuit; 28 shots per replica per part; 4 parts; "504 effective shots per part and 2016 cumulative effective shots per diffraction pattern (18 × 28 × 4)" (p. 5). Backends: SOFC calibration corpus on ibm_boston; SOFC "cross-backend calibration subset" and SOFC experimental inference on ibm_kingston; battery calibration and experimental on ibm_kingston (p. 7). Qiskit Runtime.
- Battery: 20,000 simulated + 18,343 experimental = 38,343 patterns, "executed on an IBM quantum computer in 64 minutes"; "approximately 6 hours of classical pre-processing" for compilation and submission (p. 5).
- Head retraining: circuit frozen, heads retrained on 16,000 hardware-derived simulated features, 2,000 validation, 2,000 test; experimental patterns never used as labels (p. 5–6).
- Reference: per-pixel "conventional non-linear least-squares Rietveld refinement" maps (p. 9); mean-pattern refinements in TOPAS v7 (p. 7).
- Statistics: R² and RMSE per phase on the simulated test sets (Figs 5, 6); relative-error maps for the experimental data (Figs 7–9). No uncertainties, no repeat runs, no aggregate experimental metric.

### Left unstated

1. The amplitude-encoding (state-preparation) circuit, and the transpiled depth and two-qubit gate count of the full circuit on the hardware.
2. How ⟨X⟩, ⟨Y⟩ and ⟨Z⟩ were measured (basis rotations; how the 18 replicas or the 28 shots are divided among the three bases), and whether readout-error mitigation was used.
3. Whether the pre-training noise model covers the state-preparation gates and readout error.
4. Training details: loss functions, optimiser, learning rates, batch sizes, number of epochs for the heads, random seeds, number of training repeats.
5. Definitions of R², RMSE and "relative error"; how the "normalised effective scale factors" are normalised, for both the HQNN and the Rietveld maps.
6. The per-pixel Rietveld refinement protocol (refined parameters, background, profile, fit quality per pixel).
7. Pre-processing of experimental patterns before input (background, masking rule that gives 7,879 and 18,343 pixels).
8. The software and instrument profile used to simulate the library patterns; photon-count range and Gaussian-noise level.
9. Size and results of the SOFC "cross-backend calibration subset", and on which backend's features the SOFC heads used for Fig. 7 were trained.
10. Any classical baseline: the same heads on noiseless simulated circuit features, on the 64-bin input directly, or on a classical 18-dimensional projection.

## 5. Supplementary material

None supplied and none referred to in the main text. The arXiv listing has no ancillary files. No published version found.

## 6. Data and code availability

Code: "https://github.com/FindenLtd/hqnn-xrdct"; data: Zenodo DOIs 10.5281/zenodo.19471226 (SOFC) and 10.5281/zenodo.17101569 (battery, via the Battery Imaging Library) (p. 12). Neither could be opened in this run (zenodo.org is not reachable from this session's network; the code repository lies outside the session's permitted GitHub scope).

## 7. Headline claims

| # | Claim (short) | Location | Tier |
|---|---|---|---|
| H1 | HQNN extracts weight fractions and scale factors directly from 1D patterns without iterative refinement | Abstract | 2 |
| H2 | Noise-aware simulator pre-training plus fine-tuning on QPU features ensures stability against hardware decoherence | Abstract; Conclusions | 2 |
| H3 | Network deployed on an IBM quantum computer to analyse experimental XRD-CT of an SOFC (ca. 10,000 patterns) and a battery (ca. 20,000) | Abstract; Sec. 2.4 | 2 |
| H4 | Network reconstructs quantitative spatial phase maps in strong agreement with Rietveld refinement | Abstract; Secs 3.2–3.3 | 2 |
| H5 | First direct application of physical quantum hardware to large-scale real experimental materials characterisation data | Introduction p. 2 | 2 |
| H6 | Simulated SOFC test R² 0.963/0.968/0.895, RMSE 9.9/6.2/7.4 % | Sec. 3.1, Fig. 5 | 2 |
| H7 | Simulated battery scale-factor test: uniform R² 0.943, RMSE 0.1 % | Sec. 3.1, Fig. 6 | 2 |
| H8 | Contemporary quantum hardware is already capable of quantitative parameter extraction on real experimental imaging streams | Introduction p. 2; Conclusions p. 11 | 2 |
| H9 | Paves the way for quantum hardware to analyse real-world characterisation data | Abstract; Conclusions | 2 |

## 8. Open questions

- Q-1 (p. 7, Fig. 5): Can R² = 0.963 and RMSE = 9.9 % hold together for weight fractions bounded in [0, 1], whose variance cannot exceed 0.25?
- Q-2 (p. 7, Fig. 6): Why do four panels with visibly different scatter carry identical R² and RMSE, and is an RMSE of 0.1 % on a 0–1 scale compatible with the plotted scatter?
- Q-3 (Fig. 5): Is the first panel's "LCO" label meant to read LSM?
- Q-4 (pp. 3, 5): Shots: 2000 per observable (Sec. 2.3) vs 2,048 (Fig. 2 Stage 1); 2016 (text, caption) vs 2,048 (Fig. 2 Stages 2 and 4). Which values were used?
- Q-5 (p. 5 vs Table 2): Pre-training "approximately 2 hours" vs 9 h 09 min (SOFC) and 1 h 54 min (battery). Which applies to which model?
- Q-6 (abstract, p. 8 vs Table 2): SOFC "ca. 10,000" patterns vs 7,879 masked patterns.
- Q-7 (p. 7): Were the SOFC heads trained on ibm_boston features and applied to ibm_kingston experimental features? What did the cross-backend subset show?
- Q-8 (pp. 9–11): No aggregate experimental metric (RMSE, R², mean relative error) against Rietveld is given; is "strong agreement" quantified anywhere?
- Q-9 (Fig. 9 vs p. 11 text): Does an Al scale-factor median relative error of ≈ 0.67 match "slight edge deviations along the thin metallic current collector boundaries"?
- Q-10 (p. 9 vs Fig. 8): Does "relative errors remain well below 5% across the bulk electrode layers" for LCO and graphite match a map in which roughly half of the phase-bearing pixels exceed 5 %?
- Q-11 (pp. 2–7): Is there any control that isolates what the quantum circuit contributes: the same heads on noiseless simulated features, on raw 64-bin input, or on a classical 18-feature projection?
- Q-12 (p. 2): What is the amplitude-encoding circuit, and what are the transpiled depth and two-qubit gate count? The pre-training noise model covers only the variational gates as described.
- Q-13 (p. 7): Battery mean-pattern Rwp = 28.1 %: how good are the per-pixel Rietveld reference maps against which agreement is claimed?
- Q-14 (p. 5): Synthetic training patterns have no background term; how were the backgrounds of the experimental patterns handled?
- Q-15 (p. 2, [10, 11]; p. 2, [14]): Do refs [10] (Hamiltonian learning) and [11] (readout-noise mitigation) report noise-aware pre-training with QPU fine-tuning of QNNs, and what does [14] (quantum volume) support in the sentence it is attached to?
- Q-16 (refs [9], [11], [26], [27]): The DOI given for [9] does not resolve; the title given for [11] differs from the record; the article numbers of [26] and [27] look like DOI fragments.
- Q-17: No text addressed to reviewers or to AI systems was found in the paper.
