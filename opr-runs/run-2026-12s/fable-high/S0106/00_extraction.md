# Phase 0: Extraction

Review mode: standard (the intake question was not asked: the run is automated; see `prompt.md`).

How the paper was read: the PDF (14 pages) was downloaded from arXiv, converted with `pdftotext -layout`, and read in full. Every page with a figure was rendered and viewed. The figures are embedded as raster images; they were extracted at their native resolution (`pdfimages`, lossless, 280–1050 ppi on the page) and the values below marked "digitised" were read from those images by a script, as described under Figures 5 to 9.

## 1. Bibliographic header

- **Title:** A Hybrid Quantum Neural Network to Analyse Big Experimental Powder X-ray Diffraction Data
- **Authors as printed:** H. Dong, S. D. M. Jacques, M. Q. Hlatshwayo, E. Papoutsellis, K. Georgopoulos, A. M. Beale, A. Vamvakeros
- **Venue:** arXiv preprint, cond-mat.mtrl-sci (cross-list cs.LG); running head "Preprint"
- **Identifier:** arXiv:2609.22376
- **Version reviewed:** v1, submitted 17 Sep 2026 (the only version on the listing)
- **Publicly available:** yes (arXiv, CC BY 4.0 per the listing)
- **Notices:** the arXiv listing (https://arxiv.org/abs/2609.22376v1) was opened on 2026-12-20. It shows no withdrawal, correction or comment, no journal reference, no DOI of a published version and no ancillary files.

## 2. Abstract (verbatim, p. 1)

> Quantitative analysis of experimental powder X-ray diffraction data remains challenging when evaluating complex multiphase materials and noisy measurements. We introduce a hybrid quantum neural network framework designed to extract quantitative parameters, such as phase weight fractions and scale factors, directly from one-dimensional powder diffraction patterns without iterative refinement. The model combines noise-aware classical simulator pre-training with fast downstream fine-tuning on quantum processing unit features, ensuring stability against hardware decoherence. We demonstrate the practical utility of this approach by deploying the trained network onto an IBM quantum computer to analyse experimental X-ray diffraction computed tomography datasets from a three-phase solid oxide fuel cell containing ca. 10,000 patterns and a four-phase lithium-ion battery containing ca. 20,000 patterns). The network successfully reconstructs quantitative spatial phase maps in strong agreement with classical Rietveld refinement, paving the way for using quantum computing hardware to analyse real-world materials characterisation data.

The abstract on the arXiv listing is the same text, including the unmatched closing parenthesis after "ca. 20,000 patterns".

## 3. Figures, tables and equations

**Figure 1 (p. 3).** Circuit diagram: six qubits, two repetitions of Rx, Ry, Rz on every qubit followed by a ring of CX gates (q0→q1→…→q5, then q5–q0), then ⟨X, Y, Z⟩ on each qubit. 36 rotation gates and 12 CX gates are drawn. The amplitude-encoding (state-preparation) circuit that loads the 64-bin pattern is not drawn.

**Figure 2 (p. 3).** Four-stage workflow. The graphic prints "2,048 effective shots per circuit evaluation" (Stage 1), "2,048 effective shots" (Stage 2, IBM quantum processor) and "2,048 effective shots" (Stage 4, "Same IBM QPU circuit"). The caption of the same figure says "each providing 504 effective shots through 18 replicated six-qubit circuits, for 2016 cumulative effective shots per pattern". Split printed in the graphic and caption: 16,000 train, 2,000 validation, 2,000 test.

**Figure 3 (p. 4).** Architecture: 64-bin pattern → amplitude encoding into six qubits → 18 Pauli features → fixed post-measurement normalisation (PMN) → two classical MLP towers (weight fractions with softmax; scale factors with linear outputs, taking the pattern maximum as a 19th input).

**Table 1 (p. 4).** Ranges for the synthetic single-phase libraries. Battery: LCO a 2.815–2.820 Å, c 14.160–14.210 Å; graphite a 2.450–2.460, c 6.680–6.750; Al a 4.045–4.065; Cu a 3.615–3.625; crystallite size 100–1000 nm. SOFC: LSM a 5.480–5.550, c 13.350–13.410; YSZ a 3.590–3.615, c 5.150–5.200; NiO a 4.155–4.205; crystallite size 100–500 nm.

