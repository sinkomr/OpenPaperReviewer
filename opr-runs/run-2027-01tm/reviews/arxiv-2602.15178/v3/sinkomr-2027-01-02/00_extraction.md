# Phase 0: Extraction

## 1. Bibliographic header

- Title: Deciphering Majorana Zero Modes in Topological Superconductor FeTe0.55Se0.45 with Machine-Learning-Assisted Spectral Deconvolution
- Authors as printed: Jewook Park, Hoyeon Jeon, Dongwon Shin, Guannan Zhang, Michael A McGuire, Brian C. Sales, An-Ping Li
- Server and identifier: arXiv:2602.15178, version v3 (30 May 2026) reviewed; 12 pages. Publicly available.
- Notices: none found on the arXiv abstract page (https://arxiv.org/abs/2602.15178v3). The page links a published version, Communications Physics, doi:10.1038/s42005-026-02828-9, published 11 September 2026 as an "Article in Press". No correction or retraction notice was seen on its page or Crossref record.
- Published version: its PDF was opened for comparison [C-010]. The claims judged here read essentially the same in it. One difference seen: it states the grid data and scripts are public in the ORNL Constellation repository (doi:10.13139/ORNLNCCS/3377533), where v3 says "upon request". This review judges v3.

## 2. Abstract (verbatim, from v3)

"Unambiguous identification of Majorana zero modes (MZMs) in topological superconductors (TSCs) remains a challenge due to complex in-gap states that can also produce zero-bias conductance peaks (ZBPs). Here we demonstrate a data-driven workflow that integrates pixel-wise spectral deconvolution with machine-learning (ML) to analyze tunneling spectroscopy from FeTe0.55Se0.45, an intrinsic TSC. Based on the local density of states (LDOS) spectra acquired with a millikelvin scanning tunneling microscope under magnetic fields, each spectrum was decomposed into multiple Lorentzian peaks. The extracted peak parameters were assembled into a structured feature set and subsequently embedded and clustered with unsupervised ML algorithms. ML-based clustering identified distinct classes of LDOS spectra, separating superconductor vortices exhibiting ZBPs consistent with established characteristics of MZMs from vortices displaying ZBP-mimicking features of trivial origin. Furthermore, spatially resolved ZBP distributions differentiate isotropic vortex cores with well-defined ZBPs from vortices that exhibit locally distorted ZBPs. By comparing the ZBP distributions to defect locations measured without magnetic field, we found a correlation between local heterogeneity and the ZBP formation, necessitating the systematic, data-driven analysis to disentangle genuine MZM signatures in TSC. This objective and reproducible workflow advances reliable MZM detection in TSCs, providing a foundation for MZM manipulation towards quantum computation."

The arXiv listing abstract matches.

## 3. Figures, tables, equations

- Fig. 1 (p. 4). (a) topograph, caption "64 × 64 nm2, Vb = −4 mV, It = 400 pA", scale bar "15 nm", FFT inset. (b) caption "10 × 10 nm2", scale bar "5 nm". (c, d) stacked dI/dV, −2.4 to 2.4 mV, along lines across vortex 1 and vortex 2 at 2 T.
  - Read from the embedded image: panel b is 293 px wide, its "5 nm" bar 56.5 px, so the bar implies a width near 26 nm. The atomic period (2D FFT) is 11.35 px; with a = 0.38 nm (value used by this review, consistent with the Bragg circles in the panel a inset, 2.6 nm^-1) the width is 9.8 nm, as the caption says.
  - Panel a: the "15 nm" bar implies a width near 56 nm (captioned 64 nm); reading uncertainty a few per cent.
- Fig. 2 (p. 5). Workflow sketch; (g, h) a 10×10-pixel crop of spectra with fitted peaks coloured by cluster, before and after keeping C0.
- Fig. 3 (p. 7). (a) ZBC map, 80 × 80 nm2, 2 T, vortex 1 (top right box) and vortex 2 (top left box). (b) one spectrum with five Lorentzians, |V| ≤ 0.75 mV. The data maximum is at −0.08 ± 0.03 mV; fitted component 2 is centred at 0.00 ± 0.03 mV and component 3 at −0.15 ± 0.03 mV; component 2 has a full width at half maximum near 0.4 mV. (c) UMAP of fitted peaks and per-cluster histograms of peak centre. In C1 and C2 the two outermost bins (at the window edges) are the tallest bars, roughly 2 to 4 times the tallest interior bar; C0 also has small bars at both edges. C1 and C2 have a dip at zero. (d-g) 3D scatter of peak centres.
- Fig. 4 (p. 8). (a-d) 3D views of full and C0-only LDOS. Panel a is captioned "modeled LDOS"; the text calls it "raw grid LDOS data". (e) ZBC_full. (f) ZBC_ZBP with 2 red and 5 blue circles. (g) zero-field ZBC with 9 circled spots. (h) distance-to-nearest-defect map. Frame 80 nm.
  - Distances from vortex-circle centre to nearest circled defect, measured from panel h (±3 nm): red 30.4 (top, vortex 1) and 19.8 nm (left); blue 11.7 (top left, vortex 2), 4.8 (right), 7.2 (middle), 0.8 (bottom), 12.7 nm (bottom right). A uniformly random point in the frame has median distance 13.4 nm to the same defects.
  - Ratio ZBC_ZBP / ZBC_full averaged over a disc of radius 6 nm at each core, decoded from the panel colour bars (±0.1): red 0.69, 0.59; blue 0.46, 0.39, 0.33, 0.32, 0.25. A second decoding in Phase 7 gives red 0.72, 0.61; blue 0.25 to 0.50.
- No tables. Equations, unnumbered: CdGM spacing E_μ = μΔ²/E_F (p. 3); sum of K Lorentzians (p. 6); ρ_ZBP as the sum of C0 components (p. 9).
- Values in text: Δ_sc ≈ 1.8 meV, E_F ≈ 4.4 meV, E_μ ~ 0.74 meV, fit window |V| < 0.75 mV, T = 40 mK, B⊥ = 2 T.

## 4. Methods

- Sample: "FeTe0.55Se0.45 single crystal", one crystal implied; cleaved "~82 K" under "~1×10-10 Torr" (p. 4) and "83 K", "< 1×10-10 Torr" (p. 10).
- Sample lists: abstract "FeTe0.55Se0.45"; methods "The FeTe0.55Se0.45 single crystal"; results one field of view at 2 T (Fig. 3a) plus zero field (Fig. 4g); conclusion "FTS". Figures show data for that one field of view (spectra), plus the topographs of Fig. 1a,b.
- Instrument: UNISOKU USM1600 dilution STM, 40 mK, 2-2-9 T vector magnet; PtIr or W tips checked on Au(111).
- Analysis: second-derivative peak finding, multiple-Lorentzian fit (LMFIT) within |V| < 0.75 mV, superconducting regions excluded, R² for fit quality; added features (zero-bias proximity, spectral symmetry); PCA + kNN outlier removal; UMAP; HDBSCAN; three clusters; C0 summed.
- Unstated in the main text: grid size and pixel pitch; bias step; lock-in modulation; set point of the grid spectra; which tip; achieved energy resolution (said to be in Supplementary Information 1); K and how chosen; fit bounds; background term; masking threshold; number of spectra, peaks fitted and outliers removed; cluster sizes; UMAP/HDBSCAN parameters; criterion for red versus blue vortices; criterion for a zero-field "defect"; any repeat field of view.

## 5. Supplementary material

Not supplied with v3; no ancillary files on arXiv. The main text refers to Supplementary Information 1 (resolution, extrinsic origins), 2 (complementary probes), 3 (line shapes, R²), 4 (features, outliers), 5 (clusters), 6 (histograms), 7 (trivial vortices), 8 (drift correction). The published version lists a supplementary PDF (https://static-content.springer.com/esm/art%3A10.1038%2Fs42005-026-02828-9/MediaObjects/42005_2026_2828_MOESM1_ESM.pdf). It could not be opened: this session's network policy does not allow that host, and the run is automated, so nobody could be asked. Headline claims that lean on it: the exclusion of extrinsic origins, the fit quality and the attribution of blue vortices to trivial states (SI 1, 3, 7).

## 6. Data and code availability

v3: data "upon request"; scripts at https://github.com/jewook-park/ZBPs_in_FTS (not opened: outside the repositories this session may read).

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| 1 | A workflow of Lorentzian deconvolution plus unsupervised ML was applied to FTS vortex spectra | Abstract | 2 |
| 2 | Clustering robustly separates ZBPs from other subgap states | Abstract; p. 7-8 | 2 |
| 3 | Only a subset of vortices keeps a pronounced ZBP-only signal | p. 9; Fig. 4f | 2 |
| 4 | Isotropic cores with well-defined ZBPs differ from distorted ones | Abstract | 2 |
| 5 | The red vortices are consistent with MZM signatures | Abstract; p. 9 | 3 |
| 6 | The other vortices are trivial | Abstract; p. 9 | 3 |
| 7 | Local heterogeneity correlates with ZBP formation | Abstract; p. 9 | 2 |
| 8 | The workflow is objective, reproducible and advances reliable MZM detection | Abstract | 2 |

## 8. Open questions

- Q-1: What fraction of fitted peaks sit at the ±0.75 mV bounds, and why does C0 contain some? (Fig. 3c)
- Q-2: How is the red/blue vortex classification defined? (Fig. 4f)
- Q-3: Does "trivial origin" follow from low C0 weight, or could a topological vortex show the same? (p. 9)
- Q-4: Where is the magnetic-field dependence announced on p. 4-5?
- Q-5: Why does the Fig. 1b scale bar disagree with the caption?
- Q-6: How were the nine zero-field spots chosen, and why call them subsurface defects? (Fig. 4g)
- Q-7: How does the defect correlation compare with earlier work reporting no disorder correlation? (p. 9)
- Q-8: Is C0 different from a plain energy threshold on the fitted centres? (p. 6-8)
- Q-9: What is the achieved energy resolution, and how does it compare with the fitted widths? (Fig. 3b)
- Q-10: Why do the Fig. 3 caption's "black and red" lines appear blue and orange?
- Q-11: Raw or "modeled" LDOS in Fig. 4a?
- Q-12: Do the counts of reference [26] and [18] match what they are cited as? (References)
- No text addressed to a reviewer or an AI system was found.
