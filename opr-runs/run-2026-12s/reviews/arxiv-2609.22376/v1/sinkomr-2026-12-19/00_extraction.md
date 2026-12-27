# Phase 0: Extraction

Page numbers are PDF pages (the paper is 14 pages). Everything below is a map of where evidence is; nothing here is a judgement.

## 1. Bibliographic header

- **Title:** A Hybrid Quantum Neural Network to Analyse Big Experimental Powder X-ray Diffraction Data
- **Authors as printed:** H. Dong, S. D. M. Jacques, M. Q. Hlatshwayo, E. Papoutsellis, K. Georgopoulos, A. M. Beale, A. Vamvakeros
- **Venue:** arXiv preprint, cond-mat.mtrl-sci (cross-list cs.LG); page header "Preprint"
- **Identifier:** arXiv:2609.22376; **version reviewed:** v1, submitted 17 Sep 2026 (PDF read 2026-12-19)
- **Publicly available:** yes (https://arxiv.org/abs/2609.22376v1)
- **Notices:** the arXiv abstract page (https://arxiv.org/abs/2609.22376v1) was fetched. It shows one version (v1), no comments or journal reference, no ancillary files, and no correction, expression of concern or retraction notice.

## 2. Abstract (verbatim)

The abstract in the PDF and the abstract on the arXiv listing are word for word the same (including the stray closing parenthesis after "20,000 patterns").

> Quantitative analysis of experimental powder X-ray diffraction data remains challenging when evaluating complex multiphase materials and noisy measurements. We introduce a hybrid quantum neural network framework designed to extract quantitative parameters, such as phase weight fractions and scale factors, directly from one-dimensional powder diffraction patterns without iterative refinement. The model combines noise-aware classical simulator pre-training with fast downstream fine-tuning on quantum processing unit features, ensuring stability against hardware decoherence. We demonstrate the practical utility of this approach by deploying the trained network onto an IBM quantum computer to analyse experimental X-ray diffraction computed tomography datasets from a three-phase solid oxide fuel cell containing ca. 10,000 patterns and a four-phase lithium-ion battery containing ca. 20,000 patterns). The network successfully reconstructs quantitative spatial phase maps in strong agreement with classical Rietveld refinement, paving the way for using quantum computing hardware to analyse real-world materials characterisation data.

## 3. Figures, tables and equations

**Fig. 1 (p. 3).** Circuit: 6 qubits, 2 repetitions of Rx-Ry-Rz on every qubit then a CX ring; ⟨X,Y,Z⟩ read at the end. No state-preparation (amplitude-encoding) block is drawn. Parameters: 36 (stated p. 2).

**Fig. 2 (p. 3).** Four-stage workflow. Boxes read "2,048 effective shots" (stages 1, 2, 4); the caption and Sec. 2.4 give 504 effective shots per part, 2016 cumulative per pattern (18 replicas × 28 physical shots × 4 parts). Sec. 2.3 gives 2000 shots per observable for pre-training. Caption: 200,000 simulated patterns for pre-training; 20,000 simulated calibration patterns split 16,000/2,000/2,000; PMN statistics from the training split only.

**Fig. 3 (p. 4).** Architecture: 64-bin pattern → L2-normalised → amplitude-encoded into 6 qubits → 18 features → fixed post-measurement normalisation (PMN) → dual-head MLP (softmax weight-fraction head; scale-factor head also takes the classical pattern maximum).

**Table 1 (p. 4).** Parameter ranges of the synthetic single-phase libraries (a, c, crystallite size). Battery: LCO a 2.815–2.820 Å, c 14.160–14.210 Å; graphite a 2.450–2.460, c 6.680–6.750; Al a 4.045–4.065; Cu a 3.615–3.625; crystallite size 100–1000 nm for all four. SOFC: LSM a 5.480–5.550, c 13.350–13.410; YSZ a 3.590–3.615, c 5.150–5.200; NiO a 4.155–4.205; crystallite size 100–500 nm. Not stated: how the ranges relate to the Rietveld-refined values (text, p. 7: the structural parameters from the mean-pattern refinements "as baseline targets").

**Eq. (1) (p. 4):** I_mix(2θ) = Σ m_i I_i(2θ). **Eq. (2) (p. 5):** w_i = m_i s_i V_i M_i / Σ_j m_j s_j V_j M_j. **Eq. (3) (p. 5):** PMN, q̃ = (q − μ)/max(σ, ε), ε = 10⁻⁵. **Eq. (4) (p. 6):** x̂ = x/(‖x‖₂ + ε).

**Fig. 4 (p. 7).** Rietveld fits of the mean XRD-CT pattern (TOPAS v7): SOFC R_wp = 13.6 % (text), Li-ion R_wp = 28.1 % (text). SOFC window 2θ ≈ 2.5–4.7°; battery window ≈ 2.0–4.7° (axis starts at ≈1.8–2.0°). The caption lists battery phases as Al, LCO, graphite, Cu. In the battery panel the strongest peaks are at ≈2.05° and ≈4.65°, and the difference curve is visibly largest at ≈2.05° and ≈4.65° (read from the p. 7 render).

**Fig. 5 (p. 8).** HQNN weight-fraction prediction vs target on the held-out synthetic SOFC test set (2,000 patterns). Printed: first panel titled "LCO", R² = 0.963, RMSE = 9.9 %; YSZ R² = 0.968, RMSE = 6.2 %; NiO R² = 0.895, RMSE = 7.4 %. The text (p. 7) gives the same numbers and calls the first phase LSM. Many points sit at 0 and 100 wt.%.

**Fig. 6 (p. 8).** HQNN scale-factor prediction vs target on the held-out synthetic battery test set. All four panels (LCO, graphite, Al, Cu) print "R2=0.943, RMSE=0.1%". The scatter differs visibly between panels: Cu is tightest (spread about ±0.05 on the 0–1 axes, read from the plot at 1200 px width, ±0.02), graphite widest (spread up to ±0.3 for part of the points). Al predictions plateau near 0.82 for targets 0.7–1.0.

**Table 2 (p. 9).** Timings. Pre-training 200k patterns: SOFC 9 h 09 min; battery 1 h 54 min (shared dual-head). QPU feature acquisition (20k simulated + experimental): SOFC 47 min 13 s; battery 64 min. Head retraining: 2 min 24 s (SOFC WT), 9.45 s (battery WT), 33 s (battery SF). Head inference: 1.3 ms for 7,879 SOFC patterns; 14.0 ms for 18,343 battery patterns. Caption: queueing, local compilation and result download excluded. Text p. 5: battery compile and submission took ≈ 6 h; 38,343 patterns run in 64 min.

**Fig. 7 (p. 10), SOFC weight-fraction maps** (147 × 147 grid; 7,879 masked patterns). Rows: Rietveld, HQNN, relative error; columns LSM, YSZ, NiO. Colour scales: LSM 0–100, YSZ 0–100, NiO 0–≈63 wt.%; error 0–1.

**Fig. 8 (p. 10), battery weight-fraction maps** (220 × 220 grid; 18,343 masked patterns). Columns LCO, graphite, Al (scale 0–≈52), Cu; error 0–1.

**Fig. 9 (p. 11), battery normalised scale-factor maps.** Same layout; scales 0–1. The text gives no definition of the normalisation.

**Values read off Figs. 7–9.** I extracted the embedded images from the PDF (1000 ppi-class raster, far above the 300 dpi required) and inverted each panel's colourbar pixel by pixel (script in the work folder, not part of the review). Pixels were sampled at data-pixel centres, the enlarged inset circle and red outlines were excluded, and the mask is "Rietveld value > 2 % of the colour scale". Check: the relative error recomputed from the Rietveld and HQNN rows reproduces the statistics of the plotted error row to within about 0.01 (for example battery Al scale factor, median 0.674 recomputed vs 0.669 plotted). Changing the mask threshold from 2 % to 10 % of full scale moved no median by more than 0.002. Colour quantisation gives about ±0.5 % of full scale per pixel. The values below are "median |HQNN − Rietveld| / Rietveld" and the fraction of masked pixels with relative error under 10 %:

| Map | n pixels | median rel. error | fraction < 10 % | fraction > 30 % | mean (HQNN − Rietveld) |
|---|---|---|---|---|---|
| Fig. 7 LSM | 969 | 0.116 | 0.44 | 0.14 | +0.1 wt.% |
| Fig. 7 YSZ | 6242 | 0.062 | 0.75 | 0.02 | +0.7 wt.% |
| Fig. 7 NiO | 5785 | 0.046 | 0.87 | 0.04 | −0.8 wt.% |
| Fig. 8 LCO WF | 6710 | 0.036 | 0.73 (0.55 below 5 %) | 0.05 | −0.6 wt.% |
| Fig. 8 graphite WF | 7663 | 0.041 | 0.58 (0.51 below 5 %) | 0.20 | +1.0 wt.% |
| Fig. 8 Al WF | 2709 | 0.286 | 0.19 | 0.48 | −2.7 wt.% |
| Fig. 8 Cu WF | 3683 | 0.163 | 0.41 | 0.30 | +1.0 wt.% |
| Fig. 9 LCO SF | 6709 | 0.151 | 0.21 | 0.06 | −0.07 |
| Fig. 9 graphite SF | 7649 | 0.197 | 0.11 | 0.38 | −0.14 |
| Fig. 9 Al SF | 2710 | 0.674 | 0.12 | 0.75 | −0.26 (Rietveld mean 0.56) |
| Fig. 9 Cu SF | 3680 | 0.074 | 0.66 | 0.02 | −0.02 |

## 4. Methods (as stated)

**Samples and datasets.**
- Abstract: "a three-phase solid oxide fuel cell containing ca. 10,000 patterns and a four-phase lithium-ion battery containing ca. 20,000 patterns". Sec. 3.2 (p. 8): "ca. 10,000 experimental powder diffraction patterns"; Table 2 (p. 9): 7,879 patterns inside the SOFC mask; Sec. 2.6.1 (p. 6): reconstruction cropped to 147 × 147 pixels (21,609 pixels). Battery: 18,343 masked patterns (p. 5, Table 2) of a 220 × 220 reconstruction (48,400 pixels). Conclusion (p. 11): "over 38,000 combined simulated calibration and experimental patterns" (battery only: 20,000 + 18,343 = 38,343).
- One XRD-CT slice per device (p. 6): SOFC "micro-monolithic" cell [17], ESRF ID15A, 90 keV, 40 × 20 µm beam, Pilatus3 X CdTe 2M, 20 ms per point, 351 translation steps (20 µm), 176 angles over 0–180°, CeO2 calibration, 10 % trimmed-mean outlier filter, parallax-Net reconstruction [22]. Battery: Panasonic CG-320B pin-type cell [23], DESY P07, 73.3 keV, 20 × 3 µm beam, Eiger CdTe 4M, 20 ms per point, 440 translation steps (10 µm), 150 angles over 0–180°, CeO2 calibration, 20 % trimmed mean filter, filtered back projection, downscaled to 220 × 220. Open-circuit voltage; SOFC at ambient conditions.
- Phases: SOFC LSM, YSZ, NiO (three); battery LCO, graphite, Al, Cu (four). The battery data are cited as the Battery Imaging Library [23]; the SOFC to [17]. The paper does not say whether these slices were first reported in [17] and [23] or are new here.

**Synthetic data (pp. 3–5).** Single-phase libraries with uniformly sampled a, c and crystallite size (Table 1), 80:20 split of the pure-phase libraries before mixing; mixtures by Eq. (1) with phase counts 1–4 at p = 0.05/0.60/0.30/0.05 (battery) or 1–3 at 0.15/0.70/0.15 (SOFC hardware-calibration set); first phase m ~ U(0.10,1.00), later phases U(0.02,1.00) with p = 0.75 or U(0,0.02) with p = 0.25; weight-fraction labels from Eq. (2); Poisson noise with a random photon count plus additive Gaussian noise; "no synthetic background term was added to the final hardware-calibration datasets". Pattern grids: battery 1.785–4.698° max-pooled to 64 bins; SOFC 2.50–4.70° resampled to 64 bins (p. 4); then Sec. 2.7 (p. 6): SOFC cropped 2.50–4.69° (294 library grid points, indices 33–326), linearly interpolated at 64 positions; battery 680 points in 64 groups of ≈10.6, maximum kept. Each vector L2-normalised before amplitude encoding; the pre-normalisation maximum is kept for the scale-factor tower.

**Model and training (pp. 2, 5).** 6-qubit variational circuit, 36 parameters; Pauli expectation values ⟨X⟩, ⟨Y⟩, ⟨Z⟩ on each qubit give 18 features; weight-fraction tower 18 → 64 → 64 → phase branches (64 → 64 → 64 → 32 → 1) with softmax; scale-factor tower 19 → 64 → 64 → branches, linear outputs. Pre-training in simulation: stochastic Pauli errors after each single-qubit gate (p1q = 5 × 10⁻⁴) and depolarising error after each CX (p2q = 5 × 10⁻³), 2000 shots per observable, 200,000 patterns, 10 epochs, ≈ 2 h (Sec. 2.3) versus 9 h 09 min (SOFC) and 1 h 54 min (battery) in Table 2. Optimiser, learning rate, loss, batch size, seeds, initialisation: not stated.

**Hardware (pp. 5–7).** 18 copies of the 6-qubit circuit on disjoint qubit paths in one circuit; 28 physical shots per replica in each of four "statistically independent parts"; 2016 pooled effective shots per pattern; Qiskit Runtime; local calibration-aware transpilation; backends ibm_boston (principal SOFC simulated calibration corpus) and ibm_kingston (SOFC cross-backend calibration subset and SOFC experimental inference; battery calibration and experimental inference). Stage 3: quantum circuit frozen; PMN statistics from the 16,000-pattern training split; only classical head weights retrained; experimental patterns not used for fitting.

**Rietveld reference (p. 7 and Figs. 7–9).** TOPAS v7 [24] refinement of the mean XRD-CT pattern (Fig. 4). The pixel-by-pixel Rietveld refinement that produces the "Rietveld" maps in Figs. 7–9 is not described anywhere in the text.

**Unstated, that a reader would need:**
- how the amplitude-encoded state is prepared on hardware (circuit, CX count, transpiled depth) and whether the pre-training noise model includes it;
- how ⟨X⟩, ⟨Y⟩ and ⟨Z⟩ on the same qubit are obtained from 28-shot measurements (separate measurement-basis circuits or not), and how the 2016 effective shots divide between bases;
- the number of patterns in the SOFC "cross-backend" subset and which backend's features the SOFC maps and Fig. 5 use;
- the per-pixel Rietveld procedure (refined parameters, constraints, starting values, how scale factors map to weight fractions, mask definition);
- the definition of "normalised effective scale factor" and the normalisation used for Rietveld and HQNN in Fig. 9;
- the treatment of experimental background, and any change from the "no synthetic background" training set;
- classical baselines (an MLP on the 64-bin pattern, on an 18-component compression such as PCA, on a noiseless simulation of the same circuit); repeat runs, uncertainty of any reported number;
- the loss, optimiser and hyper-parameters; the distribution of true weight fractions in the test sets;
- which data and code were used for Figs. 7–9 (both repositories were not accessible from this environment; see section 6).

## 5. Supplementary material

None supplied. The text refers to no supplementary file. The arXiv listing has no ancillary files, and the paper has no published version yet. Nothing was searched for beyond that.

## 6. Data and code availability (as stated, p. 12)

Code: github.com/FindenLtd/hqnn-xrdct. Data: SOFC at doi:10.5281/zenodo.19471226; battery through the Battery Imaging Library, doi:10.5281/zenodo.17101569. The GitHub page returned HTTP 403 and zenodo.org was blocked by this environment's network policy, so neither was opened. Whether the hardware-measured features and the Rietveld maps are deposited cannot be checked from the paper.

## 7. Headline claims

| # | Claim (verbatim, trimmed) | Location | Tier |
|---|---|---|---|
| H-1 | "extract quantitative parameters, such as phase weight fractions and scale factors, directly from one-dimensional powder diffraction patterns without iterative refinement" | Abstract | 2 |
| H-2 | "The model combines noise-aware classical simulator pre-training with fast downstream fine-tuning on quantum processing unit features, ensuring stability against hardware decoherence." | Abstract | 2 |
| H-3 | "deploying the trained network onto an IBM quantum computer to analyse experimental X-ray diffraction computed tomography datasets" | Abstract | 2 |
| H-4 | "The network successfully reconstructs quantitative spatial phase maps in strong agreement with classical Rietveld refinement" | Abstract | 2 |
| H-5 | "it represents the first direct application of physical quantum computing hardware to large-scale, real-world experimental materials characterisation data" | Sec. 1, p. 2 | 2 |
| H-6 | "These results confirm that the 18-dimensional QNN feature vector reliably preserves subtle compositional diffraction signatures despite physical backend decoherence, shot noise, and gate infidelities" | Sec. 3.1, p. 7 | 2 |
| H-7 | "The parametrised quantum circuit effectively encodes non-linear structural relationships" | Sec. 4, p. 11 | 2 |
| H-8 | "underscoring the practical throughput of the hybrid approach for large-scale XRD-CT data evaluation" | Sec. 3.1, p. 8 | 2 |
| H-9 | "contemporary quantum hardware is already capable of executing quantitative parameter extraction on real experimental imaging streams" | Sec. 1, p. 2 | 2 |
| H-10 | "paving the way for using quantum computing hardware to analyse real-world materials characterisation data" | Abstract | 1 |
| H-11 | "avoids the computational burden of real-time backend error mapping while maintaining stability against experimental noise" | Sec. 4, p. 11 | 2 |

## 8. Open questions

- Q-1 (p. 8, Fig. 6; p. 7): all four battery scale-factor panels print R² = 0.943 and RMSE = 0.1 %, yet their scatter differs visibly. How can R² be identical to three digits, and how can RMSE be 0.1 % on a 0–1 scale where the scatter is several hundredths?
- Q-2 (p. 8, Fig. 5): can R² = 0.963 and RMSE = 9.9 wt.% hold together for a target bounded in 0–100 wt.%? (That pair implies a target standard deviation of ≈ 51 wt.%.)
- Q-3 (p. 8, Fig. 5): the first panel is titled "LCO", but the SOFC has no LCO; the text says LSM.
- Q-4 (pp. 3, 5, 6; Fig. 2): the shot count is 2048 in Fig. 2, 2000 in Sec. 2.3 and 2016 in Sec. 2.4 and the caption. Which was used where?
- Q-5 (p. 6, Fig. 1, Fig. 3): how is the 64-amplitude state loaded on a 6-qubit device, and is its cost in the noise model? Fig. 1 shows no state-preparation block.
- Q-6 (p. 2): how are ⟨X⟩, ⟨Y⟩ and ⟨Z⟩ of every qubit obtained from the same state with the stated 28 shots per replica?
- Q-7 (pp. 5–7): are the SOFC features used for the maps from ibm_boston or ibm_kingston, and how large is the "cross-backend subset"?
- Q-8: is there a classical baseline or a noiseless simulation of the same circuit, so that the contribution of the quantum features can be separated from the classical head?
- Q-9 (p. 8–10): the text says relative errors are "below 5–10%" and "well below 5%" in the bulk; Figs. 7–9 colour scales (0–1) cannot show 5 %, and no number is given. What are the actual statistics?
- Q-10 (p. 11, Fig. 9): the Al scale-factor error map is orange (≈ 0.5–0.8) along the whole foil, not only at its edges. Is the Al scale-factor result "closely track" Rietveld?
- Q-11 (p. 7, Fig. 4): the battery R_wp is 28.1 %. How good a reference is Rietveld refinement for the battery slice?
- Q-12 (p. 9): Table 2 gives inference time without the QPU acquisition step, which for each pattern takes about 0.1 s of QPU time plus compilation. What is the end-to-end time?
- Q-13 (abstract, p. 8–9): "ca. 10,000" SOFC patterns versus 7,879 in the mask; "ca. 20,000" battery versus 18,343.
- Q-14 (p. 6): were the experimental slices first reported in [17] and [23], and how was the per-pixel Rietveld reference made?
- Q-15 (p. 4): is the "scale factor" in Eq. (2) the Rietveld scale factor of the experimental maps, and how is the "normalised effective scale factor" in Figs. 6 and 9 defined?
- Q-16 (pp. 2–3, 6): was the experimental background removed before encoding, given that the training patterns carry no background term?
- Q-17 (Sec. 2.3 vs Table 2): pre-training "approximately 2 hours" versus 9 h 09 min (SOFC).
