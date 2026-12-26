# Extraction

## 1. Bibliographic header
- Title: A Hybrid Quantum Neural Network to Analyse Big Experimental Powder X-ray Diffraction Data
- Authors as printed: H. Dong, S.D.M. Jacques, M.Q. Hlatshwayo, E. Papoutsellis, K. Georgopoulos, A. M. Beale, A. Vamvakeros
- Venue: arXiv preprint (cond-mat.mtrl-sci; cs.LG), arXiv:2609.22376v1, submitted 17 Sep 2026. Public. 14 pages.
- Notices: the arXiv abstract page shows only v1, with no correction, withdrawal or comment (https://arxiv.org/abs/2609.22376v1). No ancillary files listed.

## 2. Abstract
"Quantitative analysis of experimental powder X-ray diffraction data remains challenging when evaluating complex multiphase materials and noisy measurements. We introduce a hybrid quantum neural network framework designed to extract quantitative parameters, such as phase weight fractions and scale factors, directly from one-dimensional powder diffraction patterns without iterative refinement. The model combines noise-aware classical simulator pre-training with fast downstream fine-tuning on quantum processing unit features, ensuring stability against hardware decoherence. We demonstrate the practical utility of this approach by deploying the trained network onto an IBM quantum computer to analyse experimental X-ray diffraction computed tomography datasets from a three-phase solid oxide fuel cell containing ca. 10,000 patterns and a four-phase lithium-ion battery containing ca. 20,000 patterns). The network successfully reconstructs quantitative spatial phase maps in strong agreement with classical Rietveld refinement, paving the way for using quantum computing hardware to analyse real-world materials characterisation data."

The arXiv listing abstract is the same.

## 3. Figures, tables, equations
- Fig. 1 (p.3): 6-qubit circuit, two repetitions of Rx, Ry, Rz and ring CNOT; X, Y, Z readout.
- Fig. 2 (p.3): four-stage workflow. Boxes give "2,048 effective shots"; the caption gives 2016.
- Fig. 3 (p.4): architecture; 64 bins, 18 features, two classical heads, pattern maximum to the scale-factor head only.
- Table 1 (p.4): lattice-parameter and crystallite-size ranges.
- Eq. 1 (p.4): mixture sum. Eq. 2 (p.5): weight fraction from scale factor, volume, mass. Eq. 3 (p.5): post-measurement normalisation. Eq. 4 (p.6): L2 normalisation.
- Fig. 4 (p.7): Rietveld fits to the mean patterns; Rwp 13.6 % (SOFC), 28.1 % (battery) in text. In the battery window Al and Cu have one tick each.
- Fig. 5 (p.8): SOFC simulated test, wt%. Titles: "LCO" R2=0.963 RMSE=9.9 %; "YSZ" 0.968, 6.2 %; "NiO" 0.895, 7.4 %. The text assigns the first panel to LSM.
- Fig. 6 (p.8): battery simulated test, scale factor on 0-1 axes. All four titles: R2=0.943, RMSE=0.1 %. Point clouds differ visibly (Cu tight, graphite wide). Al has a horizontal run of points near 0.82.
- Table 2 (p.9): pre-training 9 h 09 min (SOFC), 1 h 54 min (battery); QPU 47 min 13 s, 64 min; head retraining 2 min 24 s, 9.45 s, 33 s; prediction 1.3 ms (7,879 patterns), 14.0 ms (18,343).
- Fig. 7 (p.10): SOFC wt% maps (Rietveld, HQNN, relative error). Values obtained by inverting the colour scale of the embedded image (about ±1 colour step): median relative error LSM 0.11, YSZ 0.06, NiO 0.05; fraction of pixels above 0.10: 0.55, 0.24, 0.13. Median wt%: YSZ 43.4 (Rietveld) vs 45.4 (HQNN), NiO 57.1 vs 54.6.
- Fig. 8 (p.10): battery wt% maps. Median relative error on non-zero support: LCO 0.03, graphite 0.04, Al 0.28, Cu 0.16; fraction of pixels above 0.05: 0.45, 0.48, 0.90, 0.68; above 0.10: 0.26, 0.41, 0.80, 0.60.
- Fig. 9 (p.11): battery scale-factor maps. Median relative error: LCO 0.15, graphite 0.19, Al 0.67, Cu 0.07. Median Al value: 0.57 (Rietveld) vs 0.18 (HQNN).

## 4. Methods (as stated)
- Network: 6 qubits, 2 layers, 36 trainable parameters; 18 observables; amplitude encoding of 64 values (pp.2-6).
- Synthetic data: 200,000 patterns for pre-training; 20,000 for hardware calibration split 16,000/2,000/2,000; pure-phase libraries "randomly divided 80:20 before mixture construction" (p.5). Poisson and Gaussian noise; no background.
- Noise: Pauli errors p1q = 5e-4, p2q = 5e-3; 2000 sampled measurements per observable in pre-training (p.5).
- Hardware: 18 replicas x 28 shots x 4 parts = 2016 (p.5); ibm_boston and ibm_kingston (p.7).
- SOFC data: ESRF ID15A, 90 keV, 351 translations, 176 angles, 147x147 pixels, parallax-Net reconstruction. Battery: DESY P07, 73.3 keV, 440 translations, 150 angles, 220x220 (p.6).
- Sample lists: abstract, "three-phase solid oxide fuel cell ... ca. 10,000 patterns" and "four-phase lithium-ion battery ... ca. 20,000"; methods, a micro-monolithic SOFC and a Panasonic CG-320B cell, one slice each; results, LSM/YSZ/NiO and LCO/graphite/Al/Cu; conclusion, the same two devices. Figures show both.
- Not stated: how experimental intensities and Rietveld scale factors are put on the 0-1 scale of the training targets; pixel mask; definition of relative error; how quantum gate parameters were optimised; state-preparation circuit and its depth; any classical baseline or ablation.

## 5. Supplementary material
None supplied; the text refers to none.

## 6. Data and code availability
Code at https://github.com/FindenLtd/hqnn-xrdct (opened in this run); data at Zenodo 10.5281/zenodo.19471226 and 10.5281/zenodo.17101569 (not reachable from this run).

## 7. Headline claims
| Claim | Location | Tier |
|---|---|---|
| Framework extracts parameters without iterative refinement | Abstract | 2 |
| Stability against hardware decoherence | Abstract | 2 |
| Practical utility shown by deployment on a QPU | Abstract | 2 |
| Deployed to analyse both datasets | Abstract, Conclusions | 2 |
| Maps in strong agreement with Rietveld | Abstract | 2 |
| SOFC domains resolved | Sec. 3.2 | 1 |
| Scale-factor maps track Rietveld | Sec. 3.3, Conclusions | 2 |
| Circuit encodes structure; MLP recovers quantities | Conclusions | 2 |
| Evidence towards utility of physical quantum processors | Conclusions | 3 |
| First direct application to large-scale experimental data | Introduction | 2 |

## 8. Open questions
- Q-1: Can Fig. 5's R2/RMSE pairs hold for variables confined to 0-100 %? (p.8)
- Q-2: Why is the first SOFC panel labelled LCO? (p.8)
- Q-3: Why are all four R2 and RMSE values in Fig. 6 identical, and in what unit is "0.1%"? (p.8)
- Q-4: Do the error maps support "well below 5%" and "good agreement" for scale factors? (pp.9-11)
- Q-5: What do the quantum features add over a classical network on the 64 bins? (throughout)
- Q-6: Is the shot number 2000, 2016 or 2048? (pp.3,5)
- Q-7: Is pre-training about 2 h or 9 h 09 min? (pp.5,9)
- Q-8: Does the released code split pure-phase libraries before mixing? (p.5)
- Q-9: Do refs. [10, 11, 14, 9] support their sentences? (pp.1-2)
- No text addressed to a reviewer or AI system was found.
