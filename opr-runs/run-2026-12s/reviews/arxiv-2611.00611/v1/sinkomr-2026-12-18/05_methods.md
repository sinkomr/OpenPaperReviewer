# Phase 5: Methods deep-dive

## Topic 1: Reduction and suppression of localized (diamond) scattering

**What the paper does.** Integrates frames with pyFAI (Sec. 2.1, p. 2), keeps an azimuthal mean m and a spot-suppressed channel r, takes s = m − r to flag frames dominated by anvil reflections, estimates a SNIP baseline from r (Eqs. 1–2, p. 3), and can revert to a less aggressive channel when suppression removes sample intensity (pp. 3–4). Fig. 2 (p. 4) shows one frame.

**What standard practice requires.** Detector calibration and masking should be reported, and a step that removes localized intensity should be shown not to remove sample signal when the sample is a thin, possibly textured flake (P-5, P-9, P-11). The calibration and integration are described by the cited tools ([1], [2]).

**Assessment.** Sound for the design: keeping both channels, naming the failure mode in the paper, and stating that localized intensity is not assumed to be diamond are good practice. Gap: the suppression algorithm and its parameters, the SNIP window, the calibrant and the beamline settings are not given; the fallback (A-03) is not shown to trigger or work on the UOTe frames; the frame of Fig. 2 has no stated pressure.

**Claims affected.** A-01, A-02, A-03.

**What would close it.** The suppression algorithm and parameters, the calibrant and geometry, and a count of frames where the fallback triggered with the sample peaks recovered.

## Topic 2: Peak fitting, quality flags and tracking

**What the paper does.** MAD-based detection, pseudo-Voigt fits with joint fitting of overlapping windows, quality flags kept instead of dropping failed fits, tracking by seeding from the previous frame with width-scaled tolerance (Sec. 2.2, p. 4). Counts: 17 143 fits, 14 395 passed (Sec. 3.3, p. 7).

**What standard practice requires.** Goodness-of-fit criteria need numerical definitions and caution about what fit indices show [C-003].

**Assessment.** Gap in detail: the criteria are named (amplitude, convergence, position, width, goodness of fit) with no thresholds, and there is no comparison with independent fitting (A-04). Retaining flagged fits is good practice and aids audit.

**Claims affected.** A-04, D-01, D-04.

**What would close it.** The thresholds and, for a subset of frames, a frame-by-frame run for comparison.

## Topic 3: Phase library, pressure-aware matching and subtraction

**What the paper does.** A library with lattice parameters and EOS (Birch–Murnaghan, Vinet, anisotropic), predicted lines over an allowed pressure interval, one-to-one matching with tolerance from position uncertainty, intensity as a weak factor, a minimum match and confidence before subtraction, then a refit of the residual (Sec. 2.3, p. 5). "Five library entries" were tested per frame (Sec. 3.3, p. 7).

**What standard practice requires.** A matching procedure should state its thresholds, the library contents with sources for each EOS, and the allowed pressure interval. A subtraction that leaves residuals shaped like peak derivatives needs a check that the residuals are not mistaken for peaks (P-8, P-11).

**Assessment.** Sound ideas: one-to-one matching prevents a peak from explaining several lines; intensity is down-weighted because of texture; the pressure constraint is described with its failure mode (Sec. 4). Gap: the five library entries are not listed, EOS sources other than tungsten are not cited, the allowed interval is not given (and must be about ±15 GPa at the top of the series by the E-02 estimate), and the fitted-model subtraction leaves dispersion-shaped residuals at the tungsten lines in Fig. 4a, which the refit then partly picks up (D-03).

**Claims affected.** A-01, D-01, D-02, D-03, E-03.

**What would close it.** The library table, the pressure interval, and injected-peak tests of the subtraction and refit (D-03).

## Topic 4: Pressure determination and scales

**What the paper does.** Ruby fluorescence pressure as frame metadata (Sec. 3.1); tungsten from the gasket fitted without prior over 0–100 GPa with the Dewaele et al. [8] EOS, median absolute difference 0.72 GPa below 20 GPa, divergence above (Sec. 3.4, p. 7).