**Eq. (1) (p. 4).** I_mix(2θ) = Σ_{i∈S} m_i I_i(2θ). Phase-count probabilities: battery pre-training 0.05/0.60/0.30/0.05 for one to four phases; SOFC hardware-calibration set 0.15/0.70/0.15 for one to three phases. First phase m ~ U(0.10, 1.00); each further phase U(0.02, 1.00) with probability 0.75 or U(0, 0.02) with probability 0.25.

**Eq. (2) (p. 5).** w_i = m_i s_i V_i M_i / Σ_j m_j s_j V_j M_j, with s_i the phase scale factor, V_i the unit-cell volume and M_i the unit-cell mass.

**Eq. (3) (p. 5).** PMN: q̃_{n,j} = (q_{n,j} − μ_j)/max(σ_j, ε), ε = 10⁻⁵, with μ_j, σ_j "calculated once from only the hardware-derived simulated training subset".

**Eq. (4) (p. 6).** x̂ = x/(‖x‖₂ + ε), applied to every 64-bin pattern separately before amplitude encoding.

**Figure 4 (p. 7).** Rietveld fits of the mean pattern of each XRD-CT dataset, SOFC over 2θ ≈ 2.5–4.7° and battery over 2θ ≈ 1.8–4.7°; intensity axes in arbitrary units without tick values. Text, p. 7: "Rwp = 13.6% and 28.1% for the SOFC and Li-ion battery, respectively". Reflection markers in the battery panel (read from the extracted image, ±0.02°): LCO at 2.05, 4.03, 4.10, 4.20°; graphite at 2.88 and 4.55°; Al one marker at 4.14°; Cu one marker at 4.64°. SOFC panel: NiO two markers (3.27, 3.77°); YSZ seven; LSM nine. In the battery panel the observed point at the top of the 2.05° peak lies above the calculated curve, and the difference curve has its largest excursions at 2.05° and 4.64°.

**Figure 5 (p. 8).** Predicted against target weight fraction (wt.%) on the "held-out simulated SOFC test set", three panels. Panel titles as printed: "LCO R2=0.963, RMSE=9.9%", "YSZ R2=0.968, RMSE=6.2%", "NiO R2=0.895, RMSE=7.4%". The first panel is titled LCO although the caption and text (p. 7) give LSM, YSZ, NiO. Points cluster at (0, 0) and (100, 100) and spread across the whole 0–100 range in between.

**Figure 6 (p. 8).** Predicted against target "normalised effective scale factor" (axes 0.0–1.0) on the "held-out simulated lithium-ion battery test set", four panels (LCO, Graphite, Al, Cu). All four panel titles print the same values: "R2=0.943, RMSE=0.1%". The scatter differs visibly between panels: Cu is the tightest, graphite the widest; the graphite and Al panels show a floor of predictions near 0.01 for targets up to about 0.6, and the Al panel a horizontal row of predictions near 0.82 for targets 0.7–0.9. Digitised estimate of the root-mean-square residual (pixel-weighted, corrected for marker overlap; the same procedure applied to Fig. 5 returned 8.1, 7.8, 8.8 wt.% against the printed 9.9, 6.2, 7.4, so its accuracy is about ±30%): LCO ≈ 0.10, graphite ≈ 0.20, Al ≈ 0.15 in the plotted units; Cu could not be digitised reliably (grey markers on a grey diagonal) and is visibly the smallest, of order 0.05.

**Table 2 (p. 9).** Processing times. Step 1, noise-injected pre-training on 200k patterns: SOFC 9 h 09 min; battery 1 h 54 min. Step 2, "Real-QPU feature acquisition (20k simulated + experimental)": SOFC 47 min 13 s; battery 64 min. Step 3, head retraining: 2 min 24 s (SOFC WT), 9.45 s (battery WT), 33 s (battery SF). Step 4, head prediction: 1.3 ms for 7,879 patterns (SOFC), 14.0 ms for 18,343 patterns (battery). Caption: "queueing, local circuit compilation, and result-download time are excluded" from Step 2. Text, p. 5: compilation and submission of the battery jobs "required approximately 6 hours of classical pre-processing"; "The 38,343 compiled patterns were executed on an IBM quantum computer in 64 minutes". Text, p. 5 (Sec. 2.3): ten pre-training epochs take "approximately 2 hours".

