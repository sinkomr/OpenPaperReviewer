# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** A Hybrid Quantum Neural Network to Analyse Big Experimental Powder X-ray Diffraction Data
- **Authors as printed:** H. Dong, S. D.M. Jacques, M. Q. Hlatshwayo, E. Papoutsellis, K. Georgopoulos, A. M. Beale, A. Vamvakeros
- **Venue:** arXiv preprint, arXiv:2609.22376v1 [cond-mat.mtrl-sci], submitted 17 Sep 2026; 14 pages; public.
- **Notices:** the arXiv landing page (read 2026-12-22) shows one version, no comment, no withdrawal or correction, and no ancillary files.

## 2. Abstract (verbatim)

"Quantitative analysis of experimental powder X-ray diffraction data remains challenging when evaluating complex multiphase materials and noisy measurements. We introduce a hybrid quantum neural network framework designed to extract quantitative parameters, such as phase weight fractions and scale factors, directly from one-dimensional powder diffraction patterns without iterative refinement. The model combines noise-aware classical simulator pre-training with fast downstream fine-tuning on quantum processing unit features, ensuring stability against hardware decoherence. We demonstrate the practical utility of this approach by deploying the trained network onto an IBM quantum computer to analyse experimental X-ray diffraction computed tomography datasets from a three-phase solid oxide fuel cell containing ca. 10,000 patterns and a four-phase lithium-ion battery containing ca. 20,000 patterns). The network successfully reconstructs quantitative spatial phase maps in strong agreement with classical Rietveld refinement, paving the way for using quantum computing hardware to analyse real-world materials characterisation data."

The abstract on the arXiv listing is the same.

## 3. Figures, tables and equations

Pixel digitisation. Figs. 7-9 are embedded as lossless images (3395 x 2925, 4587 x 2925 and 4582 x 2925 px; 866-1003 dpi). Each map panel is 876 x 876 px and shows a 147 x 147 (SOFC) or 220 x 220 (battery) grid, so each map pixel covers about 6 x 6 or 4 x 4 image px. The centre of every map pixel was matched to the nearest of the 256 colours of the inferno map, scaled by the printed colour bar (YSZ and LSM 0-100, NiO 0-63, Al 0-52, others 0-100 wt%; scale factors 0-1). Pixels under the magnified inset and the red annotations were left out. Reading uncertainty: about 1/256 of the colour bar (0.2-0.4 wt%, 0.004 in scale factor), plus saturation of the relative-error panels at 1.0. Cross-check: the median |HQNN - Rietveld|/Rietveld computed from rows 1 and 2 agrees with the median read directly from the printed error maps in row 3 to within 0.01 for all 11 phase maps.

- **Fig. 1 (p. 3):** 6-qubit circuit, two repetitions of Rx, Ry, Rz and a CNOT ring, then X, Y, Z readout. The amplitude-encoding (state-preparation) step is not drawn.
- **Fig. 2 (p. 3):** workflow. Caption: "A separate calibration set of 20,000 simulated patterns"; 16,000/2,000/2,000 split; 504 effective shots per part, 2016 in total.
- **Fig. 3 (p. 4):** architecture: 64 bins, amplitude encoding, 18 features, two MLP heads.
- **Table 1 (p. 4):** lattice-parameter and crystallite-size ranges of the single-phase libraries.
- **Eq. 1 (p. 4), Eq. 2 (p. 5), Eq. 3 (p. 5), Eq. 4 (p. 6):** mixture; weight fraction from s, V, M; fixed post-measurement normalisation; L2 normalisation.
- **Fig. 4 (p. 7):** Rietveld fits to the mean pattern of each scan; text gives Rwp = 13.6% (SOFC) and 28.1% (battery). In the battery window Al and Cu each have one reflection. An observed peak near 2.35 degrees has no tick mark or calculated intensity.
- **Fig. 5 (p. 8):** SOFC held-out synthetic weight fractions, 0-100 wt% axes. Printed R2/RMSE: 0.963/9.9%, 0.968/6.2%, 0.895/7.4%. The first panel is titled "LCO"; caption and text say LSM.
- **Fig. 6 (p. 8):** battery held-out synthetic scale factors, axes 0-1. All four panels are labelled "R2=0.943, RMSE=0.1%". Scatter differs visibly between panels. RMS distance of the coloured pixels from the diagonal, corner clusters left out (overplotting makes this a rough measure): LCO 0.11, graphite 0.21, Al 0.16, Cu 0.07.
- **Table 2 (p. 9):** times. QPU 47 min 13 s (SOFC), 64 min (battery). Heads evaluated on 7,879 (SOFC) and 18,343 (battery) patterns. Caption excludes queueing, compilation and download.
- **Fig. 7 (p. 10):** SOFC weight-fraction maps (Rietveld, HQNN, relative error). Digitised, 6,616 sample pixels outside the inset:

