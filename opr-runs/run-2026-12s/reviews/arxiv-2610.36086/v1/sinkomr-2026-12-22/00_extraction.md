# Extraction

## 1. Bibliographic header

- Title: STEM-Bank-26: An Open Dataset of Analytical Scanning Transmission Electron Microscopy Images and Spectra
- Authors (as printed): George G. Hollyer, Eric A. Stach
- Venue: arXiv preprint (cond-mat.mtrl-sci), marked "Preprint."
- Identifier: arXiv:2610.36086v1, submitted 26 Oct 2026; 11 pages; public
- Notices: none found on https://arxiv.org/abs/2610.36086v1 (no comments, withdrawal or ancillary files listed)

## 2. Abstract (verbatim; the listing's abstract matches)

"Scanning transmission electron microscopy (STEM) is a versatile, multi-modal method for studying materials at the nanoscale. It integrates multiple signal sources to provide atomic resolution imaging alongside spectroscopy for elemental composition and electronic structure. Despite its utility, few datasets spanning multiple years of data have been published. We introduce STEM-Bank-26, a 929 GB open dataset of 37,921 STEM images that spans 1,095 material samples across 1,499 sessions and includes energy-dispersive spectroscopy (EDS) or electron-energy loss spectroscopy (EELS) data for 65.5% of sessions. We extract microscope control trajectories by comparing metadata between sequential images and provide tools for building similar datasets from archival data. To our knowledge, this is the largest openly available dataset that integrates experimental STEM, EDS and EELS data across a broad distribution of samples and sessions."

## 3. Figures and tables

- Table 1 (p.2): comparison of datasets. Ede 2020 429 GB, 17,266 TEM, 19,769 STEM; Channing 2026 128 GB, 7,330 STEM; Sytwu 2023 33.7 GB, 407 TEM; Ewels 2016 7.82 MB, 290 EELS single spectra; this work 929 GB, 37,921 STEM, 4,996 EDS, 7,707 EELS.
- Fig. 1 (p.3): schematic of signals, and an example trajectory (survey, high magnification, SI), EDS Cu/Pt maps, EELS spectrum, orbital-cloud graphic labelled "Electronic Structure" (credited on p.5 to Wikimedia).
- Table 2 (p.3): images per session N=1499, mean 27.85, median 13, max 516; SI acquisitions per session mean 4.63, median 2, max 49; transitions per trajectory N=3191, mean 13.12, median 6, max 515.
- Fig. 2 (p.4), bar heights measured on the embedded 3000x1800 image (about ±1 count per bar in b, c; ±10 in a, d, f):
  - (a) magnification: sum of bars about 44,500.
  - (b) images per session (log axis): sum about 1,400 sessions; images implied by bin limits about 31,800 to 38,900.
  - (c) SI per session: sum about 974 sessions; SI implied about 6,600 to 7,040.
  - (d) SI size in pixels: sum about 7,070; bins between about 10^3 and 10^4 hold about 4,510 (63.8%).
  - (e) transitions per trajectory: sum about 2,720 trajectories (zeros not shown); transitions implied about 36,900 to 44,200.
  - (f) EELS target energy loss: sum about 7,600.
- Table 3 (p.4): sessions with no SI 517, EDS only 341, EELS only 161, both 480, total 1,499.
- Fig. A.1 (p.8): "40 randomly sampled ADF-STEM images" with magnification, size and date (2019-08-06 to 2024-04-12). Nine are labelled 512x512, 31 1024x1024. Panels include a cross-shaped frequency-domain pattern (5Mx, 2019-09-26), a scan about three quarters black (1.2Mx, 2019-11-04), an essentially blank frame (2Mx, 2024-04-12) and a dark particle on a white field (100kx, 2024-01-24).
- Fig. A.2 (p.9): samples containing each element, inferred from names (Pt about 255, Cu 193, Ti 131, O 127, Li 69).
- Table A.1 (p.9): element level P 94.9, R 91.9, F1 93.3%; sample level P 93.3, R 94.1, F1 89.7%.
- Fig. A.3 (p.10): flow chart for session and sample assignment.
- A.4 (p.11): example metadata entry: session_key "2019-01-16/Vohs group", path "Vohs group/JEOL image 1 0014.dm3", 768x768, voltage "80kV", magnification "3Mx"; magnification_text, beam_energy, beam_current, camera_length, dwell_time and all lens and focus fields empty; probe current and size 0.0.

## 4. Methods (pp.2-3)

- Instrument: JEOL NEOARM STEM with EDS detectors and Gatan GIF Quantum EELS; 1,499 sessions, 2019-2024.
- Files: Gatan .dm4/.dm3, "free of post-session processing".
- SQLite metadata database; session = unique sample-day pair; trajectory = consecutive images and SI within 1 hour or 50 microns.
- Survey images: saved for every SI and excluded from the overall STEM image count (Sec. 3, p.4).
- Sample names from file paths and names; condition words merged; elements from names after filtering; audit of 100 random samples having inferred labels (214 labels).
- Sample counts as given: abstract 1,095 material samples, 1,499 sessions; Sec. 3 "1,095 unique samples across 1,499 sessions"; conclusion gives none.
- Unstated: accelerating voltages, convergence and collection angles, ADF angles, EELS dispersion, calibration of pixel size or energy scales, inclusion and exclusion rules (test scans, blank frames, FFTs), who audited labels and against what ground truth, accuracy of sample and session assignment, consent of sample owners.

## 5. Supplementary material

None separate. Appendix A is in the PDF. The dataset and code are external.

## 6. Data and code availability

"The full dataset and codebase is available at https://huggingface.co/buckets/ghollyer/STEM-Bank-26 and at the Materials Data Facility (https://www.materialsdatafacility.org/) under a CC BY 4.0 license. The codebase is additionally available at https://github.com/ghollyer/STEM-Bank-26" (p.5). None of the three was opened in this run.

## 7. Headline claims

1. 929 GB open dataset of 37,921 STEM images (abstract, Table 1), tier 2
2. 1,095 material samples across 1,499 sessions (abstract), tier 2
3. EDS or EELS for 65.5% of sessions (abstract, Table 3), tier 1
4. 4,996 EDS and 7,707 EELS spectrum images (Sec. 3, Table 1), tier 2
5. Trajectories extracted by comparing metadata (abstract, conclusion), tier 1
6. Tools provided for building similar datasets (abstract), tier 1
7. Full dataset and code available under CC BY 4.0 (Sec. 5), tier 1
8. Largest openly available integrated dataset, to the authors' knowledge (abstract, conclusion), tier 2

## 8. Open questions

- Q-1 (p.3): Table 2's mean of 27.85 images over 1,499 sessions gives 41,747; why is it not 37,921 (are survey images counted)?
- Q-2 (p.3): Table 2 gives about 6,940 SI acquisitions; the text gives 12,703 spectrum images. What is counted?
- Q-3 (p.4): what populations do Fig. 2a and 2d plot?
- Q-4 (p.8): are non-micrographs counted among the 37,921 images?
- Q-5 (p.11): is a lab-group folder counted as a material sample?
- Q-6 (p.9): how is sample-level F1 defined, when it is below both precision and recall?
- Q-7 (p.5): what persistent identifier does the data deposit have?
- Q-8 (p.4): why are 9 of 40 random images 512x512 when the stated share is 6.1%?
- Q-9 (p.2): does the metadata really include dwell time and camera length?
