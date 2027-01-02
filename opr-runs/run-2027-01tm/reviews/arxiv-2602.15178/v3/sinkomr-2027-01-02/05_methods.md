# Phase 5: Methods deep-dive

## Topic 1: Vortex spectroscopy

**What the paper does.** dI/dV grid over 80 × 80 nm2 at 40 mK, 2 T, normal-metal PtIr or W tip; a zero-field zero-bias map of the same field (p. 4, 8, 11).

**What standard practice requires.** Measured energy resolution, set-point and modulation; for a Majorana candidate, the peak followed in space, field, temperature and barrier [C-001], and the level sequence [C-003].

**Assessment.** Sound: millikelvin grid spectroscopy over several vortices with a zero-field reference is a strong data set. Gap: resolution, modulation, bias step, grid size and set-point are not in the main text, and one field is analysed.

**Claims affected.** A-05, C-05, C-06, C-08.

**What would close it.** A methods table of settings and measured resolution; field and barrier series.

## Topic 2: Lorentzian deconvolution

**What the paper does.** Second-derivative seeds, multiple-Lorentzian least squares within |V| < 0.75 mV, superconducting pixels excluded, R² (p. 6-7).

**What standard practice requires.** Stated peak number, bounds, background and residuals; check of parameters at bounds. This is the reviewer's judgement; no benchmark source was verified for it.

**Assessment.** Gap. The window edge sits on the expected first integer level (0.74 meV); C1 and C2 histograms pile up at both edges and C0 has edge entries (Fig. 3c); a background term is not stated; one example fit is shown.

**Claims affected.** B-03, B-07, B-08, C-02, C-06.

**What would close it.** Wider window, explicit background or coherence-peak terms, bound-hit fraction, per-pixel R² map, sensitivity of C0 maps to the number of peaks.

## Topic 3: Unsupervised clustering

**What the paper does.** Peak features plus zero-bias proximity and symmetry; PCA and kNN outlier removal; UMAP; HDBSCAN; three clusters; positions excluded (p. 6).

**What standard practice requires.** Stability to settings and features, and comparison with a simple baseline (reviewer's judgement, unverified).

**Assessment.** Sound: excluding position makes the spatial grouping of C0 at vortices an informative consistency check. Gap: no stability test, baseline or synthetic validation in the main text; zero-bias proximity as a feature builds in the near-zero cluster.

**Claims affected.** B-07, B-08, E-03, E-04.

**What would close it.** Re-clustering across settings; energy-window baseline; synthetic spectra.

## Topic 4: Vortex classification and defect correlation

**What the paper does.** Circles vortices red or blue from the C0 map, circles nine zero-field spots, and compares distances (Fig. 4).

**What standard practice requires.** Pre-stated criteria, many vortices, a null model; Machida et al. used cross-correlation against several disorder maps [C-002].

**Assessment.** Gap: both selections are visual; seven vortices in one field. Sound: the distance ordering is real in the plotted data (D-02), and the colour-scale ratio supports the red/blue intensity difference (C-02).

**Claims affected.** C-03, C-06, D-01, D-03, D-04.

**What would close it.** Numerical criteria, repeats across fields of view and fields, a permutation or random-position null.

## Topic 5: Internal consistency and presentation

**What the paper does.** Figures 1-4 and captions.

**What standard practice requires.** Labels, scale bars and colours that match the text.

**Assessment.** Gap: Fig. 1b scale bar (about 2.6 times off); Fig. 1a bar implies about 56 nm for a "64 × 64 nm2" image; Fig. 3 caption says black and red lines where the plot is blue and orange; Fig. 4a is "modeled LDOS" in the caption and raw data in the text; cleave temperature 82 K and 83 K.

**Claims affected.** A-06, A-07.

**What would close it.** Corrected figures and captions.

## Topic 6: Availability

**What the paper does.** Data on request; code on GitHub (v3). The published version reports a public repository for data and scripts [C-010].

**What standard practice requires.** Public data and versioned code.

**Assessment.** Gap in v3; apparently closed for data in the published version (repository not opened).

**Claims affected.** E-04, E-05.

**What would close it.** The repository identifier in the preprint, with parameters and versions.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data, code, repeatability | departs | Topic 6; E-04 |
| P-2 | Uncertainties and calibration | departs | Topic 1; C-01, C-03 |
| P-3 | Controls, expectation, alternatives | departs | C-06, D-03 |
| P-4 | Processing described and robust | departs | Topic 2 |
| P-5 | Evidence proportionate to claims | departs | C-05, C-06 |
| P-6 | Internal consistency of figures | departs | Topic 5; A-07 |
| P-7 | Sample size and selection rules | departs | Topic 4; D-03 |
| P-8 | Energy resolution stated | not enough detail to tell | A-05 |
| P-9 | Field, temperature, barrier, non-splitting | departs | C-05, C-08 |
| P-10 | Bound-state level sequence | departs | C-05, C-06 |
| P-11 | Fit details and bound hits | departs | Topic 2; B-03 |
| P-12 | Cluster stability and baseline | departs | Topic 3; B-07 |
| P-13 | Defect correlation test | departs | Topic 4; D-01, D-03 |

## Effect on verdicts

No verdict changed.