| Phase | Pixels non-zero in Rietveld | Pixels where only one of the two maps is non-zero | Median relative error | Share below 10% | R2 of HQNN against Rietveld |
|---|---|---|---|---|---|
| LSM | 1,036 | 0 | 0.12 | 0.44 | 0.90 |
| YSZ | 6,603 | 0 | 0.06 | 0.74 | 0.48 |
| NiO | 6,111 | 0 | 0.05 | 0.86 | 0.84 |

  Mean YSZ against distance from the outer edge: at 2-3 pixels in, Rietveld 52.0, HQNN 44.3 wt%; deeper than 8 pixels (n = 3,844), Rietveld 42.7, HQNN 44.8 wt%. In that bulk region the spread (SD) of Rietveld is 2.4 wt%, the RMSE of HQNN 3.2 wt%, the correlation 0.46.
- **Fig. 8 (p. 10):** battery weight-fraction maps. Digitised, 15,017 sample pixels; 7,593 contain one phase only, 7,414 two, 10 three:

| Phase | Pixels non-zero in Rietveld | Pixels where only one map is non-zero | Pixels with two or more phases | Median relative error in those | Share of those below 5% | R2 in those |
|---|---|---|---|---|---|---|
| LCO | 7,241 | 0 | 4,373 | 0.09 | 0.26 | 0.57 |
| Graphite | 8,351 | 0 | 4,543 | 0.21 | 0.11 | 0.53 |
| Al | 2,891 | 0 | 2,891 | 0.28 | 0.10 | 0.16 |
| Cu | 3,968 | 0 | 3,051 | 0.24 | 0.12 | 0.34 |

  In every one-phase pixel both maps read 100 wt%. 1,492 pixels hold LCO and graphite together, in both maps.
- **Fig. 9 (p. 11):** battery scale-factor maps. Digitised:

| Phase | Mean Rietveld | Mean HQNN | Median relative error | Share above 10% | Correlation | R2 |
|---|---|---|---|---|---|---|
| LCO | 0.45 | 0.38 | 0.15 | 0.79 | 0.98 | 0.80 |
| Graphite | 0.50 | 0.37 | 0.20 | 0.89 | 0.81 | 0.23 |
| Al | 0.57 | 0.30 | 0.67 | 0.88 | 0.75 | -2.6 |
| Cu | 0.39 | 0.37 | 0.07 | 0.34 | 0.99 | 0.96 |

  Pixels holding one electrode phase only: median relative error 0.16 (LCO, n = 2,874) and 0.15 (graphite, n = 3,807). Graphite in pixels shared with Cu: 0.51 (n = 3,052).

## 4. Methods

