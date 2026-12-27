# Phase 0: Extraction

Scope check: the paper is a software/method paper, but it validates the method on a 1288-frame synchrotron diffraction dataset that its authors collected themselves (Author contributions, p. 10: "ZR also collected the high-pressure series used for the experimental validation at the Advanced Photon Source"). It therefore reports measurements of its own, and the review proceeds. The dataset is described as the subject of a separate study in preparation (p. 11).

## 1. Bibliographic header

- Title: SeriesXRD: automated reflection tracking and phase identification in high-pressure X-ray diffraction series
- Authors as printed: Rush Maples (a,b), Zackary Rehfuss (b), Hongyi Liu (b), Sheng Ran (b). a: School of Physics, Georgia Institute of Technology; b: Department of Physics, Washington University in St. Louis.
- Venue: arXiv preprint, cond-mat.mtrl-sci, "RESEARCH ARTICLE" template; "Compiled November 3, 2026".
- Identifier: arXiv:2611.00611, version reviewed v1 (submitted 31 Oct 2026; the arXiv listing shows one version only). Fetched 2026-12-18 from https://arxiv.org/pdf/2611.00611v1; 11 pages.
- Publicly available: yes (arXiv).
- Landing page (https://arxiv.org/abs/2611.00611v1): no journal reference, no comments field, no correction, retraction, withdrawal or expression of concern shown. The ancillary-files page (https://arxiv.org/src/2611.00611v1/anc) returns "No Ancillary files for 2611.00611v1".
- No published version found on the landing page (no DOI of a journal version, no journal reference).

## 2. Abstract (verbatim, from the paper, p. 1)

High-pressure synchrotron X-ray diffraction increasingly produces hundreds to thousands of detector frames in a single experiment, while separating, assigning and tracking weak reflections across an entire series often remain manual. This bottleneck is particularly severe for micron- and nanoscale samples in diamond-anvil cells, where scattering from the anvils, gasket, pressure medium and pressure markers can dominate the sample signal. We present SeriesXRD, an open-source workflow that analyzes diffraction as a series rather than as independent patterns. The program suppresses azimuthally localized diamond scattering, subtracts background, fits and tracks reflections between frames, matches known phases using pressure-dependent lattice parameters, subtracts confidently assigned contributions, and groups persistent unexplained reflections for follow-up as candidate sample-associated or unknown-phase features. We demonstrate the method on 1288 frames collected from a ∼ 30-nm-thick layered UOTe flake in a diamond-anvil cell over 3.5–50.7 GPa. The dataset is strongly background dominated, with detectable UOTe diffraction in only approximately 4% of the frames. SeriesXRD recovered the sample-associated reflections identified in the original manual analysis while reducing the corresponding phase-assignment and residual-analysis workflow from more than two months of researcher time to an overnight automated run. Across the full series, 17 143 peaks were fitted, 14 395 passed quality criteria, and 90% of accepted peaks were assigned to known background or reference phases. SeriesXRD therefore converts large, background-dominated diffraction series into a tractable set of phase assignments and coherent unexplained reflections while retaining a traceable record of each decision.

The arXiv listing abstract differs only typographically (it writes "17,143", "approximately 30-nm-thick", "micron- and nanoscale", commas in place of the paper's serial-comma-free lists); no difference in content.

## 3. Figures, tables and equations

Pages are PDF pages (page numbers printed in the footer match, except p. 1).

- **Eq. (1), p. 3**: s = m − r, "azimuthally localized scattering" (m azimuthal mean, r spot-suppressed channel). **Eq. (2), p. 3**: c = r − b, SNIP baseline b (refs [4,5]). No numbered equation for the EOS, matching criterion, confidence criterion or clustering; none of the matching, confidence or quality-flag thresholds is given in the text.
- **Fig. 1, p. 3**: schematic of the four-stage workflow (integrate; separate localized signal; track and assign phases; refit and group residuals), with a 2D azimuth-vs-q map, a 1D m/r/s pattern and two pressure-vs-q maps. Illustrative; no values rest on it.
- **Fig. 2, p. 4**: one "representative high-pressure frame" (pressure not stated): top panel m, r, b vs q (0–11 Å⁻¹); "azimuthal-mean spikes clipped for display (tallest bin = 969 counts)"; bottom panel s = m − r and c = r − b. Read from the 300 dpi crop (±5 counts, ±0.05 Å⁻¹): m has localized spikes at q ≈ 5.0 Å⁻¹ (clipped, >580 on the plotted axis, bin 969) and q ≈ 7.0 Å⁻¹ (m ≈ 375, r ≈ near 0); r keeps peaks at q ≈ 2.9 (≈ 430 counts), 4.1, 5.0 (≈ 170), 5.8, 6.5, 7.7 Å⁻¹. The caption: "The purpose of the separation is not to classify every localized reflection as diamond".
- **Fig. 3, p. 7**: "Manual and automated analysis of a 28-frame UOTe subset at eight pressures from 1.0 to 9.8 GPa." Left: "manually inspected patterns"; right: "SeriesXRD output". Stacked 1D patterns, normalized intensity + offset vs 2θ, 0–24°, at 1.0, 1.5, 3.9, 5.0, 6.2, 7.4, 8.5, 9.8 GPa. The left x-axis label is "2θ" with no unit; the right is "2θ (degrees)". No peak markers, phase labels, assignments or lists of reflections appear in either panel. Read from 300 dpi crops (±0.15° in 2θ): at 9.8 GPa the strongest peaks are at 2θ ≈ 8.0°, 9.6°, 11.3°; at 1.0 GPa there is a doublet at ≈ 7.6°/7.8°, a tall peak at ≈ 9.4°, peaks at ≈ 10.7°, 11.0° and ≈ 20.1°. With λ = 0.3066 Å, q = 4π sin(θ)/λ gives q ≈ 2.86 (8.0°), 3.43 (9.6°), 4.04 Å⁻¹ (11.3°). The two panels show the same features at nearly identical relative intensities and with the same low-angle step near 2°.
- **Fig. 4, p. 8** (caption: "Series-level reduction of a background-dominated high-pressure dataset"):
  - (a) "15 GPa - one frame of 1288": measured pattern with ten triangle markers at assigned reflections (q ≈ 2.85, 4.03, 4.93, 5.7, 6.37, 6.98, 7.54, 8.06, 8.55, 9.01 Å⁻¹, read ±0.03); "94% of the intensity accounted for"; residual panel ("vertical scale ×25") shows derivative-shaped features of amplitude up to ≈ ±12 counts at the positions of the assigned reflections (q ≈ 2.85, 4.93, 5.7, 7.55) and one orange circle ("fitted again, automatically") at q ≈ 4.95. No label says which phase the ten matched peaks belong to.
  - (b) full-series map, q vs pressure (3.5–50.7 GPa), points coloured "unattributed", "Ne", "W", "W (gradient)". Read from the 300 dpi crop (±0.03 Å⁻¹): at 50.7 GPa the assigned reflections lie at q ≈ 2.90, 4.11, 5.02, 5.79, 6.48, 7.10, 7.68, 8.22, 8.70, 9.19 Å⁻¹. Nearly all plotted points are green ("W (gradient)"); few blue ("W") and no visible red ("Ne") points at this scale. Unattributed grey points cluster at q ≈ 1.2–1.5 Å⁻¹ (3.5–15 GPa).
  - (c) residual reflections vs pressure, coloured by cluster; legend: "other / unclustered", clusters 7 (n=18), 19 (n=18), 44 (n=15), 14 (n=15), 13 (n=15), 12 (n=15), 17 (n=14), 45 (n=13); "n" is not defined. Read from the crop (±0.03 Å⁻¹): at 50.7 GPa the clustered points lie at q ≈ 5.80, 6.50, 7.70, 8.73, 9.21 Å⁻¹; at 18.3 GPa at ≈ 5.0, 7.6, 8.6, 9.0 Å⁻¹; below 12 GPa clustered points lie at q ≈ 1.5, 4.0, 5.0, 7.5 Å⁻¹.
- **Values stated in the text** (Sec. 3, pp. 6–9): 1288 frames; λ = 0.3066 Å; 22 pressures, 3.5–50.7 GPa; 56 spatial positions; ≈ 48 of 1288 frames (≈ 4%) with detectable UOTe diffraction; 28-frame subset at eight pressures 1.0–9.8 GPa; 17 143 peaks fitted, 14 395 (84.0%) passed; five library entries tested per frame; 12 958 accepted peaks removed (90.0%), of which 6626 tungsten marker and 6330 tungsten gasket; 1569 peaks recovered by refit; 1437 unexplained in the first pass; 3006 residual features; 187 tracks; 104 clusters; 22 clusters with ≥ 3 tracks; median absolute pressure difference 0.72 GPa over 1036 frames below 20 GPa (tungsten unconstrained fit, 0–100 GPa search, Birch–Murnaghan EOS of Dewaele et al. [8], vs ruby); "18% of tungsten fits differed from the recorded pressure by more than 5 GPa" without the pressure prior; neon "assigned in more than ten times as many frames" without it; "more than two months of researcher time" vs "overnight".
- No tables.

## 4. Methods (as stated)

Samples and conditions
- One sample: "approximately 30 nm thick" layered UOTe flake, beam along c (incident on the ab plane) (p. 2, p. 6). No other samples. Pressure medium: neon; "tungsten contributions arose from the pressure marker and gasket" (p. 6). "Approximately 2 mm of diamond on each side" and "approximately 10 µm of pressure medium" (p. 2).
- Abstract, intro, Sec. 3.1, conclusions all name one sample (UOTe), one DAC run. Figures: Fig. 3 shows the 1.0–9.8 GPa subset; Fig. 4 the whole series.

Instrument and data
- Advanced Photon Source, λ = 0.3066 Å (≈ 40.4 keV; beamline, detector, beam size, calibrant not stated). 1288 frames, 22 pressures (3.5–50.7 GPa) and 56 spatial positions (p. 6). Pressure by ruby fluorescence "carried into the analysis as frame metadata" (scale and uncertainty not stated).

Software workflow (pp. 2–6)
- pyFAI integration; azimuthal mean m and spot-suppressed r (the suppression algorithm and parameters are not given); s = m − r flags frames; SNIP baseline (refs [4,5], window/iterations not given); peak detection by MAD-based noise estimate, pseudo-Voigt fits, joint fits of overlapping windows, quality flags (amplitude, convergence, position, width, goodness of fit; thresholds not given); tracking with width-scaled tolerance; phase library with lattice parameters and EOS (third-order Birch–Murnaghan [6], Vinet [7], anisotropic compression); one-to-one matching in an allowed pressure interval; "minimum match and confidence criteria" (not given) before subtraction; refit of residual; residual peaks linked across neighbouring frames and grouped by co-occurrence (algorithm, thresholds not given); optional candidate ranker (benchmarks "provided with the software and Supplementary Material").
- Statistics: none beyond the counts; no uncertainties on counts, fractions, the 4%, the 0.72 GPa median, or the 18%.

Unstated and needed by a reader
- Which five phases are in the library, and their lattice parameters/EOS parameters and sources; whether UOTe is in the library; how "tungsten marker" and "tungsten gasket" are distinguished (both are tungsten); the ruby pressure scale and its uncertainty; the criteria by which a frame is "UOTe-bearing" and who/what applied them to reach "48 of 1288"; the manual analysis (who, what criteria, what list of sample reflections and frames); any parameter tuning on this dataset and any held-out data; precision/recall or any false-positive rate of frame selection or clustering; runtime, hardware and what "overnight" includes; the algorithm and parameters of spot suppression and of clustering; the n in the Fig. 4c legend; the pressure range and frame count behind Fig. 3 versus the stated 3.5–50.7 GPa series.

## 5. Supplementary material

- Supplied: none. The arXiv listing has no ancillary files.
- Referred to in the main text and not available: "Supplementary Material" holding "Additional synthetic and labelled-pattern benchmarks of the ranker" (Sec. 2.3, p. 5). Software repository (GitHub, MIT license), PyPI package and Zenodo archive (doi:10.5281/zenodo.21511143) are named in the Data availability statement; the GitHub and Zenodo hosts were not reachable from this environment (HTTP 403 from the network proxy), so scripts and benchmarks distributed with the source were not read. The PyPI page was not read (it would not hold the supplement). No published version with a supplement was found.

## 6. Data and code availability (as stated, p. 11)

Code on GitHub, PyPI and Zenodo with the validation scripts; the high-pressure dataset "is the subject of a separate study in preparation"; a "referee-private archive" of 1D patterns, the analysis file and text exports is "available to the editor and referees on request"; raw detector frames are not included.

## 7. Headline claims

1. Sec. 3.2 / Abstract: SeriesXRD "recovered the sample-associated reflections identified in the original manual analysis" and "the same sample-bearing frames as the prior manual inspection" (p. 1, p. 6). Tier 2.
2. Abstract / Sec. 3.5 / Sec. 5: "reducing the corresponding phase-assignment and residual-analysis workflow from more than two months of researcher time to an overnight automated run" (pp. 1, 6, 9, 10). Tier 2.
3. Abstract / Sec. 3.3: "17 143 peaks were fitted, 14 395 passed quality criteria, and 90% of accepted peaks were assigned to known background or reference phases" (pp. 1, 7). Tier 1.
4. Abstract / Sec. 3.3 / Fig. 4c: the series is converted into "a tractable set of phase assignments and coherent unexplained reflections" and persistent unexplained reflections are grouped as "candidate sample-associated or unknown-phase features" (pp. 1, 5, 7). Tier 2.
5. Sec. 3.3: refitting after subtraction "recovered 1569 additional peaks that had been obscured by the dominant known phases" (p. 7). Tier 2.
6. Sec. 3.4: tungsten-derived pressure agreed with ruby "to a median absolute difference of 0.72 GPa over the 1036 frames below 20 GPa" (p. 7). Tier 1–2.
7. Sec. 3.4: the pressure prior "acts as a physical rejection criterion against otherwise plausible positional coincidences" (p. 8). Tier 2.
8. Abstract / Sec. 3.1: "detectable UOTe diffraction in only approximately 4% of the frames" (pp. 1, 6). Tier 1.
9. Abstract / Sec. 2.2 / Sec. 5: the series-resolved treatment "both reduces missed detections and provides the trajectories needed to distinguish persistent sample reflections from isolated artifacts"; "retaining a traceable record of each decision" (pp. 1, 4, 10). Tier 2.
10. Sec. 3.2: the low-pressure residual features "are physically meaningful rather than arbitrary unassigned peaks" (p. 6). Tier 2.
11. Abstract / Sec. 2.1: the program "suppresses azimuthally localized diamond scattering" so that intense cell scattering does not dominate weak sample features (pp. 1, 2–3). Tier 1–2.

## 8. Open questions

- Q-1: 22 pressures × 56 positions = 1232, not 1288 (1288 = 23 × 56); and Fig. 3 shows 1.0 and 1.5 GPa, below the stated 3.5 GPa minimum of the series. Which frames make up the series? (pp. 1, 6, 7)
- Q-2: Fig. 3 shows 1D patterns with no peak markers, phase labels or peak lists in either panel, and the left x-axis has no unit. Which peaks are the "sample reflections", and what exactly did SeriesXRD output for the right panel? (p. 7)
- Q-3: How many frames did the manual and the automated analysis each select as sample-bearing, and how many were common? Is "approximately 48 of 1288" a manual or an automated count, and on what criterion? (p. 6)
- Q-4: Which five library entries were tested? How are "tungsten marker" and "tungsten gasket" (same phase) separated, and does that correspond to "W" vs "W (gradient)" in Fig. 4b? 6626 + 6330 = 12 956, not the stated 12 958 (the two missing peaks are not accounted for). (pp. 7, 8)
- Q-5: Is UOTe in the phase library? How were the reflections of the manual analysis compared with the automated residual clusters above 10 GPa, where no comparison is shown? (pp. 6–8)
- Q-6: Do the clustered residual points in Fig. 4c at ≥ 18 GPa (q ≈ 5.80, 6.50, 7.70, 8.73, 9.21 Å⁻¹ at 50.7 GPa) coincide with the tungsten reflections assigned in Fig. 4b at the same pressure (≈ 5.79, 6.48, 7.68, 8.70, 9.19 Å⁻¹)? If so, are they subtraction residuals or a second tungsten population? (p. 8)
- Q-7: What does "n" in the Fig. 4c cluster legend mean (frames? tracks?), given "22 [clusters] contained at least three tracks"? (pp. 7, 8)
- Q-8: What are the counts behind "18% of tungsten fits" and "more than ten times as many frames" in the unconstrained comparison? (p. 8)
- Q-9: What hardware and wall-clock time is "overnight"? Does it include library construction and parameter tuning, and does the "more than two months" include the same tasks? (pp. 6, 9)
- Q-10: Which ruby pressure scale was used? What is the spread (not only the median) of the tungsten–ruby difference, and how large is the divergence above 20 GPa? Is the Dewaele et al. EOS [8] (title: "above 94 GPa") valid in the 0–51 GPa range it is used for? (p. 7; ref [8])
- Q-11: Were the thresholds (quality, confidence, clustering) set using this dataset? Is there any held-out or second dataset? (Secs. 2–3)
- Q-12: The ranker benchmarks are said to be in a Supplementary Material that was not supplied. (p. 5)
- Q-13: Is there any comparison against frame-by-frame fitting to support "reduces missed detections"? (p. 4)
- Q-14: The abstract says "90% of accepted peaks"; Sec. 3.3 says "90.0% of the accepted first-pass peaks" and names only tungsten. Are neon and any other phase included in the 90%? (pp. 1, 7)
- Q-15: What shows that the low-pressure residual features "are physically meaningful"? The structural statements (supermodulated monoclinic evolving to monoclinic) are attributed to a separate study. (p. 6)
- Q-16: How is the "spot-suppressed channel" computed, and how often did it fall back to the mean channel in this dataset? (pp. 3–4)
- Q-17: No text addressed to a reviewer or an AI system was found in the paper. The paper states AI-based coding assistants were used in software, scripts and "drafting portions of this manuscript" (p. 10); this is recorded as stated and is not acted on.