**What standard practice requires.** Name the ruby scale and the EOS parameters, quote uncertainties, and show the difference against pressure [C-002; C-001].

**Assessment.** Gap: no scale name or uncertainty, a median without spread, no plot, and an unquantified high-pressure divergence that Fig. 4b puts near 14 GPa at 50.7 GPa (E-02; EOS parameters recalled and not verified). The cross-check itself is a good idea and it is run without the prior, which keeps it independent of the metadata.

**Claims affected.** B-02, E-01, E-02, E-03.

**What would close it.** Tungsten-minus-ruby pressure against pressure with scale names, spread and uncertainties.

## Topic 5: Residual re-fitting and clustering

**What the paper does.** Residual peaks are linked between neighbouring frames and grouped by co-occurrence; 3006 features, 187 tracks, 104 clusters, 22 with at least three tracks (Sec. 2.4, p. 5; Sec. 3.3, p. 7; Fig. 4c).

**What standard practice requires.** An unsupervised grouping output needs the algorithm and thresholds, a check against known cases, and a test of the alternative that the groups are artefacts of the preceding steps (P-8, P-9, P-25).

**Assessment.** Gap: the algorithm and thresholds are not given; "n" in the legend is undefined; most clustered markers coincide in q with assigned tungsten markers (D-05, measured); no cluster is linked to a manual UOTe reflection. The paper's own hedging ("candidate", "not as crystallographic identifications", Sec. 2.4 and Sec. 4) is appropriate and limits the claim, but the abstract and Sec. 5 still call the output "coherent unexplained reflections".

**Claims affected.** D-03, D-04, D-05, D-06, F-02, F-03.

**What would close it.** The clustering algorithm and parameters, and the per-cluster offset from every predicted library line.

## Topic 6: Validation design

**What the paper does.** A single dataset (one 30 nm flake, one cell, one run, 1288 frames) is analysed automatically and compared with a prior manual analysis by the same group (Secs. 3.1–3.2). The dataset was selected as a hard case (Sec. 3.1, "intentionally difficult"). Counts of peaks, tracks and clusters are reported; the pressure prior is tested with and without.

**What standard practice requires.** A validation of an automated analysis reports agreement with a ground truth by a quantitative metric, on data not used for tuning, and states how thresholds were set (P-7, P-20, P-21, P-25; C-004 for the general practice of reporting accuracy on labelled patterns).

**Assessment.** Gap. Agreement is shown only by Fig. 3, which plots 1D patterns without marked peaks (C-01) and shows the same strong peaks in both panels; frame-level agreement is stated, not tabulated (C-02); whether thresholds were tuned on this dataset is not stated; no second dataset or synthetic benchmark is shown in the paper (the ranker benchmarks are in unavailable material, A-05). The honest scoping in Sec. 4 (validation specific to high-pressure XRD; screening, not refinement) is sound.

**Claims affected.** C-01, C-02, D-03, D-05, F-05.

**What would close it.** A table of manual versus automated sample frames and peaks with counts of agreements, misses and extras, on frames not used for tuning, plus a second dataset.

## Topic 7: Workload comparison

**What the paper does.** States "more than two months" manual against "overnight" automated (Abstract; Secs. 3.1, 3.5, 5).

**What standard practice requires.** The two efforts should cover the same task, with hardware, versions and setup cost stated (P-26, P-28; C-005 for the general principle of documenting what is needed to repeat an analysis).

**Assessment.** Gap: no timings, hardware or breakdown; scopes may differ (Sec. 3.1 and Sec. 3.5 word the manual task differently); development, library construction and tuning are not counted; the dataset is a stated best case.

**Claims affected.** C-03.

**What would close it.** The run log and the breakdown of the manual effort.

## Topic 8: Availability of data, code and supplementary material

