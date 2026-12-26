# Phase 5: Methods deep-dive

## Topic 1: Test set and ground truth

**What the paper does.** 61 pristine and 69 stress patterns (Fig. 2a), commercial powders mixed by SpeedMixer (Methods 8). Compositions and weighed fractions of the pristine mixtures are not listed.

**What standard practice requires.** The composition behind each test label stated and checked independently of the method under test.

**Assessment.** Gap. Fig. S8 shows a labelled four-phase pattern without MnO2 reflections and with unlisted MnO reflections. 24 stress patterns are numerical shifts. Sound: the test patterns are measured separately from the literature patterns used for tuning, and noisy short scans make a demanding test.

**Claims affected.** B-01, B-03, B-09.

**What would close it.** A per-pattern table (truth, weighed fractions, predictions).

## Topic 2: Benchmark design

**What the paper does.** Four baselines retrained on the 365-phase catalog; XRD-AutoAnalyzer truncated to one forward pass; custom search-match (p. 28). Top-15 candidates of each go to DARA.

**What standard practice requires.** Each baseline run as designed [C-001, C-002] with comparable data and tuning.

**Assessment.** Gap. The multiphase mechanism of one baseline was removed, the others were designed for different outputs [C-002, C-008], and only GALAXI is reported as tuned on experimental data. Sound: the same downstream refinement and grouping are applied to all, and departures are disclosed. A DARA-only ablation is given (Fig. 6), which is a useful control.

**Claims affected.** B-07.

**What would close it.** The runs listed under B-07.

## Topic 3: Statistics and scoring

**What the paper does.** Micro-averaged precision, recall and F1 at the level of 0.90-similarity groups (Methods 5, 6). One training per configuration; no intervals.

**What standard practice requires.** Sample size and uncertainty with each score; numbers reproducible across figures.

**Assessment.** Gap. About 150 phase calls give a binomial standard error near 0.02 (assumption: independent calls), comparable to many sweep differences. Fig. S2 per-class precisions cannot pool to the reported 0.941. Sound: the metric equations are stated and grouping is illustrated (Figs. S3, S4).

**Claims affected.** B-03, B-04, A-04, A-07.

**What would close it.** Bootstrap over patterns, seed repeats, exact-CIF scores, one results file.

## Topic 4: Rietveld refinement and quantification

**What the paper does.** Modified DARA picks phases and weight fractions (Methods 4). No R factors shown.

**What standard practice requires.** Judge fits by residuals, fit indices and physical sense [C-009, C-010]; check fractions against known mixtures or element balance (reviewer's recommendation).

**Assessment.** Gap. Fe balance fails at 550 and 575 C; a rutile dropout at 275 C in the CaTiO3 series; a spurious phase in a single-phase sample (Fig. S10). Sound: observed-calculated overlays are shown for failure cases.

**Claims affected.** D-01, D-02, D-06, D-07.

**What would close it.** R factors per fit, refined versus weighed table, balance checks.

## Topic 5: Preprocessing and synthetic training

**What the paper does.** Savitzky-Golay, two-pass SNIP, noise gating and power-law magnification (Methods 3.1); detailed artifact model (Methods 2); one-factor sweeps (Table S1).

**What standard practice requires.** Each step specified with parameters and shown robust.

**Assessment.** Mostly sound: the steps and sweeps are unusually complete. Gaps: the SNIP iteration window of the local pass is not given; it is not clear whether the noise estimate is on the same scale as the max-normalised signal that it gates; goniometer radius is missing; several text summaries of the sweeps overstate them.

**Claims affected.** A-06, A-07.

**What would close it.** The released code (not inspected here) or one sentence per item.

## Topic 6: Robustness tests

**What the paper does.** CNN probability of the correct phase against perturbation size (Fig. 4, Fig. S5).

**What standard practice requires.** Both sensitivity and specificity of the full pipeline.

**Assessment.** Gap: sensitivity only, 1-3 compounds per artifact, levels 0.4 deg and 0.2 mm listed but not plotted. Sound: perturbations are taken beyond the training range and the failures are reported.

**Claims affected.** C-01, C-02, C-06.

**What would close it.** Full-pipeline scores per stress series.

## Topic 7: Availability

**What the paper does.** Names code, data and model repositories (p. 19).

**What standard practice requires.** Public, identified repositories.

**Assessment.** As stated, sound; not opened in this review.

**Claims affected.** E-06, E-07.

**What would close it.** Inspection of the repositories.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | not enough detail to tell (not opened) | Topic 7; E-07 |
| P-2 | Uncertainties on scores | departs | Topic 3 |
| P-3 | Control isolating the advantage | departs | Topic 2; A-04, B-07 |
| P-4 | Tuning and omissions disclosed | departs in part (two levels not plotted) | Topic 6; C-04, C-05 |
| P-5 | Processing specified and robust | complies, small gaps | Topic 5 |
| P-6 | Evidence proportionate to claims | departs | C-01, C-02, E-04 |
| P-7 | Numbers consistent | departs | A-05, B-03, B-06, B-08, D-05, E-03 |
| P-8 | Sample size | departs for stress series | Topic 6 |
| P-9 | Ground truth checked | departs | Topic 1; B-09 |
| P-10 | Fractions and fit quality checked | departs | Topic 4; D-02 |
| P-11 | Baselines run as designed | departs | Topic 2; B-07 |

## Effect on verdicts

No verdict changed.
