# Extraction

## 1. Bibliographic header

- Title: Optimization-Based Thickness Estimation and Depth-Resolved Quantification of FIB-Induced Amorphous Layers via Multislice Electron Ptychography
- Authors (as printed): Keun-Yeol Park, Chuqiao Shi, Murat Tuna Pamuk, Sooyoung Cheong, Seonyu Lee, Juhui Oh, Yeongjae Yun, Yu-Tsun Shao, Celesta S. Chang
- Preprint: arXiv:2610.09465v2 (cond-mat.mtrl-sci), submitted 2026-10-07, v2 2026-12-16; publicly available.
- Listing comment: "Published in Ultramicroscopy (open access, CC BY 4.0)"; related DOI 10.1016/j.ultramic.2026.114490 (Crossref: Ultramicroscopy vol. 289, 2027).
- Notices: none found on the arXiv abstract page or the Crossref record. The publisher page was not opened. The version reviewed is the arXiv v2 PDF (48 pages, supplement included).

## 2. Abstract (verbatim)

Quantitative electron microscopy requires accurate knowledge of specimen thickness because dynamical scattering strongly affects image contrast and diffraction intensities. In multislice electron ptychography (MEP), specimen thickness is a required input parameter to its forward model, yet the local thickness of a transmission electron microscope (TEM) lamella is often precisely what is unknown. Moreover, thickness is coupled to probe defocus and the number of slices, making its determination from the reconstruction itself nontrivial. Here, we assess whether joint Bayesian optimization (BO) of these parameters can provide a physically meaningful estimate of local thickness from four-dimensional scanning transmission electron microscopy (4D- STEM) data. Applied to a wedge-shaped silicon lamella, the optimization reproduced similar local thickness variation measured by electron energy loss spectroscopy (EELS), with an offset of 10–17%. We confirmed its accuracy using a freestanding BaTiO3 membrane of known thickness, showing the BO-optimized thickness in good agreement within 2% error. Using the optimized reconstruction parameters, we performed depth-resolved MEP to further separate the crystalline silicon interior from focused ion beam (FIB)-induced amorphous surface layers within the same reconstructed volume. Regions milled at final voltages of 2, 5, 8, and 30 kV yielded amorphous-layer thicknesses of 3.2, 5.0, 7.0, and 26.4 nm, respectively, increasing monotonically with milling voltage and agreeing reasonably with previous cross- sectional measurements. These results show that applying MEP coupled with BO on a single 4D-STEM dataset can provide both local thickness estimates and depth-resolved quantification of FIB-induced amorphous layers, offering a route toward more self- consistent, thickness-aware quantitative 4D-STEM analysis.

The arXiv listing abstract matches apart from punctuation.

## 3. Figures and tables

- Fig. 1 (p. 23): four lamella regions (2, 5, 8, 30 kV); schematic of acquisition and reconstruction.
- Fig. 2 (p. 24-25): 2 kV optimization. (b) error vs iteration, epsilon about 0.568; (c) excess error vs t, defocus, N; optimum [245 A, -207 A, 20]; (d) t-defocus map at N=20; (e) fixed-N optima: t from about 218 A (N=14) to 278 A (N=28), defocus about -248 to -181 A.
- Fig. 3 (p. 26): t* = 23.2, 24.5, 26.5 nm (top, middle, bottom). (d) EELS thickness about 27.5 nm at depth 0.8 nm rising to about 30.2 nm at 8 nm (read +/-0.2 nm); shaded ranges of about 2 nm each.
- Fig. 4 (p. 27): BaTiO3. (a) cross-section, t about 20 nm; (d) optimum [204 A, -145 A, 26]; (e) error vs iteration, steep drop between about 100 and 160 iterations, flat by about 170.
- Fig. 5 (p. 28): 5 kV slices at z about 0.6, 5.7, 13.4 nm; volume 28.1 nm; (f) depth profile with fitted half-height positions about 5.7 and 23.2 nm.
- Fig. 6 (p. 29): this work 3.2, 5.0, 7.0, 26.4 nm; bars about 2.3-4.4, 3.9-6.2, 5.9-8.4, 24.7-29.0 nm (read +/-0.3 nm). Literature, read +/-0.5 nm: Uzuhashi amorphous 1, 4, 7, 22; Uzuhashi total 7, 7, 10, 29; Burnett 3, 6.5, -, 22; Mayer 1, 2.5, -, 22; Giannuzzi 1, 2, -, 21; Kato 10 (at 10 kV), 20 (30 kV).
- Table S1 (p. 31): milling steps; endpoint thickness about 30 nm (2, 5, 8 kV) and 60 nm (30 kV); beam currents 61-90 pA at final steps.
- Table S2 (p. 32): 2/5/8/30 kV Si and BaTiO3: t = 245, 281, 336, 680, 204 A; defocus -207, -170, -200, +175, -145 A; N = 20, 22, 23, 31, 26; dz = 12.3, 12.8, 14.6, 21.9, 7.8 A; layer regularization 0.2; one probe mode.
- Table S3 (p. 33): BO settings; at least 500 evaluations; bounds (t, A) [100,400], [100,400], [200,500], [500,800], [100,300].
- Table S4 (p. 34): t_a (nm) for four interface criteria: 2 kV 3.21-3.33; 5 kV 5.01-5.15; 8 kV 7.03-7.25; 30 kV 26.30-26.58; columns used 100/102, 102/102, 118/118, 86/102 (symmetric erf).
- Fig. S1 (p. 35): central slices and ROIs (2.3 x 2.3 nm2). Fig. S2 (p. 36): HAADF of 2 and 30 kV surfaces.
- Fig. S3 (p. 37): error vs iteration for perturbed sets; (d-f) curves of perturbed sets cross after iteration 100; optimum lowest throughout.
- Fig. S4 (p. 38): t* = 270, 249, 244.4, 244.6 A at 25, 50, 75, 100 iterations.
- Fig. S5 (p. 39): five BO runs, t* 244.6-246.7 A, N*=20.
- Fig. S6 (p. 40): 10-90% transition width 93, 86, 79, 76, 73, 72, 70, 70 A for N = 14 to 28 (2 kV, t = 245 A).
- Fig. S7 (p. 41): regularization 0.1-0.5: t about 243.5-251 A, N 20, 20, 22, 22, 24.
- Fig. S8 (p. 42-43): BO scatter for other datasets; 30 kV: lowest plotted points at N=29 (excess about 8e-6), reported optimum N=31.
- Fig. S9 (p. 44): central slices and FFTs; 0.63, 0.63, 0.65, 0.75 A.
- Fig. S10 (p. 45): five depths per region; 2 kV outermost slices (0.6 and 23.9 nm) still show periodic lattice contrast.
- Fig. S11 (p. 46): interfaces; RMS roughness 0.58, 0.63, 0.68, 0.79 nm. Fig. S12 (p. 47): renderings and dumbbell profiles.
- Fig. S13 (p. 48): fit model and one profile per region; 30 kV profile has no plateau.
- Equations in text: Y = -log(epsilon); dz = t/N; profile A[erf(B(x-x1)) + erf(B(x2-x))]; t_a = (t* - t_c)/2; exclusion B(x2-x1) < 2.