- **Samples, wherever listed:** abstract: "a three-phase solid oxide fuel cell containing ca. 10,000 patterns and a four-phase lithium-ion battery containing ca. 20,000 patterns"; Sec. 2.6 (p. 6): micro-monolithic SOFC, ID15A, 147 x 147 px map; Panasonic CG-320B pin battery, P07, 220 x 220 px map; Table 2 (p. 9): 7,879 and 18,343 patterns; conclusions (p. 11): "over 38,000 combined simulated calibration and experimental patterns". One scan of one object for each system. Figures show SOFC weight fractions (synthetic and experimental), battery scale factors (synthetic and experimental) and battery weight fractions (experimental only).
- **Synthetic data (pp. 3-5):** single-phase libraries, mixtures by Eq. 1, Poisson and Gaussian noise, no background, 200,000 patterns.
- **Input (pp. 5-6):** 2theta window of about 2.2 degrees (SOFC, interpolated) or 2.9 degrees (battery, max-pooled) to 64 bins; L2 norm.
- **Pre-training (p. 5):** Pauli errors after ansatz gates, p1q = 5e-4, p2q = 5e-3; 2000 shots; 10 epochs.
- **Hardware (pp. 5-7):** 18 replicas x 28 shots x 4 parts; ibm_boston for the main SOFC calibration corpus, ibm_kingston for an SOFC cross-backend subset, all experimental patterns and all battery patterns.
- **Heads (p. 5):** circuit frozen, heads retrained on 16,000 patterns.
- **Reference (p. 7):** TOPAS v7 Rietveld.
- **Released code (public repository named on p. 12, read at commit f2f183b, 21 Oct 2026, five weeks after v1):** training, compilation, submission and head-retraining scripts. The two dataset files are Git LFS pointers whose content could not be fetched here. No script writes the published maps.

**Left unstated:** how the per-pixel Rietveld maps were refined (free parameters, background, texture, thresholds); how pixels come to read exactly zero in either map; the size of the SOFC cross-backend subset and which head was used for the SOFC maps; synthetic test scores for battery weight fractions and SOFC scale factors; any numerical summary for the experimental maps; any comparison without the quantum circuit, with an untrained circuit, or between simulator and hardware features; depth of the compiled circuit; uncertainty on any metric.

## 5. Supplementary material

None supplied, and the main text refers to none.

## 6. Data and code availability

Code on GitHub (FindenLtd/hqnn-xrdct); SOFC data at Zenodo 19471226; battery data at Zenodo 17101569. Zenodo could not be reached from this environment.

## 7. Headline claims

1. Patterns are quantified without iterative refinement (abstract) - tier 1 (A-05)
2. The trained network ran on an IBM quantum computer on experimental XRD-CT data (abstract) - tier 2 (B-01)
3. The training scheme ensures stability against decoherence (abstract) - tier 2 (B-04)
4. Maps agree strongly with Rietveld (abstract) - tier 2 (D-01)
5. Practical utility is demonstrated (abstract) - tier 2 (E-03)
6. Quantum devices can execute quantitative parameter extraction (conclusions) - tier 2 (E-05)

## 8. Open questions

- Q-1 Do the HQNN and Rietveld maps have the same zero pixels, and if so why? (pp. 10-11)
- Q-2 How can four panels with different scatter share one R2 and RMSE? (Fig. 6, p. 8)
- Q-3 Can RMSE 9.9% and R2 0.963 both hold for a quantity between 0 and 100? (Fig. 5, p. 8)
- Q-4 Do the error maps support "well below 5%" and "slight edge deviations"? (pp. 9-11)
- Q-5 Is the YSZ electrolyte ring visible in the HQNN map? (Fig. 7, p. 10)
- Q-6 What does the quantum circuit contribute that a classical compression to 18 numbers would not? (pp. 9, 11)
- Q-7 Is there any test of stability against decoherence? (abstract, p. 11)
- Q-8 Do references 10 and 11 say what they are cited for? (p. 2)
- Q-9 Were pre-training and calibration data separate, and libraries split before mixing? (pp. 3, 5)
- Q-10 How good is the Rietveld reference in a window with one reflection each for Al and Cu? (Fig. 4, p. 7)
- Q-11 Is this the first use of quantum hardware on experimental materials characterisation data? (p. 2)
- Q-12 Why is the first panel of Fig. 5 titled "LCO"? (p. 8)