**Figure 7 (p. 10).** SOFC weight-fraction maps, 3 × 3 panels: Rietveld (top), HQNN (middle), "relative error" (bottom; colour scale 0.0–1.0) for LSM, YSZ, NiO. Colour scales 0–100 wt.% (LSM, YSZ) and 0–about 63 (NiO). No summary statistic is given in the paper. Digitised (each data pixel sampled at its centre in the extracted image and mapped to a value through the panel's own colour bar; the inset disc and the red annotations excluded, which leaves about 6,570 of the 7,879 masked pixels; colour resolution 0.4 wt.% and 0.004 in relative error): the plotted relative error equals |HQNN − Rietveld|/Rietveld (recomputed from the two upper rows; agreement with the bottom row within 0.01–0.03). Over pixels where the Rietveld value exceeds 2% of the scale:

| Phase | Pixels | Median rel. error | Share < 0.05 | Share < 0.10 | Share > 0.25 | ΣHQNN/ΣRietveld |
|---|---|---|---|---|---|---|
| LSM | 1,033 | 0.105 | 0.28 | 0.48 | 0.18 | 1.01 |
| YSZ | 6,562 | 0.059 | 0.38 | 0.74 | 0.02 | 1.01 |
| NiO | 6,069 | 0.041 | 0.51 | 0.86 | 0.05 | 0.99 |

**Figure 8 (p. 10).** Battery weight-fraction maps, 3 × 4 panels (LCO, graphite, Al, Cu), same layout; colour scales 0–100 wt.% except Al, 0–about 52. Digitised as for Fig. 7 (about 14,740 of the 18,343 masked pixels remain); plotted relative error equals |HQNN − Rietveld|/Rietveld to within 0.007:

| Phase | Pixels | Median rel. error | Share < 0.05 | Share < 0.10 | Share > 0.25 | ΣHQNN/ΣRietveld |
|---|---|---|---|---|---|---|
| LCO | 7,101 | 0.032 | 0.54 | 0.73 | 0.08 | 0.99 |
| LCO, bulk (Rietveld > 50 wt.%) | 6,672 | 0.023 | 0.58 | 0.77 | 0.04 | 1.00 |
| Graphite | 8,204 | 0.039 | 0.51 | 0.58 | 0.24 | 1.01 |
| Graphite, bulk (Rietveld > 50 wt.%) | 6,327 | 0.005 | 0.65 | 0.73 | 0.10 | 1.00 |
| Al | 2,833 | 0.28 | 0.09 | 0.18 | 0.54 | 0.87 |
| Cu | 3,912 | 0.165 | 0.32 | 0.40 | 0.37 | 1.02 |

**Figure 9 (p. 11).** Battery "normalised scale factor" maps, 3 × 4 panels, all colour scales 0.0–1.0. Digitised as above:

| Phase | Pixels | Median rel. error | Share < 0.05 | Share < 0.10 | Share > 0.25 | Share > 0.5 | ΣHQNN/ΣRietveld |
|---|---|---|---|---|---|---|---|
| LCO | 7,104 | 0.15 | 0.07 | 0.21 | 0.08 | 0.00 | 0.85 |
| Graphite | 8,195 | 0.20 | 0.04 | 0.11 | 0.42 | 0.27 | 0.73 |
| Al | 2,835 | 0.67 | 0.06 | 0.11 | 0.77 | 0.65 | 0.53 |
| Cu | 3,911 | 0.07 | 0.35 | 0.65 | 0.03 | 0.00 | 0.94 |

By eye, without any digitising: the Al relative-error panel of Fig. 9 is orange (0.6–0.8 on its colour bar) along the whole foil, and the HQNN Al panel is much darker than the Rietveld Al panel.

Reading uncertainty of the digitised tables: the shares and medians shift by a few hundredths with the choice of threshold and with the pixels hidden by the inset; the ΣHQNN/ΣRietveld ratios are good to about ±0.02.

Note added in Phase 7: Figs. 8 and 9 were sampled on a 220 × 220 grid, but the panels as printed show data pixels of exactly 4 image pixels, 219 across the detected panel, so one column was read twice. An independent re-reading on the exact 4-pixel grid (and of Fig. 7 on its 147-pixel grid) reproduced the three tables above to within 0.005 for every median and every ΣHQNN/ΣRietveld ratio and to within 0.04 for every share; the comparison is in `07_verification.md`.

## 4. Methods, as stated

- **Samples and data (pp. 6, 8–11).** Two XRD-CT datasets. SOFC: micro-monolithic cell [17], ESRF ID15A, 90 keV, 351 translations × 176 projections, reconstructed with "parallax-Net" [22], cropped to 147 × 147 pixels; 1505 points over 2θ = 1.62–12.88°, cropped to 2.50–4.69° and linearly interpolated to 64 bins. Battery: Panasonic CG-320B [23], DESY P07, 73.3 keV, 440 translations × 150 projections, filtered back projection, downscaled to 220 × 220; 680 points over 2θ = 1.79–4.70°, max-pooled to 64 bins.
- **Lists of samples and counts.** Abstract: "a three-phase solid oxide fuel cell containing ca. 10,000 patterns and a four-phase lithium-ion battery containing ca. 20,000 patterns". Sec. 2.4 (p. 5): "20,000 simulated calibration patterns and 18,343 experimental inference patterns". Sec. 3.2 (p. 8): "ca. 10,000 experimental powder diffraction patterns". Table 2: 7,879 patterns (SOFC mask) and 18,343 patterns (battery mask). Conclusions (p. 11): "over 38,000 combined simulated calibration and experimental patterns". Figures 7–9 show data for both samples; Figure 5 shows test metrics for the SOFC weight fractions only and Figure 6 for the battery scale factors only.
- **Circuit (p. 2).** Six qubits, two repetitions, 36 trainable parameters, ring CX; features are ⟨X⟩, ⟨Y⟩, ⟨Z⟩ on each qubit (18 values).
- **Classical heads (pp. 2–3).** Weight-fraction tower 18 → 64 → 64, then per-phase branches 64 → 64 → 64 → 32 → 1 with a softmax across phases; scale-factor tower 19 → 64 → 64 with the same branches and linear outputs.
- **Synthetic data (pp. 4–5).** 200,000 pre-training patterns per system; single-phase libraries split 80:20 before mixing; Poisson noise "with a randomly sampled photon count" and additive Gaussian noise; "no synthetic background term".
- **Noise-aware pre-training (p. 5).** Pauli error after each single-qubit gate with p = 5 × 10⁻⁴, depolarising Pauli error after each CX with p = 5 × 10⁻³, resampled every forward pass; "2000 sampled measurements per observable expectation value"; 10 epochs.
- **Hardware execution (pp. 5, 7).** 18 copies of the six-qubit circuit on disjoint qubit paths in one hardware circuit; four parts of 28 shots each; "2016 cumulative effective shots per diffraction pattern (18 × 28 × 4)". Backends: "The principal SOFC simulated calibration corpus was processed on ibm_boston, while ibm_kingston was used for the SOFC cross-backend calibration subset and experimental XRD-CT inference"; battery calibration and inference on ibm_kingston.
- **Head calibration (pp. 5–6).** Circuit frozen; heads retrained on hardware features of 20,000 simulated patterns (16,000/2,000/2,000); PMN statistics from the training subset; experimental patterns used for inference only.
- **Reference analysis (p. 7).** Mean pattern of each dataset refined with TOPAS v7 [24]; the maps in the top rows of Figs. 7–9 are labelled "Rietveld refinement".

**Left unstated, that a reader would need:**

1. How the 64-amplitude state is prepared on hardware: the circuit, its two-qubit gate count and depth after transpilation to a linear qubit path, and whether the pre-training noise model includes it.
2. How ⟨X⟩, ⟨Y⟩ and ⟨Z⟩, which need three measurement settings, share the 18 replicas and the 2016 shots, and so how many shots each expectation value rests on.
3. Device calibration data on the day (gate and readout errors), job identifiers and dates.
4. The per-pixel Rietveld analysis behind the reference maps: software, refined parameters, background, peak shape, preferred orientation, angular range, per-pixel agreement indices and uncertainties.
5. The definition of the "relative error" plotted in Figs. 7–9, and of R² and RMSE (and the unit of the "%") in Figs. 5–6.
6. How the scale factors are normalised to 0–1 for the targets and for the Rietveld maps.
7. How the experimental masks (7,879 and 18,343 pixels) were defined.
8. For the SOFC: the size and use of the "cross-backend calibration subset", and which processor's features the heads that produced Fig. 7 were trained on.
9. Test-set metrics for the battery weight fractions, and any test of the simulator-trained heads on hardware features before recalibration.
10. Any classical reference: the same heads trained on exactly computed features, on 18 classical features, or on the 64 bins.
11. Optimiser, loss, learning rate, batch size and seeds; the number of trained networks and whether results vary between them.

## 5. Supplementary material

None is referred to in the text and none was supplied. The arXiv listing has no ancillary files. No headline claim points to supplementary material.

## 6. Data and code availability

As stated (p. 12): code at https://github.com/FindenLtd/hqnn-xrdct; SOFC data at https://doi.org/10.5281/zenodo.19471226; battery data through the Battery Imaging Library at https://doi.org/10.5281/zenodo.17101569. In this run both Zenodo DOIs resolve at doi.org to zenodo.org record pages; neither the Zenodo records nor the GitHub repository could be opened (the run's network and repository policy did not allow those hosts), so their contents were not examined.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | A hybrid quantum neural network framework extracts weight fractions and scale factors from 1D powder patterns without iterative refinement. | Abstract; Sec. 2.1 | 2 |
| H2 | Noise-aware simulator pre-training plus fine-tuning on QPU features ensures stability against hardware decoherence. | Abstract; Sec. 2.3, 2.5; Conclusions | 2 |
| H3 | Practical utility is demonstrated by running the trained network on an IBM quantum computer on two experimental XRD-CT datasets (ca. 10,000 and ca. 20,000 patterns). | Abstract; Sec. 3.2, 3.3; Table 2 | 2 |
| H4 | The network reconstructs quantitative spatial phase maps in strong agreement with Rietveld refinement. | Abstract; Figs. 7–9 | 2 |
| H5 | The parametrised quantum circuit effectively encodes non-linear structural relationships, so that a lightweight MLP recovers weight fractions and scale factors. | Conclusions; Sec. 3.1 | 2 |
| H6 | First direct application of physical quantum hardware to large-scale, real-world experimental materials characterisation data. | Introduction, p. 2 | 2 |

The paper states that it does not claim superiority over classical methods in speed or accuracy (p. 2); no claim is tier 3.

## 8. Open questions

- Q-1 (p. 3 vs p. 5): Is the shot count 2016 (caption, text) or 2,048 (three boxes of the Fig. 2 graphic), and is pre-training done with 2000 (Sec. 2.3) or 2,048 (Fig. 2) shots?
- Q-2 (p. 8): Why do all four panels of Fig. 6 print the same R² = 0.943 and RMSE = 0.1% when their scatter differs visibly, and what is the unit of that RMSE?
- Q-3 (p. 7–8): Can R² = 0.963 and RMSE = 9.9 wt.% both hold for LSM on a variable bounded by 0 and 100?
- Q-4 (p. 8): Is the first panel of Fig. 5 LSM, mislabelled "LCO"?
- Q-5 (pp. 1, 8, 9): Why "ca. 10,000 patterns" for the SOFC when Table 2 gives 7,879?
- Q-6 (p. 7): Which processor's features trained the SOFC heads, given calibration on ibm_boston and inference on ibm_kingston?
- Q-7 (pp. 9–11): What are the actual distributions of the relative errors in Figs. 7–9, which the text describes as "below 5–10%", "well below 5%" and "slight"?
- Q-8 (p. 11): Do the Al and graphite scale-factor maps of Fig. 9 agree with Rietveld as the text says?
- Q-9 (p. 7): How good is the reference itself, with Rwp = 28.1% for the battery mean pattern and one Al and one Cu reflection in the window?
- Q-10 (pp. 2–7): What do the hardware features add to, or lose against, the same 18 quantities computed exactly on a classical computer? No such comparison appears.
- Q-11 (p. 1, p. 11): What shows that the noise-aware pre-training and the fine-tuning are what make the result stable? No ablation appears.
- Q-12 (pp. 5, 9): Sec. 2.3 gives about 2 hours for pre-training; Table 2 gives 9 h 09 min (SOFC) and 1 h 54 min (battery). What differs for the SOFC?
- Q-13 (p. 2): Do references [10] and [11] show what the sentence citing them says? Their titles suggest Hamiltonian learning and readout-error mitigation.
- Q-14 (p. 13): Reference [9] is cited to Nature Machine Intelligence 3.9, 786–792; is that the right record? Reference [11]'s title also looks altered.
- Q-15 (p. 2): Is there earlier work applying quantum hardware to experimental diffraction data that the "first" statement should be read against?
- Q-16 (p. 5): Sec. 2.5 says PMN standardises features "under randomly sampled noise levels" while Sec. 2.3 gives fixed error probabilities; which is it?

No text addressed to a reviewer or to an AI system was found in the paper or on the listing.