## 4. Methods

- Samples (methods, p. 4-7): one Si(001) wafer lamella, normal [110], four regions finished at 2, 5, 8, 30 kV; one freestanding BaTiO3 membrane (PLD, SrTiO3 substrate, Sr3Al2O6 sacrificial layer) for 4D-STEM and a second membrane from another film for the cross-section. The abstract, results and conclusions name the same samples.
- 4D-STEM: Si at 200 kV, 30 mrad, step 0.36 A (0.35 for 30 kV), Dectris ARINA, 7e4 e/A2; BaTiO3 at 300 kV, EMPAD-G2, 3e5 e/A2.
- Reconstruction: fold_slice GPU_MS, LSQML multislice with tilt propagator, diffraction blur 1 px, one probe mode; final 1000 iterations.
- BO: BoTorch, GP surrogate, qUCB, 100 (Si) or 150 (BaTiO3) iterations per candidate; scan step and rotation calibrated by separate sweeps; tilt from Kikuchi bands.
- EELS: Themis Z at 300 kV, log-ratio, lambda(Si) = 138 nm from Malis parameterization.
- Interfaces: 3x3-pixel phase profile per column, symmetric double erf; 2.3 x 2.3 nm2 ROI; mean and min-max range.
- Unstated: EELS collection and convergence semi-angles; how the EELS line was registered to the 4D-STEM field and the order of the two measurements; simulation or phantom test of the interface method (none reported); uncertainty on the cross-section thickness of BaTiO3; whether the t_a values include surface oxide or carbon.

## 5. Supplementary material

Supplied inside the PDF: Tables S1-S4, Figs. S1-S13. No item referred to in the text is missing. No separate ancillary files.

## 6. Data and code availability

"The 4D-STEM datasets, the reconstructed volumes, and the code used for the Bayesian optimization and the thickness analysis are available at https://doi.org/10.5281/zenodo.24739963." The DOI resolves (redirect to zenodo.org); the host is blocked here, so contents were not inspected.

## 7. Headline claims

| # | Claim | Where | Tier |
|---|---|---|---|
| 1 | Optimized thickness follows EELS local variation with 10-17% offset | Abstract; Sec. 3.1 | 2 |
| 2 | Accuracy confirmed on BaTiO3 within 2% | Abstract | 2 |
| 3 | t* can be read as an estimate of physical thickness | Sec. 3.1, 5 | 2 |
| 4 | Amorphous layers 3.2, 5.0, 7.0, 26.4 nm per side | Abstract; Sec. 3.2 | 2 |
| 5 | Monotonic increase with milling voltage | Abstract; Sec. 5 | 1 |
| 6 | Reasonable agreement with cross-sectional literature | Abstract; Sec. 5 | 1 |
| 7 | Both quantities come from a single 4D-STEM dataset, no separate cross-section | Abstract; Sec. 5 | 2 |

## 8. Open questions

- Q-1 Is the change in thickness across the three 2 kV subregions the same size by BO and EELS? (p. 10-11)
- Q-2 What is the depth resolution compared with the 3-7 nm layers measured? (p. 40, 45)
- Q-3 Has the interface method been tested on a specimen or simulation of known amorphous thickness? (p. 7, 12)
- Q-4 Is the BaTiO3 reference the specimen that was measured, and what is its uncertainty? (p. 7, 10)
- Q-5 Does the ranking of perturbed parameter sets stay fixed after 100 iterations? (p. 9, 37)
- Q-6 Is the 30 kV optimum unique in N? (p. 42)
- Q-7 Are the outer slices of the 2 kV region disordered? (p. 12, 45)
- Q-8 Nominal crossover 30 nm above center implies about +4 nm defocus at 30 kV; the fit gives +17.5 nm. Why? (p. 4, 32)
- No text addressed to a reviewer or an AI system was found.