**What the paper does.** Code under the MIT licence on GitHub, PyPI and Zenodo (doi:10.5281/zenodo.21511143), with the validation scripts; the dataset is "the subject of a separate study in preparation"; a "referee-private archive" is available to editor and referees on request; raw frames are not included (p. 11). Supplementary Material is referred to (p. 5) and was not supplied.

**What standard practice requires.** Data for the main results in an archive with an identifier, or a reason; code in a repository (P-1, P-2; the FAIR principles and reproducibility practice are the general reference).

**Assessment.** Sound for code (open source, archived, scripts distributed). Gap for data: the integrated patterns behind every figure are available only to referees on request, so readers cannot reanalyse them. The PyPI page was reachable; the GitHub and Zenodo hosts were not from this environment, so the repository's content was not read.

**Claims affected.** A-05, all of Groups C and D indirectly.

**What would close it.** A public archive of the integrated 1D patterns and the output tables (peaks, assignments, tracks, clusters) for the 1288 frames.

## Topic 9: Internal consistency of numbers

**What the paper does.** Many numbers are given in Secs. 3.1–3.4.

**What standard practice requires.** The numbers should recompute from each other and agree across sections (P-16, P-17).

**Assessment.** Mostly sound: 14 395/17 143 = 84.0%, 12 958/14 395 = 90.0%, 14 395 − 12 958 = 1437, 1437 + 1569 = 3006, 48/1288 ≈ 3.7% all recompute. Gaps: 6626 + 6330 = 12 956 ≠ 12 958 (D-02); 22 × 56 = 1232 ≠ 1288, and the 1.0–1.5 GPa patterns of Fig. 3 lie below the stated 3.5–50.7 GPa (B-01); the abstract's 90% omits "first-pass".

**Claims affected.** B-01, D-01, D-02.

**What would close it.** A frame table and a corrected count.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8; A-05 |
| P-2 | Code and analysis detail | not enough detail to tell | Topics 1, 8; A-01 |
| P-3 | Uncertainty stated | departs | B-03; E-01; Topic 4 |
| P-4 | Uncertainty carried through | departs | E-01, E-02; Topic 4 |
| P-5 | Calibration described | departs | B-02; Topic 1 |
| P-6 | Control comparison | departs | A-04; C-01; E-03 |
| P-7 | Protection against expectation | departs | C-01; Topic 6 |
| P-8 | Alternatives tested | departs | A-03; D-03; D-05 |
| P-9 | Processing steps described | departs | A-01; Topics 1–3, 5 |
| P-10 | Unprocessed data available | departs | D-06; Topic 8 |
| P-11 | Robustness to processing choices | departs | A-03; D-03; Topic 3 |
| P-12 | Evidence matched to tier-3 claims | not applicable | Registry (no tier-3 claim); D-05 |
| P-13 | Independent lines of evidence | departs | C-01 |
| P-14 | Conclusions matched to results | departs | D-05, D-06, F-03 |
| P-15 | Values beyond established limits | complies | Topic 9; E-02 |
| P-16 | Same values everywhere | departs | B-01; D-02; Topic 9 |
| P-17 | Numbers recompute | departs | B-01; D-02; Topic 9 |
| P-18 | Figures show what text says | departs | C-01; D-04; Fig. 3 axis |
| P-19 | Separate panels show separate data | not applicable | C-01 (panels are two analyses of the same data) |
| P-20 | Number of independent samples | departs | Topic 6; F-05 |
| P-21 | Analysis choices disclosed | departs | B-03; C-02; E-03 |
| P-22 | Scatter fits the measurement | not enough detail to tell | E-01 |
| P-23 | Pressure scales named | departs | B-02; E-01 |
| P-24 | EOS applied within its range | not enough detail to tell | E-01; ref_8 |
| P-25 | Quantitative validation against ground truth | departs | C-01, C-02; D-03 |
| P-26 | Time saving documented | departs | C-03 |
| P-27 | Fit-quality criteria numeric | departs | Topic 2 |
| P-28 | Parameters and versions for reproduction | not enough detail to tell | Topics 2, 7, 8 |

## Effect on verdicts

No verdict changed.
